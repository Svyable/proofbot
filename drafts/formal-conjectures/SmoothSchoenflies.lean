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
# DRAFT: The smooth Schoenflies problem in dimension 4

*Status: open (as understood by ProofBot; see `reviews/4d-topology-triage/05-schoenflies.md`).*

Does every smoothly embedded `S³ ⊂ S⁴` bound a smooth 4-ball on (at least) one side?
Equivalently, is every smooth `S³ ⊂ S⁴` the boundary of a smoothly embedded closed 4-ball?
(The topological version is a theorem of Brown–Mazur, and the smooth statement is in
every other dimension known or reduces to other classical results — UNVERIFIED here; only
the dimension-4 smooth case is formalised below.)

## Formalisation notes (please check before any use)

* A smooth embedding `S^n → S^(n+1)` is `Manifold.IsSmoothEmbedding` between the Mathlib sphere
  manifolds.
* "One side is a smooth closed ball" is encoded as: the embedding extends to a smooth embedding
  `F : U → S^(n+1)` of an open neighbourhood `U ⊆ ℝ^(n+1)` of the closed unit ball. (A smooth
  embedding of the closed ball extends to such a `U` by a Seeley-type extension plus openness of
  immersions and injectivity on compacts; the converse direction is immediate.) This avoids needing
  a manifold-with-boundary structure on the closed ball.
* `F` maps `ball 0 1` onto one component of the complement by invariance of domain, so the image
  is a smooth ball bounded by the sphere. UNVERIFIED: that this matches "diffeomorphic to the
  standard ball" under all reasonable conventions (orientation, boundary collars).

References:
* [Wikipedia, Schoenflies problem](https://en.wikipedia.org/wiki/Schoenflies_problem)
* [M. Brown, *A proof of the generalized Schoenflies theorem*, Bull. AMS 66 (1960)] (topological
  case) — UNVERIFIED details.
-/

@[expose] public section

open scoped Manifold ContDiff
open Metric Manifold

namespace SmoothSchoenflies

/-- The unit sphere `Sⁿ ⊂ ℝⁿ⁺¹` carrying Mathlib's smooth manifold structure. -/
abbrev Sph (n : ℕ) := sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1

/--
The smooth Schoenflies statement for `Sⁿ ⊂ Sⁿ⁺¹`: every smooth embedding `Sⁿ → Sⁿ⁺¹`
extends to a smooth embedding of an open neighbourhood of the closed unit ball of `ℝⁿ⁺¹`.
-/
def SmoothSchoenfliesFor (n : ℕ) : Prop :=
  ∀ f : Sph n → Sph (n + 1), IsSmoothEmbedding (𝓡 n) (𝓡 (n + 1)) ∞ f →
    ∃ U : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin (n + 1))),
      closedBall 0 1 ⊆ (U : Set (EuclideanSpace ℝ (Fin (n + 1)))) ∧
      ∃ F : U → Sph (n + 1), IsSmoothEmbedding (𝓡 (n + 1)) (𝓡 (n + 1)) ∞ F ∧
        ∀ (x : Sph n) (hx : (x : EuclideanSpace ℝ (Fin (n + 1))) ∈ U), F ⟨x, hx⟩ = f x

/--
**The smooth Schoenflies conjecture in dimension 4**: every smoothly embedded `S³ ⊂ S⁴` bounds a
smooth closed 4-ball on one side.

DRAFT — open as far as ProofBot's literature check could establish; UNVERIFIED against a
primary survey.
-/
@[category research open, AMS 57]
theorem smooth_schoenflies_four : SmoothSchoenfliesFor 3 := by
  sorry

end SmoothSchoenflies
