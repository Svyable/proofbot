# lean-paperlib/: drafts checked against google-deepmind/formal-papers (PaperLib)

Mirrors a real `formal-papers-2026` work package (`arxiv/2601.00032`): same `leanOptions`, same
`[[require]] PaperLib` at tag `v4.36.0` (`73c76b4b`), same `lake-manifest.json` pins (Lean
`v4.36.0`, Mathlib `fc4f59e5`, TauCeti `d91980bd`, cslib `22b39634`, cslib-frontier `3edaa3eb`).

```bash
cd lean-paperlib
lake exe cache get      # upstream says: never compile Mathlib, TauCeti or PaperLib from scratch
cd ..
scripts/check_draft.sh --project lean-paperlib drafts/formal-papers/<work>/Papers/<mod>/X.lean
```

Status (2026-12-06): **not built yet**, on the box or in CI. A PaperLib checkout is several GB and
its olean cache is fetched by upstream's `scripts/fetch_lake_cache.sh`; the CI job `paperlib` is
manual (`workflow_dispatch` with `paperlib: true`) and `continue-on-error` until it has been
shown to fit on a hosted runner. PaperLib-free drafts can be checked cheaply with
`scripts/check_draft.sh --mode fp <file>` in `../lean`.

To bump: copy `lean-toolchain`, `lakefile.toml` require and `lake-manifest.json` from a current
`formal-papers-<year>` work package (or run upstream's `scripts/new_work.py` and diff).
