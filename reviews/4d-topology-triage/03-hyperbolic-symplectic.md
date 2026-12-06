# 03 — Can a closed hyperbolic 4-manifold be symplectic? (referee note)

Status: model-assisted review, not a machine-checked proof. Nothing here resolves the open question.
Date: 2026-12-05 (America/Chicago). Tags: [V] = checked against a source fetched this session; [R] = standard fact I remember but did not re-fetch this session (UNVERIFIED here).

## 0. Frozen target and attribution
- **The open question:** does any closed *real* hyperbolic 4-manifold (constant curvature −1, M = H^4/Γ) admit a symplectic structure? Stover (C. R. Math., 2026; arXiv 2506.11667) calls it "one of the major open problems in higher-dimensional hyperbolic geometry" [V]. Martelli's survey "Hyperbolic four-manifolds" (arXiv 1512.03661 §3.5) says the symplectic and Lefschetz-fibration questions are "still wide open" [V].
- **"LeBrun's conjecture" is a stronger, different statement:** LeBrun, *Hyperbolic manifolds, harmonic forms, and Seiberg–Witten invariants*, Geom. Dedicata 91 (2002) 137–154, Conjecture 1.1: every Seiberg–Witten (SW) invariant of a compact H^4/Γ vanishes [V]. Because b+ = b2/2 ≥ 2 whenever χ > 2, Taubes' theorem then rules out symplectic structures. So the user's label is roughly right (it is the SW conjecture that implies "not symplectic"). LeBrun's proven Theorem A is only a conditional vanishing result: ASD Einstein, s = −12, b+ ≥ 2, and ν(M,g) ≥ 2−√3 ⇒ all SW invariants vanish [V].
- **The complex-hyperbolic case is not the question.** Ball quotients are Kähler, so they are symplectic. For real hyperbolic manifolds in dimension ≥ 3, Carlson–Toledo (1989) showed π1 is not a Kähler group [R].

## 1. Fact-check of the premises
| Claim | Verdict |
|---|---|
| Davis manifold has χ = 26 and σ = 0 | TRUE [V]. H1 = Z^24, H2 = Z^72, spin, even form, b+ = b− = 36 (Ratcliffe–Tschantz 2001; Martelli survey). σ = 0 for every closed hyperbolic 4-manifold, by Hirzebruch with conformal flatness [V via Lin–Martelli]. |
| Davis manifold is a viable symplectic seed | **FALSE.** It is not almost complex (Ratcliffe–Tschantz; restated by Lin–Martelli [V]). Quick check: 1 − b1 + b+ = 1 − 24 + 36 = 13 is odd, and a symplectic 4-manifold needs it even, equivalently χ + σ ≡ 0 mod 4; here 26 ≡ 2. Lin–Martelli (arXiv 2503.08536, 2025) also proved that **all** SW invariants of the Davis manifold vanish, for both orientations [V]. LeBrun's conjecture is now a theorem for this manifold. |
| Closed hyperbolic 4-manifolds with vanishing SW exist | TRUE [V]: Agol–Lin (Contemp. Math. 760, 2020), using separating L-spaces. Later counting work on the commensurability classes: arXiv 2508.13464 [V]. |
| "Kodaira fibration, genus-2 fibre over a genus-2 base, σ = 0" | Internally inconsistent [R]. Kodaira fibrations have σ > 0 (Kodaira; Atiyah), and the fibre genus must be ≥ 3. Genus-2 surface bundles have σ = 0 (Meyer), but those are not Kodaira fibrations with σ ≠ 0. |
| "...after blow-up" | KILLS that branch. A blow-up contains a (−1)-sphere that is nonzero in H2. A closed aspherical manifold has π2 = 0, so no essential sphere can exist. Blow-ups are never hyperbolic. |
| "...rational blowdown" | Not applicable as stated. It needs embedded spheres (a C_p plumbing); a hyperbolic target has π2 = 0, and nothing in the proposal ensures the result is aspherical, let alone hyperbolic. |
| Branched covers along a totally geodesic surface stay hyperbolic | FALSE in general. Gromov–Thurston branched covers carry negatively *pinched* metrics, not constant curvature −1, and some are known not to admit hyperbolic metrics [R]. "Negatively curved" ≠ "hyperbolic". |
| A Kähler branched cover could be real hyperbolic | No. Branched covers of a Kähler surface along complex curves are Kähler, and Carlson–Toledo excludes real-hyperbolic π1 for those [R]. |
| Surface bundle over a surface (both genus ≥ 2) could be hyperbolic | Open, and very hard. Lin–Martelli note that LeBrun's conjecture would imply no hyperbolic 4-manifold is a surface bundle over a surface (citing Reid 2006) [V]. Martelli lists "Is there a hyperbolic four-manifold that fibers nicely in any way?" as open [V]. Genus-2/genus-2 bundles do satisfy χ = 4 > 0 and σ = 0, so the coarse numerics do not obstruct them. For the result to be hyperbolic you would first need a closed surface bundle with π1 isomorphic to a lattice in Isom(H^4). That is a stronger open problem than the target, so as a counterexample route it is circular. |
| Luttinger surgery "injects a symplectic form" while "the hyperbolic metric survives up to smooth isotopy" | **Ill-posed.** (i) Luttinger surgery needs an existing symplectic form and a Lagrangian torus; it changes ω but cannot create one. (ii) A hyperbolic manifold has no Z² in π1, so any embedded torus is π1-compressible. (iii) Surgery generally changes π1. By Mostow rigidity a hyperbolic metric is determined by π1 up to isometry, so the question is only whether the new manifold is diffeomorphic to some H^4/Γ. "The metric surviving up to isotopy" has no meaning. |

## 2. Known obstructions and constraints for a real candidate M = H^4/Γ
1. **Almost complex:** χ(M) ≡ 0 mod 4 is needed, since σ = 0 [V, MathOverflow statement of Hirzebruch's criterion].
2. **Taubes:** b+ = (χ − 2 + 2b1)/2 is ≥ 2 once χ ≥ 4, so a symplectic M needs SW(K) = ±1 with K² = 2χ + 3σ = 2χ > 0. Minimal symplectic M is forced because π2 = 0.
3. **Adjunction (Lin–Martelli):** every embedded totally geodesic genus-g surface S has S·S = 0, which gives |⟨c1(s), S⟩| ≤ 2g − 2 for every basic class [V]. For symplectic M the canonical class K must satisfy this for all such S. This is a computable test when many geodesic surfaces span H2.
4. **Vanishing criteria:** a separating L-space with b+ ≥ 1 on both sides forces SW ≡ 0 (Agol–Lin) [V].
5. **LeBrun curvature estimates:** Theorem A above, applied to the self-dual harmonic-form length ν [V].
6. **Covers:** Taubes constraints must hold on every finite cover with the pulled-back data. A cover of degree d has χ = 26d (Davis case), so even-degree covers clear obstruction 1, but SW vanishing does not lift trivially in either direction [R].

## 3. Salvage: well-defined tests
- Drop branch (a) entirely (blow-up/Kodaira/fibration). It is either self-contradictory or depends on a harder open problem.
- Branch (b) becomes the honest test: **take an explicit even-degree cover M of the Davis manifold, or a census manifold, with χ ≡ 0 mod 4, and try to prove SW(M) ≡ 0 via the Lin–Martelli method (adjunction over lifted geodesic surfaces) or the Agol–Lin method (separating L-space).** Any manifold where both methods fail to kill all basic classes, and where some class K with K² = 2χ satisfies every adjunction bound, is a genuine *suspect*, not a counterexample.
- The concrete first computation is H2 of a degree-2 cover of the Davis manifold (χ = 52 ≡ 0 mod 4), plus the lifts of the 864 geodesic genus-2 surfaces. Check whether they span H2 ⊗ Q and whether the adjunction polytope {|c·S| ≤ 2} admits a characteristic c with c² = 104. If no such c exists, that cover is killed. This is a finite linear-algebra or integer-programming check that needs the explicit cell structure (Ratcliffe–Tschantz data, not yet obtained).

## 4. Verdict
- Target question: **OPEN** (confirmed by 2025–2026 sources). LeBrun's SW conjecture is open in general, proved for the Davis manifold, and true for some Agol–Lin examples.
- Candidate (a): **KILLED.** Premises contradict each other: a Kodaira fibration cannot have σ = 0, blow-ups are not aspherical, and Kähler branched covers cannot be real hyperbolic. The residual "hyperbolic surface bundle" idea depends on a harder open problem.
- Candidate (b): **KILLED as stated.** The Davis seed is not almost complex and has SW ≡ 0, and Luttinger surgery cannot create a symplectic form or keep hyperbolicity. A **reformulated** test (an even-degree cover plus the adjunction/SW computation in §3) is well-posed but low-prior: the expected outcome is SW ≡ 0, i.e. more evidence *for* LeBrun's conjecture.
- Follow-up worth doing only if the user wants computation: obtain the Davis 120-cell gluing data and build the degree-2 cover's H2 with its geodesic surfaces (§3). Escalate any "suspect" to a human expert; no announcement.

---

## 5. Follow-up (2026-12-06, America/Chicago): finite covers of the Davis manifold

Scripts are in `compute/4d/davis/` (Python venv `.venv-davis` with numpy and sympy). GAP is not available through apt on this box, so I wrote everything directly in Python.

### 5.1 Explicit model (reproduced)
- `davis_build.py` builds the 120-cell as the dual of the 600-cell (the 120 unit quaternions of I*). It identifies opposite facets by **translation**; this gluing rule is taken from Lin–Martelli arXiv:2503.08536 §1.1 [V]. It then reads off π1 = ⟨60 facet-pairing generators | 144 ridge-cycle relators of length 5⟩ from the dual cell structure.
- Checks, all matching the literature [V]:
  - cell counts are 1 vertex, 60 edges, 144 ridges, 60 facets and 1 4-cell, so χ = 26;
  - `davis_h1.py`: Smith normal form gives H1(D) = Z^24, torsion-free, the same as Ratcliffe–Tschantz.

### 5.2 Almost-complex test for every finite cover (a theorem, no enumeration needed)
For a degree-d cover X → D: χ = 26d and σ = 0, so 1 − b1 + b+ = χ/2 = 13d.
- **Odd d (degree 3, 5, …): never almost complex, so never symplectic.** Every index-3 subgroup is therefore ruled out without listing them.
- **Even d: always almost complex.** By Wu's criterion, X is almost complex iff some c ∈ H²(X;Z) has c ≡ w2 mod 2 and c² = 2χ + 3σ (Gompf–Stipsicz p.30; Land's note, Prop. 6) [V]. Here X is spin, because it covers the spin manifold D (Ratcliffe–Tschantz) [V]. Its form is even, indefinite and unimodular with σ = 0, so its free part is ⊕H (Serre classification) [R]. Taking c = 2(e + (13d/2)f) gives c² = 52d = 2χ. This holds for both orientations.

### 5.3 All 2^24 − 1 = 16,777,215 double covers (`davis_double_covers.py`)
- H¹(D;F2) has dimension 24.
- The symmetry group of P acts on the 60 facet pairs as a group of order 7200; I only used isometries of P, not the inside-out ones. Under this action there are **3113 orbits**.
- I computed b1 of each orbit representative with Fox calculus, using b1(X) = 24 + dim H1(π; Q_φ). Ranks were taken modulo two large primes. Forty-four orbits were rechecked by exact rank over Q (`verify_exact.py`): every orbit with b1 ≥ 27 plus 15 random others, with 0 mismatches.

| b1 | covers | orbits | b2 | b+ |
|---|---|---|---|---|
| 24 | 16,278,440 | 2875 | 98 | 49 |
| 25 | 392,755 | 142 | 100 | 50 |
| 26 | 88,950 | 67 | 102 | 51 |
| 27 | 5,550 | 6 | 104 | 52 |
| 28 | 8,460 | 12 | 106 | 53 |
| 29 | 1,200 | 1 | 108 | 54 |
| 30 | 1,520 | 4 | 110 | 55 |
| 31 | 60 | 1 | 112 | 56 |
| 32 | 195 | 3 | 114 | 57 |
| 35 | 25 | 1 | 120 | 60 |
| 36 | 60 | 1 | 122 | 61 |

For every cover: χ = 52, K² = 2χ + 3σ = 104, and 1 − b1 + b+ = 26 is even, so **all of them pass** the almost-complex test. Aspherical implies minimal, and K² = 104 > 0 with K² ≤ 3χ = 156, so there is no numerical obstruction.

### 5.4 Do the Seiberg–Witten vanishing methods cover these double covers?
- **Lin–Martelli:** the paper only states and proves its theorem for D itself [V]. Their method does not automatically pass to covers. In a cover the 864 genus-2 surfaces lift either to two genus-2 copies or to one connected genus-3 surface, and the cover has b2 ≥ 98 against 72 for D. They report about one CPU-month of computation for D with 3^72 initial lattice points [V], so redoing it for a double cover is beyond what this box can do. Their code is said to be at people.dm.unipi.it/martelli/research.html; I have not fetched it.
- **My own observation (unrefereed, UNVERIFIED):** let π: X → D be the cover, τ its deck involution, and K the canonical class of a hypothetical symplectic form on X. The adjunction inequality on the lifted surfaces gives |⟨π_*K, S⟩| ≤ 4 for all 864 surfaces S in D, so π_*K lies in twice the Lin–Martelli polytope. Also (π_*K)² = 104 + K·τ*K. Getting a contradiction would need a bound on K·τ*K together with a lattice bound on 2P. I don't know either, so this is a lead only.
- **Agol–Lin:** an embedded non-separating L-space in D would give, through their Corollary 1.5 [V], an explicit double cover with SW ≡ 0, which would rule it out. I found no L-space hypersurface in D in the literature (UNVERIFIED absence). Battista–Ferrari–Santoro's L-space examples are in manifolds built from right-angled 120-cells, not in D [V].

### 5.5 Verdict per cover
- **Every odd-degree cover, including all index-3 covers: RULED OUT** (not almost complex). This is elementary.
- **All 16,777,215 double covers, and every even-degree cover: OPEN.** They are almost complex, the numerics are fine, no vanishing theorem is known for them, and Lin–Martelli does not carry over. The expected answer is still SW ≡ 0, in line with LeBrun's conjecture. None of these covers counts as a counterexample candidate, only as untested.
- Cheapest next steps:
  1. A cut-and-paste search for an L-space hypersurface in D, for example a union of dodecahedral facets of the 120-cell (needs SnapPy plus an L-space test as in Dunfield's census).
  2. Fetch Lin–Martelli's code and try the b1 = 36 orbit, which is the most symmetric one (stabilizer order 120).
