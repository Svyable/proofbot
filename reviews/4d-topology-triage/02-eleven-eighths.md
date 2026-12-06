# 02 — 11/8 Conjecture: referee audit of the "b2=20, σ=−16 spin summand" candidate

ProofBot review artifact (model-assisted, not machine-checked). Date: 2026-12-05 (America/Chicago).
Verdict up front: **CANDIDATE KILLED by published theorems (three independent ways).** The 11/8 conjecture itself remains OPEN; nothing here resolves it.

## 0. Frozen statement
- **11/8 conjecture (Matsumoto 1982):** every closed smooth spin 4-manifold M has b2(M) ≥ (11/8)|σ(M)|.
  Equivalent form (HLSX Conj. 1.7): 2pE8 ⊕ qH is the intersection form of a closed smooth spin 4-manifold iff q ≥ 3p.
  ("If" direction: #p K3 # (q−3p) S²×S².)
- **Candidate (user):** a closed smooth simply connected spin 4-manifold Y with b2=20, σ=−16, form 2E8 ⊕ 2H (sign convention aside),
  obtained as a summand split off a Z/2-quotient of a generalized Kummer surface or a log-transformed exotic K3#S²×S².
  Claimed loophole: Furuta's bound needs a "clean" SW moduli space; "broken Pin(2) symmetry" on a spin orbifold resolution evades it.

## 1. Furuta's 10/8 theorem — exact statement and hypotheses (VERIFIED)
Source: M. Furuta, "Monopole equation and the 11/8-conjecture", Math. Res. Lett. 8 (2001), no. 3, 279–291, DOI 10.4310/mrl.2001.v8.n3.a5 (read from the published PDF intro).
- Hypotheses: **M a 4-dimensional oriented closed spin manifold**, intersection form **not definite**. No simple-connectivity, no b1 condition, no genericity/transversality, no nonvanishing SW invariant.
- Conclusion: b2(M) ≥ (5/4)|σ(M)| + 2. With k = −σ/16 (integer by Rokhlin), equivalently b+ ≥ 2k+1, i.e. q ≥ 2p+1 for 2pE8 ⊕ qH.
- Definite case: Donaldson ⇒ b2 = σ = 0 (so σ≠0 forces indefinite; Furuta covers every σ≠0 case).
- Method: finite-dimensional approximation of the monopole map with its Pin(2)-symmetry + equivariant K-theory. It uses the map itself, not a moduli-space count, so **"if the moduli space behaves cleanly" is not a hypothesis. That premise of the candidate is false.**

Apply to the candidate: |σ|=16 ⇒ b2 ≥ 20+2 = **22 > 20. Excluded outright.** (Equivalently p=1 forces q ≥ 3, the candidate has q=2.)
Also 11/8·16 = 22 > 20, so the candidate would have been a counterexample to 11/8, but it is already ruled out by the weaker theorem.

## 2. Earlier and independent kill: Donaldson (VERIFIED)
S. K. Donaldson, "Connections, cohomology and the intersection forms of 4-manifolds", J. Differential Geom. 24 (1986) 275–341.
- Theorem B: smooth, simply connected, spin, b+ = 1 ⇒ form ≅ H.
- Theorem C: b+ = 2 ⇒ form ≅ 2H.
- 2E8 ⊕ 2H has b+ = 2 and σ ≠ 0, so **Theorem C excludes it directly** (and Theorem B excludes 2E8 ⊕ H). Corollary in the same paper: the Kummer K3 surface is **smoothly indecomposable**.
- Per HLSX's intro (VERIFIED as their statement): Donaldson [Don86, Don87] proved the p=1 case (q≥3) assuming H1 has no 2-torsion. Kronheimer [Kro94, a 1994 Cambridge lecture, as cited by Furuta and HLSX] removed that condition using the Pin(2)-symmetry of Seiberg–Witten.

## 3. Improvements (VERIFIED on arXiv)
- **Furuta–Kametani**, "Equivariant maps between sphere bundles over tori and KO-degree", arXiv:math/0502511 (2005). Bound b+ ≥ −σ/8 + c(X) + ε(X) for connected closed oriented spin, indefinite. The HLSX intro (Thm 1.20) quotes the S=∅ case as q ≥ 2p+1, 2p+2, 2p+3, 2p+3 for p ≡ 1,2,3,0 (mod 4).
- **Hopkins–Lin–Shi–Xu**, "Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant", arXiv:1812.04052. Theorem 1.12: for p ≥ 2, 2pE8 ⊕ qH is spin realizable only if
  q ≥ 2p+2 (p ≡ 1,2,5,6 mod 8); 2p+3 (p ≡ 3,4,7 mod 8); 2p+4 (p ≡ 0 mod 8).
  Corollary 1.13 ("10/8+4"): closed simply connected smooth spin M not homeomorphic to S⁴, S²×S², K3 ⇒ b2 ≥ (10/8)|σ| + 4.
  Theorem 1.21 + discussion: this is the **limit of the Furuta–Mahowald (Bauer–Furuta stable-homotopy) method**. Going further needs more than treating the SW map as a continuous Pin(2)-map. (Journal venue: UNVERIFIED here, cited by arXiv id only.)
- **Manolescu**: HLSX cite [Man14] for a modified proof of Furuta's Theorem 1.16 valid in any universe. Exact title/venue UNVERIFIED in this pass. (Manolescu also has Pin(2)-equivariant Floer work used for spin 4-manifolds with boundary. Not needed for this kill.)
- John Jones exhibited p=5 Furuta–Mahowald classes with q < 3p (per HLSX), so pure homotopy theory cannot prove 11/8.

## 4. Is "broken Pin(2)-symmetry" a loophole? No.
- On any spin 4-manifold, Spin(4) = SU(2)×SU(2) and the spinor bundles S± are quaternionic. The Dirac operator commutes with the quaternion j, and together with the U(1) gauge symmetry this gives the Pin(2) = ⟨U(1), j⟩ action on the monopole equations. **This is automatic for every spin structure.** It is not a genericity condition and cannot be "broken" on a smooth closed spin manifold. Perturbations, metric choice, and gluing do not affect it: Furuta's argument works with the full (unperturbed) Pin(2)-equivariant map.
- A Z/2-quotient of a Kummer-type surface with fixed points is an **orbifold**, not a manifold. The conjecture and the theorems concern closed smooth manifolds, so an orbifold is out of scope.
- Any **resolution** that is a closed smooth spin 4-manifold (e.g. T⁴/±1 resolved = K3) is in scope and obeys Furuta, Donaldson and HLSX. A non-spin resolution is irrelevant to 11/8.
- So the dichotomy is exhaustive: either the object is not a smooth spin manifold (irrelevant) or it is (theorems apply). No middle ground.

## 5. "Splits off a summand"
- If X = Y # Z smoothly with Y closed smooth simply connected spin and Q_Y = 2E8 ⊕ 2H, then Y alone is a closed smooth spin manifold with b+ = 2, σ = −16. Donaldson Thm C and Furuta both forbid it. **No such Y exists, so no such splitting exists, whatever X is.**
- "Sitting just inside K3": K3 is smoothly indecomposable (Donaldson 1986 corollary). In fact any splitting K3 = Y # Z with Z having form H would give exactly this impossible Y.
- Log transforms of K3 keep b2 = 22, σ = −16 (homeomorphic to K3), so they produce exotic K3s, not smaller b2. (General fact about log transforms on elliptic surfaces. No specific citation checked; marked as standard background.)
- Exotic K3#S²×S²: not pursued. Any summand it splits off is again a closed smooth spin manifold and dies the same way.

## 6. Where 11/8 is genuinely open (my computation from HLSX Thm 1.12 + Furuta + Donaldson)
11/8 ⇔ q ≥ 3p. Known lower bound L(p) versus target 3p:

| p (σ=−16p) | known L(p) | 11/8 needs | still open q | status |
|---|---|---|---|---|
| 1 (σ=−16) | 3 (Donaldson/Kronheimer/Furuta) | 3 | none | **11/8 holds** |
| 2 (σ=−32) | 6 (HLSX, p≡2) | 6 | none | **11/8 holds** |
| 3 (σ=−48) | 9 (HLSX, p≡3) | 9 | none | **11/8 holds** |
| 4 (σ=−64) | 11 (HLSX, p≡4) | 12 | **q=11** | open |
| 5 (σ=−80) | 12 | 15 | 12,13,14 | open |
| 6 (σ=−96) | 14 | 18 | 14–17 | open |
| 7 (σ=−112) | 17 | 21 | 17–20 | open |
| 8 (σ=−128) | 20 | 24 | 20–23 | open |

Open window ≈ 3p − L(p) ≈ p−2 to p−4, growing linearly.
**Smallest genuine target:** a closed smooth spin 4-manifold with form **8E8 ⊕ 11H** (b2 = 86, σ = −64, b+ = 11, χ = 88 if simply connected). 11/8 requires b2 ≥ 88. Nothing listed above rules out 86.
(The table uses HLSX's Theorem 1.12, which is stated for closed smooth spin manifolds generally, per their Def. 1.10 and Remark 1.8.)

## 7. Verdict
- Conversion: candidate frozen; the key premise ("Furuta needs a clean moduli space") is **false as stated**.
- Forward: hypotheses ⇒ Y closed smooth spin with b+ = 2, σ = −16 ⇒ contradiction with Donaldson 1986 Thm C, Furuta 2001, and HLSX/Corollary. **BROKEN at step 1.**
- Reverse: the conclusion (11/8 counterexample) would need Y to exist. Y's existence contradicts published theorems. No supporting obligation can be met.
- **Candidate: DEAD. Not worth following up.**
- **Meta-target worth recording:** 8E8 ⊕ 11H (and p=5, q ∈ {12,13,14}). HLSX show stable-homotopy (Bauer–Furuta) methods cannot exclude these, so a counterexample is not ruled out by current tools. But no known construction comes close: the best known realizations are #p K3 # …, which meet 11/8 exactly. Any attack needs a genuinely new smooth construction of a spin manifold with b2/|σ| < 11/8. No candidate for that is known to me (UNVERIFIED literature search for near-11/8 constructions not done).
- **Concrete next step (optional, low priority):** a literature pass for "spin 4-manifolds geography b2/σ ratio" constructions (e.g. surface bundles, complex surfaces of general type with spin structure). Check the best known ratio for closed smooth spin manifolds with σ ≠ 0. If nothing beats 11/8 asymptotically, file 8E8 ⊕ 11H as the target in `problems/` with this ledger. No announcement-worthy content here.
