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
# The Whitehead asphericity conjecture

The conjecture says that every connected subcomplex of a two-dimensional aspherical CW
complex is aspherical. A space is aspherical when all its homotopy groups $\pi_n$ with
$n \ge 2$ vanish.

References:

* [Wikipedia, Whitehead conjecture](https://en.wikipedia.org/wiki/Whitehead_conjecture)
* J. H. C. Whitehead, *On adding relations to homotopy groups*, Ann. of Math. (2) **42** (1941),
  409–428, [doi:10.2307/1968907](https://doi.org/10.2307/1968907)
* M. Bestvina and N. Brady, *Morse theory and finiteness properties of groups*, Invent. Math.
  **129** (1997), 445–470, [doi:10.1007/s002220050168](https://doi.org/10.1007/s002220050168)
-/

@[expose] public section

open Topology

namespace WhiteheadAsphericity

/-- A subset $A$ of a topological space is aspherical when, for every base point in $A$, the
homotopy groups $\pi_n(A)$ with $n \ge 2$ are trivial. We do not require $A$ to be connected:
this asks each path component of $A$ to be aspherical. -/
def IsAspherical {X : Type*} [TopologicalSpace X] (A : Set X) : Prop :=
  ∀ (x : A) (n : ℕ), 2 ≤ n → Subsingleton (π_ n A x)

/-- The empty set is aspherical. -/
@[category test, AMS 55]
theorem isAspherical_empty {X : Type*} [TopologicalSpace X] :
    IsAspherical (∅ : Set X) := by
  intro x
  exact x.2.elim

/--
**The Whitehead asphericity conjecture.**

Let $C$ be a CW complex of dimension at most $2$ that is aspherical. Then every subcomplex of
$C$ is aspherical.

Wikipedia states the conjecture for connected subcomplexes. Since `IsAspherical` asks each path
component to be aspherical, and each component of a subcomplex is a subcomplex, the statement
below for all subcomplexes is equivalent.
-/
@[category research open, AMS 55 57]
theorem whitehead_asphericity_conjecture {X : Type*} [TopologicalSpace X] [T2Space X]
    (C : Set X) [CWComplex C] (hdim : ∀ n, 2 < n → IsEmpty (RelCWComplex.cell C n))
    (hC : IsAspherical C) (E : RelCWComplex.Subcomplex C) :
    IsAspherical (E : Set X) := by
  sorry

end WhiteheadAsphericity
