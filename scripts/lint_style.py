#!/usr/bin/env python3
"""lint_style.py - static style checks for ProofBot Lean drafts, per upstream conventions.

The authoritative checks are upstream's own in-Lean linters (copyright, category, AMS,
category docstring, module docstring, LaTeX docstring, namespace, stubs, imports,
formal_proof/Palomar). `scripts/check_draft.sh` turns all of them on, exactly as the
formal-conjectures `FormalConjectures` lean_lib does, so this script does NOT re-implement
them. It adds the cheap, Lean-free checks that upstream reviewers enforce by hand or that the
linters cannot see, and runs in milliseconds (useful as a pre-commit hook and first CI step).

Modes (auto-detected per file, override with --mode):
  fc  - google-deepmind/formal-conjectures problem file (CONTRIBUTING.md "File structure
        conventions" and "Style guidelines").
  fp  - google-deepmind/formal-papers work file (AGENTS.md sections 4-6).

Usage: scripts/lint_style.py [--mode fc|fp] [--json] FILE_OR_DIR...
Exit 1 if any ERROR is found; WARNs never fail.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

FC_HEADER = """/-
Copyright {year} The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
"""
FC_HEADER_RE = re.compile(re.escape(FC_HEADER).replace(re.escape("{year}"), r"(\d{4})"))
CATEGORIES = ("research open", "research solved", "textbook", "API", "test")
ATTR_DECL_RE = re.compile(
    r"(?P<doc>/--(?:(?!-/).)*?-/\s*)?@\[(?P<attrs>[^\]]*)\]\s*"
    r"(?:(?:private|protected|noncomputable)\s+)*(?P<kw>theorem|lemma|def|abbrev)\s+"
    r"(?P<name>[^\s:({\[]+)", re.S)


def detect_mode(text: str) -> str:
    if re.search(r"^\s*namespace\s+(Papers\.|PaperLib\b)", text, re.M) or \
            "Released under Apache 2.0 license" in text:
        return "fp"
    return "fc"


def strip_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return re.sub(r"--[^\n]*", "", text)


def lint(path: pathlib.Path, mode: str | None) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    mode = mode or detect_mode(text)
    code = strip_comments(text)
    out: list[dict] = []

    def add(level, msg, line=None):
        out.append({"file": str(path), "line": line, "level": level, "mode": mode, "msg": msg})

    def lineno(idx):
        return text.count("\n", 0, idx) + 1

    # ---- common -----------------------------------------------------------
    for i, ln in enumerate(text.splitlines(), 1):
        if len(ln) > 100 and not ln.lstrip().startswith(("import", "public import", "http")) \
                and "http" not in ln:
            add("WARN", f"line longer than 100 columns ({len(ln)})", i)
    if re.search(r"^\s*axiom\s", code, re.M):
        add("ERROR", "new `axiom` declarations are not allowed")
    if re.search(r"^\s*opaque\s", code, re.M):
        add("ERROR", "`opaque` placeholder declarations are not allowed")
    if re.search(r"^\s*open\s+(scoped\s+)?Classical\b", code, re.M) and \
            not re.search(r"open\s+Classical\s+in", code):
        add("WARN", "global `open Classical`; prefer `open Classical in` (upstream openClassical linter)")
    if re.search(r"^\s*(#eval|#print|#check|#exit)\b", code, re.M):
        add("ERROR", "leftover #eval/#print/#check/#exit command")
    if not re.search(r"^\s*namespace\s+\S+", code, re.M):
        add("ERROR", "no `namespace`: every declaration must be inside a namespace")
    if not re.search(r"^module\s*$", code, re.M):
        add("ERROR", "missing `module` header (files are Lean modules upstream)")

    if mode == "fc":
        m = FC_HEADER_RE.match(text)
        if not m:
            add("ERROR", "copyright header is not the canonical formal-conjectures header "
                         "(no extra lines allowed inside it)", 1)
        if not re.search(r"^public import FormalConjecturesUtil\s*$", code, re.M):
            add("WARN", "does not `public import FormalConjecturesUtil`")
        if not re.search(r"^@\[expose\] public section", code, re.M):
            add("ERROR", "missing `@[expose] public section` (otherwise all declarations are private)")
        mdoc = re.search(r"/-!(.*?)-/", text, re.S)
        if not mdoc:
            add("ERROR", "missing module docstring `/-! # Title ... -/`")
        else:
            body = mdoc.group(1)
            if not re.search(r"^\s*#\s+\S", body, re.M):
                add("ERROR", "module docstring has no `# Title` line")
            if not re.search(r"\*?References?:\*?", body) or "http" not in body:
                add("ERROR", "module docstring needs a `*Reference:* [..](https://..)` link")
        decls = list(ATTR_DECL_RE.finditer(text))
        n_research = 0
        for d in decls:
            attrs, name, kw = d.group("attrs"), d.group("name"), d.group("kw")
            ln = lineno(d.start("attrs"))
            cats = re.findall(r"category\s+(research\s+open|research\s+solved|textbook|API|test)", attrs)
            if kw in ("theorem", "lemma"):
                if len(cats) != 1:
                    add("ERROR", f"`{name}` needs exactly one @[category ...] (found {len(cats)})", ln)
                if not re.search(r"\bAMS(\s+\d+)+", attrs):
                    add("ERROR", f"`{name}` needs at least one AMS subject tag", ln)
                if cats and cats[0].startswith("research"):
                    n_research += 1
                    if not d.group("doc"):
                        add("ERROR", f"research statement `{name}` needs a docstring", ln)
                if "question value" in attrs and f"{name}.answer" not in text and \
                        ".answer" not in text:
                    add("ERROR", f"`{name}` is @[question value] but no `{name}.answer` def", ln)
                if "formal_proof" in attrs and "palomar-registry.org" not in attrs and \
                        cats and cats[0] == "research solved":
                    add("WARN", f"`{name}`: research-solved formal_proof link should be a Palomar entry", ln)
        for m in re.finditer(r"^\s*(?:noncomputable\s+)?def\s+([^\s:({\[]+)[^\n]*?:=\s*sorry\b",
                             code, re.M):
            if not m.group(1).endswith(".answer"):
                add("ERROR", f"placeholder definition `{m.group(1)} := sorry` (only `<thm>.answer` may be sorry)",
                    lineno(m.start()))
        if n_research == 0:
            add("WARN", "no `research open|solved` statement in file")
    else:  # fp
        if "Released under Apache 2.0 license as described in the file LICENSE." not in text[:2000]:
            add("ERROR", "missing formal-papers Apache header line "
                         "(`Released under Apache 2.0 license as described in the file LICENSE.`)", 1)
        if re.search(r"@\[expose\]\s+public section", code):
            add("ERROR", "formal-papers forbids blanket `@[expose] public section`; use `public section`")
        if re.search(r"\bsorry\b", code):
            add("ERROR", "formal-papers requires 0 `sorry`")
        if re.search(r"^\s*(theorem|lemma|def)\s", code, re.M) and \
                not re.search(r"^\s*namespace\s+(Papers\.\S+|PaperLib)", code, re.M):
            add("ERROR", "declarations must live in `namespace Papers.<mod_id>` (or `PaperLib`)")
        if re.search(r"\b(arXiv|preprint|unrefereed)\b", text, re.I) and \
                re.search(r"^\s*megatheorem\s", code, re.M):
            add("WARN", "file mentions a preprint and declares a megatheorem: unrefereed results must be "
                        "explicit Prop hypotheses, never megatheorems (AGENTS.md section 5)")
        for m in re.finditer(r"@\[[^\]]*nolint[^\]]*\]", code):
            add("WARN", "`@[nolint]` needs an upstream allowlist entry", lineno(m.start()))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--mode", choices=["fc", "fp"])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    files: list[pathlib.Path] = []
    for p in map(pathlib.Path, a.paths):
        files += sorted(p.rglob("*.lean")) if p.is_dir() else [p]
    findings = [f for p in files for f in lint(p, a.mode)]
    if a.json:
        print(json.dumps({"files": [str(f) for f in files], "findings": findings,
                          "pass": not any(f["level"] == "ERROR" for f in findings)}, indent=2))
    else:
        for f in findings:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"{f['level']:5} [{f['mode']}] {loc}: {f['msg']}")
        n_err = sum(f["level"] == "ERROR" for f in findings)
        print(f"lint_style: {len(files)} file(s), {n_err} error(s), "
              f"{sum(f['level'] == 'WARN' for f in findings)} warning(s)", file=sys.stderr)
    return 1 if any(f["level"] == "ERROR" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
