#!/usr/bin/env bash
# check_draft.sh - build one ProofBot draft against the pinned formal-conjectures
# toolchain, print the axioms of every declaration it defines, and emit a JSON report.
#
# Usage:
#   scripts/check_draft.sh <draft.lean> [--out report.json] [--strict] [--allow-axiom NAME]...
#   scripts/check_draft.sh --project lean-paperlib <draft.lean> ...   (formal-papers mode)
#   scripts/check_draft.sh --mode fp <draft.lean>   (formal-papers rules, but elaborated in ../lean:
#                                                    a cheap syntax/axiom check for PaperLib-free files)
#
# Exit codes: 0 = pass, 1 = build/lint failure or unexpected axiom, 2 = usage error.
#
# Axiom policy (mirrors upstream):
#   * always allowed: propext, Classical.choice, Quot.sound ("standard Lean axioms");
#   * sorryAx: allowed on `@[category research open|research solved]` statements and on
#     `<thm>.answer` definitions (formal-conjectures convention: statements are `sorry`).
#     On any other declaration (API / test / textbook lemmas, helper defs) it is reported as
#     `unproved`; that is a warning by default and a failure with --strict.
#   * formal-papers mode (--project lean-paperlib, or --mode fp): sorryAx is never allowed; private
#     `*.megatheoremAx` axioms from PaperLib are allowed, as `lake exe axioms` does upstream.
#   * anything else (Lean.ofReduceBool, Lean.trustCompiler, user `axiom`s, ...) fails.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT="lean"
MODE=""
OUT=""
STRICT=0
EXTRA_ALLOW=()
FILE=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --out) OUT="$2"; shift 2 ;;
    --strict) STRICT=1; shift ;;
    --allow-axiom) EXTRA_ALLOW+=("$2"); shift 2 ;;
    --project) PROJECT="$2"; shift 2 ;;
    --mode) MODE="$2"; shift 2 ;;
    -h|--help) sed -n '2,22p' "$0"; exit 0 ;;
    *) if [[ -z "$FILE" ]]; then FILE="$1"; shift; else echo "unexpected arg: $1" >&2; exit 2; fi ;;
  esac
done
[[ -n "$FILE" && -f "$FILE" ]] || { echo "usage: $0 <draft.lean> [--out f.json] [--strict]" >&2; exit 2; }
FILE_ABS="$(cd "$(dirname "$FILE")" && pwd)/$(basename "$FILE")"
PROJ_DIR="$ROOT/$PROJECT"
[[ -f "$PROJ_DIR/lakefile.toml" ]] || { echo "no Lake project at $PROJ_DIR" >&2; exit 2; }
export PATH="$HOME/.elan/bin:$PATH"
if [[ -z "$MODE" ]]; then [[ "$PROJECT" == "lean-paperlib" ]] && MODE=fp || MODE=fc; fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
CHECK="$TMP/$(basename "$FILE")"
cp "$FILE_ABS" "$CHECK"
# Append an axiom dump for every non-internal declaration defined in this file.
cat >> "$CHECK" <<'LEAN'

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  for (n, ci) in env.constants.map₂.toList do
    if n.isInternalDetail then continue
    let kind := match ci with
      | .thmInfo _ => "theorem" | .defnInfo _ => "def" | .axiomInfo _ => "axiom"
      | .opaqueInfo _ => "opaque" | _ => "other"
    let axs ← liftCoreM <| Lean.collectAxioms n
    logInfo m!"PROOFBOT_AXIOMS\t{n}\t{kind}\t{",".intercalate (axs.toList.map toString)}"
LEAN

if [[ "$MODE" == "fc" ]]; then
  # Same options as upstream's `FormalConjectures` lean_lib plus the package-wide ones
  # (formal-conjectures lakefile.toml at the pinned commit), and `--wfail`.
  OPTS=(-DwarningAsError=true -Dwarn.sorry=false -DautoImplicit=false -DrelaxedAutoImplicit=false
        -Dpp.unicode.fun=true
        -Dweak.linter.style.copyright.formalConjectures=true -Dweak.linter.style.namespace=true
        -Dweak.linter.style.stubs=true -Dweak.linter.style.openClassical=true
        -Dweak.linter.style.ams_attribute=true -Dweak.linter.style.category_attribute=true
        -Dweak.linter.style.conditional_formal_proof=true -Dweak.linter.style.moduleDocstring=true
        -Dweak.linter.style.latex_docstring=true -Dweak.linter.style.imports=true
        -Dweak.linter.privateModule=true)
else
  # formal-papers lakefile.toml leanOptions (warningAsError, warn.sorry, Mathlib standard set).
  OPTS=(-DwarningAsError=true -Dwarn.sorry=true -DautoImplicit=false -DrelaxedAutoImplicit=false
        -Dpp.unicode.fun=true -DmaxSynthPendingDepth=3 -Dweak.linter.mathlibStandardSet=true
        -Dweak.linter.flexible=true -Dweak.linter.style.longFile=1500)
fi

set +e
( cd "$PROJ_DIR" && lake env lean "${OPTS[@]}" "$CHECK" ) > "$TMP/out.txt" 2>&1
RC=$?
set -e

PROOFBOT_PROJ_DIR="$PROJECT" python3 - "$FILE_ABS" "$TMP/out.txt" "$RC" "$STRICT" "$MODE" "$OUT" "$ROOT" "${EXTRA_ALLOW[@]:-}" <<'PY'
import json, os, re, sys, subprocess, datetime, pathlib, hashlib
src, outp, rc, strict, mode, out, root = sys.argv[1:8]
project = "lean" if mode == "fc" else "fp"
extra = [a for a in sys.argv[8:] if a]
rc, strict = int(rc), strict == "1"
text = pathlib.Path(src).read_text()
log = pathlib.Path(outp).read_text().replace(str(pathlib.Path(outp).parent) + "/", "")
STANDARD = {"propext", "Classical.choice", "Quot.sound"} | set(extra)

# category of each theorem, from `@[category ...]` immediately preceding `theorem|lemma NAME`
cats = {}
for m in re.finditer(r"@\[([^\]]*?)\]\s*(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma)\s+([^\s:({\[]+)", text, re.S):
    cm = re.search(r"category\s+(research\s+open|research\s+solved|textbook|API|test)", m.group(1))
    if cm:
        cats[m.group(3).split(".")[-1]] = re.sub(r"\s+", " ", cm.group(1))

decls, problems, warnings = [], [], []
for line in log.splitlines():
    i = line.find("PROOFBOT_AXIOMS\t")
    if i < 0:
        continue
    _, name, kind, axs = line[i:].split("\t", 3)
    axs = [a for a in axs.strip().split(",") if a]
    short = name.split(".")[-1].strip("«»")
    cat = cats.get(short)
    bad = []
    for a in axs:
        if a in STANDARD:
            continue
        if project != "lean" and a.endswith(".megatheoremAx"):
            continue
        if a == "sorryAx" and project == "lean":
            if (kind == "theorem" and cat in ("research open", "research solved")) or \
               (kind == "def" and short == "answer"):
                continue
            msg = f"{name}: uses sorryAx but is not a research statement (category={cat})"
            (problems if strict else warnings).append(msg)
            continue
        bad.append(a)
    if project == "lean" and kind == "theorem" and cat == "research open" and "sorryAx" not in axs:
        # upstream scripts/check_category_warnings.py: this one is blocking
        problems.append(f"{name}: categorised `research open` but has a sorry-free proof")
    if kind == "axiom":
        bad.append("<declares an axiom>")
    if bad:
        problems.append(f"{name}: unexpected axioms {bad}")
    decls.append({"name": name, "kind": kind, "category": cat, "axioms": axs,
                  "unexpected": bad})

errors = [l for l in log.splitlines() if ": error" in l]
if rc != 0:
    problems.append(f"lean exited with code {rc} ({len(errors)} error line(s))")
if not decls and rc == 0:
    problems.append("no declarations found (axiom dump missing?)")

def git(*a):
    try:
        return subprocess.check_output(["git", "-C", root, *a], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None
proj_dir = os.environ.get("PROOFBOT_PROJ_DIR", "lean")
manifest = pathlib.Path(root, proj_dir, "lake-manifest.json")
pins = {}
if manifest.exists():
    for p in json.loads(manifest.read_text())["packages"]:
        pins[p["name"]] = p["rev"]
report = {
    "file": str(pathlib.Path(src).resolve().relative_to(pathlib.Path(root).resolve()))
            if str(pathlib.Path(src).resolve()).startswith(str(pathlib.Path(root).resolve())) else src,
    "sha256": hashlib.sha256(text.encode()).hexdigest(),
    "project": proj_dir,
    "mode": mode,
    "toolchain": pathlib.Path(root, proj_dir, "lean-toolchain").read_text().strip(),
    "pins": {k: v for k, v in pins.items() if k in ("formal_conjectures", "mathlib", "FormalPapers", "PaperLib")},
    "proofbot_commit": git("rev-parse", "HEAD"),
    "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "lean_exit_code": rc,
    "strict": strict,
    "declarations": decls,
    "warnings": warnings,
    "problems": problems,
    "diagnostics": [l for l in log.splitlines() if "PROOFBOT_AXIOMS" not in l][:200],
    "pass": not problems,
}
js = json.dumps(report, indent=2, ensure_ascii=False)
if out:
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out).write_text(js + "\n")
print(js)
status = "PASS" if report["pass"] else "FAIL"
print(f"[check_draft] {status} {report['file']}: {len(decls)} decls, "
      f"{len(problems)} problem(s), {len(warnings)} warning(s)", file=sys.stderr)
for p in problems:
    print(f"  problem: {p}", file=sys.stderr)
for w in warnings:
    print(f"  warning: {w}", file=sys.stderr)
sys.exit(0 if report["pass"] else 1)
PY
