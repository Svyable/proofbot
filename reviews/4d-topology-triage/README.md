# 4D topology counterexample triage (model-assisted)

> **Disclaimers.** These are **model-assisted review artifacts, not machine-checked proofs.** They are **counterexample triages** of candidates proposed by the repo owner ("spray and pray" lineups), **not** convert / forward / reverse Lamport audits of a submitted proof: there is no submitted proof, so the three-stage verdicts of `templates/review-package.md` are *not applicable* and none is claimed. **No conjecture is claimed resolved, and no counterexample is claimed.** A killed candidate says nothing about the truth of the underlying conjecture. Tags such as `UNVERIFIED` / `[R]` / `DERIVED` inside the reports are preserved from the original notes; "VERIFIED"/`[V]` means a source was opened by the model in that session, not independently refereed. This snapshot was taken while other work (handle-slide search in `compute/4d/slides/`, Davis covers in `compute/4d/davis/`, further targets) was still running; **more files may follow**.

Frozen problem statements: [`problems/other/4d-topology/`](../../problems/other/4d-topology/). Code and raw outputs: [`compute/4d/`](../../compute/4d/). Mapping to Google DeepMind's `formal-conjectures`: [`docs/formal-conjectures-map.md`](../../docs/formal-conjectures-map.md); draft Lean statements (not submitted): [`drafts/formal-conjectures/`](../../drafts/formal-conjectures/).

## Verdicts

### Six original candidates — all killed *as stated*

| # | Target | Candidate | Verdict | Report |
| --- | --- | --- | --- | --- |
| 1 | Slice–ribbon | Δ = 1 infected Whitehead double of trefoil | **Killed.** Only L-space knot with Δ = 1 is the unknot; figure-eight is not slice; the double has τ = 1 so is not smoothly slice (Hedden). | [01](01-slice-ribbon.md) |
| 2 | 11/8 | spin summand with b₂ = 20, σ = −16 | **Killed** by Furuta's 10/8 (b₂ ≥ 22) and by Donaldson's Theorem C. Conjecture open; smallest case still open per Hopkins–Lin–Shi–Xu: **8E₈ ⊕ 11H** (b₂ = 86, σ = −64). | [02](02-eleven-eighths.md) |
| 3 | Hyperbolic ⇒ symplectic (LeBrun) | Kodaira-fibration / Davis branched cover | **Killed as stated** (Kodaira σ ≠ 0; blow-ups not hyperbolic; Luttinger surgery needs a symplectic form; Davis manifold has all Seiberg–Witten invariants vanishing — **Lin–Martelli**). Question open. | [03](03-hyperbolic-symplectic.md) |
| 4 | Smooth unknotting of 2-knots | twist-spun (3,5,7)-pretzel / KT ribbon 2-knot | **Killed:** Δ = 1 ⇏ π₁ = ℤ; (3,5,7) has Δ ≠ 1. Kawauchi's claimed proof is disputed; treated as open. | [04](04-2knot-unknotting.md) |
| 5 | Smooth Schoenflies (dim 4) | exotic S⁴ ⇒ knotted S³ | **Killed:** "standard ball one side, fake the other" is impossible; any counterexample needs both sides non-standard (DERIVED). | [05](05-schoenflies.md) |
| 6 | Kirby 4.18 | Akbulut–Kirby sphere / Mazur pattern | **Killed:** the Akbulut–Kirby sphere is standard (Gompf 1991; Akbulut 2010); target misdescribed. | [06](06-kirby-418.md) |

### Follow-up targets (second lineup)

| # | Target | Verdict | Report |
| --- | --- | --- | --- |
| 9 | Smooth S¹-actions on exotic simply connected 4-manifolds | **Closed:** none exist (Fintushel / Fintushel–Pao + Perelman; Baldridge 2004 Thm 1.4 independently for symplectic ones). Candidate killed. | [08](08-exotic-E1-S1.md) |
| 10 | Geometric simple connectivity (Kirby 4.18 cousin), exotic K3 | **Candidate ruled out:** Tange arXiv:2501.03935 — E(n)_K needs no 1-handles when b(K) ≤ 9n. Open suspects: **E(1)_{10,11}** (Tange Q1.5) and **E(2)_K with b(K) ≥ 19**. | [09](09-geom-simply-connected.md) |

### Open suspects (not counterexamples)

- **`18nh_00000601`** (Dunfield–Gong census knot): smoothly slice (Oliveira-Smith, arXiv:2603.23717), **not known to be ribbon**; fibered, genus 5. Every known obstruction either must pass (slice) or is vacuous here. The shortcut "ψ(U) is unknotted ⇒ ribbon" gave a **negative test**: in 7 runs ψ(U) = **K13n469** (fibered, genus 2, itself ribbon). That is **not** evidence of non-ribbonness; the component is defined only up to sliding over K_G. Model-level identification with Oliveira-Smith's exact link is not machine-checked. Reports [01](01-slice-ribbon.md), [07](07-gst-gpr.md); problem file `slice-ribbon-18nh_00000601.md`. A handle-slide search is in progress (`compute/4d/slides/`, partial, no hit reported).
- **GST links L_{n,k}** (Gompf–Scharlemann–Thompson): Generalized Property R and ribbonness of their band-sum slice knots remain open; the only real obstruction is the Andrews–Curtis class of the presentation, which is not computable in practice. All 4-manifold invariants (skein lasagna included) agree with the unlink because the traces are the same 4-manifold. Report [07](07-gst-gpr.md). (No diagrams were transcribed; none invented.)
- **Davis 120-cell manifold covers:** all odd-degree covers are **ruled out** (1 − b₁ + b⁺ = 13d is odd, so not almost complex, so not symplectic). All **3113 symmetry orbits** of the 16,777,215 double covers are almost complex and **remain open** (SW-vanishing methods of Lin–Martelli do not obviously transfer). Report [03](03-hyperbolic-symplectic.md) §5; code in `compute/4d/davis/`.
- **11/8 conjecture:** open; smallest unresolved case 8E₈ ⊕ 11H.
- **E(1)_{10,11} and E(2)_K, b(K) ≥ 19** for Kirby 4.18 (above).

## After OpenAI release (Dec 4, 2026)

ProofBot has now read the TeX introductions (and X §1 in full) of the six unrefereed family-381 preprints in [`openai/math`](https://github.com/openai/math) at commit [`231fff3`](https://github.com/openai/math/commit/231fff3d84657fd4e36282e32c099d048bbe6b68). See the notes [openai-exotic-s4-notes.md](openai-exotic-s4-notes.md), the method upgrade in [`docs/METHOD-UPGRADE.md`](../../docs/METHOD-UPGRADE.md), and quote-only source pointers in [`sources/openai-381/README.md`](../../sources/openai-381/README.md) (PDFs and TeX are **not** vendored). All conclusions that depend on these preprints are tagged `[COND-OAI381]`. The preprints are unrefereed; their theorems are claimed, not established. Proof bodies remain UNREAD. The Lean formalization of `¬ SmoothConjectureFor 4` was not built here.

- **Kirby's Problem 4.18** (both parts) and the **smooth unknotting conjecture for 2-knots** (Kirby 1.55(A)) are **claimed negative** by the unrefereed OpenAI preprints [COND-OAI381]. Neither of those two claims is Lean-checked (OpenAI's Lean target covers only the negation of the smooth 4D Poincaré conjecture).
- **Smooth 4D Schoenflies** is **explicitly left open** by the Khovanov paper (X §1).
- **Our candidate verdicts are unchanged.** All six original candidates, and the follow-up candidates in [08](08-exotic-E1-S1.md) and [09](09-geom-simply-connected.md), remain killed as stated.

This supersedes the earlier note in this README that the 4.18 and 2-knot claims had not been confirmed: they are present in X §1 and K Theorem 1.1; they had not been confirmed because the PDFs had not yet been read.

## Notes on source fidelity

- Correction to a premise in the request: handle slides do not preserve a link's Khovanov homology, and skein lasagna modules only see the resulting 4-manifold (standard S⁴ for R-links).
