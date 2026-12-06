# 04 — Smooth unknotting conjecture for 2-knots (+ Gluck twists): referee report

Status: model-assisted review, not machine-checked. No conjecture is claimed resolved. Date: 2026-12-05 (CST).

## 0. Frozen targets
- **Smooth unknotting conjecture (SUC):** a smooth S^2 in S^4 with pi1(S^4 - S^2) = Z bounds a smooth 3-ball (is smoothly unknotted).
- **Gluck twist question:** is every Gluck twist of S^4 along a 2-knot diffeomorphic to S^4? (Each is a homotopy S^4, homeomorphic to S^4 by Freedman.)
- **User candidates:** (a) 2-twist-spun (3,5,7)-pretzel knot; (b) ribbon 2-knot from spinning a "1-bridge band sum" of the Kinoshita–Terasaka knot (KT) and its mirror.
- **User's claimed mechanism:** Delta_KT = 1 ⇒ the twist spin has pi1 = Z ⇒ classically invisible ⇒ a Khovanov skein lasagna rank jump 0→1 detects knotting.

## 1. Fact-check of the pi1 claim — FALSE
- **Spun knots.** Spinning (Artin 1925) gives a 2-knot whose group equals the classical knot group. Nontrivial classical knot groups are not Z (Papakyriakopoulos's Dehn lemma / asphericity, 1957, standard). So every spun nontrivial knot has group ≠ Z.
- **Twist spins.** Zeeman, *Twisting spun knots*, Trans. AMS 115 (1965) 471–495 [verified, primary PDF + AMS page]: the k-twist spin has complement fibering over S^1 with fiber the punctured k-fold cyclic branched cover of S^3 over K. So its commutator subgroup is pi1(Sigma_k(K)); the group is Z only if that cover is S^3. ±1-twist spins are trivial (Zeeman). For nontrivial K and |k| ≥ 2, tau_k(K) is nontrivial, via the generalized Smith conjecture (as quoted in Teragaito, Proc. AMS 122 (1994) [verified]).
- **Delta = 1** forces a trivial Alexander module (perfect commutator subgroup). It does **not** force pi1 = Z. The parent's mechanism mixes up these two conditions.

## 2. Candidate (a): tau_2 of a (3,5,7)-pretzel — KILLED
Computed here (standard formula for odd pretzels; recheck independently): Delta_{P(p,q,r)} = ¼[(pq+qr+rp)(t−2+t^{-1}) + (t+2+t^{-1})].
- **P(3,5,7):** pq+qr+rp = 71, so Delta = 18t − 35 + 18t^{-1} and det = 71. **Delta ≠ 1.** The candidate as stated fails even its own premise. H1(Sigma_2) = Z/71, so the group of tau_2 has an abelianized commutator subgroup Z/71. The group is not Z.
- **Charitable reading P(−3,5,7):** pq+qr+rp = −1, so Delta = 1. Sigma_2 is the Seifert-fibered homology sphere with exceptional fibers of orders 3, 5, 7 (Brieskorn Σ(3,5,7), up to orientation). Its pi1 is infinite because 1/3+1/5+1/7 < 1. So the group of tau_2 has commutator subgroup pi1(Σ(3,5,7)) ≠ 1 and is not Z. It has a trivial Alexander module but is distinguished from the unknot by pi1 (and by its fiber). **Not a SUC candidate.**
- Gluck twist: twist-spun knots have standard Gluck twists (Gordon 1976; Pao 1978) [verified via secondary statements in Naylor–Schwartz, AGT 22 (2022), arXiv:2009.05703, and arXiv:1811.05109]. **Not a Gluck candidate either.**

## 3. Candidate (b): ribbon 2-knot built from KT # mirror(KT) — KILLED
- If it is a spun knot of K = KT # −KT (or of any nontrivial band sum), its group is the classical group of K, which is non-abelian. Not Z. KT's Delta = 1 does not make its knot group Z.
- Band sums of nontrivial knots are nontrivial (Scharlemann, "Smooth spheres in R^4 with four critical points are standard", Invent. Math. 1985). Citation details are from memory: **UNVERIFIED**.
- Even if some ribbon construction did reach group Z, it would very likely be trivial. Kawauchi (arXiv:1804.02654) [verified text] says "a ribbon surface-knot with infinite cyclic group is trivial", combining Freedman's TOP-unknotting with his chord-diagram classification of ribbon surface-links. This corrects an erroneous proof by Yanagawa (ResearchGate abstract, verified snippet). How widely the community accepts it: **UNVERIFIED**.
- Gluck twists of ribbon 2-knots are standard (Gluck 1962 / Melvin 1977, per arXiv:2307.06388 and arXiv:1103.5571 [verified secondary]). **Dead on both targets.**

## 4. Skein lasagna "smoking gun" — UNSUPPORTED
- Ren–Willis, arXiv:2402.10452 (Annals, accepted 2026-06) [verified]: the gl2 Khovanov skein lasagna module distinguishes the exotic knot traces X_{-1}(−5_2) and X_{-1}(P(3,−3,−8)). It is an invariant of 4-manifolds, possibly with links on the boundary. I found **no verified result** that it detects knotted 2-spheres in S^4, and no "rank 0→1" phenomenon for 2-knots. Expository notes: arXiv:2612.06028 (Dec 3 2026).
- Related negative evidence:
  - Rasmussen, arXiv:math/0502527 [verified]: the Khovanov–Jacobsson number of a closed surface in R^4 vanishes unless chi = 0, and is 2 for every torus. So closed-surface Khovanov invariants do not see 2-knot knotting.
  - Manolescu–Marengon–Sarkar–Willis, Duke 172 (2023) [verified]: the Rasmussen-type invariant cannot show that Gluck-twist homotopy 4-balls are nonstandard.
- Verdict: the claimed obstruction is not an existing theorem or computation.

## 5. Background status
- Freedman: pi1 = Z 2-knots are topologically (locally flat) unknotted. Verified as cited in Kawauchi and in Naylor–Schwartz.
- **SUC status — caution.** Kawauchi, arXiv:1804.02654 (multiple revisions, v12) and the "Ribbonness II" preprint, **claims** every surface-knot with pi1 = Z is smoothly trivial. A MathOverflow revision notes a gap in an earlier lemma (1.3). Kawauchi gave a 2025 survey talk on smooth unknotting (mathnet.ru). Whether the claim is accepted: **UNVERIFIED**. Treat SUC as open in the literature, with a disputed claimed proof. Escalate before stating either way.
- Gluck twists: whether all Gluck twists are standard is still open (Naylor–Schwartz 2022; arXiv:2307.06388).

## 6. Salvage: credible suspects (none is a "candidate" in the sense of expected counterexample)
1. **SUC.** Any genuine test object must be non-ribbon (ribbon + Z is claimed trivial), have group exactly Z, and be smooth. Topological theory of such surfaces: Conway–Powell, "Embedded surfaces with infinite cyclic knot group", arXiv:2009.13461 [verified title/abstract]. I know of no specific published smooth suspect. **UNVERIFIED** whether one exists.
2. **Gluck twists not yet known standard (verified as open families):**
   - m-twist n-roll spins of knots with unknotting number ≥ 2. Naylor–Schwartz handle unknotting number 1 only.
   - Gluck twists of 2-spheres with two minima not covered by the arXiv:2307.06388 result. That result covers doubles Σ_{S#−S} where S splits into two ribbon disks, one with undisking number 1.
   - Some 2-knots from the Cappell–Shaneson construction. Some are proven standard; status per case is **UNVERIFIED** here.
   - These are smooth Poincaré-conjecture-adjacent, **not** SUC counterexamples: their groups are not Z.

## 7. Verdict
- (a) **KILLED.** P(3,5,7) has Delta ≠ 1. Even P(−3,5,7) gives group ≠ Z. Its Gluck twist is standard (Gordon/Pao).
- (b) **KILLED.** The group is the non-abelian knot group, and the Gluck twist of a ribbon knot is standard.
- Mechanism: **REFUTED.** Delta = 1 does not imply pi1 = Z. The lasagna obstruction is **UNSUPPORTED**.
- Follow-up worth doing: (i) check whether the community accepts Kawauchi's claim; (ii) if pursuing Gluck twists, pick a 2-twist 1-roll spin of a knot with unknotting number 2 and attempt Kirby calculus, in the style of Naylor–Schwartz. Escalate any "standard / exotic" claim to Chief of Staff.

## Update after OpenAI release (2026-12-06, America/Chicago) [COND-OAI381]
Source: OpenAI, "A smoothly knotted two-sphere with infinite cyclic knot group", openai/math commit 231fff3, Dec 4, 2026 edition, 43 pp.
Primary source (not vendored here): see [`sources/openai-381/README.md`](../../sources/openai-381/README.md) and the GitHub PDF linked there (TeX intro read; body UNREAD).
- **CLAIMED-PREPRINT (Thm 1.1, quoted):** "There is a smooth 2-knot K ⊂ S^4 that has infinite cyclic knot group and bounds no smoothly embedded 3-ball. It is topologically ambiently isotopic to the equator. Ordinary surgery on K gives a smooth manifold Y homeomorphic to S^1×S^3. For every smooth homotopy 4-sphere Σ, Y ≇ (S^1×S^3) # Σ." The paper says this gives "a negative answer" to the smooth unknotting conjecture (Kirby list Problem 1.55(A)).
- Method: a framed torus T in the knot exterior. A lifted gl_2 Khovanov skein lasagna functional Φ_n on each finite cyclic cover Y_n gives the pair of oppositely oriented copies of T a transcendental value, so T lies in no smooth ball. No software is cited. **Not Lean-checked:** OpenAI's only Lean target is ¬(smooth 4D Poincaré).
- **Kawauchi:** the paper says (quoted) "Theorem 1.1 contradicts Corollary 1.3 in genus zero" of Kawauchi's claimed proof, and gives a section on why the "common handle" in Kawauchi's destabilization comparison "need not exist" (UNREAD).
- **Status revision:** §5 said "Treat SUC as open in the literature, with a disputed claimed proof." It should now read: SUC is **claimed false** by an unrefereed OpenAI preprint [COND-OAI381], and Kawauchi's claimed proof is directly contradicted by it. Do not call SUC settled either way until refereed.
- **Unchanged:** both user candidates stay killed. Their groups are not Z (spun / twist-spun nontrivial knots). The OpenAI knot is not a spun or twist-spun knot; it comes from a surgery-reversal construction (§1 "Constructing the knot").
- **Gluck twists:** the release makes no claim about Gluck twists (grep of all six TeX sources); §5's Gluck status is unchanged (open).
- Correction for the parent thread: the earlier remark "I haven't seen it claim ... the 2-knot unknotting conjecture" was wrong. The companion paper claims exactly that.
