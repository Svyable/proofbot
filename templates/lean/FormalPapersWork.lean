/-
Copyright 2026 ProofBot contributors.
Released under Apache 2.0 license as described in the file LICENSE.
-/
module

public import Mathlib.NumberTheory.Bertrand
-- In a real work package you import concrete PaperLib leaves, never an umbrella, e.g.
--   public import PaperLib.LowDimTopology.FourManifold.FourManifoldClassification
-- (search first: `python3 scripts/search_paper_lib.py --carriers <Concept>` in formal-papers).

/-!
# Template: formal-papers work module (`Papers/<mod_id>/<Section>.lean`)

HOW TO USE (delete this block in a real work):
* Lives in a `formal-papers-<period>` work package, e.g. `arxiv/<id>/Papers/arxiv_<id>/Main.lean`,
  never in the `formal-papers` hub (that one only takes `PaperLib/` and megatheorem proofs).
* 100% of declarations inside `namespace Papers.<mod_id>`; plain `public section` (no blanket
  `@[expose]`); `0` `sorry`; only standard Lean axioms plus documented PaperLib megatheorems.
* **Unrefereed results and open conjectures are explicit `Prop` hypotheses**, never axioms or
  megatheorems (formal-papers AGENTS.md section 5). ProofBot tags such statements
  `[COND-OAI381]` (or another COND-* tag) in its claim ledger.
* Give a non-vacuity witness for headline theorems with custom predicates, and guard Mathlib
  totalisations (`/ 0`, `ℕ` subtraction, `Real.log`, `finrank`, ...).
* Match theorem binders 1-to-1 with the paper's statement; document repairs in the work's
  `README.md ## Formalization Notes`.
* Only permissively licensed sources (CC BY, CC0, public domain, Apache/MIT/BSD) or the user's
  own arXiv paper; never commit `.source/`.
-/

public section

namespace Papers.template_conditional

/-- The hypothesis predicate. In a real work this is the `Prop` of the open conjecture or the
unrefereed theorem the paper relies on (e.g. `¬ SmoothPoincareConjecture4`), stated with
existing Mathlib / PaperLib carriers. Here it is a toy number-theory statement. -/
def PrimeGapHypothesis : Prop := ∀ n : ℕ, 2 ≤ n → ∃ p, p.Prime ∧ n < p ∧ p ≤ 2 * n

/-- **Conditional theorem.** The unrefereed input enters as the explicit hypothesis `hPG`; the
conclusion holds *if* the hypothesis does. Nothing is axiomatised. -/
theorem exists_prime_between_of_hypothesis (hPG : PrimeGapHypothesis) (n : ℕ) (hn : 2 ≤ n) :
    ∃ p, p.Prime ∧ n < p ∧ p < 2 * n + 1 := by
  obtain ⟨p, hp, h1, h2⟩ := hPG n hn
  exact ⟨p, hp, h1, by omega⟩

/-- **Non-vacuity witness.** The hypothesis is not contradictory with the standing assumptions:
here it is actually a theorem (Bertrand's postulate, `Nat.exists_prime_lt_and_le_two_mul`), so
we can discharge it. For a genuinely open hypothesis, instead exhibit a model of the *other*
hypotheses of the headline theorem. -/
theorem primeGapHypothesis_holds : PrimeGapHypothesis := fun n hn =>
  Nat.exists_prime_lt_and_le_two_mul n (by omega)

/-- Unconditional corollary, obtained by discharging the hypothesis. -/
theorem exists_prime_between (n : ℕ) (hn : 2 ≤ n) : ∃ p, p.Prime ∧ n < p ∧ p < 2 * n + 1 :=
  exists_prime_between_of_hypothesis primeGapHypothesis_holds n hn

end Papers.template_conditional
