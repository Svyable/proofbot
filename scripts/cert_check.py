#!/usr/bin/env python3
"""cert_check.py - validate ProofBot computation certificates and re-run their checkers.

For each certificate (default: every `**/certs/*.json` in the repo):
  1. validate against schemas/certificate.schema.json (jsonschema if installed; otherwise a
     reduced structural check, reported as such);
  2. recompute SHA-256 of every input/output artifact (`path` relative to the repo root, or
     the canonical JSON of an inline `value`) and compare with the recorded hash;
  3. re-run `checker.command` from the repo root (or checker.cwd), with `{cert}` replaced by
     the certificate path, and require exit 0 (and `expect_stdout_regex`, if given).
     If a module in `checker.requires` is not importable the certificate is SKIPPED
     (FAIL with --strict).

Also validates claim ledgers (`**/ledger*.json`) against schemas/claim-ledger.schema.json
with --ledgers, including the rule that VERIFIED-COMPUTE rows point at a certificate that
exists and passes.

Usage: scripts/cert_check.py [--no-run] [--strict] [--ledgers] [--json out.json] [CERT.json ...]
Exit 1 if anything FAILs.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import shlex
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".lake", ".git", "node_modules", ".venv"}


def canon_value_sha(v) -> str:
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def file_sha(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_validator(schema_path: pathlib.Path):
    schema = json.loads(schema_path.read_text())
    try:
        import jsonschema  # type: ignore
        cls = jsonschema.validators.validator_for(schema)
        cls.check_schema(schema)
        v = cls(schema, format_checker=jsonschema.FormatChecker())
        return (lambda doc: [f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
                             for e in v.iter_errors(doc)]), "jsonschema"
    except ImportError:
        def reduced(doc):
            errs = [f"missing required key {k!r}" for k in schema.get("required", []) if k not in doc]
            extra = set(doc) - set(schema.get("properties", {}))
            if schema.get("additionalProperties") is False and extra:
                errs.append(f"unknown keys {sorted(extra)}")
            return errs
        return reduced, "reduced (pip install jsonschema for full validation)"


def find(pattern_dirs: str) -> list[pathlib.Path]:
    out = []
    for p in ROOT.rglob("*.json"):
        if SKIP_DIRS & set(p.relative_to(ROOT).parts):
            continue
        if pattern_dirs == "certs" and p.parent.name == "certs":
            out.append(p)
        if pattern_dirs == "ledgers" and re.match(r"ledger.*\.json$", p.name):
            out.append(p)
    return sorted(out)


def check_cert(path: pathlib.Path, validate, run: bool, strict: bool) -> dict:
    rel = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    res = {"certificate": rel, "status": "PASS", "problems": [], "notes": []}
    try:
        doc = json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        res.update(status="FAIL", problems=[f"unreadable JSON: {e}"])
        return res
    res["id"] = doc.get("id")
    res["problems"] += [f"schema: {e}" for e in validate(doc)]
    for kind in ("inputs", "outputs"):
        for a in doc.get(kind, []) or []:
            if "path" in a:
                f = (ROOT / a["path"]).resolve()
                if not f.exists():
                    res["problems"].append(f"{kind}.{a.get('name')}: missing file {a['path']}")
                elif a.get("sha256") and file_sha(f) != a["sha256"]:
                    res["problems"].append(f"{kind}.{a.get('name')}: sha256 mismatch for {a['path']}")
            elif "value" in a and a.get("sha256") and canon_value_sha(a["value"]) != a["sha256"]:
                res["problems"].append(f"{kind}.{a.get('name')}: sha256 mismatch for inline value")
    ch = doc.get("checker") or {}
    if run and ch.get("command") and not res["problems"]:
        missing = [m for m in ch.get("requires", []) if importlib.util.find_spec(m) is None]
        if missing:
            msg = f"checker needs missing Python modules {missing}"
            if strict:
                res["problems"].append(msg)
            else:
                res["status"] = "SKIPPED"
                res["notes"].append(msg)
                return res
        cmd = ch["command"].replace("{cert}", shlex.quote(str(path)))
        try:
            p = subprocess.run(cmd, shell=True, cwd=ROOT / ch.get("cwd", "."), capture_output=True,
                               text=True, timeout=ch.get("timeout_s", 600))
            res["checker_exit"] = p.returncode
            res["checker_stdout_tail"] = p.stdout[-2000:]
            if p.returncode != 0:
                res["problems"].append(f"checker exited {p.returncode}: {p.stderr[-500:]}")
            rx = ch.get("expect_stdout_regex")
            if rx and not re.search(rx, p.stdout, re.M):
                res["problems"].append(f"checker stdout does not match {rx!r}")
        except subprocess.TimeoutExpired:
            res["problems"].append(f"checker timed out after {ch.get('timeout_s', 600)}s")
    elif not run:
        res["notes"].append("checker not run (--no-run)")
    if doc.get("result_kind") == "UNVERIFIED-NUMERIC":
        res["notes"].append("UNVERIFIED-NUMERIC: may not back a VERIFIED-COMPUTE ledger row")
    if res["problems"]:
        res["status"] = "FAIL"
    return res


def check_ledger(path: pathlib.Path, validate, cert_results: dict) -> dict:
    rel = str(path.relative_to(ROOT))
    res = {"ledger": rel, "status": "PASS", "problems": []}
    doc = json.loads(path.read_text())
    res["problems"] += [f"schema: {e}" for e in validate(doc)]
    for c in doc.get("claims", []):
        if c.get("status") == "VERIFIED-COMPUTE":
            cert = (c.get("verifier") or {}).get("certificate")
            if cert and cert_results.get(cert, {}).get("status") not in ("PASS",):
                res["problems"].append(f"{c['id']}: VERIFIED-COMPUTE but certificate {cert} "
                                       f"is {cert_results.get(cert, {}).get('status', 'not checked')}")
        if "COND-OAI381" in (c.get("tags") or []) and c.get("status", "").startswith("VERIFIED") \
                and c.get("status") != "VERIFIED-LEAN":
            res["problems"].append(f"{c['id']}: COND-OAI381 claims cannot be VERIFIED-* "
                                   "(except VERIFIED-LEAN of the conditional statement)")
    if res["problems"]:
        res["status"] = "FAIL"
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("certs", nargs="*")
    ap.add_argument("--no-run", action="store_true")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--ledgers", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    vcert, mode = load_validator(ROOT / "schemas/certificate.schema.json")
    certs = [pathlib.Path(c).resolve() for c in a.certs] or find("certs")
    results = [check_cert(c, vcert, not a.no_run, a.strict) for c in certs]
    by_path = {r["certificate"]: r for r in results}
    ledgers = []
    if a.ledgers:
        vled, _ = load_validator(ROOT / "schemas/claim-ledger.schema.json")
        ledgers = [check_ledger(p, vled, by_path) for p in find("ledgers")]
    print(f"cert_check: schema validation = {mode}")
    for r in results:
        print(f"{r['status']:7} {r['certificate']}" + (f"  [{'; '.join(r['notes'])}]" if r["notes"] else ""))
        for p in r["problems"]:
            print(f"        - {p}")
    for r in ledgers:
        print(f"{r['status']:7} {r['ledger']}")
        for p in r["problems"]:
            print(f"        - {p}")
    if not results:
        print("cert_check: no certificates found (nothing to do)")
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps({"validation": mode, "certificates": results,
                                                    "ledgers": ledgers}, indent=2) + "\n")
    return 1 if any(r["status"] == "FAIL" for r in results + ledgers) else 0


if __name__ == "__main__":
    sys.exit(main())
