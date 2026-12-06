/-
DRAFT — NOT SUBMITTED to google-deepmind/formal-conjectures (prepared by ProofBot, a
model-assisted artifact; statement not human-reviewed; no claim of resolution).

Copyright 2026 The Formal Conjectures Authors (header kept only so the file mirrors the repo's
style; licensing of any eventual contribution is the contributor's decision).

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
# DRAFT: The Slice–Ribbon conjecture (Fox)

*Status: open (see `reviews/4d-topology-triage/01-slice-ribbon.md` and
`problems/other/4d-topology/slice-ribbon-18nh_00000601.md` in the ProofBot repo).*

Every smoothly slice knot in `S³` is ribbon.

## Formalisation notes (please check before any use)

* A knot is a smooth embedding `S¹ → S³` (Mathlib sphere manifolds), regarded as a map into
  `ℝ⁴` through `S³ ⊂ ℝ⁴`.
* *Slice*: there is a smooth embedding `F` of an open neighbourhood `U ⊆ ℝ²` of the closed unit
  disc into `ℝ⁴` such that `F|∂D² = K`, `F(D²) ⊆ B⁴`, interior goes to the open ball, and the
  disc is transverse to `S³` along the boundary (radial derivative of `‖F‖²` is nonzero on `∂D²`).
  Transversality is part of the usual convention (properly embedded disc); it is encoded
  explicitly.  UNVERIFIED: that this is equivalent to the textbook definition under all
  conventions (extension to a neighbourhood of the closed disc is assumed to lose nothing).
* *Ribbon*: a slice disc as above on which `g = ‖F‖²` is a Morse function on the open disc with
  no local maximum.  Morse is encoded as: at every critical point of `g` in the open disc the
  second derivative `fderiv (fderiv g)` is an injective (hence nondegenerate) bilinear form.
* Orientation / mirror conventions are not tracked (the conjecture is insensitive to them).
* The slice–ribbon conjecture is *not* about topologically slice knots.

References:
* [Wikipedia, Ribbon knot](https://en.wikipedia.org/wiki/Ribbon_knot)
* [Wikipedia, Slice knot](https://en.wikipedia.org/wiki/Slice_knot)
* [R. H. Fox, *Some problems in knot theory* (1962)] — UNVERIFIED citation details.
-/

@[expose] public section

open scoped Manifold ContDiff
open Metric Manifold

namespace SliceRibbon

/-- The unit sphere `Sⁿ ⊂ ℝⁿ⁺¹` carrying Mathlib's smooth manifold structure. -/
abbrev Sph (n : ℕ) := sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1

/-- A smooth knot: a smooth embedding `S¹ → S³`. -/
def IsKnot (K : Sph 1 → Sph 3) : Prop :=
  IsSmoothEmbedding (𝓡 1) (𝓡 3) ∞ K

open Classical in
/-- The squared radial function `z ↦ ‖F z‖²`, extended by `0` outside the domain `U` of `F`
(only used at points of `U`, where it is smooth if `F` is). -/
noncomputable def radialSq {U : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin 2))}
    (F : U → EuclideanSpace ℝ (Fin 4)) : EuclideanSpace ℝ (Fin 2) → ℝ :=
  fun z => if h : z ∈ (U : Set (EuclideanSpace ℝ (Fin 2))) then ‖F ⟨z, h⟩‖ ^ 2 else 0

/--
A smooth slice disc for `K`: a smooth embedding `F` of a neighbourhood `U` of the closed unit disc
of `ℝ²` into `ℝ⁴`, restricting to `K` on the boundary circle, with the closed disc inside `B⁴`,
the open disc inside the open ball, and transverse to `S³` along the boundary.
-/
structure SliceDisc (K : Sph 1 → Sph 3) where
  U : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin 2))
  F : U → EuclideanSpace ℝ (Fin 4)
  closedDisc_subset : closedBall (0 : EuclideanSpace ℝ (Fin 2)) 1 ⊆ (U : Set _)
  isSmoothEmbedding : IsSmoothEmbedding (𝓡 2) (𝓡 4) ∞ F
  boundary_eq : ∀ (x : Sph 1) (hx : (x : EuclideanSpace ℝ (Fin 2)) ∈ U), F ⟨x, hx⟩ = (K x : EuclideanSpace ℝ (Fin 4))
  norm_le : ∀ (y : U), ‖(y : EuclideanSpace ℝ (Fin 2))‖ ≤ 1 → ‖F y‖ ≤ 1
  norm_lt : ∀ (y : U), ‖(y : EuclideanSpace ℝ (Fin 2))‖ < 1 → ‖F y‖ < 1
  transverse : ∀ (y : U), ‖(y : EuclideanSpace ℝ (Fin 2))‖ = 1 →
    fderiv ℝ (radialSq F) y (y : EuclideanSpace ℝ (Fin 2)) ≠ 0

/-- A knot is smoothly slice if it bounds a smooth slice disc in `B⁴`. -/
def IsSlice (K : Sph 1 → Sph 3) : Prop := Nonempty (SliceDisc K)

/--
A slice disc is *ribbon* if the radial function `g = ‖F‖²` is Morse on the open unit disc and has
no local maximum there.
-/
def SliceDisc.IsRibbon {K : Sph 1 → Sph 3} (D : SliceDisc K) : Prop :=
  let g : EuclideanSpace ℝ (Fin 2) → ℝ := radialSq D.F
  (∀ y ∈ ball (0 : EuclideanSpace ℝ (Fin 2)) 1,
      fderiv ℝ g y = 0 → Function.Injective (fderiv ℝ (fderiv ℝ g) y)) ∧
  (∀ y ∈ ball (0 : EuclideanSpace ℝ (Fin 2)) 1, ¬ IsLocalMax g y)

/-- A knot is ribbon if it admits a ribbon slice disc. -/
def IsRibbon (K : Sph 1 → Sph 3) : Prop := ∃ D : SliceDisc K, D.IsRibbon

/--
**The Slice–Ribbon conjecture** (Fox): every smoothly slice knot in `S³` is ribbon.

DRAFT — open; ProofBot's triage found no counterexample.
-/
@[category research open, AMS 57]
theorem slice_ribbon_conjecture (K : Sph 1 → Sph 3) (hK : IsKnot K) (hs : IsSlice K) :
    IsRibbon K := by
  sorry

end SliceRibbon
