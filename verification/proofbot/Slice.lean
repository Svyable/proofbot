/-
Copyright (c) 2026 Sven Hardy Benson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Sven Hardy Benson
-/
module

/-! Check dependency certificates on the selected rows of a claim ledger.
Row status, evidence and the validity of local implications are external obligations. -/

@[expose] public section

namespace Slice

structure Row where
  key : String
  rank : Nat
  deps : List String

/-- A row must have an earlier witness for every listed dependency. -/
def check (rows : List Row) (roots : List String) : Bool :=
  roots.all (fun k => rows.any (fun r => r.key == k)) &&
    rows.all (fun r => r.deps.all fun k =>
      rows.any fun u => u.key == k && decide (u.rank < r.rank))

theorem check_iff (rows : List Row) (roots : List String) :
    check rows roots = true ↔
      (∀ k ∈ roots, ∃ r ∈ rows, r.key = k) ∧
      ∀ r ∈ rows, ∀ k ∈ r.deps, ∃ u ∈ rows, u.key = k ∧ u.rank < r.rank := by
  simp [check]

/-- No local justification is needed outside the supplied slice. -/
theorem sound {rows : List Row} {roots : List String} (ok : check rows roots = true)
    (claim : String → Prop)
    (step : ∀ r ∈ rows, (∀ k ∈ r.deps, claim k) → claim r.key) :
    ∀ k ∈ roots, claim k := by
  obtain ⟨cover, prior⟩ := (check_iff rows roots).mp ok
  have valid (n : Nat) : ∀ r ∈ rows, r.rank < n → claim r.key := by
    induction n with
    | zero => intro r _ h; omega
    | succ n ih =>
      intro r hr hn
      apply step r hr
      intro k hk
      obtain ⟨u, hu, rfl, lt⟩ := prior r hr k hk
      exact ih u hu (by omega)
  intro k hk
  obtain ⟨r, hr, rfl⟩ := cover k hk
  exact valid _ r hr (Nat.lt_succ_self _)

example : check [⟨"A", 1, ["B"]⟩, ⟨"B", 0, []⟩] ["A"] = true := by decide
example : check [⟨"A", 1, ["B"]⟩] ["A"] = false := by decide
example : check [⟨"A", 1, ["B"]⟩, ⟨"B", 0, ["A"]⟩] ["A"] = false := by decide

end Slice
