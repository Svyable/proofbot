# Problem: slice-ribbon-18nh_00000601

- **Set:** other/4d-topology
- **Status:** open
- **External id / link:** Dunfield–Gong (arXiv id UNVERIFIED here); Oliveira-Smith arXiv:2603.23717 Question 3.4
- **Last review:** 2026-12-05 / 2026-12-06 — counterexample **triage** (not a convert/forward/reverse audit); see `reviews/4d-topology-triage/01-slice-ribbon.md`

> ProofBot template header added at publication time. The frozen problem text below keeps its original title and wording.
> Model-assisted review artifact, not machine-checked. No claim that this problem is resolved.

## Reviews

| Date | Package | Convert | Forward | Reverse |
| --- | --- | --- | --- | --- |
| 2026-12-05 | `reviews/4d-topology-triage/01-slice-ribbon.md` | n/a (no submitted proof) | n/a | n/a |

---

# Problem freeze: Is 18nh_00000601 ribbon? (Slice–Ribbon suspect)

Status: **OPEN**. Frozen 2026-12-05 (America/Chicago) by ProofBot. (Published in the ProofBot repo on branch `triage/4d-topology`; more files may follow.)
This is a model-assisted review artifact, not a machine-checked proof. Nothing here claims the knot is non-ribbon.

## 1. Statement frozen

- **Theorem under audit (Oliveira-Smith, Cor. 1.1.1):** K_G = 18nh_00000601 is smoothly slice in the standard B⁴.
- **Open question (Oliveira-Smith Question 3.4; Dunfield–Gong §1.17):** Is K_G ribbon?
- A **no** would give a counterexample to the Slice–Ribbon Conjecture. A **yes** would close this suspect. Neither is claimed here.

## 2. Exact identification of the knot

- **Name:** `18nh_00000601`. The naming follows the census of prime knots up to 19 crossings ("PS19") used by Dunfield–Gong. The prefix denotes an 18-crossing, nonalternating, hyperbolic knot.
- **PD code:** taken verbatim from Dunfield–Gong's Harvard Dataverse archive, doi:10.7910/DVN/YBDTBT, file `plausibly_slice_V1/knots_mentioned_PD_codes.csv`. The dataset is licensed CC0 1.0 (per the Dataverse record) but is ~1 GB, so it is not vendored; the 3 relevant rows of `unknown_with_0-friend_final.csv` are extracted in `compute/4d/data/`.
  ```
  [[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
  ```
  To load it in SnapPy: `snappy.Link(PD)`.
- **SnapPy triangulation isosig of the exterior** (computed here; SnapPy 3.3.2 via pip, no Sage): `oLvLPAwLQQccfehhfijmknlmnnltelgwvugogokgj_bBBa`
- **RBG link for the 0-surgery homeomorphism:** Dunfield–Gong Table 11 gives DT code `ycjkdnhQyUtMsaVweFIRCXOBgLJDkP` with r = 1, and its 0-friend is ribbon. Oliveira-Smith Fig. 3 reproduces it with framings r = 1, b = 0, g = 0. SnapPy loads it as a 3-component, 25-crossing link.
- **0-friends K_B:** the Dataverse file `data/unknown_with_0-friend_final.csv` lists three 31-crossing 0-friends (`18nh_00000601_0/1/2`), all ribbon.
  - Here SnapPy reports each 0-surgery as isometric to S³₀(K_G). This is a numerical check.
  - For each K_B, a SnapPy band search found a single band to the unlink, and `verify_ribbon_to_unknot` checked it independently. Certificates: `7858_0_1`, `131b_0_0`, `513f_0_1`.

## 3. Oliveira-Smith's slice argument, with a source map

Source: T. Oliveira-Smith, "A Dunfield–Gong 4-Sphere is Standard", arXiv:2603.23717v1 (24 Mar 2026). Fetch it from arXiv (not vendored).

| Step | Content | Source |
|---|---|---|
| S0 | Dunfield–Gong find an RBG link giving a homeomorphism ψ_RBG: S³₀(K_B) → S³₀(K_G), with K_B ribbon via one band. If K_G were not smoothly slice, an exotic S⁴ would exist. | DG Thm 1.12 / 5.14, Table 11, §2.7. OS §1 and §2.3 (Fig. 1–3) |
| S1 | Manolescu–Piccirillo construction: X_DG = E_{D_{K_B}} ∪_ψ X̄₀(K_G) is a homotopy 4-sphere. | OS §2.2 (Def. 2.1, Remark 2.1); OS §2.3 (display defining X_DG) |
| S2 | **Lemma 2.1:** a Kirby diagram for X_DG. Slide B over R to get K_B (Fig. 4). Dot the ribbon-disk unlink (Akbulut dotted-circle notation), attach the dual 0-framed 2-handle, and cap off (Fig. 5 left). Then do a ribbon move on the dotted component (Fig. 5 right). | OS §2.3, Lemma 2.1 and proof, Fig. 4–5 |
| S3 | **Theorem 1.1 (X_DG ≅ S⁴):** slide the red component under the blue 1-handle along an untwisted band (Fig. 6) and cancel a Hopf pair. That leaves a homotopy 4-ball W with one 0-, one 1- and one 2-handle. ∂W is S³, obtained as surgery on a 2-component link with an unknotted component. Gabai's work (cited as the Property R paper [16]) lets the remaining attaching circle be isotoped to cancel the 1-handle. So W ≅ B⁴ and X_DG ≅ S⁴. | OS §2.3, proof of Thm 1.1, Fig. 6 |
| S4 | **Trace Embedding Lemma:** K is slice ⇔ X₀(K) embeds smoothly in S⁴. X₀(K_G) ⊂ X_DG ≅ S⁴, so **K_G is smoothly slice (Cor. 1.1.1).** | OS Lemma 2.2, Cor. 1.1.1, Cor. 1.1.2 |
| S5 | **Theorem 1.2:** K_G bounds a fibered handle-ribbon disk. Turn the decomposition upside down (Nakamura §4.1), get a 2-component R-link (Fig. 7–9), and apply Miller–Zupan Thm 3.3. K_G is a genus-5 fibered knot (SnapPy HFK). Casson–Gordon Thm 3.1 then gives an extension of the closed monodromy over a handlebody. The disk is the same one as in Cor. 1.1.1. | OS §3.1 (Def. 3.1–3.2, Thm 3.1, Lemma 3.2, Thm 3.3), §3.2, Fig. 7–9 |
| S6 | Open: is D_{K_G} ribbon (Q3.3)? Is K_G ribbon (Q3.4)? | OS §3.2 end |

**Audit obligations (for forward/reverse audits, not yet done):**
- (i) S3: identify the exact Gabai theorem used. The configuration is a knot in S¹×S² with an S³ surgery, which is not literally Property R in S³. Also check that the isotopy in S¹×S² is realized by handle slides over the 1-handle.
- (ii) S2: check that the ribbon move and the dotted-circle conventions match the cited sources.
- (iii) Kirby moves in Fig. 4–9 can only be checked from the figures, which a text pipeline cannot read. A human or diagram-level check is required.
- (iv) S5 depends on Miller–Zupan Thm 3.3 and Nakamura's method, which were not checked here.

## 4. Accepted background (not re-proved)

Freedman–Quinn; Gabai (Property R and the related S¹×S² result); the Trace Embedding Lemma; Manolescu–Piccirillo's RBG construction; Casson–Gordon 1983; Miller–Zupan 2023; Nakamura 2023. Their correctness is assumed. The bibliographic entries were read from OS's reference list, and only some were checked independently (see 01-slice-ribbon.md).

## 5. Gap register

- G1: K_G is not ribbon. **UNPROVEN.** No known obstruction applies (see the survey in 01-slice-ribbon.md, Addendum A).
- G2: The handle-ribbon disk D_{K_G} is not ribbon. UNPROVEN.
- G3: Audit obligations (i)–(iv) above are open.

## Update 2026-12-05 (America/Chicago): an explicit R-link K_G ∪ ψ(U)

Full details are in 07-gst-gpr.md Addendum B; code and outputs are in `compute/4d/psiU/`.

- **Recovered link:** following OS §3.2, I rebuilt a 2R-link K_G ∪ ψ(U). In all 7 runs (three 0-friends, several γ choices, both isometries), the recovered representative of ψ(U) is **K13n469**: genus 2, fibered, τ = 0, ribbon.
  - The R-link property and the K_G component are rigorously verified.
  - The identification with OS's exact ψ_RBG(U) is model-level only (the U construction and the isometry standing in for ψ_RBG).
- **Gap G4 (new):** ψ(U) is not unknotted in this representative, so GST Prop. 3.2 does not give a ribbon disk.
  - This is **not** evidence that K_G is non-ribbon.
  - Open tasks: a handle-slide search on K_G ∪ K13n469; the Z_G isometry group; the second geodesic of length 2.2194.
- **Explicit link** (PD codes in `compute/4d/psiU/psiU_links.json`; the smallest diagram has 73 crossings).
