# Review package: EP-514 / cardinal classification / 6 December 2026

This is a model-assisted hierarchy audit of frozen material, not a new proof, human referee report, or priority finding. Independent kernel evidence is separately linked.

## Frozen sources

All mathematical source links below refer to [b59c5840beb7](https://github.com/Svyable/erdos-514/tree/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72), the head of merged [PR #12](https://github.com/Svyable/erdos-514/pull/12).

- Theorem and definitions: [CardinalStatement.lean](https://github.com/Svyable/erdos-514/blob/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72/Erdos514/CardinalStatement.lean), especially CardinalEqualityStatement and SmallMenuStatement.
- Submitted prose proof: [paper/erdos514.tex](https://github.com/Svyable/erdos-514/blob/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72/paper/erdos514.tex), section "A cardinality classification: structured proof."
- Formal solution: [CardinalSolution.lean](https://github.com/Svyable/erdos-514/blob/b59c5840beb744b0e6587c689b7c4b2c4638c13aa602e6aea2fbf1043672fa72/CardinalSolution.lean).
- Accepted background in the submitted proof: superpolynomial path theorem (Boas, attributed imported proof by HongJin HE); local uniform holomorphic convergence, Cauchy/primitive integration, maximum modulus, elementary cardinal characteristics and classical choice. The direct construction replaces the classical Hayman envelope as an assumed existence theorem.
- Historical evidence: [priority report](https://github.com/Svyable/erdos-514/blob/9d8041c292b9c78a4f7c99fdd237676ef04edcc8b7801b16c57151b5e4443cf7/research/PriorityRefereeReview.md). That report is not a human peer review.

### Exact claim under review

Let \(M_f(r)=\max_{|z|=r}|f(z)|\) for entire \(f\). A family of functions \(\Phi:\mathbb R\to\mathbb R\), all tending to \(+\infty\), is universal if for each transcendental entire \(f\) some member and a continuous path escaping to infinity give a quotient tending to \(+\infty\).

The minimum cardinality of such a family equals \(\mathfrak d\), the minimum cardinality of a family eventually dominating \(\mathbb N^{\mathbb N}\). In addition, each family of size strictly below \(\mathfrak d\) admits a single transcendental entire witness with literal real-valued liminf zero for every member on every escaping path. Use the exact Lean definitions in the frozen source for machine reproduction.

## Convert

**Verdict: SOURCE-MAPPED.** The manuscript already supplies a numbered proof. This ledger maps its existing claims rather than filling gaps.

| ID | Submitted step | Formal source |
| --- | --- | --- |
| U1 | 〈1〉1 adaptive comparison from an escaping path | AdaptiveComparison.lean; Solution.lean adaptive_comparison |
| U2 | 〈1〉2 dominating family gives positive step-function menu | DominatingThreshold.lean universal_of_dominating |
| A1 | 〈2〉1 integral defines entire spike | LaplaceKernel.lean |
| A2 | 〈2〉2 compact and finite-order bounds | LaplaceBounds.lean |
| A3 | 〈2〉3 exterior bound by rotation | ArcRotation.lean; LaplaceRotation.lean |
| A4 | 〈2〉4 unbounded peak | LaplaceRotation.lean spike_peak_tendsto |
| A5 | 〈2〉5 disjoint sectors and entire sum | SectorSpikes.lean; LocalizedEnvelope.lean |
| A6 | 〈2〉6 confinement and finite-order bound | LocalizedEnvelope.lean finite_order_on_paths |
| L1 | 〈1〉4 non-domination of thresholds | SmallMenu.lean small_menu_liminf |
| L2 | 〈1〉4 every-path lower limit | SmallMenu.lean; Liminf.lean; CardinalSolution.lean |
| Q | 〈1〉5 exact attained minimum | CardinalThreshold.lean; SectorSpikes.lean exact_threshold_unconditional |

Gap register:
- GAP-001: original Hayman 1960 article was inaccessible in the prior-art review; this is a historical-source gap, not an analytic proof hypothesis.
- GAP-002: exhaustive priority and independent human review remain outstanding. Do not represent absence of a discovered antecedent as proof of originality.
- No mathematical omission identified in this hierarchy review. A1–A6 are supported by the frozen formal construction; no conjectural analytic lemma is silently supplied.

## Forward

**Verdict: PASS WITH MINOR ISSUES** (model-assisted prose review; independent machine verification separately confirmed).

- U1: choose the path for each f; boundedness on compact time intervals makes the adaptive selection divergent. The comparison is at least one.
- U2: choose the dominating family before f; the particular threshold sequence depends on f, but the menu member is already in the fixed family. Multiplicative constant is positive and fixed.
- A1–A4: compact domination, exact density mass, closing-arc decay and positive-real peak are existing lemmas. The degree threshold is uniform over the sector exterior; amplitude selection is independent of degree.
- A5: each spike is chosen after its prescribed peak, with error summably bounded off the sector and on the inner disk; all other terms have bounded total at the peak. Transcendence follows from the superpolynomial lower bound versus a polynomial upper bound implied by algebraicity.
- A6: a connected tail on which modulus diverges cannot meet distinct open sectors. Fixed-order bound may depend on that path.
- L1: threshold family is not dominating because its index cardinal is smaller than d. One g exceeds every threshold infinitely often; the good indices may differ across comparisons. Select one f after g, before the member and path.
- L2: a divergent-modulus path crosses arbitrarily large good radii, where finite-order numerator is dominated by exp(n^n). A nondivergent-modulus path has arbitrarily late bounded values. Denominators are eventually positive. The literal liminf wrapper uses the existing eventual-nonnegative and arbitrarily-small-values lemma.
- Q: feasible cardinal sets are nonempty and attain minima. Upper and lower bounds coincide. No regularity assumption on d.

Minor issues: the prose should foreground the classical antecedents and make the simultaneous small-menu theorem a separately named result. These editorial findings do not invalidate the proof.

## Reverse

**Verdict: FOLLOWS**, from the frozen statements and submitted dependencies, subject to the stated model-assisted review scope.

\[
Q\leftarrow (U2,L1,L2),\quad U2\leftarrow U1,\quad
(L1,L2)\leftarrow (A5,A6),\quad A5\leftarrow(A1,A2,A3,A4).
\]

The critical reverse obligations are: existence of a universal family of size at most d, no universal smaller family, and a witness for every comparison and every path using the same f. U1/U2 discharge the first; A1–A6 and L1/L2 discharge the second and third. The cardinal minimum exists by the separate cardinal arithmetic module. No remaining edge relies on a proposed Hayman existence axiom.

## Independent verification (not performed by ProofBot itself)

- [Cardinal replay run 47647820285](https://github.com/Svyable/erdos-514/actions/runs/47647820285): con-ron, NanoDa and Lean default kernels accepted the four public statements.
- [Axiom audit run 47647820349](https://github.com/Svyable/erdos-514/actions/runs/47647820349): only propext, Classical.choice, Quot.sound for all four public statements.
- Earlier replay failed statement matching despite successful compilation. Shared proof-free definitions and explicit definition comparison repaired this without relaxing the permitted axioms.
- All nine workflows passed for the frozen PR #12 revision. This review does not substitute for the logs.

## Summary for humans

The verified result is the precise cardinal extension, with simultaneous smaller-menu obstruction. The original negative question follows from Hayman's classical theorem; no historical priority or claim that the original open problem was newly solved is made. This package does not change the registry, certify novelty, or claim human endorsement. External complex-analysis and set-theory review is recommended; the original 1960 article should be obtained.

The canonical project contains the dedication to Leslie Lamport and Paul Erdős. This audit follows ProofBot's own method independently of those mathematicians.
