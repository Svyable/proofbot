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
# Problem 5.52

by J. Wiegold

A finite perfect group is the normal closure of a single element. Is the same true for
infinite finitely generated groups?

*Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 5.52.

*Solution:* L. Chen and Y. Lodha,
[The Wiegold problem and free products of left-orderable groups](https://arxiv.org/abs/2510.26073),
Theorem A.
-/

@[expose] public section

namespace Kourovka.«5.52»

/--
A finite perfect group is the normal closure of a single element. Is the same true for
infinite finitely generated groups?

A group $G$ is perfect when its commutator subgroup $[G, G]$ is all of $G$.

The Kourovka Notebook marks the problem as answered in the negative, citing the preprint of
Chen and Lodha. Their Theorem B states that a free product of nontrivial left-orderable groups
is not the normal closure of a single element. Free products of finitely generated perfect
left-orderable groups are finitely generated and perfect.
-/
@[category research solved, question, AMS 20]
theorem kourovka_5_52 :
    ¬ ∀ (G : Type) [Group G], Group.FG G → commutator G = ⊤ →
      ∃ g : G, Subgroup.normalClosure {g} = ⊤ := by
  sorry

/--
Theorem A of the preprint of Chen and Lodha states a stronger answer: some finitely presented
perfect group is not the normal closure of a single element.
-/
@[category research solved, AMS 20]
theorem kourovka_5_52.variants.finitely_presented :
    ∃ (G : Type) (_ : Group G), Group.IsFinitelyPresented G ∧ commutator G = ⊤ ∧
      ∀ g : G, Subgroup.normalClosure {g} ≠ ⊤ := by
  sorry

/--
Wiegold's observation in the statement of the problem: every finite perfect group is the
normal closure of a single element.
-/
@[category research solved, AMS 20]
theorem kourovka_5_52.variants.finite :
    ∀ (G : Type) [Group G], Finite G → commutator G = ⊤ →
      ∃ g : G, Subgroup.normalClosure {g} = ⊤ := by
  sorry

end Kourovka.«5.52»
