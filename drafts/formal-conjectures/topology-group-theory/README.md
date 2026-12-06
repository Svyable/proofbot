# formal-conjectures drafts: topology and topology-adjacent group theory

These are prepared for google-deepmind/formal-conjectures. Nothing has been submitted upstream.

- Upstream base: `google-deepmind/formal-conjectures@e1528c85` (main, 2026-12-06), Mathlib `0df444a3`, Lean `v4.33.1`.
- Local branch: `/workspace/formal-conjectures`, branch `proofbot/topology-drafts`, commit `e69fd1c5`. The patch file `0001-*.patch` applies with `git am`.
- Build: every changed module passed `lake --wfail build <module>` (log: `fc-build2.log`). This runs the repo's in-Lean linters (category, AMS, docstring, copyright).
- Axioms (`fc-axioms.log`): the proved helper lemmas use only `propext`, `Classical.choice` and `Quot.sound`. The conjecture statements are `sorry`, as the repo requires.
- These are statements. Nothing open is proved here. The helper lemmas below are Lean-checked; nothing else is.

| Draft file | Target path upstream | Status tag | Proved here (no sorry) |
|---|---|---|---|
| `Kourovka_17_86.lean` | `FormalConjectures/Kourovka/17_86.lean` | research open | `test_standard` |
| `Kourovka_18_6.lean` | `FormalConjectures/Kourovka/18_6.lean` | research open, question | `isAmenable_of_finite`, `isResiduallyAmenable_of_residuallyFinite` |
| `Kourovka_11_63.lean` | `FormalConjectures/Kourovka/11_63.lean` | research open, question | none |
| `Kourovka_5_52.lean` | `FormalConjectures/Kourovka/5_52.lean` | research solved (see risk) | none |
| `Wikipedia_WhiteheadAsphericity.lean` | `FormalConjectures/Wikipedia/WhiteheadAsphericity.lean` | research open | `isAspherical_empty` |
| `Wikipedia_AndrewsCurtis.lean` + `.diff` | adds variants to the existing `FormalConjectures/Wikipedia/AndrewsCurtis.lean` | AK(3), AK(n≥3): open question; AK(2): solved | none |

## References checked this session

- Kourovka Notebook arXiv:1401.0300v51 (2026-11-30). I downloaded it and read the text of 5.52, 11.63, 17.86 and 18.6. In v51, 11.63, 17.86(a) and 18.6 have no ∗ (they are open), and 5.52 has a ∗ (solved).
- Chen–Lodha, arXiv:2510.26073: abstract, Theorem A and Theorem B read.
- Wikipedia "Whitehead conjecture", read. Its references are Whitehead 1941 (doi:10.2307/1968907) and Bestvina–Brady 1997 (doi:10.1007/s002220050168).
- Akbulut–Kirby, Topology 24 (1985) 375–390, doi:10.1016/0040-9383(85)90010-2, confirmed via ScienceDirect and Semantic Scholar.
- Shehper et al., arXiv:2408.15332, read. It gives the AK(n) definition, says AK(n) for n ≥ 3 is open, and says AK(2) is AC-trivial (it cites [Mia03], which I did not open).

## Faithfulness notes and risks

1. **17.86(a)**: "presentation of the trivial group" is stated as `Subsingleton (PresentedGroup (Set.range r))`. "Torsion-free" is `Monoid.IsTorsionFree`, as in the repo's Kaplansky file. Dropping r₃ fixes which relator is removed. This loses nothing, because the hypothesis is symmetric under permuting the relators.
2. **18.6**: neither Mathlib nor the repo defines amenability. I use von Neumann's definition: a finitely additive, left-invariant probability mean on all subsets. "Residually amenable" uses normal subgroups with amenable quotient, which avoids universe issues. Mathlib's `FoelnerFilter` file says it deliberately gives no group-amenability definition yet. Reviewers may prefer moving the definition to `FormalConjecturesForMathlib/GroupTheory/` and reconciling it with open PR #7748 (Thompson F), which defines `InvariantMean` on ℓ^∞.
3. **11.63**: stated for finitely generated one-relator groups (finite generating type `α`). The notebook just says "one-relator group". `IsFreeGroup ↥H` is Mathlib's free-group predicate.
4. **5.52**: the solution is an arXiv preprint, and I have not confirmed it is refereed. Kourovka v51 marks the problem solved with ∗, citing it. The docstrings attribute the claim to the preprint and do not state it as fact. If you require refereed sources for `research solved`, change the tag to `research open` or hold the file back. The finite-group variant (Wiegold's remark) is tagged `research solved` without a proof.
5. **Whitehead asphericity**: uses Mathlib's classical `CWComplex`, `RelCWComplex.Subcomplex` and `π_ n`. Dimension ≤ 2 is stated as `IsEmpty (cell C n)` for n > 2. `IsAspherical` checks every base point (each path component), so I state it for all subcomplexes rather than connected ones; the docstring argues this is equivalent. Risk: the topology on `C` is the subspace topology. Mathlib's CW axioms make it coherent with the cells, but a reviewer should confirm.
6. **AK variants**: the relators are x^n y^{-(n+1)} and xyx(yxy)^{-1}. Other ways of writing the same relations differ only by inversion or conjugation, which are AC moves, so the choice doesn't matter. There is no `test` proving AK(n) presents the trivial group; that would be a good cheap addition. The AK(3) variant is implied by the main conjecture; it is included because AK(3) is the famous potential counterexample.

## Already upstream (skipped)

- Andrews–Curtis main conjecture: `FormalConjectures/Wikipedia/AndrewsCurtis.lean` (I only add variants).
- Kaplansky (unit, zero-divisor and others, including Gardam): `Wikipedia/Kaplansky.lean`, plus open PRs #8213 and #8633.
- Bounded Burnside: `Wikipedia/BoundedBurnsideProblem.lean`, `Kourovka/20_52.lean`. Finitely presented Burnside: open PR #7412.
- Hyperbolic groups residually finite (Baumslag-type): `Other/HyperbolicGroupsResiduallyFinite.lean`.
- Sofic groups: `GreensOpenProblems/100.lean`.
- Smooth 4D Poincaré: `Millennium/Poincare.lean` (PR #9386 marks it disproved; not touched).

## Claimed solved in the OpenAI math release, or already in an upstream PR (skipped)

- Kervaire–Laudenbach: PR #7763 was closed as out of scope because it is solved. Kourovka 17.94 and 18.87(a) are marked solved ("AI solution confirmed").
- Thompson F amenability: open PR #7748, which formalises the nonamenability claim.
- The openai/math preprint list also claims: Eilenberg–Ganea (finitely generated counterexample), Wall's D2 problem, Cannon's conjecture, coarse Novikov, a non-residually-finite hyperbolic group, the Artin K(π,1) conjecture, a knotted 2-sphere with knot group ℤ (2-knot unknotting, 4 Dec 2026), and exotic 4-spheres. All are unrefereed.
- Hanna Neumann: solved (Friedman; Mineyev), and outside a problem list, so it is out of scope.

## Not statable in current Mathlib (documented, not drafted)

- Slice–ribbon, the 11/8 conjecture, smooth Schoenflies, Property R and Generalized Property R: Mathlib has no smooth knots or links in S³, no smooth 4-manifolds, no intersection forms, and no Kirby calculus. A purely combinatorial knot-diagram encoding would be a large new library and hard to review. Drafts of SmoothSchoenflies and SliceRibbon already exist in Svyable/proofbot PR #3 and are not redone here.
- Zeeman's conjecture (open upstream issue #2168): needs polyhedral collapsing of K × I. Mathlib has no simplicial collapses or PL product triangulations.
- Upstream issue #2189 (Whitehead) is unassigned; its description wrongly says π_n = 0 for n ≥ 1. The draft here uses n ≥ 2.

## Possible fit for google-deepmind/formal-papers (PaperLib)

Contributions there need a Google CLA from you. A candidate is the Chen–Lodha Theorem B (free products of nontrivial left-orderable groups have weight > 1), as a paper-level statement. It is solved, so it is out of scope for formal-conjectures except as the 5.52 entry.
