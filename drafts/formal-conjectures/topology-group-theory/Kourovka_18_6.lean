/-
Copyright 2026 The Formal Conjectures Authors.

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
module

public import FormalConjecturesUtil

/-!
# Problem 18.6

by G. N. Arzhantseva

Is every finitely generated one-relator group residually amenable?

*Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 18.6.
-/

@[expose] public section

open scoped Pointwise

namespace Kourovka.«18.6»

/-- A group $G$ is amenable if there is a finitely additive, left-invariant probability
measure defined on all subsets of $G$. This is von Neumann's definition for discrete groups. -/
def IsAmenable (G : Type*) [Group G] : Prop :=
  ∃ m : Set G → ℝ, (∀ A, 0 ≤ m A) ∧ m Set.univ = 1 ∧
    (∀ A B, Disjoint A B → m (A ∪ B) = m A + m B) ∧ ∀ (g : G) (A : Set G), m (g • A) = m A

/-- A group $G$ is residually amenable if every nontrivial element of $G$ survives in some
amenable quotient of $G$. -/
def IsResiduallyAmenable (G : Type*) [Group G] : Prop :=
  ∀ g : G, g ≠ 1 → ∃ (N : Subgroup G) (_ : N.Normal), g ∉ N ∧ IsAmenable (G ⧸ N)

/-- Every finite group is amenable: take the normalised counting measure. -/
@[category API, AMS 20 43]
theorem isAmenable_of_finite (G : Type*) [Group G] [Finite G] : IsAmenable G := by
  have hpos : (0 : ℝ) < Nat.card G := by exact_mod_cast Nat.card_pos
  refine ⟨fun A => (A.ncard : ℝ) / Nat.card G, fun A => by positivity, ?_, ?_, ?_⟩
  · simp only [Set.ncard_univ]
    exact div_self hpos.ne'
  · intro A B h
    simp only
    rw [Set.ncard_union_eq h (Set.toFinite _) (Set.toFinite _)]
    push_cast
    ring
  · intro g A
    simp only [Set.ncard_smul_set]

/-- Every residually finite group is residually amenable. -/
@[category API, AMS 20 43]
theorem isResiduallyAmenable_of_residuallyFinite (G : Type*) [Group G] [Group.ResiduallyFinite G] :
    IsResiduallyAmenable G := by
  intro g hg
  obtain ⟨H, hH⟩ := Group.exists_finiteIndexNormalSubgroup_notMem g hg
  exact ⟨H.toSubgroup, inferInstance, hH, isAmenable_of_finite _⟩

/--
Is every finitely generated one-relator group residually amenable?

A finitely generated one-relator group is a group $\langle X \mid r \rangle$ with $X$ finite and
$r$ a single element of the free group on $X$.
-/
@[category research open, question, AMS 20 43]
theorem kourovka_18_6 :
    ∀ (α : Type) [Finite α] (r : FreeGroup α),
      IsResiduallyAmenable (PresentedGroup ({r} : Set (FreeGroup α))) := by
  sorry

end Kourovka.«18.6»
