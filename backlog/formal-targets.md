# Formalization backlog: topology, low-dimensional topology, group theory

Scored targets for google-deepmind/formal-conjectures (FC) and google-deepmind/formal-papers
(FP: PaperLib in `formal-papers`, or a work package in `formal-papers-<year>`).
Last checked 2026-12-06 (America/Chicago). Model-assisted triage: every row needs a human read
of the encoding before anything goes upstream, and nothing here has been submitted.

**Evidence.** Each "not upstream" claim was checked with `scripts/dup_check.py` against
formal-conjectures `e1528c85`, formal-papers PaperLib `91adefe6`, TauCeti `v4.36.0` (PaperLib's
upstream dependency, which already holds many low-dim conjecture predicates), and
`gh search prs/issues` on both DeepMind repos. Raw results: `backlog/dup-check/<keyword>.json`.
Verdicts: `CLEAR` (nothing found), `MENTIONED` (only citations/comments), `IN-FLIGHT` (open
issue/PR), `UPSTREAM` (a file or declaration exists). CLEAR means "not found by these
searches", not proof of absence. Keyword hits were then read by hand; the "Dup" column gives the
hand-checked conclusion.

**Scores (1-5, higher is better).** S = statable with existing Mathlib (FC) or PaperLib/TauCeti
(FP) carriers; N = novelty after dup-check; V = value to DeepMind's efforts (fills a gap in a
library they actively grow, unlocks other items, or is a famous open problem); E = ease (5 = an
afternoon, 1 = needs a new sub-library). Total = S+N+V+E (max 20).

**Why most topology goes to FP.** FC is pinned to Lean v4.33.1 / Mathlib v4.33.1, which has no
knots, Dehn surgery, intersection forms or Floer theory; PaperLib + TauCeti (Lean v4.36.0) have
all of these (Freedman and Donaldson megatheorems, `bauer_furuta_stolz_bound` (Furuta's 10/8 +
Hopkins–Lin–Shi–Xu), `GayKirbyTrisection`, corks and `IsExoticPair`, `IsSmoothlySlice`,
`IsRibbonKnot`, Jones polynomial on PD codes, Dehn surgery with `HasPropertyP/R`). PaperLib
accepts open-conjecture `Prop` predicates (e.g. `SmoothFourDimensionalPoincareConjecture`,
`FoxTrapezoidalConjecture`, `Group.CannonConjecture` already exist) and refereed theorems as
`megatheorem`s; unrefereed results only as explicit hypotheses.

## A. New targets (ranked)

| # | Target | Repo / where | Carriers that already exist | Dup (hand-checked) | S | N | V | E | Total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **11/8 conjecture** (closed smooth simply connected 4-manifold with even form: `11·|σ| ≤ 8·b₂`) as `ElevenEighthsConjecture : Prop`, plus the remark that Furuta's 10/8+2 is the best proved bound | FP: `PaperLib/LowDimTopology/FourManifold/` next to `bauer_furuta_stolz_bound` | `HomologicalOrientation.intersectionForm`, `.signature`, `.b2`, `IsEvenInt` | CLEAR / MENTIONED (only as Furuta's paper title) | 5 | 5 | 5 | 4 | **19** |
| 2 | **Slice–ribbon conjecture** in library terms (`∀ K, IsSmoothlySlice K → IsRibbonKnot K`) | FP: `PaperLib/KnotTheory/Slice/` | `IsSmoothlySlice`, `IsRibbonKnot` (`RibbonConcordance.lean`), `GordonRibbon` megatheorem | MENTIONED (citation only). Complements our FC draft `drafts/formal-conjectures/SliceRibbon.lean`; checking that the two encodings agree is itself useful | 5 | 4 | 5 | 5 | **19** |
| 3 | **Jones unknot conjecture** (a knot with Jones polynomial 1 is the unknot), with the known link counterexamples as a sharpness test | FP: `PaperLib/KnotTheory/JonesPolynomial/` | `OrientedPDCode.jonesPolynomial`, `jonesPolynomial_unknot`, Reidemeister equivalence + `reidemeisterEquiv_toOrientedPDCode_iff` megatheorem | CLEAR for the conjecture ("detects the unknot" only MENTIONED) | 5 | 5 | 4 | 5 | **19** |
| 4 | **Rokhlin's theorem** (smooth closed spin/even simply connected: `16 ∣ σ`) as a megatheorem or as a `@[megatheorem_corollary]` of existing Kirby–Siebenmann material | FP: `PaperLib/LowDimTopology/FourManifold/` | same carriers as #1; `UnimodularFormParity` (algebraic mod 8/16), KS congruence text in `FourManifoldClassification` | "Rokhlin theorem" CLEAR; only algebraic congruences and a docstring mention of the KS congruence found. Confirm with `search_paper_lib.py` before drafting | 5 | 4 | 4 | 5 | **18** |
| 5 | **Smooth 4D Schoenflies** in library terms (every smooth `S³ ⊂ S⁴` bounds smooth balls on both sides) | FP: next to TauCeti's topological `Topology/Schoenflies/` | TauCeti generalized (locally flat) Schoenflies; `submanifoldExterior`, `IsExoticPair` (`Cork/Basic.lean`) | "smooth Schoenflies" CLEAR; only planar/topological Schoenflies upstream. Complements FC draft `SmoothSchoenflies.lean` | 4 | 4 | 5 | 4 | **17** |
| 6 | **Unknotting number is not additive** (Brittenham–Hermiller): `u(T(2,7)) = 3` but `u(T(2,7) # mirror) ≤ 5`; answers Kirby 1.69(B). The upper bound is an explicit 5-move sequence, so it is *provable*, not just statable | FC as a solved problem-list item needs knot defs in `FormalConjecturesForMathlib` (heavy). FP work package is **blocked by license** (arXiv non-exclusive licence; formal-papers excludes third-party arXiv-1.0) unless an author contributes | PaperLib Gordian distance, exact `u(T(2,2k+1))` (`MurasugiNakanishiBounds`) | "connected sum unknotting" CLEAR | 4 | 5 | 5 | 3 | **17** |
| 7 | **Wall's D2 problem** as a `Prop` predicate | FP: `PaperLib/AlgebraicTopology/CellComplex/D2Complex/` | `TauCeti.IsD2Complex` | "Wall D2 problem" CLEAR; D2 complexes exist. OpenAI's Oct 6, 2026 preprint claims a counterexample (unrefereed, `CLAIMED-PREPRINT`): state as open, never as solved | 4 | 4 | 4 | 4 | **16** |
| 8 | **Cork theorem** (Matveyev 1996; Curtis–Freedman–Hsiang–Stong 1996): exotic simply connected closed pairs differ by one cork twist, as a megatheorem | FP: `PaperLib/LowDimTopology/Cork/` | `IsExoticPair`, cork twist API in `Cork/Basic.lean` | "Matveyev", "Matveyev cork" CLEAR; "cork twist" only MENTIONED | 4 | 5 | 4 | 3 | **16** |
| 9 | **Existence of an exotic ℝ⁴** (Freedman + Donaldson era; continuum by Taubes 1987) as a megatheorem | FP: `PaperLib/LowDimTopology/Cork/` or `Topology/GeometricManifolds/` | `IsExoticPair`, `ManifoldGalaxy`, `nonempty_manifoldGalaxy_euclidean_four`; `ExistsExoticSphere` | "exotic R4" CLEAR | 4 | 5 | 4 | 3 | **16** |
| 10 | **Generalized Property R conjecture** (0-surgery on an n-component link giving `#ₙ S¹×S²` ⇒ handle-slide equivalent to the unlink) | FP: extend TauCeti `LowDimTopology/DehnSurgery/` from knots to links | `HasPropertyR`, `GabaiPropertyRTheorem` (knot case, TauCeti) | "Generalized Property R" CLEAR. Needs links and handle slides (new API) | 3 | 5 | 5 | 2 | **15** |
| 11 | **Cabling conjecture** (González-Acuña–Short): a knot with a reducible surgery is a cable and the slope is the cabling slope | FP: TauCeti `DehnSurgery/` | Dehn filling, solid-torus neighbourhoods, torus knots | "cabling conjecture" CLEAR. Needs "reducible 3-manifold" and cables | 3 | 5 | 4 | 3 | **15** |
| 12 | **L-space conjecture** (Boyer–Gordon–Watson), the L-space ⇔ non-left-orderable part | FP | `Group.IsLeftOrderable` (PaperLib), Heegaard Floer leaves | "L-space conjecture" CLEAR. Needs HF-hat rank as a carrier; taut-foliation part out of reach | 2 | 5 | 4 | 2 | **13** |
| 13 | **Milnor's unknotting conjecture** (Kronheimer–Mrowka): `u(T(p,q)) = (p−1)(q−1)/2`, as a `@[megatheorem_corollary]` | FP: `PaperLib/KnotTheory/Unknotting/` | exact `u(T(2,2k+1))`, `ozsvathSzabo_tau_sliceGenus_bound`, `rasmussen_sliceGenus_bound`, `sliceGenus_torusKnot_*` | Partly upstream: `(2,q)` case and slice-genus bounds exist. Check whether the general `(p,q)` statement is missing | 4 | 3 | 3 | 3 | **13** |
| 14 | **Waldhausen surface subgroup conjecture** (Kirby 3.75; Kahn–Markovic, Annals 2012) as a megatheorem | FP: `PaperLib/GroupTheory/Geometric/` or `LowDimTopology/Hyperbolic/` | `Subgroup.IsClosedHyperbolicSurfaceSubgroup` (in `CannonConjecture.lean`), closed hyperbolic manifolds | "surface subgroup conjecture" CLEAR; carrier exists | 3 | 4 | 3 | 3 | **13** |
| 15 | **Thom conjecture** (Kronheimer–Mrowka 1994): genus bound for smooth surfaces in `ℂP²` | FP | intersection forms; needs `ℂP²` as a smooth 4-manifold + embedded surfaces | "Thom conjecture" MENTIONED (unrelated hit) | 2 | 4 | 4 | 2 | **12** |

## B. Already drafted by ProofBot (not new targets)

All pass `scripts/check_draft.sh` (upstream linters, `--wfail`, axiom dump) in CI.

| Draft | Upstream target | Status / note |
|---|---|---|
| `drafts/formal-conjectures/SliceRibbon.lean` | FC `Wikipedia/` (new file) | drafted; encoding needs a topologist's read. FP version is target #2 |
| `drafts/formal-conjectures/SmoothSchoenflies.lean` | FC `Wikipedia/` (new file) | drafted; FP version is target #5 |
| `topology-group-theory/Kourovka_17_86.lean` | FC `Kourovka/17_86.lean` | drafted (17.86(a), research open) |
| `topology-group-theory/Kourovka_18_6.lean` | FC `Kourovka/18_6.lean` | drafted (residual amenability of one-relator groups); "Kourovka 18.6" CLEAR |
| `topology-group-theory/Kourovka_11_63.lean` | FC `Kourovka/11_63.lean` | drafted |
| `topology-group-theory/Kourovka_5_52.lean` | FC `Kourovka/5_52.lean` | drafted; tagged solved on an unrefereed source, see its README risk note |
| `topology-group-theory/Wikipedia_WhiteheadAsphericity.lean` | FC `Wikipedia/WhiteheadAsphericity.lean` | drafted; **FC issue #2189 is open** for this problem, so comment there (user) before a PR |
| `topology-group-theory/Wikipedia_AndrewsCurtis.lean` + `Wikipedia_AndrewsCurtis_AK-variants.diff` | adds AK(3)/AK(n)/AK(2) variants to existing FC `Wikipedia/AndrewsCurtis.lean` | drafted |

## C. Excluded (upstream, in flight, claimed, or status unclear)

| Item | Why excluded (evidence) |
|---|---|
| Kervaire–Laudenbach | FC PR #7763 |
| Thompson's group F amenability | FC PR #7748 open |
| Kaplansky, bounded Burnside, hyperbolic groups residually finite | already in FC (see `drafts/formal-conjectures/topology-group-theory/README.md`) |
| Sofic groups (every group sofic?) | excluded on Chief of Staff's instruction as upstream/claimed; not separately dup-checked here |
| Smooth 4D Poincaré | FC (dup-check UPSTREAM) and PaperLib `SmoothFourDimensionalPoincareConjecture` |
| Andrews–Curtis (main) | FC `Wikipedia/AndrewsCurtis.lean`, PaperLib `GroupTheory/Presentation/AndrewsCurtis.lean` |
| Property R (knots), Gabai's theorem | TauCeti `HasPropertyR`, `GabaiPropertyRTheorem` |
| Property P | PaperLib megatheorem `kronheimer_mrowka_property_p` |
| Gordon–Luecke | TauCeti `NontrivialKnot` documents the Gordon–Luecke surgery statement; confirm before drafting |
| Cosmetic surgery conjecture | TauCeti `CosmeticSurgeryConjecture`; PaperLib `UnknotCosmetic.lean` |
| Akbulut–Kirby conjecture | TauCeti `AkbulutKirbyConjecture` (with Yasui's disproof) |
| Fox trapezoidal conjecture | PaperLib `FoxTrapezoidalConjecture` |
| Cannon's conjecture | PaperLib `Group.CannonConjecture` |
| Zeeman's conjecture | TauCeti `ZeemanConjecture`; FC issue #2168 open |
| Borel conjecture | FC issue #2186 and PR #8043 open; PaperLib `TopologicalStructureSet.lean` |
| Novikov conjecture | FC issue #1359 open |
| Eilenberg–Ganea | FC issue #1794 open (also claimed in OpenAI's release, unrefereed) |
| Berge conjecture | FC issue #2167 open |
| Hilbert–Smith | FC `HilbertProblems/5.lean` |
| Gluck twists of `S⁴` standard (Kirby 4.24) | **Status unclear**: arXiv:1804.09169 (Hughes–Kim–Miller, 2018) claims all Gluck twists are standard, while arXiv:2307.06388 (2023) still calls the question open. Don't draft until a human resolves the status |
| Trisection genus additivity | No reliable primary reference found (only a student REU paper); park until one is found |
| 2-knot with knot group ℤ that is not unknotted | Claimed in OpenAI's unrefereed Dec 4, 2026 release (`COND-OAI381`); not draftable as solved |

## References verified this session (2026-12-06)

- Hopkins, Lin, Shi, Xu, *Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant*, arXiv:1812.04052 (abstract read; it discusses the 11/8-conjecture and proves 10/8+4).
- Furuta, *Monopole equation and the 11/8-conjecture*, Math. Res. Lett. 8 (2001) 279–291, DOI 10.4310/mrl.2001.v8.n3.a5 (as cited in PaperLib `FourManifoldIrreducibility.lean`; not opened).
- Gompf, Scharlemann, Thompson, *Fibered knots and potential counterexamples to the Property 2R and Slice-Ribbon Conjectures*, Geom. Topol. 14 (2010) 2305–2347, arXiv:1103.1601 (abstract read).
- Wikipedia, *Jones polynomial*, section "Detection of the unknot" (read; Tuzun–Sikora, JKTR 2021, arXiv:1809.02285, verification to 24 crossings).
- Wikipedia, *Rokhlin's theorem* (read; Rokhlin 1952).
- Wikipedia, *Schoenflies problem* (read).
- Wikipedia, *Akbulut cork* (read; Matveyev, JDG 44 (1996), arXiv:dg-ga/9505001; Curtis–Freedman–Hsiang–Stong, Invent. Math. 123 (1996)).
- Wikipedia, *Exotic R4* (read; Taubes, JDG 25 (1987)).
- Wikipedia, *Thom conjecture* (read; Kronheimer–Mrowka, MRL 1 (1994), DOI 10.4310/mrl.1994.v1.n6.a14).
- Wikipedia, *Surface subgroup conjecture* (read; Kirby 3.75; Kahn–Markovic, Annals of Mathematics 2012).
- Boyer, Gordon, Watson, *On L-spaces and left-orderable fundamental groups*, arXiv:1107.5016 (abstract and definitions read).
- Brittenham, Hermiller, *Unknotting number is not additive under connected sum*, arXiv:2506.24088; Annals of Mathematics 204(2) (2026) (abstract read; arXiv licence: perpetual non-exclusive).
- DeYeso, *Thin knots and the Cabling Conjecture*, Algebr. Geom. Topol. 25 (2025), arXiv:2112.08074 (abstract read; states the González-Acuña–Short conjecture).
- Wall's D2 problem: MathWorld entry and OpenAI's preprint *A Counterexample to Wall's D(2) Problem* (Oct 6, 2026; first lines only, unrefereed).
- Gluck twists: arXiv:1804.09169 and arXiv:2307.06388 (abstracts/introductions read; they conflict, see section C).

## How to work an item

1. Re-run `scripts/dup_check.py --fp <formal-papers> --extra <TauCeti> --fp-prs "<keywords>"`.
2. FP items: in a formal-papers checkout, run `python3 scripts/search_paper_lib.py --carriers <Concept>`
   and `--conjectures` (upstream's own search) before defining anything.
3. Copy `templates/lean/FormalPapersWork.lean` (or `FormalConjecturesProblem.lean`), draft under
   `drafts/formal-papers/<slug>/` (or `drafts/formal-conjectures/`), then `lint_style.py` + `check_draft.sh`.
4. Add a claim-ledger row (`schemas/claim-ledger.schema.json`); anything resting on an unrefereed
   result gets `CLAIMED-PREPRINT` / `COND-OAI381` and enters Lean as an explicit hypothesis.
5. Human expert review of the encoding, then the user opens the upstream issue/PR (CLA).
