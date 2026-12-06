# 01 — Slice–Ribbon Conjecture: referee audit of the "Δ=1 infected Whitehead double" candidate

ProofBot referee note, 2026-12-05 (America/Chicago). This is a model-assisted review, not a machine-checked proof.
Nothing here shows the Slice–Ribbon Conjecture is true or false. A broken candidate does not settle the conjecture either way.

## 0. Frozen target and candidate

**Conjecture (Fox).** Every smoothly slice knot K ⊂ S³ is ribbon.
A counterexample needs a knot that is **smoothly** slice, with that proved by some means other than a ribbon disk, and **proved** non-ribbon.

**Candidate (user's words, condensed).** "Zero-surgery twin knots with nontrivial 4-ball genus-zero concordance, specifically satellite knots built from L-space knots with trivial Alexander polynomial (Δ=1), such as infected Whitehead doubles of the (2,3)-torus knot where the companion is an amphicheiral slice knot (like the figure-eight) twisted along a dual curve. Δ=1 so Freedman gives topologically slice; a high-twist pattern forces ribbon presentations to accumulate band crossings, while a smooth slice disk can cheat with a local maximum inside a cork-like neighborhood."

## 1. Well-definedness audit (each claim)

| # | Claim | Status | Reason |
|---|---|---|---|
| 1 | "Zero-surgery twin knots" | Ill-defined as stated; usable once repaired | The standard notions are knots with the same 0-surgery ("0-friends" in Dunfield–Gong) or the same 0-trace. Neither phrase appears in the candidate in a precise form. |
| 2 | "Nontrivial 4-ball genus-zero concordance" | Ill-defined / self-contradictory | 4-ball genus 0 means slice, which is the trivial concordance class. "Nontrivial … genus-zero" has no standard meaning. |
| 3 | "L-space knots with Δ=1" | **False** (only the unknot qualifies) | Ozsváth–Szabó (Topology 44 (2005) 1281–1300, verified): if an integer surgery on K is an L-space, the nonzero coefficients of Δ_K are ±1 and alternate in sign. Also, HFK of an L-space knot is determined by Δ_K. Knot Floer homology detects genus (Ozsváth–Szabó) and fiberedness (Ni, Invent. Math. 170 (2007), verified). So Δ=1 forces HFK to equal HFK(unknot), which forces genus 0, which forces the unknot. A "nontrivial L-space knot with Δ=1" does not exist. |
| 4 | "Whitehead double of T(2,3) with Δ=1" | True only for twist t = 0 | The t-twisted double has Δ = −t·T + (2t+1) − t·T⁻¹ (standard genus-1 Seifert matrix computation; textbook fact, no single citation checked). Δ=1 ⇔ t=0. **The "high-twist" pattern contradicts Δ=1.** |
| 5 | "Figure-eight is an amphicheiral slice knot" | **False** | 4₁ is amphicheiral but not slice. Δ = −T+3−T⁻¹ fails Fox–Milnor (det 5 is not a square). It has order 2 in the concordance group. |
| 6 | "Companion … twisted along a dual curve" | Ill-defined | No curve η, framing, or infection pattern is specified. "Dual curve" has no standard meaning here. |
| 7 | "Δ=1 ⇒ topologically slice (Freedman)" | True | This is Freedman's theorem (Freedman–Quinn). |
| 8 | "Many band crossings obstruct ribbon presentations" | Not a valid argument | Crossing count in one diagram is not an invariant. No known invariant turns "too many crossings" into non-ribbonness. |
| 9 | "A slice disk can cheat with a local max inside a cork-like neighborhood" | Heuristic only | Having local maxima is exactly what "not ribbon" means for a disk. Saying a disk *could* have them proves neither that a smooth disk exists nor that no ribbon disk exists. "Cork-like neighborhood" is not tied to any construction. |

## 2. Key logical point: smooth vs topological

- Topological sliceness does not matter for Slice–Ribbon. The conjecture is about smoothly slice knots only.
- Does the construction give a **smoothly** slice knot? In every reading checked, no:
  - **Untwisted positive-clasped double D₊(T₂,₃, 0).** Hedden (Geom. Topol. 11 (2007) 2277–2338, verified) shows τ(D₊(K,t)) = 1 when t < 2τ(K), and 0 otherwise. Since τ(T₂,₃)=1, τ(D₊(T₂,₃,0)) = 1 ≠ 0, so it is **not smoothly slice**. Rudolph's quasipositivity / slice-Bennequin method (Bull. AMS 29 (1993) 51–59, verified to exist) is the older route. Whether Rudolph's paper or Akbulut first applied it to this specific knot is UNVERIFIED and not relied on here.
  - **Infection with a slice companion J along η.** Infection R_η(J) depends only on the concordance class of J. If J is slice, then R_η(J) is concordant to R = D₊(T₂,₃,0), which has τ = 1. So the result is not slice. **This kills the candidate whichever companion is meant, as long as it is slice.**
  - **Infection with 4₁ (not slice, order 2).** Nothing makes the result smoothly slice. Δ may stay 1, giving topological sliceness, but that is irrelevant.
  - **High twist t ≥ 2.** τ no longer obstructs, but Δ ≠ 1 (row 4). Topological sliceness is lost too, unless another argument applies.
- **Net:** the construction never produces a smoothly slice knot. With no slice disk, it cannot be a counterexample.

## 3. Known landscape (citations checked via web unless marked otherwise)

- **Casson–Gordon**, "A loop theorem for duality spaces and fibred ribbon knots", Invent. Math. 74 (1983) 119–137. A fibered knot in a homology 3-sphere is homotopically ribbon iff its closed monodromy extends over a handlebody. This is the main obstruction for fibered candidates.
- **Miyazaki**, "Nonsimple, ribbon fibered knots", Trans. AMS 341 (1994). Constraints on ribbon fibered connected sums and cables. Related: Rudolph, "A non-ribbon plumbing of fibered ribbon knots" (arXiv math/0105257).
- **Lisca**, "Lens spaces, rational balls and the ribbon conjecture", Geom. Topol. 11 (2007) 429–472. Slice–Ribbon holds for 2-bridge knots. Analogous pretzel-knot results (Greene–Jabuka, Lecuona) are known to exist, but their exact citations were not checked here: UNVERIFIED.
- **Gompf–Scharlemann–Thompson**, "Fibered knots and potential counterexamples to the Property 2R and Slice-Ribbon Conjectures", Geom. Topol. 14 (2010) 2305–2347. Links L_{n,k} containing the square knot are slice. Band-summing their components gives slice knots "not known to be ribbon". The paper calls this apparently the only known method at the time.
- **Abe–Tagami**, "Fibered knots with the same 0-surgery and the slice-ribbon conjecture", Math. Res. Lett. 23 (2016) 303–323 (arXiv:1502.01102). If Slice–Ribbon holds, then the modified Akbulut–Kirby conjecture fails. They also give a fibered potential counterexample built with annulus twists. **This is the rigorous version of the user's "zero-surgery twin" idea.**
- **Dunfield–Gong**, "Ribbon concordances and slice obstructions: experiments and examples", arXiv:2512.21825 (Dec 2025). Covers all 352.2M prime knots up to 19 crossings. Smooth sliceness is decided for all but about 11,400. About 1.6M are slice, and all of those were shown ribbon. The paper also produces 500,000 pairs of 0-friends.
- **Oliveira-Smith**, "A Dunfield–Gong 4-Sphere is Standard", arXiv:2603.23717 (listed date Aug 24, 2026). Shows the 18-crossing knot **18nh_00000601** (K_G) is smoothly slice by standardizing a homotopy 4-sphere built from a 0-surgery pair (K_G, K_B), where K_B is ribbon. K_G is "not known to be ribbon" and bounds a fibered handle-ribbon disk. The paper itself calls this a **potential counterexample**.
- Other related tools, not checked in detail: Zemke (knot Floer homology obstructs ribbon concordance), Agol (ribbon concordance is a partial order), and minimality of tight fibered knots (2022, title seen in Semantic Scholar listings). Treat these as pointers only.

## 4. Salvage: nearby well-defined open suspects

The user's instinct ("0-surgery partners plus a slice disk that is not obviously ribbon") matches the real modern strategy. Precisely:

> **Strategy (trace / 0-surgery transfer).** Take K_B ribbon and K_G with S³₀(K_G) ≅ S³₀(K_B), or with the same 0-trace. Prove K_G is smoothly slice, e.g. by showing an associated homotopy S⁴ is standard, or by the trace embedding lemma. Then K_G is slice by a non-ribbon route. A counterexample would further need a **proof** that K_G is not ribbon.

Concrete open suspects (open as far as these sources state):
1. **18nh_00000601**: smoothly slice (Oliveira-Smith 2026), not known to be ribbon. **This is the strongest concrete suspect.**
2. GST band sums from L_{n,k} with n ≥ 3 (GST 2010).
3. Abe–Tagami's fibered annulus-twist example (2016).
4. Dunfield–Gong's list of unresolved knots up to 19 crossings. Those are open on sliceness itself, so they are weaker suspects.

None of these is a Δ=1 infected Whitehead double of the trefoil.

## 5. Verdict

- **Original candidate: KILLED / ILL-DEFINED.**
  - Its central object (a nontrivial L-space knot with Δ=1) does not exist.
  - The figure-eight is not slice.
  - "High twist" contradicts Δ=1.
  - Under every repair checked (untwisted positive double, or infection by a slice companion), the knot has τ = 1 and is not smoothly slice.
  - Topological sliceness is irrelevant to the conjecture.
  - The non-ribbon heuristic (crossing count / local max) is not an argument.
- **Salvage: SURVIVES-AS-OPEN-SUSPECT** for the repaired strategy, with 18nh_00000601 as the concrete suspect. These are suspects only; nobody has a non-ribbon proof.

**Worth following up? Yes, on the salvage only.**
Next steps:
- (a) Freeze 18nh_00000601 into `problems/` with Oliveira-Smith's slice proof as accepted background. Run forward and reverse audits of that slice proof.
- (b) Survey the non-ribbon obstructions available for a fibered handle-ribbon slice knot: Casson–Gordon monodromy extension, and ribbon-concordance invariants (Zemke-type, Khovanov/Floer). Record which are known to vanish or be inconclusive for K_G, using Dunfield–Gong data.
- Do not claim non-ribbonness without a proof. Escalate any "counterexample" language to Chief of Staff / the user.

---

# Addendum A (2026-12-05, ~12:30 PM CST): follow-up on 18nh_00000601

The problem freeze is in `problems/other/4d-topology/slice-ribbon-18nh_00000601.md`. Scripts and raw outputs are in `compute/4d/`, and the sources were read from arXiv and the Dunfield–Gong Dataverse archive (CC0, doi:10.7910/DVN/YBDTBT); they are not vendored in this repo (only a 3-row extract in `compute/4d/data/`).

## A1. Computed here (SnapPy 3.3.2 from pip, no Sage)

| Quantity | Value | Reliability |
|---|---|---|
| Hyperbolic volume | 11.9345 (DG Table 3 gives 11.93) | Numerical. `verify_hyperbolicity` needs Sage and was not run. |
| Symmetry group | Z/2, amphicheiral; the exterior is isometric to the mirror's exterior | Numerical (SnapPy canonical triangulation), not rigorously verified. I did not determine the amphicheirality type (±). |
| Knot Floer homology (Szabó HFK calculator inside SnapPy) | Fibered, genus 5, τ = 0, ν = 0, ε = 0, total rank 25, not an L-space knot, δ-thin (Maslov = Alexander everywhere) | Combinatorial and exact. Matches DG Table 5 and OS §3.2 (genus-5 fibered). |
| Alexander polynomial (Fox calculus and det(V − tVᵀ) agree) | Δ = t¹⁰−2t⁹+t⁸−t⁷+4t⁶−7t⁵+4t⁴−t³+t²−2t+1 = **f(t)·f(t⁻¹)** up to units, with f(t) = t⁵ − t² + 2t − 1 | Exact (sympy). Fox–Milnor holds, as it must for a slice knot. Δ ≠ 1, consistent with DG getting topological sliceness only through the 0-friend. |
| Determinant and H₁ of the double branched cover | det = 25; H₁(Σ₂) ≅ **Z/25**, cyclic (Smith normal form of V+Vᵀ) | Exact |
| Signature and Levine–Tristram signatures | σ = 0; σ_ω = 0 at ω = e^{2πik/24}, k = 1..11 | Floating point at sampled ω only |
| 0-surgery | Hyperbolic, volume 8.7839; isometric to S³₀(K_B) for all three listed 0-friends | Numerical |
| 0-friends K_B (31 crossings) | Ribbon: one band to the unlink found and independently re-verified for all three | Computational certificate (SnapPy `verify_ribbon_to_unknot`) |

## A2. Survey: which known obstructions could detect non-ribbonness here?

The structural point decides most rows:
- OS Thm 1.2 says K_G bounds a **handle-ribbon** disk, also called strongly homotopy-ribbon: its exterior has no 3-handles. Hence π₁(S³∖K) → π₁(B⁴∖D) is onto, so K_G is (smoothly) homotopy-ribbon.
- **My inference:** this also settles DG §1.17's remark that 18nh_00000601 was the only knot of theirs not known to be topologically homotopy ribbon. OS do not state this consequence explicitly.

| Obstruction | Ribbon or slice obstruction? | Applies to K_G? | Computable here? |
|---|---|---|---|
| Fox–Milnor Δ = f f̄ | Slice (topological) | Satisfied (A1) | Done |
| Signatures, Levine–Tristram, Casson–Gordon, twisted Alexander / HKL (Herald–Kirk–Livingston type) | Topological slice obstructions | All must vanish: K_G is smoothly slice, hence topologically slice | Signatures done. HKL is in SnapPy but needs Sage; pointless here anyway. |
| **Casson–Gordon fibered criterion** (Invent. Math. 74, 1983) | Homotopy-ribbon: a fibered K is homotopically ribbon ⇔ the closed monodromy extends over a handlebody | Already **satisfied**: OS §3.2 builds the extension | Fiberedness and genus 5 confirmed (A1). Cannot obstruct. |
| **Zemke** HFK injectivity (Ann. Math. 190, 2019) | Ribbon-*concordance* obstruction: K₀ ≤ K₁ ⇒ HFK(K₀) ↪ HFK(K₁) | Vacuous for K_G versus the unknot. It only asks that HFK(unknot) embed in HFK(K_G) at bidegree (0,0), and rank there is 7. Miller–Zemke (MRL 28, 2021, cited in OS) extend injectivity to *strongly homotopy-ribbon* concordances, so HF methods of this type cannot separate ribbon from handle-ribbon. | Trivially passes |
| **Levine–Zemke** Khovanov injectivity (Bull. LMS 51, 2019) | Ribbon-concordance obstruction | Vacuous for a concordance from the unknot, for the same reason. I did not check whether it extends to handle-ribbon: UNVERIFIED. | Khovanov homology not computed (no Sage/KnotJob here); vacuous anyway |
| Gilmer-type Δ divisibility under ribbon concordance | Ribbon-concordance obstruction | Vacuous against the unknot | n/a |
| Fusion and band number: Juhász–Miller–Zemke Ord_v(K) ≤ Fus(K) (J. Topol. 13, 2020, Cor. 1.8); Nakanishi–Nakagawa b(K) ≥ ½·rk H₁(Σ₂) (as quoted by Sarkar, AGT 20, 2020); Sarkar's Khovanov extortion order; Kanenobu's Jones bounds (not checked) | **Conditional lower bounds assuming ribbon**, not obstructions to ribbonness | rk H₁(Σ₂) = 1 gives b ≥ 1, which is trivial. HFK is δ-thin, which **suggests** Ord_v = 1 (inferred from the thin-complex structure, not computed), again giving only Fus ≥ 1. | Partly. Nothing rules out a 1-band ribbon presentation. |

**Conclusion of the survey:** every known tool I found falls into one of three groups:
- (a) a slice obstruction, which must vanish here;
- (b) a homotopy-ribbon or π₁-level criterion, which K_G satisfies by OS Thm 1.2;
- (c) a ribbon-*concordance* or fusion bound, which is vacuous against the unknot or only gives a lower bound if ribbon. Some of these are known to hold for strongly homotopy-ribbon concordances too.

I found **no known computable invariant that separates "ribbon" from "handle-ribbon"** for this knot. Proving K_G non-ribbon would need a genuinely new obstruction. That is the real wall, and it is a research-level open question, not a computation.

## A3. Bounded ribbon search (attempted)

Tool: SnapPy/Spherogram 3.3.2 includes Dunfield–Gong's `ribbon_concordant_links` band search.
- Its default filter calls `signature()`, which needs Sage. I replaced that filter with a linking-number-only filter. This makes the search slower but no less complete.
- **Sanity checks:**
  - K6a3 (6₁): one ribbon band found.
  - All three 31-crossing 0-friends K_B: a ribbon band to the unlink found in under 3 s each and re-verified.
- **K_G search:** 11 diagrams (the original plus 10 from `many_diagrams`). One band, ≤ 2 twists, shortest-path bands, using the RibbonLinks cache. About 170–216 one-band results per diagram, 254 s total. **No band gave an unlink or a cached ribbon link.**
- **What this means:** it says almost nothing. DG §2.7 report that a far larger search (expanded diagram counts, more and longer bands) also failed for this knot, while it succeeded on every other suspicious knot. A failed search is **not** evidence of non-ribbonness. Hidden ribbon disks are common: DG expect hundreds of "obscure ribbon disks" among their unresolved knots.

## A4. Updated verdict for the salvage

18nh_00000601 **SURVIVES-AS-OPEN-SUSPECT**. It is smoothly slice (OS 2026, subject to audit obligations (i)–(iv) in the problem file), fibered of genus 5, hyperbolic, apparently amphicheiral, and homotopy-ribbon via a handle-ribbon disk. It is not known to be ribbon. **No claim of non-ribbonness is made.**

**Worth following up? Yes, but bounded.** Concrete next steps:
1. Forward and reverse audit of OS §2.3 (S2–S4), especially which Gabai theorem is used. This needs a human or diagram-level check of Fig. 4–9.
2. A larger ribbon search with Sage-enabled SnapPy (2 bands, longer bands, more diagrams), or a ribbon search on the 2-component R-link / handle-ribbon disk itself, aimed at OS Q3.3.
3. Use the apparent amphicheirality. Determine whether K_G is ±-amphicheiral, and check whether symmetric (equivariant) ribbon obstructions apply. This is speculative; no such obstruction has been identified yet.

Any "counterexample" language goes to Chief of Staff / the user first.
