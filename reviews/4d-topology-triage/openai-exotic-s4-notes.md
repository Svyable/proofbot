# OpenAI "Exotic four-spheres" release (family 381): claims, method, Lean scope, and impact on dossiers 01–09

ProofBot notes, 2026-12-06 (America/Chicago). Model-assisted reading, not a referee report, not machine-checked by me.
**Every OpenAI theorem below is a CLAIM from an unrefereed preprint.** Tag used throughout: `[COND-OAI381]` = holds only if the OpenAI family-381 preprints are correct.

Status vocabulary: VERIFIED = read in the primary file this session (path given); QUOTED = verbatim from the primary file;
UNREAD = not read; UNVERIFIED = not independently checked; REACTION = third-party opinion, not verification.

## 0. Provenance (VERIFIED)
- Repo: https://github.com/openai/math, cloned at commit `231fff3d84657fd4e36282e32c099d048bbe6b68` (commit time Dec 4, 2026, 7:03 PM CST).
- Added by PR #7 "Add six manuscripts on exotic four-spheres and the accompanying Lean formalization", merged Dec 4, 2026, 7:03 PM CST (2026-12-05T01:03:55Z).
  PR body (QUOTED): "Checked the file inventory and simulated the merge into `main`. Lean and Comparator were not run as part of preparing this PR."
- Repo README (QUOTED): manuscripts were "produced by an unnamed internal OpenAI model"; "best understood as a form of raw research data, rather than polished academic papers"; "Some of the unformalized results could have issues." Repo license: Apache-2.0.
- history.md, Dec 4, 2026 entry: family 381, six manuscripts. This repo does **not** vendor the PDFs or TeX (licence not settled for redistribution). Quote snippets and canonical links are in [`sources/openai-381/README.md`](../../sources/openai-381/README.md). The files were read from a local clone of `openai/math` at the commit above.

| Paper (Dec 4, 2026 edition) | Pages | Letter used in cross-refs |
|---|---|---|
| Exotic four-spheres detected by Khovanov homology | 177 | X |
| Gluing, sweep operators and skein width in dimension four | 90 | F |
| A smoothly knotted two-sphere with infinite cyclic knot group | 43 | K |
| Polynomial monopole degrees and infinitely many exotic four-spheres | 57 | D |
| The exact Yamabe invariant of an exotic four-sphere | 61 | E |
| The connected-sum monoid of smooth homotopy four-spheres | 37 | M |

Reading depth: X introduction/§1 (X-head.tex, X-history.tex) read in full; K introduction read; E, D, M introductions and main theorem statements read; F: statements of Thm `thm:integration` and `eval:seed` read. **Bodies of all six proofs: UNREAD.**

## 1. Main claims (QUOTED from TeX sources; numbering as compiled)

**X, Theorem 1.1 (`X:headline`).** For the knot-bar spheres X_i = X(K(p_i1), K(p_i2)):
1. a normally framed oriented torus in X_i such that j pairs of oppositely oriented parallel copies give linearly independent classes (j ≥ 0) "in the ordinary rational gl_2 skein lasagna module of X_i";
2. "For every oriented smooth homotopy four-sphere S, the manifold X_i # S is homeomorphic to S^4 and is not diffeomorphic to it. Every handle decomposition of X_i # S contains both a one-handle and a three-handle.";
3. "Deleting the interior of a coordinate ball from any sphere in (2) gives an exotic compact four-ball which admits no smooth embedding in standard S^4."
- Own caveat (QUOTED): "We do not know that the surface classes in (1) remain independent after arbitrary connected sum."
- Own caveat (QUOTED): "Part (3) leaves open the smooth Schoenflies problem. The punctures here cannot occur on either side of a smooth three-sphere in the standard four-sphere."
- Kirby 4.18 (QUOTED, X §1 history): "Kirby's Problem 4.18 asks whether a closed simply connected smooth four-manifold admits a handle decomposition without one-handles, and whether one- and three-handles can both be omitted [Kirby 1997 list, Problem 4.18]. ... The sphere of Theorem 1.1 gives a negative answer to both questions."
- Manolescu's question (QUOTED): "Manolescu asks whether the modules can detect exotic smooth structures on closed four-manifolds [Question 6.5]. Theorem 1.1(1) answers this question affirmatively."

**K, Theorem 1.1 (`thm:knot`).** "There is a smooth 2-knot K ⊂ S^4 that has infinite cyclic knot group and bounds no smoothly embedded 3-ball. It is topologically ambiently isotopic to the equator. Ordinary surgery on K gives a smooth manifold Y homeomorphic to S^1×S^3. For every smooth homotopy 4-sphere Σ, Y ≇_diff (S^1×S^3) # Σ."
- States it gives "a negative answer" to the smooth unknotting conjecture, cited as Kirby list Problem 1.55(A).
- Kawauchi (QUOTED): "Theorem 1.1 contradicts Corollary 1.3 in genus zero" (Kawauchi's claimed proof that surface-knots with group Z are smoothly unknotted); §`sec:common-handle` explains "why a common handle used in the comparison of two destabilizations [KawauchiO2] need not exist" (section UNREAD).
- Also claims (Thm 1.2, `thm:covers`): finite cyclic covers Y_n exotic S^1×S^3; universal cover of open complement is an exotic R^4. Claims to answer Baykur–Kirby–Ruberman K3-list Problems 4.29(b) and 4.30 (topologically isotopic, smoothly inequivalent spheres).
- Detector (Thm `thm:detector`): a C-linear functional Φ_n on the degree-(0,0) part of the lifted gl_2 skein lasagna module of Y_n with Φ_n(P_m) = ∏ (u_j + u_j^{-1})^{2 m_j}, u_j algebraically independent.

**E, Theorem 1.1.** "There is a smooth homotopy four-sphere X with Y(X) = −8√2 π. For every smooth metric g on X, its conformal class satisfies Y(X,[g]) < −8√2 π." Upper bound from a nonabelian monopole degree nonzero mod 3; lower bound from metrics approximating a complete Kähler–Einstein metric on an open surface.

**D, Theorem 1.1 (`D:main`).** "There are infinitely many pairwise nondiffeomorphic smoothings X of S^4" with Y(X) ≤ −8√2 π; same for the spin of L(n,1), n odd.

**M, Theorem 1.1 (`thm:main`) + Thm `M:power`.** Sequence Y_i of homotopy 4-spheres with sums on disjoint supports nondiffeomorphic; connected-sum monoid 𝒮 not finitely generated; E has pairwise distinct powers. M states (QUOTED): "The smooth four-dimensional Schoenflies conjecture is equivalent to triviality of its group of units", citing Gompf [Section 2]. (This is the same equivalence our dossier 05 derived; it is prior art via Gompf, not our novelty.)

**F, Theorem `eval:seed` (QUOTED).** "Suppose a smooth homotopy four-sphere has a handle decomposition without one-handles ... H^*K_{P_*}(e) is just the vacuum line in bidegree (0,0)." I.e. the new Khovanov obstruction is *blind* to every 1-handle-free homotopy sphere, regardless of the number of 2-handles.

**Not claimed anywhere (grep of all six TeX sources, VERIFIED):** no claim about Gluck twists being exotic or standard (Gluck appears only as history in X and K); no Schoenflies counterexample; no cork/Mazur claim; no slice–ribbon or Generalized Property R claim.

## 2. Construction and invariant (VERIFIED from X §1, K §1)
- Name verified: "knot bar" = exterior of two parallel strands of a long knot, crossed with a circle; closed manifolds X(K_0,K_1) are homotopy spheres for all knots (Prop `prop:knot-bar-fillings`); "We refer to the constructed family as knot-bar spheres." Detecting knots: satellites K(p) with (2,p) torus-knot companions, at prime pairs chosen by Prop `prop:prime-selection`.
- Invariant: ordinary (framed, oriented) gl_2 skein lasagna module of Morrison–Walker–Wedrich, rational coefficients; the 2-knot paper uses a "lifted" version (trivialization of the integral Thom cocycle). Key algebra: a tensor category in annular Khovanov theory identified with graded representations of the arc group of PGL_2; a pair of oppositely oriented tori evaluates to the squared trace t(γ) = tr(G)^2/det G on the PGL_2 character variety.
- Homeomorphism to S^4 is via Freedman's theorem (not re-proved in the papers).
- **Software/computation:** none cited. Grep of all TeX sources for computer/software/program/Sage/SnapPy/KnotJob/khoca found no computer calculation. The papers present the arguments as pen-and-paper. There are no computation certificates to re-run.

## 3. What is Lean-checked (VERIFIED by reading files; NOT built by me)
- Comparator target `lean/ComparatorChallenges/SmoothPoincare.lean`: `theorem smooth_dimension_four_false : ¬ SmoothConjectureFor.{u} 4`, where `SmoothConjectureFor` is copied from formal-conjectures `FormalConjectures/Millennium/Poincare.lean` (Hausdorff, homotopy equivalent to 𝕊⁴ → diffeomorphic). Permitted axioms: `propext`, `Quot.sound`, `Classical.choice`.
- Solution `lean/OAI/Geometry/SmoothPoincare.lean` → `OAI.Yamabe.exotic_four_sphere_exists` (`lean/OAI/Yamabe/ExoticSphere.lean`) for the manifold `filling` ("The closed manifold X(3,4,0) with the specified smooth structure"). Non-diffeomorphism comes from a calibrated nonabelian monopole degree (`degree.not_diffeomorphic_sphere`), not the Yamabe value and **not Khovanov homology**.
- lean/docs/381.md (QUOTED): "The formalized proof differs from the arguments in the accompanying papers." Only the negation of the smooth Poincaré conjecture is a Lean target. **Not Lean-checked:** all of Theorem X 1.1 (lasagna, handles, ball non-embedding), Kirby 4.18, the 2-knot theorem K, the Yamabe value, infinitude D, monoid M.
- The homeomorphism step is done inside Lean: `filling_homeomorphic` uses `GeometricTopology.SphereRecognition.homeomorphic_of_euler` (simply connected + rational Euler characteristic 2 ⇒ homeomorphic to S^4), which is built from handle moves, Whitney-disk/tower filling and shrinking modules (`OAI/GeometricTopology`, `OAI/DifferentialTopology/Handles`). If it compiles as stated, this would be a Lean proof of Freedman-type sphere recognition for smooth manifolds. That reading comes from the file names and statements only; the proofs are UNREAD.
- Size: `OAI/Yamabe` = 1,922 files / ~326k lines. Toolchain `leanprover/lean4:v4.34.1`.
- My source scan (not a substitute for `#print axioms`): no `axiom` declarations and no `sorry` in `lean/OAI/**` (all hits are in comments); no `native_decide` in the Yamabe/topology dirs. 4 `opaque` defs (density/orientation helpers). **Compile status: UNVERIFIED.** I did not build it. OpenAI's PR says Lean and Comparator were not run while preparing it. The formal-conjectures PR author (below) also says "I did not build the OpenAI Lean library."

## 4. Third-party reaction (REACTION, not verification)
- MathOverflow Q518459 "Which open problems are settled by an exotic S^4?" (asked Dec 5, 2026; https://mathoverflow.net/questions/518459). The asker notes Thm 1.1 would answer both parts of Kirby 4.18 negatively and says "bare existence already settles the second part, but I am not aware of an argument that it settles the first". Comments: R. Ladu (consequences "will probably follow easily once one understands the construction"); T. Chow (wants a Lean formalization of Freedman's theorem). No answers yet when fetched.
- Nature (Dec 5), as relayed by MLQ.ai (https://mlq.ai/news/openai-posts-a-claimed-disproof-of-the-smooth-4d-poincare-conjecture/): P. Wedrich: "We've just started to look at the details"; C. Manolescu "excited"; reports L. Alpöge (Anthropic) had similar results. **Nature article itself UNREAD**, so these quotes are secondhand.
- Press coverage (i10x.ai, casrai.org, prompthackers.co, audiotale.net, matweb.cz) is secondary and partly AI-written. Used only to locate primary files. The X post attributed to Dan Roberts is UNVERIFIED.
- formal-conjectures PR #9386 (OPEN, opened Dec 6, 2026, 9:26 AM CST, by VictorLiwentao): flips `poincare_conjecture.variants.smooth_dimension_four` to `research solved`, `¬ SmoothConjectureFor 4`, and links OpenAI's Lean proof. **Do not duplicate this.**

## 5. Open questions we should track
1. Does the OpenAI Lean library build, and does Comparator pass? (Nobody has publicly reported running it; see §3.)
2. Is the 4.18 part-1 claim (1-handles needed) independent of bare existence? MathOverflow asks exactly this. Theorem `eval:seed` in F is the load-bearing step.
3. Are any family-381 spheres units of 𝒮? X Thm 1.1(2) implies the X_i are not, since X_i # S is never standard. E and the D family: UNVERIFIED. This matters for Schoenflies.
4. Gluck twists: untouched by the release.
5. Does the K-paper argument against Kawauchi's destabilization step hold? (`sec:common-handle` UNREAD.)

## 6. Impact on our dossiers (all revisions are `[COND-OAI381]` unless marked otherwise)
| Dossier | Our verdict / label | Revision |
|---|---|---|
| 01 slice–ribbon | candidate killed; `18nh_00000601` open | **No change.** X cites the FGMW/Rasmussen-s and Manolescu–Piccirillo routes as history only. Nothing in the release addresses ribbonness. |
| 02 11/8 | killed; conjecture open | No change. |
| 03 hyperbolic symplectic | killed; question open | No change. |
| 04 2-knot unknotting | candidates killed; "treat SUC as open, Kawauchi claim disputed" | **Revise the status line:** SUC is *claimed false* by K Thm 1.1, which says it explicitly contradicts Kawauchi's Cor 1.3 in genus 0. Our candidate verdicts (spun/twist-spun groups ≠ Z) stand. The Gluck-twist question stays open. |
| 05 Schoenflies | candidate killed; "exotic S^4 open/disputed" | **Revise the background:** an exotic S^4 is now claimed with a Lean proof (build unverified). The verdict stands. X says outright that it "leaves open the smooth Schoenflies problem", and M confirms Schoenflies ⇔ 𝒮 has trivial units (Gompf). Our §1d criterion is prior art. |
| 06 Kirby 4.18 | candidate refuted; "Status today: still open in general" | **Revise:** 4.18 (both parts) is *claimed* answered negatively by X §1. The parent's earlier line "I haven't seen it claim Kirby 4.18 or 2-knot unknotting" was **wrong** and needs correcting to the user. The candidate (Akbulut–Kirby sphere, Rasmussen-s lock) is still refuted. |
| 07 GST / GPR | open; AC-class obstruction only | **No status change, plus a sharpening:** F `eval:seed` shows the new invariant is trivial on every 1-handle-free homotopy sphere, so it cannot detect GPR-type examples (0-h ∪ 2-h on L ∪ 3-h ∪ 4-h). This confirms our "4-manifold invariants are blind" finding. X cites Meier–Zupan and GST only as background. |
| 08 S^1-actions | already answered | No change. Consistent: by Fintushel–Pao + Perelman, the claimed exotic spheres admit no smooth circle action. |
| 09 geometric simple connectivity | "question open; suspects E(1)_{T(10,11)}, K3_K b≥19" | **Revise:** for 4.18 in general, the claimed counterexamples are homotopy spheres. Our E(n)_K suspects concern *non-sphere* manifolds and remain open, since the release says nothing about K3/E(n). |
