# LB-001 / LB-002: bounded proof-obligation audit

Status: INCOMPLETE; author-side audit, not independent acceptance. No claim that LeBrun is disproved. Candidate source: [Lin–Martelli](https://arxiv.org/html/2610.15698v1). Frozen computational artifact: [exact checker commit](https://github.com/Svyable/unsolved-math-lab/commit/fc8a733f1096a6af04ff14d744855c83cfe98e13).

## Frozen claims

C1: for the specific transcribed binary color model, the 600-cell graph has 120 vertices, 720 edges, 1200 triangles and 600 tetrahedra, with independent color vectors at each tetrahedron.

C2: the nonzero free orientation-preserving color elements are {15,48,63,127}, yielding one subgroup of order four, {0,15,48,63}, and four of order two. This concerns only the color group, not the entire isometry group.

C3: conditional on the rational cohomology formula and faithful source transcription, the order-four quotient has Euler characteristic 272, b1=5 and b2=280.

C4: a symplectic form on an unbranched quotient lifts to a symplectic form upstairs. Existence of that form is not supplied.

C5: an earlier finite branch-sign assignment satisfies the 158 implemented integer relations on 200 signs. This asserts feasibility for the model only; it does not assert that these are all geometric relations, that the signs extend to an integral characteristic class, or that any class has nonzero Seiberg–Witten invariant.

## Convert: PARTIALLY SOURCE-MAPPED

1. Transcribed quaternion and color formulas -> exact integer-pair arithmetic with phi²=phi+1.
2. Dot product adjacency -> clique enumeration -> finite color span tests.
3. Face stabilizer criterion -> free action calculation; geometric bridge requires a separate proof.
4. Transfer and character decomposition -> Betti calculations; formula application requires source audit.
5. Covering lift of a closed nondegenerate 2-form -> conditional implication, not an existence construction.
6. Branch relations -> integer witness; geometric provenance unresolved.

## Forward: INCOMPLETE

| Step | Status | Missing evidence |
|---|---|---|
| Arithmetic replay | Author checked | Independent transcription and rerun |
| Free action | Conditional | Exhaustive face stabilizer argument; orientation character |
| Cohomology | Conditional | Transfer proof and formula hypotheses |
| Branch sign witness | Finite model only | Integral oriented cycles, relation completeness, normal Euler classes |
| Characteristic class | Not established | Integral intersection pairing, w2, class extension and square |
| Symplecticity | Not established | Explicit closed nondegenerate form or separate SW theorem |

## Reverse: NOT ESTABLISHED BY THIS PROOF

Counterexample to symplectic nonexistence requires a genuine closed hyperbolic four-manifold and a symplectic form. A quotient construction can supply the first only after geometric verification. Almost-complex admissibility, sign feasibility and the necessary Chern square do not imply the second. A nonzero SW invariant would attack the vanishing conjecture, not by itself prove symplecticity.

## Falsification checks and next tasks

- Reconstruct source table independently, hash canonical edges, compare vertex stabilizers; reject if mismatch.
- Check each purported free subgroup against every vertex stabilizer; one nonzero intersection falsifies freeness.
- Independently build oriented cellular chains over Z, verify boundary-square zero and Poincaré duality; compare rational ranks.
- Prove relation generation from integral cycles and test a mutated branch-sign witness against the matrix.
- No solved state, no novelty claim, no independent acceptance. The general conjecture remains outside the computational certificate.
