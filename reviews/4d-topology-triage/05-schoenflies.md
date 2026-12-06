# 05 — Smooth 4D Schoenflies: "exotic S^4 → knotted S^3" candidate
Referee: ProofBot (model-assisted review, not a machine-checked proof). Date: 2026-12-05 (America/Chicago).
Status vocabulary: VERIFIED = source opened this session; DERIVED = my own argument from verified facts; UNVERIFIED = not checked.

## Verdict (one line)
**KILLED as a counterexample route.** As stated it is circular (assumes an exotic S^4, which is open/disputed), its key "standard ball on one side, exotic ball on the other" configuration is impossible, and the one thing that *would* work (an invertible exotic S^4) is exactly SS4-failure restated. Nothing here resolves anything.

## 0. Does the "OpenAI knot-bar spheres" preprint exist?
VERIFIED (via search results + raw README, secondary press): OpenAI's `openai/math` repo has a Dec 4, 2026 preprint "Exotic four-spheres detected by Khovanov homology" (177 pp., author "OpenAI"), building "knot-bar spheres" from knot pairs, claiming skein-lasagna detection. Source: raw.githubusercontent.com/openai/math/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/README.md ; press: i10x.ai, mlq.ai, aichatdaily.com, officechai.com.
Status: **unrefereed claim**, <1 day old; Wedrich (Nature, via MLQ) "just started to look"; Lean target covers only the existence claim, and per the PR, Lean/Comparator were not run at merge (i10x). I did NOT read the PDF. Treat "exotic S^4 exists" as UNVERIFIED hypothesis.

KEY: that README itself says "Removing an open coordinate ball gives an exotic compact four-ball that **cannot embed smoothly in the standard four-sphere**. Both obstructions persist under connected sum with any smooth homotopy four-sphere." If true, this is the opposite of what the candidate needs (see §1): the exotic ball is a non-Schoenflies Poincaré ball. (My inference, UNVERIFIED against the PDF: persistence under #  suggests these spheres are not invertible, hence give no SS4 counterexample.)

## 1. Logic audit (DERIVED unless cited)
Setup: S ⊂ S^4 smooth 3-sphere, sides W, W'. By van Kampen + homology, each side is a compact contractible ("Poincaré") 4-ball with boundary S^3 (Kawauchi arXiv:1911.11904 Cor 1.6 proof states the same step; Gabai arXiv:2212.02004 Def 1.3).
Cerf: Γ4=0 (π0 Diff+(S^3)=0; also Hatcher) — VERIFIED as cited in Kawauchi/Gabai. Hence Σ(W)=W∪D^4 is well defined, and W≅B^4 ⇔ Σ(W)≅S^4.
(a) S^4 = W∪W' ⇒ S^4 ≅ Σ(W) # Σ(W').
(b) **"Standard B^4 on one side, exotic on the other" is impossible**: if W' ≅ B^4 then Σ(W')=S^4, so Σ(W)=S^4 and W≅B^4. Also by uniqueness of smooth discs the complement of a smooth ball in S^4 is B^4 (Palais/Cerf). Any SS4 counterexample has BOTH sides non-standard.
(c) "Exotic S^4 isn't S^4": a smooth S^3 inside an exotic Σ is not a subset of standard S^4. "Capping an exotic ball to get standard S^4" is possible only if the cap is the inverse: Σ(W)#Σ(W')=S^4 with both non-trivial.
(d) **Exact equivalence (DERIVED):** SS4 fails ⇔ ∃ exotic homotopy 4-sphere Σ that is invertible under connected sum (Σ#Σ'≅S^4), equivalently a Poincaré ball embedding in S^4 that isn't B^4. Consistent with Gabai 2212.02004 Prop 1.9 (Schoenflies balls form a group; inverse = complementary ball in S^4; VERIFIED text).
(e) SPC4 true ⇒ SS4 true (immediate from (a)). Converse not known. An exotic S^4 alone does NOT yield a Schoenflies counterexample. Poénaru (arXiv:1609.05094) lists the same link: SS4 ⇒ any Σ with Σ−pt ≅ R^4 standard is S^4 (stated by Poénaru; I did not check his proof; his GSC claim is not established consensus — UNVERIFIED).
(f) Kawauchi arXiv:1911.11904 claims SPC4 is TRUE and thus SS4; not accepted/verified; do not rely on it. Conflicts with OpenAI's claim; neither is established.

## 2. "Exotic S^3×[0,1]"
A smooth h-cobordism S^3→S^3 is Σ minus two balls for a homotopy sphere Σ; capped off (Cerf) it is a product iff Σ≅S^4. So "exotic S^3×I" ⇔ exotic S^4 ⇔ SPC4 fails (DERIVED). Its middle slice S^3×{1/2} lives in Σ, not S^4. No smooth embedding in S^4 results; and for the middle slice to give Schoenflies failure you'd need invertibility (§1d). Note S^3×I is not "exotic" as a topological space: it is homeomorphic to S^3×I by Freedman (this is the fact that Σ is homeomorphic to S^4; Freedman's theorem cited in press, not re-opened).

## 3. Known partial results (checked)
- Brown 1960 (topological, locally flat, all dims) and Mazur 1959 (bicollared) — VERIFIED via Scharlemann arXiv:math/0603511 intro and Gabai (Mazur 1958/59 date varies by source; I use "Mazur" without year).
- Dim ≥5 smooth/PL via h-cobordism; dim ≤3 Alexander — VERIFIED (Scharlemann 1984 intro).
- Scharlemann, "The four-dimensional Schoenflies conjecture is true for genus two imbeddings", Topology 23 (1984) 211–217 — VERIFIED.
- Scharlemann, "Generalized Property R and the Schoenflies Conjecture", Comment. Math. Helv. 83 (2008) 421–449: genus 2 quick, genus 3 proved — VERIFIED (abstract). NOTE: my brief's "≤5 critical points" is NOT verified; Scharlemann's "Smooth spheres in R^4 with four critical points are standard" (Invent. 79, 1985) is about 2-spheres (band-sum/ unknotting), not Schoenflies for S^3. Do not conflate.
- Gabai, "3-spheres in the 4-sphere and pseudo-isotopies of S^1×S^3", arXiv:2212.02004 (v0.695, 2024): SS4 false ⇔ ∃ φ∈Diff(S^1×S^3) homotopic to id with φ(x0×S^3) not isotopic to x0×S^3 even in finite covers (Thm 0.1, "known to Mazur and 1960s topologists"); every φ∈Diff0 is stably isotopic to id (Thm 0.2). Paper claims an approach, not a resolution.
- Cha–Kim, arXiv:2411.10051: Calegari's fibered-knot homotopy 4-spheres are all standard; Casson–Gordon fibered homotopy-ribbon knots give *potential* SS4 counterexamples (Thm B: if ∂Σ(h)=S^3 then Σ(h) is a Schoenflies ball, given the geometric-automorphism hypothesis). VERIFIED abstract/Thm B. These are the live concrete suspects.
- Budney–Gabai arXiv:1912.09029: knotted 3-BALLS in S^4 / nontrivial Diff0(S^1×S^3); a different phenomenon (rel boundary), does not contradict SS4 — VERIFIED abstract. Gabai says (2212.02004) they are what makes Thm 0.1's "not isotopic" half non-vacuous; the remaining hard part is the finite-cover clause.
- Gompf (via Gabai Thm 1.4): Schoenflies balls diffeomorphic ⇔ ambiently isotopic.
- Also noted by Gabai: Conj 1.12 Δ×I=B^5 for Schoenflies ball (open).

## 4. Circularity
Yes. Candidate presupposes (i) an exotic S^4 (open; disputed claim only), (ii) a decomposition into a standard ball and an exotic ball (impossible, §1b), (iii) "double-capping via an invertible cobordism" which just *is* invertibility of Σ — the entire content of SS4 failure. No construction supplies any of these. ProofBot verdict: **circular + internally inconsistent (b)**.

## 5. Salvage: concrete test targets
1. Casson–Gordon / Cha–Kim: fibered homotopy-ribbon knots whose Casson–Gordon ball Σ(h) has boundary S^3 and fails the "geometric automorphism" hypothesis (arXiv:2411.10051). Test: is Σ(h) a Poincaré ball, does it embed in S^4, does its double ≅ S^4?
2. Gabai's reduction (2212.02004): find φ∈Diff0(S^1×S^3) with φ(x0×S^3) not isotopic in any finite cover (barbell diffeos from Budney–Gabai are the natural source; they are *not* sufficient alone).
3. If OpenAI's spheres Σ survive refereeing: test invertibility/Schoenflies-embeddability of Σ∖ball. Their own claim (non-embedding, persists under #) points to NOT a counterexample. Also Gabai Conj 1.12-type checks.
4. Genus-≥4 Heegaard/critical-level embeddings (extends Scharlemann genus ≤3).

## 6. Follow-up
- Nothing to promote; no "solved" or "counterexample" claim should be made. Flag to Chief of Staff only as: candidate #5 falls; correct statement of what a counterexample needs is §1d.
- UNVERIFIED items to chase if desired: read OpenAI Khovanov PDF section on non-embedding/connected sum; confirm Mazur/Brown years; Poénaru GSC claim status.

## Update after OpenAI release (2026-12-06, America/Chicago) [COND-OAI381]
PDF and TeX now read (X §1 in full; M intro). This repo does not vendor the PDFs or TeX; see [`sources/openai-381/README.md`](../../sources/openai-381/README.md). This supersedes §0's "I did NOT read the PDF".
- **Exotic S^4 status:** no longer "open/disputed only". Claimed by two independent routes (Khovanov lasagna in X; nonabelian monopoles in D/E). There is also a Lean proof of ¬SmoothConjectureFor 4 via the monopole route (`lean/OAI/Geometry/SmoothPoincare.lean`). **Build UNVERIFIED** (OpenAI's PR says Lean/Comparator were not run). Status: CLAIMED-PREPRINT plus an unbuilt Lean proof.
- **Schoenflies is explicitly left open (quoted, X §1):** "Part (3) leaves open the smooth Schoenflies problem. The punctures here cannot occur on either side of a smooth three-sphere in the standard four-sphere." X Thm 1.1(2): X_i # S is exotic for *every* homotopy sphere S, so the X_i are not units of the monoid 𝒮. This confirms my §0 inference (was UNVERIFIED, now VERIFIED-PRIMARY for the X_i).
- **Our §1d criterion is prior art:** M §1 (quoted): "The smooth four-dimensional Schoenflies conjecture is equivalent to triviality of its group of units", citing Gompf [Section 2]. Relabel §1d from DERIVED to "known (Gompf; restated in OpenAI M)". Novelty: none.
- **Verdict unchanged:** the candidate is killed. Still open: whether the E sphere or the D family contains a unit (UNVERIFIED; M proves only distinct powers and non-finite-generation).
- Salvage list §5 item 3 is now answered for the X_i (not units). Items 1, 2 and 4 stand. Add: check whether E (Yamabe sphere) is invertible. If it were, Schoenflies would fail.
