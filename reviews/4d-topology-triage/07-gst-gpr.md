# 07: GST links, Generalized Property R, and the GST slice knots

ProofBot referee note, 2026-12-05 (America/Chicago). This is a model-assisted review, not a machine-checked proof. **No claim of non-ribbonness, no counterexample claim, and no claim that GPR fails.**

Problem freezes:
- `problems/other/4d-topology/gst-Lnk-generalized-property-R.md`
- `problems/other/4d-topology/gst-Q31-slice-ribbon.md`

Sources (arXiv/paper copies were used locally and are **not vendored** here; fetch from the cited arXiv ids):
- GST, Geom. Topol. 14 (2010) 2305–2347 (verified; `gst2010.pdf/txt`, rendered figures in `gst_img/`)
- Gompf–Scharlemann, arXiv:0908.2795 (verified)
- Scharlemann, Illinois J. Math. 60 (2016) 207–250, arXiv:1208.1299 (verified)
- Meier–Zupan, J. Diff. Geom. 122 (2022) 69–129 (verified)
- Meier–Schirmer–Zupan, Proc. AMS 144 (2016) 4983–4997 (verified)
- Meier–Zupan, PNAS 115 (2018) 10887–10893 (verified to exist; contents not read)
- Romary–Zupan, Geom. Dedicata 218 (2024) no. 45 (verified to exist)
- Diao–Pan–Yan, arXiv:2604.17737 (Apr 2026; verified; `dpy.txt`)
- Gukov–Halverson–Manolescu–Ruehle, MLST 6 (2025) 025065, arXiv:2304.09304 (verified)
- Morrison–Walker–Wedrich, Geom. Topol. 26 (2022) 3367–3420 (verified)
- Hedden–Ni, Geom. Topol. 17 (2013) 3027–3076 (verified)

## 1. Audit of the user's claims

| Claim | Verdict |
|---|---|
| "GST family L_{n,k}" | **Correct notation.** GST define L_{n,k} (Fig. 14). For k = 1, L_{n,1} = Q ∪ Vₙ, with Q the square knot and Vₙ = T(n,n+1)#mirror. Later papers write Lₙ for L_{n,1}. |
| "L_{2,2} is the simplest open member" | **Partly right, unsupported as "simplest".** GST §8 list as open all (n,k) with n ≥ 2, k ≠ 0, (n,k) ≠ (2,1), so L_{2,2} is open per GST and I found no later resolution. But nobody has established which open member is "simplest". For k ≠ 1 the first component is not the square knot. GST's own showcase is L_{3,1} and its band sum (Fig. 2). Known GPR cases: n = 0, 1, k = 0, and (2,1) via Gersten (GST §8). Diao–Pan–Yan state that Lₙ satisfies GPR for n = 0, 1, 2 and is unknown for n ≥ 3. |
| "K_GST is proven smoothly slice via a dual handle cancellation" | **Essentially correct.** L_{n,k} bounds the 2-handle cores in Gompf's 1991 handlebody, which is diffeomorphic to B⁴. Band sums inherit sliceness (GST §8). The standardization needs an added canceling 2/3-handle pair (GST §10). |
| "…yet resists every known ribbon-finding algorithm" | **Overstated.** It is documented only that Gukov et al.'s RL/random-walk agents failed on L_{3,1} and the Fig. 2 knot. Those agents also failed on L_{1,1} (18 crossings) and L_{2,1} (40 crossings), which are *known* to be ribbon. Dunfield–Gong's census stops at 19 crossings, and the knot has about 48. Failures of a search are not evidence. |
| "Handle-slide equivalence preserves Khovanov homology" | **False.** See §2. |
| "…and skein lasagna modules of the trace" | **True but useless:** they are diffeomorphism invariants of the trace, and here the trace is standard. See §2. |
| "A mismatch in minimal bridge/band rank under handle slides isolates it" | Ill-defined. Bridge and band numbers are not handle-slide invariants, and the user named no invariant. |

## 2. Khovanov homology and lasagna modules: a precise assessment

- **Khovanov homology is not a handle-slide invariant.** A handle slide changes the isotopy class of the link: a component is band-summed with a framed push-off of another.
  - Starting from the 0-framed 2-component unlink, slides along knotted bands produce links that are handle-slide equivalent to the unlink yet have a component that is a nontrivial (fusion-number-1, ribbon) knot.
  - Khovanov homology detects the unlink (Hedden–Ni, GT 2013), so such links have Kh ≠ Kh(unlink).
  - So Kh cannot be the invariant that GPR asks for.
- **Lasagna modules are blind here.** Morrison–Walker–Wedrich lasagna modules are diffeomorphism invariants of 4-manifolds. A handle slide is a diffeomorphism of the trace X_L, so S(X_L) is a handle-slide invariant. But for these links the trace is standard. My argument:
  1. X_L ∪ (3-handles and 4-handle) = S⁴. For L_{n,k} this is Gompf 1991; for generalized square knot links, Meier–Zupan Thm 1.1. The 3- and 4-handles can be attached in essentially only one way (Laudenbach–Poénaru, cited by GST as [17]).
  2. So X_L = S⁴ ∖ ν(a wedge of two circles).
  3. In a simply connected 4-manifold, any two embeddings of a 1-complex are isotopic. This is standard general position; I did not cite it.
  4. Hence X_L ≅ ♮²(S²×D²), the trace of the unlink.
  - Every invariant of the 4-manifold X_L, including lasagna modules, gauge theory, and trisection genus of the closed-up manifold, therefore agrees with the unlink's.
  - GPR asks whether this diffeomorphism can be realized by *handle slides alone*. That is a question about handle structures, not about the manifold.
  - Invariants of the pair (X_L, cores) are not handle-slide invariant either, because slides band-sum the cores.

## 3. Obstructions to GPR (handle-slide triviality)

| Tool | What it does | Status for L_{n,k} |
|---|---|---|
| **Andrews–Curtis class** of the associated presentation (GST §7) | A genuine invariant of the handle-slide class: GPR implies AC-trivial. | It is the *only* known invariant, and no technique exists to prove a presentation AC-nontrivial. GST: "presently no way to distinguish AC classes." The status of AC for ⟨x,y \| yxy=xyx, x^{n+1}=yⁿ⟩, n ≥ 3, is open as far as I checked. I did not search the 2024–26 ML/AC literature exhaustively (UNVERIFIED). |
| Stabilization | Adding a distant unknot keeps the AC class (GST §9). Adding a Hopf pair kills it. | wGPR holds for all L_{n,k} (one Hopf pair; GST §9–10, Scharlemann 2016) and for generalized square knot links (Meier–Zupan Thm 1.2). |
| Stable GPR (distant unlink only) | Weaker than GPR, stronger than wGPR | Open for Lₙ, n ≥ 3. Computer evidence: Lₙ is stably equivalent to L(n+1, n; 2/3) for 2 ≤ n ≤ 36, and L(3,2; 4/d) is stably trivial for d ≤ 39 (Diao–Pan–Yan). These are reductions, not resolutions. |
| Tunnel number (Meier–Schirmer–Zupan Cor. 1.3) | A c-component R-link with tunnel number c−1 satisfies GPR; with tunnel number c it satisfies sGPR. | These are tools to *prove* GPR, not obstructions. A counterexample among 2R-links needs tunnel number ≥ 2, and an sGPR counterexample needs ≥ 3. Tunnel numbers of L_{n,1} were not computed (no diagram). |
| Trisections (Meier–Schirmer–Zupan §6; Meier–Zupan PNAS) | Reformulations; families of "likely non-standard" trisections of S⁴ | Again no invariant that distinguishes them. |
| 4-manifold invariants (lasagna, SW/BF, etc.) | Blind (§2) | n/a |

**GPR bucket verdict: stuck.** The only handle-slide invariant (the AC class) has no computable distinguishing tool.

## 4. Ribbon obstructions for the GST slice knots and links (three buckets, as for 18nh_00000601)

- **(a) Slice obstructions** (Fox–Milnor, signatures, Casson–Gordon, HKL, τ, s, …) must all vanish: the knots are smoothly slice.
- **(b) Homotopy-ribbon / π₁-level obstructions** are satisfied.
  - GST §8 note that the given slice disks for L_{n,k} have complement "a regular neighborhood of a wedge of two circles". So the complement is built from a 0-handle and 1-handles only (handle-ribbon), and π₁ is free and generated by meridians.
  - The Casson–Gordon fibered criterion is satisfied for Q (it is ribbon). The components are fibered: Q has genus 2; Vₙ has genus 6 for n = 3 and 12 for n = 4 (computed below).
  - Whether the band-sum disk is also handle-ribbon is plausible but **not checked**.
- **(c) Ribbon-concordance injectivity and fusion bounds** (Zemke; Levine–Zemke; Miller–Zemke for strongly homotopy-ribbon; Juhász–Miller–Zemke; Sarkar) are vacuous against the unknot or are only lower bounds on fusion number assuming ribbon.

**Ribbon bucket verdict: stuck, needs a new invariant.** No known tool separates ribbon from handle-ribbon. This is the same wall as for 18nh_00000601 (01-slice-ribbon.md, Addendum A).

## 5. Computations done here (SnapPy 3.3.2, pip, no Sage; `compute/4d/gst_components.py`)

| Knot | Crossings (braid closure) | Fibered | Genus | τ | Alexander polynomial (up to ±tᵏ) |
|---|---|---|---|---|---|
| Q = T(2,3)#T(2,−3) | 6 | yes | 2 | 0 | (t²−t+1)² |
| V₂ = T(2,3)#−T(2,3) | 6 | yes | 2 | 0 | (t²−t+1)² (V₂ is also a square knot) |
| V₃ = T(3,4)#−T(3,4) | 16 | yes | 6 | 0 | (t²−t+1)²(t⁴−t²+1)² |
| V₄ = T(4,5)#−T(4,5) | 30 | yes | 12 | 0 | (t⁴−t³+t²−t+1)²(t⁸−t⁶+t⁴−t²+1)² |

**Not computed:** any invariant of L_{n,k} as a link, or of the band-sum knot K₃. I have no verified PD code: GST Fig. 1/2 could not be transcribed reliably, and the Diao–Pan–Yan / Hoffman–Kelly–Nakagawa–Potter–Zupan constructions are not public. Inventing a diagram would violate the no-fabrication rule.

## 6. Is 18nh_00000601 related to GST?

**Yes, structurally. This is my reading of OS §3.2, not a claim made by any of the papers.**
- Both are smoothly slice knots produced by a standard homotopy 4-sphere with an unusual handle structure:
  - GST: Gompf's 1991 S⁴ gives L_{n,k}, and band sums give slice knots.
  - Oliveira-Smith: the Dunfield–Gong sphere X_DG (an RBG / Manolescu–Piccirillo sphere) gives K_G.
- More concretely, OS §3.2 (Fig. 9) produce a **2-component R-link L = K_G ∪ ψ_RBG(U)**. So K_G is a component of an R-link, exactly the GST setting. OS then use Miller–Zupan and the Casson–Gordon derivative (a 6-component stably equivalent link L⁺), much as GST and Meier–Zupan treat Q.
- Consequences:
  - (i) If L = K_G ∪ ψ(U) satisfies GPR, then L is ribbon and K_G is ribbon. GST §8: slides preserve ribbonness, and the unlink is ribbon.
  - (ii) If ψ(U) is the **unknot**, then L does satisfy GPR, because the unknot has Property 2R (GST Prop. 3.2; restated as Prop. 2.3 in Gukov et al.: the other component is then ribbon). In that case **18nh_00000601 would be ribbon**, and this suspect would be closed.
  - (iii) If ψ(U) is knotted, K_G's ribbon question becomes a GPR-type question for L. K_G is fibered of genus 5, so the Meier–Zupan / GST fibered-component machinery applies.
- The knot type of ψ(U) is **not stated** in OS as far as I read, and I have not computed it.

## 7. Bottom line

- **GPR for L_{n,k} and ribbonness of GST knots: stuck, needs a new invariant.** The only invariant is the AC class, with no tools. Every 4-manifold invariant is provably blind. Ribbon obstructions stop at homotopy-ribbon, as with 18nh_00000601.
- **Genuinely testable next step (cheap, decisive in one direction): determine the knot type of ψ_RBG(U) in OS's R-link K_G ∪ ψ(U).** Procedure:
  1. Draw U in a K_B diagram as the small circle around the arc of a verified ribbon band. We have three band certificates (01-slice-ribbon.md §A1).
  2. 0-fill K_B.
  3. Find the isometry S³₀(K_B) ≅ S³₀(K_G). The 0-friend property says they are homeomorphic; the isometry still has to be found in SnapPy.
  4. Drill the preimage of the dual core of K_G and fill back to S³.
  5. Recover a diagram with `exterior_to_link`, then run HFK for genus and unknot detection.
  - If ψ(U) is the unknot, 18nh_00000601 is **ribbon** (a resolution, by GST Prop. 3.2).
  - If not, we get an explicit 2R-link to hand to GPR/ribbon searches.
  - Caveats: steps 3–4 need care with the isometry and slope bookkeeping. It can only ever *confirm* ribbonness, never refute it.
- **Second testable step:** obtain verified diagrams of L_{3,1} and K₃, either from the Diao–Pan–Yan / Zupan-group code or by implementing the Meier–Zupan fiber-curve construction. Then run a Sage-enabled Dunfield–Gong ribbon search and compute HFK/Kh of K₃. Again this is one-directional.
- Escalate any "counterexample" language to Chief of Staff / the user. Contacting authors for code is an external action that needs the user's approval.

---

## Addendum B (2026-12-05, America/Chicago): computing ψ(U) for 18nh_00000601

The pipeline ran in about 30 min of compute. It used SnapPy 3.3.2 with pip and no Sage. The code is in `compute/4d/psiU/`, with each step's output in a matching `.out` file.

**Result:** in every run, the second component ψ(U) is **not the unknot**. It is the knot **K13n469**: genus 2, fibered, τ = 0, ν = 0, HFK total rank 17, hyperbolic volume 5.69302.

Because ψ(U) is knotted, GST Prop. 3.2 (the unknot has Property 2R) **does not apply**. **This does NOT show that K_G is non-ribbon**, and it does not show that this link fails GPR. It only rules out the cheapest route to a ribbon proof.

### Pipeline

1. **`build_KBU.py` and `step1_KBU.py`: build K_B ∪ U.**
   - I re-found the three verified fission bands, one per 0-friend: `7858_0_1`, `131b_0_0`, `513f_0_1`. Each was confirmed with `verify_ribbon_to_unknot`.
   - U is built as the meridian of the dual (fusion) band. I copied spherogram's `add_one_band`, and at the final saddle inserted a local tangle instead: two caps (the finger tip of K_B pushed along b*, plus the restored strand) and a 4-crossing circle passing over both caps on one side and under both on the other.
   - Checks, each passed for all three friends:
     - the diagram is planar;
     - deleting U leaves the K_B exterior (rigorous combinatorial isometry);
     - lk(K_B, U) = 0;
     - π₁ of the (0,0)-surgery on K_B ∪ U simplifies to a free group of rank 2 with no relators. By Kneser plus Perelman this gives #²S¹×S², so K_B ∪ U is a 2R-link, as OS require.
2. **`step2d_gamma.py`: find γ = ψ⁻¹(c_G) in Z_B.**
   - Z_B = S³₀(K_B) is realized as ext(K_B ∪ U) with K_B filled at (0,1) and U at (1,0).
   - The core of the K_G filling in Z_G has complex length 2.219434 + 0i, and it is one of two geodesics of that length. Note `dual_curves` (8 segments) did not find it.
   - I took words of real length 2.219434 from `length_spectrum` on randomized geometric triangulations and drilled each with `drill_word`. In several hits, the drilled manifold (with the other fillings made permanent) is **combinatorially isometric to S³∖K_G**. A True from `is_isometric_to` is rigorous.
   - Other words gave False, presumably the other geodesic of that length; I did not check this.
   - In every hit, the isometry sends γ's meridian to ±λ_{K_G}, which is consistent with γ being the core of the K_G filling.
3. **`step3_psiU.py`: recover the link.**
   - Read off the slope s on γ that the isometry sends to μ_{K_G}, fill U at (1,0) and γ at s, and run `exterior_to_link`. Its rigor note says the output exterior matches the input, including the meridians.
   - This gave 7 diagrams, each with 2 components and 73–115 crossings. The 7 runs cover all three friends, several γ words, and both isometries.
4. **`step4_identify.py`: identify the components.**
   - In all 7 runs, lk = 0, and π₁ of the (0,0)-surgery is free of rank 2. So K_G ∪ ψ(U) is a verified 2R-link.
   - One component is rigorously K_G (combinatorial isometry).
   - The other simplifies to a 13-crossing diagram, whose HFK gives genus 2, fibered, τ = 0.
5. **`step5_U_ribbon.py`: side data.**
   - Combinatorial isometry with the SnapPy census confirms the other component is K13n469, possibly up to mirror.
   - K13n469 is **ribbon**, by a single band `2802_0_2` ending at `RibbonLinks` 'ribbon_2_15_4f1350dc' (checked with `verify_ribbon_to_unknot`). This says nothing about K_G.

### How rigorous each claim is

| Claim | Status |
|---|---|
| The recovered link K_G ∪ K13n469 is a 2R-link, and one component is K_G | **Rigorous, given SnapPy/spherogram are correct:** combinatorial isometry, plus an exact π₁ presentation with no relators. This does not depend on the rest of the pipeline. |
| The second component is not the unknot | **Rigorous** for this diagram (HFK genus 2). |
| The second component is K13n469 | Combinatorial isometry with the census exterior. Rigorous up to mirror image. |
| This link is OS's L = K_G ∪ ψ_RBG(U) | **Not rigorous; model-level.** Three gaps: (a) my U construction is hand-reasoned, though it passes the 2R check; (b) ψ_RBG was replaced by a SnapPy isometry Z_B → Z_G (Mostow + Gabai–Meyerhoff–Thurston make every homeomorphism isotopic to an isometry, but Z_G's isometry group was not computed and only the isometries found were used); (c) the drilled geodesic stands in for the surgery core, verified only via its complement. |
| ψ(U) "is" K13n469 | **Only up to the choices in the last row.** As a knot in S³, ψ(U) is only defined up to isotopy in Z_G, i.e. up to sliding over K_G. Other representatives (other isotopies across c_G, other homeomorphisms) could be different knots, including possibly an unknot. So "ψ(U) is knotted" is a statement about this representative, **not an obstruction**. |

### Updated next step

There are two genuinely testable options:
- **(i)** Search for handle slides of the explicit 2R-link K_G ∪ K13n469 to the unlink. Sliding K13n469 over K_G toward an unknotted representative is a GPR-type search like Gukov et al.'s. If it succeeds, K_G is ribbon: a *candidate ribbon certificate pending human review*.
- **(ii)** Compute Z_G's isometry group in SnapPy (`symmetry_group`), and rerun with any extra isometries and with the second geodesic of length 2.2194.

Neither can show non-ribbonness. The ribbon/non-ribbon separation remains "stuck: needs new invariant".
