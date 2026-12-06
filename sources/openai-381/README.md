# OpenAI family 381 — source pointers and extracted quotes

This directory does **not** contain OpenAI's PDFs or TeX. Redistribution of those files is not settled for this repo, so only links, a pinned commit, and short quoted snippets used in the triage reports are kept here.

**Pinned upstream commit:** `231fff3d84657fd4e36282e32c099d048bbe6b68` (short: `231fff3`), dated Fri Dec 4, 2026, 17:03:54 −0800 (7:03 PM CST).

**Repository:** https://github.com/openai/math  
**Family 381 catalogue entry:** https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md#family-381  
**Release history entry (Dec 4, 2026):** https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/history.md  
**Lean scope note:** https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md  
**PR that added the family:** https://github.com/openai/math/pull/7 (merged 2026-12-05T01:03:55Z)

All OpenAI theorems below are **claimed** in unrefereed preprints. Tag: `[COND-OAI381]`. Proof bodies were not read. ProofBot did not build the Lean library.

## Paper links (Dec 4, 2026 edition)

Paths are relative to `https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/`.

| Letter | Title | PDF |
| --- | --- | --- |
| X | Exotic four-spheres detected by Khovanov homology | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) |
| F | Gluing, sweep operators and skein width in dimension four | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf) |
| K | A smoothly knotted two-sphere with infinite cyclic knot group | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf) |
| D | Polynomial monopole degrees and infinitely many exotic four-spheres | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf) |
| E | The exact Yamabe invariant of an exotic four-sphere | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf) |
| M | The connected-sum monoid of smooth homotopy four-spheres | [paper.pdf](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf) |

## Lean targets

- Challenge (statement only, ends in `sorry`): [lean/ComparatorChallenges/SmoothPoincare.lean](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/ComparatorChallenges/SmoothPoincare.lean)
- Solution: [lean/OAI/Geometry/SmoothPoincare.lean](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/SmoothPoincare.lean)
- Existence theorem: [lean/OAI/Yamabe/ExoticSphere.lean](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Yamabe/ExoticSphere.lean)

## Extracted quotes

Quotes are from the TeX sources or repo files in the pinned commit. Ellipses mark omissions. Theorem numbers such as “1.1” are the natural section-numbering of the first theorem in section 1 of each introduction; the TeX labels are given as well.

### Repo README

> This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model.
>
> […]
>
> In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers.
>
> […]
>
> Some of the unformalized results could have issues.

### history.md (Dec 4, 2026)

> *Exotic four-spheres and the smooth Poincaré conjecture* (family 381). Six manuscripts give two approaches to constructing exotic four-spheres, one using Khovanov homology and the other using nonabelian monopoles.
>
> […]
>
> The accompanying Lean proof establishes that a smooth four-manifold exists which is homeomorphic but not diffeomorphic to the standard four-sphere.

### openai/math PR #7 body

> The new Comparator target is the negation of the smooth Poincaré conjecture in dimension four. […] The exact Yamabe invariant, infinitude and the other manuscript claims fall outside this target.
>
> […]
>
> Checked the file inventory and simulated the merge into `main`. Lean and Comparator were not run as part of preparing this PR.

### lean/docs/381.md

> The smooth four-dimensional Poincaré conjecture is false. The formalized proof differs from the arguments in the accompanying papers.
>
> […]
>
> As in *The exact Yamabe invariant of an exotic four-sphere*, the construction uses torus fillings to produce a smooth manifold homeomorphic to the standard four-sphere. The Lean proof also uses a nonabelian monopole count. It rules out a diffeomorphism to the standard sphere directly, without computing the Yamabe invariant.

### X, construction name (`X-head.tex`)

> Our construction uses two knots \(K_0,K_1\). Each enters through the exterior of two parallel strands of a long knot, crossed with a circle. We call such a piece a *knot bar*. For every choice of knots the resulting closed manifold \(X(K_0,K_1)\) is a homotopy sphere (Proposition `prop:knot-bar-fillings`). We refer to the constructed family as *knot-bar spheres*.

### X, Theorem `X:headline` (Theorem 1.1)

> Let \(X_i\) be any member of this sequence.
>
> 1. There is a normally framed oriented torus in \(X_i\) such that the surfaces consisting of \(j\) pairs of parallel copies, one of each orientation in every pair, give linearly independent classes for \(j\ge 0\) in the ordinary rational \(\mathfrak{gl}_2\) skein lasagna module of \(X_i\).
> 2. For every oriented smooth homotopy four-sphere \(S\), the manifold \(X_i\# S\) is homeomorphic to \(S^4\) and is not diffeomorphic to it. Every handle decomposition of \(X_i\# S\) contains both a one-handle and a three-handle. These conclusions hold in particular for \(X_i\) itself.
> 3. Deleting the interior of a coordinate ball from any sphere in (2) gives an exotic compact four-ball which admits no smooth embedding in standard \(S^4\).

Caveats in the same section:

> We do not know that the surface classes in (1) remain independent after arbitrary connected sum.
>
> Part (3) leaves open the smooth Schoenflies problem. The punctures here cannot occur on either side of a smooth three-sphere in the standard four-sphere.

### X, Kirby 4.18 (`X-history.tex`)

> Kirby's Problem 4.18 asks whether a closed simply connected smooth four-manifold admits a handle decomposition without one-handles, and whether one- and three-handles can both be omitted [Problem 4.18]. The first property is called geometric simple connectivity. The sphere of Theorem 1.1 gives a negative answer to both questions.

(The TeX cites `[Problem~4.18]{KirbyHandles}` and `Theorem~\ref{X:headline}`.)

### F, Theorem `eval:seed`

> Suppose a smooth homotopy four-sphere has a handle decomposition without one-handles, and let \(P_*\) be its coordinate puncture. Over \(\mathbb{C}\), with or without lifts, \(H^*K_{P_*}(e)\) is just the vacuum line in bidegree \((0,0)\).

### K, Theorem `thm:knot` (Theorem 1.1)

> There is a smooth 2-knot \(K\subset S^4\) that has infinite cyclic knot group and bounds no smoothly embedded 3-ball. It is topologically ambiently isotopic to the equator. Ordinary surgery on \(K\) gives a smooth manifold \(Y\) homeomorphic to \(S^1\times S^3\). For every smooth homotopy 4-sphere \(\Sigma\),
> \[
>  Y\not\cong_{\mathrm{diff}}(S^1\times S^3)\#\Sigma .
> \]

And, from the same introduction:

> The smooth unknotting conjecture asks whether \(K\) must then be smoothly isotopic to the equator, or equivalently bound a smooth 3-ball [Problem 1.55(A)]. We give a negative answer.
>
> Theorem 1.1 contradicts Corollary 1.3 in genus zero.

(The TeX cites `[Problem~1.55(A)]{Kirby}` and Kawauchi's Corollary 1.3.)

### M, on Schoenflies and units (`M-intro.tex`)

> The smooth four-dimensional Schoenflies conjecture is equivalent to triviality of its group of units. Indeed, as Gompf explains [Section 2], deleting an open coordinate ball identifies \(\mathcal{S}\) with the monoid of smoothings of the compact four-ball under boundary connected sum. A sphere is a unit precisely when the resulting punctured manifold embeds smoothly in \(S^4\).

### E, Theorem `thm:main` (Theorem 1.1)

> There is a smooth homotopy four-sphere \(X\) with
> \[
>  Y(X)=-8\sqrt{2}\,\pi .
> \]
> For every smooth metric \(g\) on \(X\), its conformal class satisfies \(Y(X,[g])<-8\sqrt{2}\,\pi\).

### D, Theorem `D:main` (Theorem 1.1)

> There are infinitely many pairwise nondiffeomorphic smoothings \(X\) of \(S^4\) satisfying
> \[
>  Y(X)\le -8\sqrt{2}\,\pi,\qquad
>  \|R_g^-\|_{L^2}\ge 8\sqrt{2}\,\pi
>  \quad\text{for every metric }g.
> \]

## What is not claimed (grep of all six TeX sources)

No claim that a Gluck twist of \(S^4\) is exotic or standard. No Schoenflies counterexample. No claim about the slice–ribbon conjecture or Generalized Property R.
