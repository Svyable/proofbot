# Problem: gst-Q31-slice-ribbon

- **Set:** other/4d-topology
- **Status:** open
- **External id / link:** Gompf–Scharlemann–Thompson, arXiv:0906.5177, Fig. 2
- **Last review:** 2026-12-05 / 2026-12-06 — counterexample **triage** (not a convert/forward/reverse audit); see `reviews/4d-topology-triage/07-gst-gpr.md`

> ProofBot template header added at publication time. The frozen problem text below keeps its original title and wording.
> Model-assisted review artifact, not machine-checked. No claim that this problem is resolved.

## Reviews

| Date | Package | Convert | Forward | Reverse |
| --- | --- | --- | --- | --- |
| 2026-12-05 | `reviews/4d-topology-triage/07-gst-gpr.md` | n/a (no submitted proof) | n/a | n/a |

---

# Problem freeze: the GST band-sum knot from L_{3,1} (GST Fig. 2)

Status: **OPEN**. Frozen 2026-12-05 (America/Chicago).

- **Object:** the knot K₃ obtained from L_{3,1} = Q ∪ V₃ by the band move along the dotted arc in GST Fig. 1. It is drawn in GST Fig. 2 ("A slice knot that might not be ribbon").
- **Smoothly slice:** yes. L_{n,k} bounds disjoint disks (the 2-handle cores) in Gompf's handlebody, which is diffeomorphic to B⁴ [Gompf 1991]. Band sums of slice links are slice (GST §8).
  - So the user's phrase "proven smoothly slice via dual handle cancellation" is roughly right. More precisely, sliceness comes from Gompf's 1991 standardization of the handlebody, which needs an extra canceling 2/3-handle pair. GST §10 and Scharlemann 2016 describe that pair.
- **Ribbon:** unknown (GST §8 Questions: "Are the slice knots made by band-summing its components always ribbon? Are they ever ribbon?").
- **Search history:** Gukov et al. (2025) §7 list "L_{3,1} and the slice knot associated to it shown in Figure 2 of [GST]" among knots and links whose ribbon status is unknown and on which their programs failed. The same programs also failed on L_{1,1} and L_{2,1}, which are known to be ribbon.
  - The user's claim that it "resists every known ribbon-finding algorithm" is **overstated**. It is documented only for the Gukov et al. agents. Dunfield–Gong's census stops at 19 crossings, and this knot has about 48.
- **Component data (computed here, SnapPy HFK, exact):**
  - Q: fibered, genus 2, τ = 0, Δ = (t²−t+1)².
  - V₃ = T(3,4)#−T(3,4): fibered, genus 6, τ = 0, Δ = t²(t²−t+1)²(t⁴−t²+1)², up to units.
  - Both components are ribbon (each is K # −K). Their individual ribbon disks "seem to interfere" (GST §8).
- **Knot-level invariants of K₃:** not computed, because there is no verified diagram (gap G1 in gst-Lnk-generalized-property-R.md).
