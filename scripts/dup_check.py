#!/usr/bin/env python3
"""dup_check.py - flag possible duplicates of a planned contribution in the DeepMind repos.

Read-only. It never comments, opens, or edits anything upstream.

Sources searched for each keyword (case-insensitive; spaces, hyphens, underscores and
en-dashes in a keyword match each other, so "slice ribbon" also finds SliceRibbon):
  1. a local formal-conjectures checkout: file paths and file contents of
     FormalConjectures/ and FormalConjecturesForMathlib/;
  2. a local formal-papers checkout (optional, sparse PaperLib/ is enough): paths and contents;
     plus any --extra trees, e.g. TauCeti (PaperLib's upstream dependency, which already holds
     conjecture predicates such as CosmeticSurgeryConjecture and ZeemanConjecture);
  3. `gh search prs` and `gh search issues` on google-deepmind/formal-conjectures
     (open and closed) and, with --fp-prs, on google-deepmind/formal-papers.

Verdict per keyword (worst wins):
  UPSTREAM   - a file path, or a declaration/attribute/title line, on main matches;
  IN-FLIGHT  - an open PR or issue matches (coordinate, don't duplicate);
  CLOSED-PR  - only closed PRs/issues match (read why they were closed);
  MENTIONED  - the keyword only appears in comments/docstrings/citations on main;
  CLEAR      - nothing found. CLEAR is "not found by these searches", not proof of absence.

Usage:
  scripts/dup_check.py "slice ribbon" "Schoenflies"
  scripts/dup_check.py --fc ~/formal-conjectures --fp ~/formal-papers --fp-prs --json "11/8"
Defaults: --fc lean/.lake/packages/formal_conjectures, else ../formal-conjectures;
          --fp $FORMAL_PAPERS_DIR if set.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
FC_REPO = "google-deepmind/formal-conjectures"
FP_REPO = "google-deepmind/formal-papers"


def kw_regex(kw: str) -> re.Pattern:
    parts = [re.escape(p) for p in re.split(r"[\s_\-–—]+", kw.strip()) if p]
    return re.compile(r"[\s_\-–—]*".join(parts), re.I)


DECL_RX = re.compile(r"^\s*(@\[|(private |protected |public |noncomputable )*"
                     r"(theorem|lemma|def|abbrev|structure|class|megatheorem|inductive)\b|#\s)")


def _classify(line_text: str) -> str:
    return "decl" if DECL_RX.search(line_text) else "mention"


def grep_tree(base: pathlib.Path, subdirs: list[str], rx: re.Pattern, limit: int = 25):
    """Return (path_hits, content_hits, total). Uses ripgrep when available (PaperLib is GBs)."""
    path_hits, content_hits = [], []
    dirs = [base / sd for sd in subdirs if (base / sd).exists()]
    if not dirs:
        return [], [], 0
    rg = shutil.which("rg")
    if rg:
        p = subprocess.run([rg, "-n", "-i", "-m", "50", "-g", "*.lean", "--no-heading", "-e", rx.pattern,
                            *map(str, dirs)], capture_output=True, text=True)
        best: dict[str, dict] = {}  # one hit per file, preferring a declaration line
        for ln in p.stdout.splitlines():
            f, line, text = ln.split(":", 2)
            hit = {"file": str(pathlib.Path(f).relative_to(base)), "line": int(line),
                   "text": text.strip()[:140], "kind": _classify(text)}
            if f not in best or (best[f]["kind"] != "decl" and hit["kind"] == "decl"):
                best[f] = hit
        content_hits = list(best.values())
        p = subprocess.run([rg, "--files", "-g", "*.lean", *map(str, dirs)], capture_output=True, text=True)
        path_hits = [str(pathlib.Path(f).relative_to(base)) for f in p.stdout.splitlines()
                     if rx.search(str(pathlib.Path(f).relative_to(base)))]
    else:
        for d in dirs:
            for f in d.rglob("*.lean"):
                rel = str(f.relative_to(base))
                if rx.search(rel):
                    path_hits.append(rel)
                txt = f.read_text(encoding="utf-8", errors="ignore")
                hits = [(i, ln) for i, ln in enumerate(txt.splitlines(), 1) if rx.search(ln)]
                if hits:
                    i, ln = next(((i, ln) for i, ln in hits if _classify(ln) == "decl"), hits[0])
                    content_hits.append({"file": rel, "line": i, "text": ln.strip()[:140],
                                         "kind": _classify(ln)})
    content_hits.sort(key=lambda c: (c["kind"] != "decl", c["file"]))
    return sorted(set(path_hits))[:limit], content_hits[:limit], len(content_hits)


def gh_search(kind: str, repo: str, kw: str, limit: int = 30):
    q = f'"{kw}"' if re.search(r"[\s/]", kw) else kw  # exact phrase for multi-word keywords
    cmd = ["gh", "search", kind, q, "--repo", repo, "--limit", str(limit),
           "--json", "number,title,state,url,updatedAt"]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            return json.loads(p.stdout or "[]"), None
        if "rate limit" in (p.stderr or "").lower():
            time.sleep(20 * (attempt + 1))
            continue
        return [], p.stderr.strip()[:300]
    return [], "rate limited"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("keywords", nargs="+")
    ap.add_argument("--fc", help="formal-conjectures checkout")
    ap.add_argument("--fp", default=os.environ.get("FORMAL_PAPERS_DIR"), help="formal-papers checkout")
    ap.add_argument("--fp-prs", action="store_true", help="also search formal-papers PRs/issues")
    ap.add_argument("--extra", action="append", default=[p for p in [os.environ.get("TAUCETI_DIR")] if p],
                    help="extra Lean source tree to grep (repeatable), e.g. a TauCeti checkout "
                         "(PaperLib's upstream dependency; also $TAUCETI_DIR)")
    ap.add_argument("--no-gh", action="store_true", help="skip GitHub searches (offline)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    fc = pathlib.Path(a.fc) if a.fc else next(
        (p for p in [ROOT / "lean/.lake/packages/formal_conjectures", ROOT.parent / "formal-conjectures"]
         if (p / "FormalConjectures").exists()), None)
    fp = pathlib.Path(a.fp) if a.fp else None
    results = []
    rank = {"CLEAR": 0, "MENTIONED": 1, "CLOSED-PR": 2, "IN-FLIGHT": 3, "UPSTREAM": 4}
    for kw in a.keywords:
        rx = kw_regex(kw)
        r = {"keyword": kw, "fc_checkout": str(fc) if fc else None, "fp_checkout": str(fp) if fp else None,
             "fc_paths": [], "fc_content": [], "fc_content_total": 0, "fp_paths": [], "fp_content": [],
             "fp_content_total": 0, "prs": [], "issues": [], "errors": []}
        if fc:
            r["fc_paths"], r["fc_content"], r["fc_content_total"] = grep_tree(
                fc, ["FormalConjectures", "FormalConjecturesForMathlib"], rx)
        else:
            r["errors"].append("no formal-conjectures checkout found")
        if fp and fp.exists():
            r["fp_paths"], r["fp_content"], r["fp_content_total"] = grep_tree(fp, ["PaperLib"], rx)
        for ex in map(pathlib.Path, a.extra):
            ps, cs, _ = grep_tree(ex.parent, [ex.name], rx)
            r["fp_paths"] += ps
            r["fp_content"] += cs
        if not a.no_gh:
            repos = [FC_REPO] + ([FP_REPO] if a.fp_prs else [])
            for repo in repos:
                for kind, key in (("prs", "prs"), ("issues", "issues")):
                    items, err = gh_search(kind, repo, kw)
                    if err:
                        r["errors"].append(f"gh search {kind} {repo}: {err}")
                    for it in items:
                        it["repo"] = repo
                    r[key] += items
        verdict = "CLEAR"
        if r["fc_content"] or r["fp_content"]:
            verdict = "MENTIONED"
        if r["prs"] or r["issues"]:
            states = {i["state"].lower() for i in r["prs"] + r["issues"]}
            verdict = "IN-FLIGHT" if "open" in states else "CLOSED-PR"
        if r["fc_paths"] or r["fp_paths"] or any(
                c["kind"] == "decl" for c in r["fc_content"] + r["fp_content"]):
            verdict = "UPSTREAM"
        r["verdict"] = verdict
        results.append(r)

    overall = max((r["verdict"] for r in results), key=rank.get)
    if a.json:
        print(json.dumps({"overall": overall, "results": results}, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(f"== {r['keyword']!r}: {r['verdict']}")
            for p in r["fc_paths"][:10]:
                print(f"   fc path    {p}")
            for c in r["fc_content"][:8]:
                print(f"   fc {c['kind']:7} {c['file']}:{c['line']}  {c['text']}")
            if r["fc_content_total"] > 8:
                print(f"   ... {r['fc_content_total']} fc content hits in total")
            for p in r["fp_paths"][:10]:
                print(f"   fp path    {p}")
            for c in r["fp_content"][:5]:
                print(f"   fp {c['kind']:7} {c['file']}:{c['line']}  {c['text']}")
            for i in r["prs"][:10]:
                print(f"   PR  {i['state']:6} {i['repo'].split('/')[1]}#{i['number']}  {i['title'][:90]}")
            for i in r["issues"][:10]:
                print(f"   ISS {i['state']:6} {i['repo'].split('/')[1]}#{i['number']}  {i['title'][:90]}")
            for e in r["errors"]:
                print(f"   ! {e}")
        print(f"overall: {overall}  (CLEAR means 'not found by these searches')")
    return 0


if __name__ == "__main__":
    sys.exit(main())
