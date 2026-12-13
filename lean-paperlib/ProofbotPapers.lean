/-
Copyright 2026 ProofBot contributors.
Released under Apache 2.0 license as described in the file LICENSE.
-/
module

public import Mathlib.Order.Basic

/-!
# ProofBot formal-papers smoke root

Kept dependency-light on purpose: drafts under `../drafts/formal-papers/` are checked one at a
time with `scripts/check_draft.sh --project lean-paperlib <file>`, which elaborates them in this
workspace (Lean v4.36.0, Mathlib v4.36.0, TauCeti, cslib, PaperLib at tag v4.36.0).
-/
