/-
Smoke-test root for the ProofBot draft-checking project.

It only checks that `FormalConjecturesUtil` (and through it all of Mathlib and the upstream
linters) resolves at the pinned commit. Drafts themselves live under `../drafts/` and are
checked one at a time by `scripts/check_draft.sh`, so a broken draft never breaks this target.
-/
module

public import FormalConjecturesUtil
