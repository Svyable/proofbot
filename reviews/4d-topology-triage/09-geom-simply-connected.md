# 09 — Geometric simple connectivity of exotic simply connected 4-manifolds (user target #10; Kirby 4.18)

Status: **USER CANDIDATE KILLED; question open; precise open suspects identified.** Referee pass 2026-12-06 (CST).
Model-assisted review artifact; not machine-checked.

## 1. Frozen question (Kirby Problem 4.18, as quoted in arXiv:2501.03935 and arXiv:2503.06102)
Does every simply connected closed smooth 4-manifold admit a handle decomposition without 1-handles? Without 1- and 3-handles?

## 2. User candidate: K3_K = E(2)_K with bridge number b(K) >= 3 — KILLED for 3 <= b(K) <= 18
- **Tange, "Exotic elliptic surfaces without 1-handles", arXiv:2501.03935 (Jan 2025)** [abstract + intro read], Thm 1.2:
  if b(K) <= 9n then E(n)_K has a handle decomposition without 1-handles. For K3 = E(2): any K with b(K) <= 18.
  Cor 1.3: E(1)_{p,q} has no 1-handles needed when min(p,q) <= 9. Thm 1.4: E(n)_{p,q} when min(p,q) <= 4.
  (Note the bridge-number link runs the *opposite* way to the user's hope: low bridge number is a sufficient condition for
  removing 1-handles; no lower bound is known.)
- **Lee–Yun, arXiv:2601.11211 (Jan 2026, unrefereed)** [abstract read]: E(n)_K has no 1- and no 3-handles for every n when K is a
  fibered two-bridge knot C(2e_1,...,2e_{2g}) or a Stallings knot (3-bridge). Figure-eight = C(2,-2) is covered.
- **Monden–Yabuguchi, arXiv:2503.06102**: E(n)_{T(2,2h+1)} and E(1)_{2,2h+1} have no 1- and 3-handles.
- History (per Tange's intro): Harer–Kas–Kirby conjecture (E(1)_{2,3} needs 1-handles) refuted by Yasui and Akbulut;
  Yasui arXiv:0802.3372 (E(n)_{p,q}, (p,q) = (2,3),(2,5),(3,4),(4,5)); Akbulut infinite exotic family E(1)_{K_n} w/o 1- and 3-handles;
  Sakamoto E(1)_{2,7}; Kusuda E(n)_{5,6..8,9} for large n. Baykur arXiv:2403.14586: infinitely many irreducible exotic
  #m(S^2xS^2), #n(CP^2#-CP^2) with perfect Morse functions.

## 3. Trisection genus as a 1-handle detector — does not work
- A (g; k1,k2,k3) trisection yields a handle decomposition with k1 1-handles (Gay–Kirby; standard). So trisection data gives
  *upper* bounds on 1-handle count, never lower bounds. Lower bounds on 1-handles in the simply connected case would require an
  invariant that sees more than pi_1 (trivial here); none is known. Trisection-genus lower bounds (from b_2 etc.) say nothing about
  k1. (This paragraph is standard background + my reasoning; no source claims otherwise.)
- Any obstruction must be a smooth invariant that changes between "has a 1-handle-free decomposition" and not; no such invariant
  is known (SW/HF/lasagna invariants do not see handle structure directly). Any claimed obstruction would be a major result.

## 4. Best genuinely open suspects (precise, sourced)
- **S1 (explicitly posed): E(1)_{10,11}** — Tange, arXiv:2501.03935, Question 1.5: "Does E(1)_{10,11} admit a handle decomposition
  without 1-handles?" Smallest double log-transform of E(1) outside Cor 1.3 (min(p,q) = 10 > 9). E(1)_{p,q} is exotic to
  CP^2#9(-CP^2) (Dolgachev/Donaldson/Friedman–Morgan; background). Equivalently E(1)_{T(10,11)} (knot surgery, Tange cites FS).
- **S2: E(2)_K (exotic K3) with b(K) >= 19** and K not a fibered two-bridge/Stallings knot, e.g. K = T(19,20). Outside Tange Thm 1.2
  and Lee–Yun. Not explicitly posed in a source as far as I found — mark "not known to be covered", not "conjectured to fail".
- Caveat: "open" here means "no 1-handle-free diagram published", not "suspected counterexample". Every tested family so far has
  eventually yielded 1-handle-free diagrams; expert expectation (Gompf/HKK conjectures notwithstanding) is unclear. UNVERIFIED.

## 5. Testable next steps
1. (Positive direction, most tractable) T(10,11) is fibered (genus 45), so E(1)_{T(10,11)} carries a genus-90 Lefschetz fibration
   with known monodromy (Lee–Yun §2.1 formula Phi_K(W^2)W^2). Try to extend the Monden–Yabuguchi / Lee–Yun "Kirby diagram on a
   surface" cancellation to torus-knot monodromies; a success answers Tange Q1.5 positively (not a counterexample).
2. (Negative direction) No known computable obstruction; a counterexample would need a new invariant. Not a computation target.
3. Ask a human expert whether Akbulut's "Variations on Fintushel–Stern knot surgery" already handles all E(n)_K — Tange's 2025 history
   does not say so, so I treat it as not covering S1/S2. UNVERIFIED.

## 6. Gap register
- G1: Tange paper is a preprint (v4 Jan 2025); refereed status UNVERIFIED. Lee–Yun is an unrefereed Jan 2026 preprint.
- G2: whether any post-Jan-2025 work resolves Q1.5 — one search found none; not exhaustive.

## Update after OpenAI release (2026-12-06, America/Chicago) [COND-OAI381]
- OpenAI X §1 claims a negative answer to both parts of Kirby 4.18 via knot-bar homotopy spheres that need both 1- and 3-handles (see `06-kirby-418.md`, Update). If correct, the general question in §1 is answered **negatively**.
- **Unaffected:** our suspects (E(1)_{T(10,11)}; K3_K with bridge number ≥ 19) are exotic *non-sphere* manifolds. The release says nothing about E(n) or K3 handle structures (grep). "Does every exotic E(n)_K admit a 1-handle-free decomposition?" stays open, and so do Tange's questions.
- Tool note: the new obstruction (F `eval:seed`) is formulated for homotopy *spheres*. Whether it extends to b_2 > 0 is UNVERIFIED. F's abstract mentions an |H_1|-dimensional evaluation for surgeries on loops in #^r S^1×S^3, which is not a K3 statement.
