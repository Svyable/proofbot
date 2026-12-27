import Slice
import Cslib.Foundations.Relation.Termination

namespace Slice

/-- The dependency relation uses every declared edge between retained rows. -/
def edge (r u : Row) : Prop := u.key ∈ r.deps

theorem witnesses {rows : List Row} {roots : List String}
    (ok : check rows roots = true) {r : Row} (hr : r ∈ rows)
    {k : String} (hk : k ∈ r.deps) : ∃ u ∈ rows, u.key = k ∧ edge r u := by
  obtain ⟨u, hu, rfl, _⟩ := ((check_iff rows roots).mp ok).2 r hr k hk
  exact ⟨u, hu, rfl, hk⟩

/-- The reader rejects duplicate identifiers. Under this condition every dependency
edge in the retained graph is strongly normalizing, even for arbitrary input ranks. -/
theorem terminating {rows : List Row} {roots : List String}
    (ok : check rows roots = true)
    (unique : ∀ r ∈ rows, ∀ u ∈ rows, r.key = u.key → r = u)
    (r : {x // x ∈ rows}) :
    Relation.SN (fun a b : {x // x ∈ rows} => edge a.val b.val) r := by
  suffices ∀ n, ∀ u : {x // x ∈ rows}, u.val.rank < n →
      Relation.SN (fun a b : {x // x ∈ rows} => edge a.val b.val) u from
    this _ r (Nat.lt_succ_self _)
  intro n
  induction n with
  | zero => intro u h; omega
  | succ n ih =>
    intro u h
    apply Relation.SN.intro
    intro v hv
    obtain ⟨w, hw, he, lt⟩ := ((check_iff rows roots).mp ok).2 u.val u.property v.val.key hv
    rw [unique w hw v.val v.property he] at lt
    exact ih v (by omega)
end Slice
