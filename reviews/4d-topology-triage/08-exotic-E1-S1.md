# 08 — Smooth S^1-actions on exotic simply connected 4-manifolds (user target #9)

Status: **CANDIDATE KILLED, QUESTION ALREADY ANSWERED (simply connected case).** Referee pass 2026-12-06 (CST).
Model-assisted review artifact; not machine-checked.

## 1. Frozen question
Can an exotic smooth structure on a standard simply connected closed 4-manifold (e.g. E(1)_K, homeomorphic to
CP^2 # 9(-CP^2)) admit a smooth, effective (nontrivial) S^1-action? User's candidate: E(1)_K, K = figure-eight 4_1.

Premise corrections: 4_1 is **not** slice (it is fibered, genus 1, Delta = -t + 3 - t^{-1}); "symmetric slice/fibered" is
wrong for slice. Delta_{4_1} != 1, so E(1)_{4_1} is exotic by Fintushel–Stern knot surgery (standard background).

## 2. Kill chain (sources checked)
1. **Fixed points are forced.** For a smooth S^1-action, chi(M) = chi(Fix). Simply connected closed M has chi = 2 + b_2 > 0,
   so Fix is nonempty; free / fixed-point-free actions are impossible. (Standard Lefschetz/localization fact.)
2. **Fintushel, "Circle actions on simply connected 4-manifolds", Trans. AMS 230 (1977)** [abstract read]: locally smooth
   S^1-actions classified by weighted orbit spaces; M is homotopy equivalent to # of S^4, ±CP^2, S^2xS^2.
   **Fintushel, "Classification of circle actions on 4-manifolds", Trans. AMS 242 (1978)** [abstract/intro read]: improves this (§13).
   Statement as quoted in **arXiv:0810.1232** (positively curved 4-manifolds with S^1-symmetry),
   Thm 2.2 / Cor 2.3: *any S^1-action on a simply connected 4-manifold M: M is equivariantly homeomorphic to a connected sum
   of S^4, ±CP^2, S^2xS^2*, the Poincaré-conjecture hypothesis on the orbit space being removed by Perelman.
   Survey arXiv:0907.0454 (§ on circle actions) confirms: Fintushel (using Pao's replacement trick) + Yoshida independently.
3. **Upgrade homeomorphism -> diffeomorphism.** Fintushel–Pao, "Identification of certain 4-manifolds with group actions",
   Proc. AMS 67 (1977) [search excerpt of p.2]: "it follows easily from the proof of the classification theorem that if W and W'
   are smooth S^1-manifolds with isomorphic weighted orbit spaces there is a (not necessarily equivariant) PL homeomorphism
   W -> W'. Thus W and W' are diffeomorphic since PL = DIFF" (in dim 4).
   Since the equivariant connected sum of linear actions on S^4, ±CP^2, S^2xS^2 is itself smooth and realizes the same weighted
   orbit space, **a simply connected closed smooth 4-manifold with a smooth effective S^1-action is diffeomorphic to a standard
   connected sum.** (Composition of 2+3 is my derivation from quoted statements; I could not open the 1978 PDF — AMS returns 403 —
   so §13's exact wording is UNVERIFIED. The 0810.1232 authors explicitly treat it as a diffeomorphism classification route.)
4. **Independent SW kill (b+ > 1 cases, e.g. K3_K, E(n)_K n>=2):** Baldridge, "Seiberg–Witten vanishing theorem for
   S^1-manifolds with fixed points", Pacific J. Math. 217 (2004), arXiv:math/0201034 [abstract + Thm 1.1 read]: b+ > 1 and a circle
   action with a fixed point => SW = 0. Knot-surgered E(n)_K (n>=2) has SW != 0 for every K (FS formula SW_{E(n)_K} = SW_{E(n)} * Delta_K(t^2), background), so no circle action.
   Also Thm 1.4 there: a symplectic 4-manifold with a circle action having a fixed point is rational or ruled. E(1)_K with K fibered
   (e.g. 4_1) is symplectic and exotic, hence not rational => no action. This covers the user's exact b+ = 1 target without wall-crossing.
   (The user's "unless b+ = 1 wall-crossing hides it" loophole is closed by Thm 1.4 and by step 3.)

## 3. Verdict
- E(1)_{4_1}: **admits no smooth nontrivial S^1-action** (two independent arguments: Fintushel/Fintushel–Pao + Perelman; Baldridge Thm 1.4).
- The general simply connected question (#9 as posed) is **not open**: no exotic simply connected closed 4-manifold admits a
  smooth S^1-action (modulo the UNVERIFIED exact wording noted in step 3; the conclusion is the standard reading of the literature).

## 4. What is genuinely nearby and open-ish (pointers only, not vetted as open)
- Finite cyclic group actions on exotic simply connected manifolds DO exist: Fintushel–Stern–Sunukjian, "Exotic group actions on
  simply connected smooth 4-manifolds", J. Topol. 2 (2009), arXiv:0902.0963. So the S^1 rigidity is special to S^1.
- Non-simply-connected exotica with circle actions (e.g. free actions; Baldridge's orbifold formula arXiv:math/0107092) — UNVERIFIED
  whether any crisp open question there; not pursued.

## 5. Gap register
- G1: exact text of Fintushel 1978 §13 (AMS PDF blocked). Need a human/browser read.
- G2: step 3 composition (weighted orbit space of M = that of the linear connected sum) — standard but my phrasing.
