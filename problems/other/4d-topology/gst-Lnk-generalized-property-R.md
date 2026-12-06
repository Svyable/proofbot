# Problem: gst-Lnk-generalized-property-R

- **Set:** other/4d-topology
- **Status:** open
- **External id / link:** Gompf–Scharlemann–Thompson, arXiv:0906.5177 (Conjecture 1)
- **Last review:** 2026-12-05 / 2026-12-06 — counterexample **triage** (not a convert/forward/reverse audit); see `reviews/4d-topology-triage/07-gst-gpr.md`

> ProofBot template header added at publication time. The frozen problem text below keeps its original title and wording.
> Model-assisted review artifact, not machine-checked. No claim that this problem is resolved.

## Reviews

| Date | Package | Convert | Forward | Reverse |
| --- | --- | --- | --- | --- |
| 2026-12-05 | `reviews/4d-topology-triage/07-gst-gpr.md` | n/a (no submitted proof) | n/a | n/a |

---

# Problem freeze: GST links L_{n,k} and Generalized Property R

Status: **OPEN**. Frozen 2026-12-05 (America/Chicago) by ProofBot. This is a model-assisted review artifact. It makes no claim that any L_{n,k} is a counterexample.

## Definitions (from the source)

- **R-link (nR-link):** an n-component link L ⊂ S³ such that 0-framed surgery gives #ₙ(S¹×S²). Framings and linking numbers are forced to be 0 (GST Prop. 2.2).
- **Generalized Property R (GPR):** every R-link is handle-slide equivalent to the 0-framed unlink. Source: GST Conjecture 1. Diao–Pan–Yan say this is Problem 1.82 in Kirby's list; I have not checked that against the list (UNVERIFIED).
- **Stable GPR (sGPR):** L ⊔ (0-framed unlink) is handle-slide equivalent to an unlink.
  **Weak GPR (wGPR):** the same, but split canceling Hopf pairs may also be added and removed (GST Conjecture 4).
  GST Prop. 9.2: wGPR is equivalent to the smooth 4D Poincaré conjecture for homotopy 4-spheres without 1-handles.
- **L_{n,k}:** the two meridians of the 2-handles in Gompf's 1991 handlebody of S⁴ (Topology 30 (1991) 97–115, "Killing the Akbulut–Kirby 4-sphere…"), redrawn in the dual picture. Sources: GST §7, Fig. 9–11 and Fig. 14 for general k.
  - k = 1 gives L_{n,1} = Q ∪ Vₙ. Here Q = T(2,3)#T(2,−3) is the square knot, and Vₙ = T(n,n+1) # mirror(T(n,n+1)) is interleaved with it (GST Fig. 1).
  - Scharlemann ("Proposed Property 2R counterexamples examined", Illinois J. Math. 60 (2016) 207–250; arXiv:1208.1299) writes Lₙ := L_{n,1} and places it in the GST/Meier–Zupan classification. The slope he gives is n/(2n+1) on the arXiv v3 abstract page, while Diao–Pan–Yan quote it as 2n/(2n+1) (L(3,2; 2n/(2n+1))). This is a convention difference I have not resolved.
- **Associated presentation of the trivial group:**
  - L_{n,k}: ⟨x, y | y = w⁻¹xw, x^{n+1} = yⁿ⟩, with w = yx when k = 1 (GST §7). The text extraction drops minus signs, so check the PDF.
  - L_{n,1}: ⟨x, y | yxy = xyx, x^{n+1} = yⁿ⟩ (GST p. 2306).
  - If L_{n,k} satisfies GPR, this presentation is Andrews–Curtis (AC) trivial.

## Known status (each claim with its source)

| Member | Status | Source |
|---|---|---|
| n = 0, 1; k = 0 | Satisfies GPR (AC-trivial; ribbon) | GST §8 |
| (n, k) = (2, 1) | Satisfies GPR. Gersten's AC-trivialization of ⟨x, y \| yxyx⁻¹y⁻¹x⁻¹, x³y⁻²⟩ | GST §8 (attributed by GST to Gersten [9]) |
| L_{n,1}, n ≥ 3 | GPR **open**. The presentation is "regarded as very unlikely" to be AC-trivial. Diao–Pan–Yan likewise say GPR is not known for n ≥ 3 and cite Meier–Zupan, PNAS 115 (2018). | GST §7 Question 2; Diao–Pan–Yan §1 |
| All L_{n,k} | Satisfy **wGPR** with r = 0, s = 1: one Hopf pair suffices | GST §9–10; Scharlemann 2016 abstract (arXiv v3) |
| Lₙ, 2 ≤ n ≤ 36 | Stably handle-slide **equivalent** to L(n+1, n; 2/3). This is a computer-verified equivalence, not a proof of triviality. | Diao–Pan–Yan, arXiv:2604.17737, Thm 1.1(1) |
| Generalized square knot links L(p,q; c/d) | wGPR holds (at most two Hopf pairs); the homotopy spheres are standard. GPR/sGPR open in general. | Meier–Zupan, J. Diff. Geom. 122 (2022), Thm 1.1–1.2 |
| L(3,2; 4/d) | Presentations AC-trivial (Romary–Zupan, Geom. Dedicata 218 (2024)). Stably handle-slide trivial for 1 ≤ d ≤ 39 (Diao–Pan–Yan, computer-verified). | as stated |
| L(2k+1, 2; 2/(2m+1)) | Handle-slide trivial, per Diao–Pan–Yan citing Hoffman–Kelly–Nakagawa–Potter–Zupan, "in preparation". **Not independently checkable: UNVERIFIED.** | Diao–Pan–Yan §1 |
| (n, k) with n ≥ 2, k ≠ 0, (n,k) ≠ (2,1), e.g. **L_{2,2}** | Open as of GST 2010. I found no later resolution, but my search was limited. | GST §8 "Questions" |

**User's "L_{2,2} is the simplest open member":** L_{2,2} is in GST's open range, but nobody has shown it is "simplest". For k ≠ 1 the first component is not the square knot (GST: k = 1 gives the square knot). GST's own showcase example is L_{3,1} and its band sum (Fig. 2).

## Explicit diagrams

- I have **no PD codes**. Sources:
  - GST Fig. 1: L_{n,1} with two n-stranded spirals and ±1 full-twist boxes.
  - GST Fig. 2: the band sum of L_{3,1} along the dotted arc.
  - GST Fig. 14: general k.
  - Gukov–Halverson–Manolescu–Ruehle (Mach. Learn.: Sci. Technol. 6 (2025) 025065; arXiv:2304.09304) report L_{1,1} with 18 crossings, L_{2,1} with 40 crossings, and the "simplest" GST potential counterexample with 48 crossings. Their public repo `ruehlef/ribbon` does not contain the GST links (checked).
- I tried to transcribe Fig. 1 from a 300-dpi render and abandoned it. Over/under data along the n-strand bands cannot be read reliably, and a mis-transcribed link would be worse than none.
- Diao–Pan–Yan have an explicit construction algorithm, with details "in another paper". Their code was not found publicly.

## Gap register

- G1: no verified PD codes for L_{3,1} or its band sum. Blocks all knot-level computation.
- G2: GPR for L_{n,1} (n ≥ 3) and L_{n,k} (open range): open. Equivalent in strength to AC-type questions that have no known invariant.
- G3: ribbonness of L_{n,k} and of the band-sum knots: open (GST §8 Questions; Gukov et al. §7 list L_{3,1} and the Fig. 2 knot as unknown).
