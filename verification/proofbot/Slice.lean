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

namespace Slice

/-- Reverse witnesses rule out padding by valid but unused rows. -/
def tight (rows : List Row) (roots : List String) : Bool :=
  rows.all fun r => roots.contains r.key || rows.any fun u =>
    decide (r.rank < u.rank) && u.deps.contains r.key

/-- Every row is forced by roots and downward closure on ranked edges. -/
def least (rows : List Row) (roots : List String) : Prop :=
  ∀ keep : Row → Prop, (∀ r ∈ rows, r.key ∈ roots → keep r) →
    (∀ u ∈ rows, keep u → ∀ r ∈ rows, r.rank < u.rank → r.key ∈ u.deps → keep r) →
    ∀ r ∈ rows, keep r

theorem tight_iff (rows : List Row) (roots : List String) :
    tight rows roots = true ↔ least rows roots := by
  simp only [tight, List.all_eq_true, Bool.or_eq_true, List.contains_iff_mem,
    List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · intro h keep base step
    let bound := (rows.map Row.rank).sum
    have le (r : Row) (hr : r ∈ rows) : r.rank ≤ bound := by
      unfold bound
      clear h base step
      induction rows with
      | nil => contradiction
      | cons a xs ih =>
        rw [List.map_cons, List.sum_cons]
        rcases List.mem_cons.mp hr with eq | mem
        · subst a; omega
        · have := ih mem; omega
    have aux (n : Nat) : ∀ r ∈ rows, bound < r.rank + n → keep r := by
      induction n with
      | zero => intro r hr hn; have := le r hr; omega
      | succ n ih =>
        intro r hr hn
        rcases h r hr with root | ⟨u, hu, lt, dep⟩
        · exact base r hr root
        · exact step u hu (ih u hu (by omega)) r hr lt dep
    exact fun r hr => aux (bound + 1) r hr (by omega)
  · intro h
    exact h (fun r => r.key ∈ roots ∨ ∃ u ∈ rows, r.rank < u.rank ∧ r.key ∈ u.deps)
      (fun _ _ hroot => Or.inl hroot)
      (fun u hu _ _ _ lt dep => Or.inr ⟨u, hu, lt, dep⟩)

example : tight [⟨"root", 1, []⟩, ⟨"padding", 0, []⟩] ["root"] = false := by decide

end Slice
