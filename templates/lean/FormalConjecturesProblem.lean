/-
Copyright 2026 The Formal Conjectures Authors.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
module

public import FormalConjecturesUtil

/-!
# Template: formal-conjectures problem file

*Reference:* [Wikipedia, Twin prime](https://en.wikipedia.org/wiki/Twin_prime)

HOW TO USE (delete this block before submitting upstream):
* Copy to `drafts/formal-conjectures/<Source>_<Name>.lean`; the upstream target path is
  `FormalConjectures/<Source>/<Name>.lean`, where `<Source>` is the folder named after the source
  you cite (`Wikipedia`, `Kourovka`, `Arxiv`, `Books`, `Paper`, `Other`, ...).
* Keep the copyright header byte-for-byte (the upstream copyright linter rejects any extra line;
  put ProofBot/DRAFT notes in this docstring instead). Use the current year.
* One problem per file; variants and special cases may share it.
* Every theorem: exactly one `@[category ...]`, at least one `AMS` number, and a docstring.
* No new axioms, no `opaque`, no `def foo : T := sorry` (only `<thm>.answer` may be `sorry`).
* Bespoke definitions are fine if they come with `@[category API]` or `@[category test]` lemmas.
* Run `scripts/lint_style.py`, `scripts/check_draft.sh` and `scripts/dup_check.py` before review.

The example content (twin primes) is only illustrative; twin primes are already upstream.
-/

@[expose] public section

namespace Template.TwinPrimes

/-- A *twin prime* is a prime `p` such that `p + 2` is also prime. A bespoke definition like
this needs a short API/test section below. -/
def IsTwinPrime (p : ℕ) : Prop := p.Prime ∧ (p + 2).Prime

/-- Unit test of the definition: `3` is a twin prime. -/
@[category test, AMS 11]
theorem isTwinPrime_three : IsTwinPrime 3 := by
  unfold IsTwinPrime
  norm_num

/-- Unit test of the definition: `7` is not a twin prime, since `9` is not prime. -/
@[category test, AMS 11]
theorem not_isTwinPrime_seven : ¬ IsTwinPrime 7 := by
  unfold IsTwinPrime
  norm_num

/-- **Open conjecture** (statement only, proof is `sorry`): there are infinitely many twin
primes. -/
@[category research open, AMS 11]
theorem twin_primes_infinite : {p : ℕ | IsTwinPrime p}.Infinite := by
  sorry

/-- **Solved variant** (statement only, proof is `sorry`). For a `research solved` item, add
`@[formal_proof using <kind> at "https://palomar-registry.org/entry.html?id=..."]` when a formal
proof exists. Here: there is at least one twin prime greater than `10`. -/
@[category research solved, AMS 11]
theorem exists_twin_prime_gt_ten : ∃ p, 10 < p ∧ IsTwinPrime p := by
  sorry

/-- The unknown of a value question is a plain `<thm>.answer` definition declared with `sorry`
right before the theorem. -/
def smallest_twin_prime_gt_ten.answer : ℕ := sorry

/-- **Value question**: what is the smallest twin prime greater than `10`? -/
@[category research solved, question value, AMS 11]
theorem smallest_twin_prime_gt_ten :
    IsLeast {p : ℕ | 10 < p ∧ IsTwinPrime p} smallest_twin_prime_gt_ten.answer := by
  sorry

end Template.TwinPrimes
