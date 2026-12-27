# Dependency certificate

Run python3 adapter.py ROOT ... on a schema-validated claim ledger on stdin. It emits
one JSON line for lean --run Main.lean with Slice.olean on LEAN_PATH. Exit codes 0, 1
and 2 mean structural success, failed dependency checks and malformed checker input.
The adapter rejects duplicate IDs, missing live dependencies and live cycles. It preserves
status and tags for review. The Lean checker inspects IDs, roots, ranks and dependencies.

A pass only certifies closure and rank decrease on the supplied slice. It cannot establish
a claim's truth, evidence status, schema validity, or integrity of extraction from prose.
Apply the original evidence rules to every retained row. The soundness theorem assumes a
valid local proof at each retained row. Adapter.lean derives CSLib strong normalization
for the retained dependency graph under unique keys.

## Least closed slice

The CLI also checks Slice.tight. Every retained non-root must be used by a
strictly higher-ranked row. Slice.tight_iff proves this equivalent to membership
of every row in every root-containing set closed under ranked dependencies.
With unique keys and Slice.check, this is exactly the least dependency closure.
An extra isolated lemma now fails even if it is true. This is minimality for
the supplied dependencies. A different proof could need fewer dependencies.

## Incremental rechecking

incremental(ledger, roots, edits) adds edits and dirty fields to the usual certificate.
Supply all changed live IDs, including rows with changed premises or evidence and any
new rows. Removed IDs require updating their consumers. Missing live references fail.
Slice.exact_impact identifies dirty membership with a path from a live edit, including
a zero-length path. This is structural invalidation. A cached claim still needs a
validity argument for unchanged input and clean dependencies, as in Slice.rebuild.
The checker cannot detect an edit omitted by the caller or verify external evidence.

## Alternative derivations

optimize(roots,rules) calls lean --run Main.lean optimize. Each rule has a unique
id, a claim key, rank, deps and nonnegative integer cost. Different proofs can
share a key. Use a zero-cost premise-free rule for a trusted cache entry.
The result is [minimum cost, selected rule IDs] or None if infeasible. The
objective counts a shared rule once across all roots. The selected proof still
requires valid local implications. A zero-cost tie need not minimize rule count.
The reference search enumerates sublists, so the CLI accepts at most 14 rules.

## Branch and bound

branch_bound(roots,rules) maintains a decreasing incumbent price. The bound
command validates the selected IDs in menu order and independently searches
for any strictly cheaper valid sublist. Slice.beats_iff proves the pruned
search is exact. Missing roots and dependencies must each have an affordable
supplier. Costs of those suppliers are never blindly added because a single
derivation can satisfy several requests. The search remains exponential in
the worst case. Use trusted inputs. For a missing plan the adapter requests
Lean replay at one above the total
menu cost. Slice.exhausted_iff proves this covers every sublist.

## Incremental optimal repair

Pass a previous incremental certificate as the optional third argument to
branch_bound. The CLI checks the old ranked slice and edit propagation before
removing unaffected keys from the requested roots and prerequisites. Unknown
keys remain obligations. repair_iff preserves the strict improvement problem
on original rule sublists. repair_sound requires valid evidence for every
reused fact and every selected local implication. The caller must identify
all edits and supply only current derivations, with stable claim IDs.
