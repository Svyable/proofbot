# lean/: drafts checked against google-deepmind/formal-conjectures

A Lake project whose only dependency is formal-conjectures at a pinned commit, so drafts import
`FormalConjecturesUtil` (all of Mathlib plus upstream's linters and attributes) exactly as
upstream files do. Mathlib is the one formal-conjectures pins (inherited through its manifest).

| | pin |
|---|---|
| formal-conjectures | `e1528c85e79cbeb98f16943eeef9079c068c79e7` (main, 2026-12-05 23:21 CST) |
| Lean | `leanprover/lean4:v4.33.1` (copied from upstream's `lean-toolchain`) |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` (tag `v4.33.1`, inherited) |

## Use

```bash
cd lean
lake exe cache get        # Mathlib oleans (never build Mathlib from source)
lake build                # builds FormalConjecturesForMathlib + FormalConjecturesUtil once
cd ..
scripts/check_draft.sh drafts/formal-conjectures/SliceRibbon.lean --out reports/sr.json
```

Drafts are *not* modules of this project. `check_draft.sh` elaborates each file on its own with
`lake env lean` and upstream's options, so a broken draft never breaks the build, and the same
file can be copied unchanged into `FormalConjectures/<Source>/` upstream.

## Bumping the pin

```bash
scripts/bump_fc_pin.sh            # to current upstream main
scripts/bump_fc_pin.sh <sha>      # to a specific commit
```

It copies upstream's `lean-toolchain` at that commit, rewrites `rev` in `lakefile.toml`, runs
`lake update formal_conjectures` (which also fetches the matching Mathlib cache), rebuilds, and
re-checks every draft. Commit `lakefile.toml`, `lean-toolchain` and `lake-manifest.json`
together. Bump before preparing an upstream PR, because upstream reviewers build against main.

## Why formal-papers is a separate project

formal-papers/PaperLib is on Lean `v4.36.0` with Mathlib `v4.36.0` + TauCeti + cslib. A Lake
workspace has one toolchain and one Mathlib, so it cannot also depend on formal-conjectures
(`v4.33.1`). See `../lean-paperlib/`.
