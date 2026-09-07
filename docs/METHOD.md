# Method

ProofBot follows the Lamport-proof review contract from [WWresearch/lamport-proof](https://github.com/WWresearch/lamport-proof).

## Freeze first

Before any skill run, freeze:

- theorem / problem statement
- submitted proof text (exact)
- definitions in play
- accepted primitives / background that need not be reproved

## Convert (optional)

Organize the proof into a hierarchy without filling gaps.

| Verdict | Meaning |
| --- | --- |
| `SOURCE-MAPPED` | Faithful auditable rendering exists |
| `PARTIALLY SOURCE-MAPPED` | Audit only the exact defensible rendering; keep unresolved readings open |
| `NOT SOURCE-MAPPABLE` | Stop — no auditable rendering |

Conversion describes **traceability**, not validity.

## Forward audit

Check hierarchy, dependencies, scope, witnesses, cases, and side conditions from assumptions toward the conclusion.

| Verdict |
| --- |
| `PASS` |
| `PASS WITH MINOR ISSUES` |
| `FAIL` |
| `INCOMPLETE` |
| `NOT AUDITABLE` |

## Reverse audit

Trace the route supporting the conclusion. OR branches are alternative routes; AND groups are obligations one route needs together. Only supplied routes are followed.

| Verdict |
| --- |
| `FOLLOWS` |
| `NOT ESTABLISHED BY THIS PROOF` |
| `DOES NOT FOLLOW FROM THE STATED ASSUMPTIONS` |
| `INDETERMINATE FROM THE PROVIDED MATERIAL` |

Non-entailment requires decisive evidence (for example a counterexample), not vibes.

## Full review order

1. Freeze sources.
2. Convert if needed; freeze hierarchy and exposed gaps.
3. Forward audit.
4. Reverse audit using the same theorem and forward step ledger.
5. Report all outcomes separately.

## Limits

Outputs are model-assisted review artifacts. They do not establish mathematical truth. Do not treat a green headline verdict as a solved Erdős problem.
