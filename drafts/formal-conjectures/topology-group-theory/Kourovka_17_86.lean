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
# Problem 17.86 (a)

by R. Mikhailov

Problem 17.86 is titled "Simplest questions related to the Whitehead asphericity
conjecture". Let $\langle x_1, x_2, x_3 \mid r_1, r_2, r_3 \rangle$ be a presentation of the
trivial group. Part (a) asks to prove that the group
$\langle x_1, x_2, x_3 \mid r_1, r_2 \rangle$ is torsion-free.

Part (b) was answered in the negative by V. A. Roman'kov and is not stated here.

*Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 17.86.
-/

@[expose] public section

namespace Kourovka.«17.86»

/--
Let $\langle x_1, x_2, x_3 \mid r_1, r_2, r_3 \rangle$ be a presentation of the trivial group.
Then the group $\langle x_1, x_2, x_3 \mid r_1, r_2 \rangle$ is torsion-free.

Here "torsion-free" means that the identity is the only element of finite order
(`Monoid.IsTorsionFree`).
-/
@[category research open, AMS 20 57]
theorem kourovka_17_86_a (r : Fin 3 → FreeGroup (Fin 3))
    (hr : Subsingleton (PresentedGroup (Set.range r))) :
    Monoid.IsTorsionFree (PresentedGroup ({r 0, r 1} : Set (FreeGroup (Fin 3)))) := by
  sorry

/-- The hypothesis of `kourovka_17_86_a` holds for the standard presentation
$\langle x_1, x_2, x_3 \mid x_1, x_2, x_3 \rangle$. -/
@[category test, AMS 20]
theorem kourovka_17_86_a.test_standard :
    Subsingleton (PresentedGroup (Set.range (FreeGroup.of : Fin 3 → FreeGroup (Fin 3)))) := by
  have h : Subgroup.normalClosure (Set.range (FreeGroup.of : Fin 3 → FreeGroup (Fin 3))) = ⊤ :=
    eq_top_iff.2 ((FreeGroup.closure_range_of _).symm.le.trans Subgroup.closure_le_normalClosure)
  unfold PresentedGroup
  rw [h]
  exact QuotientGroup.subsingleton_quotient_top

end Kourovka.«17.86»
