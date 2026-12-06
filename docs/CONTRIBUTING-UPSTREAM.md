# Contributing to google-deepmind/formal-conjectures and formal-papers: the rules we follow

Sources, read on 2026-12-06 (America/Chicago):

- formal-conjectures `CONTRIBUTING.md`, `lakefile.toml` and `FormalConjecturesUtil/Linters/` at
  commit `e1528c85` (main, 2026-12-05 23:21 CST), the commit `lean/` is pinned to.
- formal-papers `CONTRIBUTING.md`, `AGENTS.md`, `README.md`, `lakefile.toml` at commit
  `91adefe6` (main, 2026-12-05 16:52 CST); release tag `v4.36.0` = `73c76b4b`.
- a real work package, `google-deepmind/formal-papers-2026/arxiv/2601.00032` (lakefile + manifest).

When upstream changes, re-read these files and update this page; the date above says how stale it is.
ProofBot prepares drafts only. **ProofBot never opens issues, PRs or comments on the DeepMind
repos.** The user does that, under their own GitHub account and Google CLA.

## 0. Things only the user can do

1. **Sign the Google CLA** at <https://cla.developers.google.com/> (both repos require it; once per
   contributor; it covers AI-assisted code as long as the contributor can make the CLA promises).
2. **formal-papers rule on AI:** AI tools must not be listed as commit authors or co-authors (no
   `Co-Authored-By:` trailers for bots), and the origin of material must not be misrepresented.
   So upstream commits are authored by the user, and PR text says plainly that drafts were
   model-assisted.
3. formal-conjectures asks contributors to open (or comment on) an issue first, "I plan to work on
   this", to get it assigned, then link the PR to it.
4. Decide licensing of anything we didn't write (formal-papers: only CC BY*, CC0, public domain,
   Apache/MIT/BSD sources, or the user's own arXiv paper).

## 1. formal-conjectures (statements of open problems)

**Scope.** Open conjectures from the literature, community resources (Wikipedia list, MathOverflow,
OEIS) and problem lists (Erdős, Kourovka, Green, Scottish Book, Millennium, ...). Solved variants
of open problems and solved items from dedicated problem lists are welcome; **other solved problems
are out of scope**, and *never* add solved problems from `Arxiv/`, `OEIS/` or `Mathoverflow/`.
Proofs longer than ~25-50 lines don't go in; link them with `@[formal_proof ...]` instead (for
research problems, to a Palomar entry).

**File layout.** One problem per file (variants may share), placed in the folder named after the
source you cite: `Arxiv, Books, ErdosProblems, GreensOpenProblems, HilbertProblems, Kourovka,
Mathoverflow, Millennium, OEIS, OpenQuantumProblems, OptimizationConstants, Paper, Wikipedia,
WrittenOnTheWallII, Other`. Supporting definitions + API go in `FormalConjecturesForMathlib/`
(with proofs, added to the index `FormalConjecturesForMathlib.lean`).

**File skeleton (enforced by in-Lean linters).**
1. The exact Apache copyright header `Copyright YYYY The Formal Conjectures Authors.` with
   nothing added inside the comment (the copyright linter rejects extra lines; we learned this
   on `SliceRibbon.lean`).
2. `module`, then `public import FormalConjecturesUtil` (or narrower imports).
3. A module docstring `/-! # Title ... *Reference:* [..](https://..) -/`.
4. `@[expose] public section` (without it every declaration is private).
5. Everything inside a `namespace` (namespace linter).

**Attributes.**
- `@[category ...]`: exactly one of `research open`, `research solved`, `textbook`, `API`, `test`.
  A `research open` statement with a sorry-free proof fails upstream CI; `test`/`API` statements
  without proofs only warn.
- `@[AMS n ...]`: at least one MSC2020 top-level number (e.g. `57` manifolds and cell complexes,
  `20` group theory, `55` algebraic topology, `11` number theory). `#AMS` lists them.
- `@[question]` for yes/no questions (statement = the proposition asked; a "no" answer later just
  prepends `¬`), `@[question value]` for "what is ...?" with a `def <thm>.answer : T := sorry`
  right before the theorem. A conjecture phrased as a question is not a question.
- `@[formal_proof using formal_conjectures|lean4|other_system at "<url>"]`; for `research solved`
  the URL must be a Palomar entry `https://palomar-registry.org/entry.html?id=...`.
- Every research statement has a docstring (category docstring linter); LaTeX in docstrings is
  linted.

**Style.** `theorem`/`lemma` for statements. No placeholder definitions (`def foo : Type := sorry`,
`opaque`), no holes, no new `axiom`s, no global `open Classical`. Bespoke definitions are allowed
when they clarify the statement and come with basic API/test lemmas. Check links aren't broken.
Consider adding the contributor to `AUTHORS`.

**Build.** `lake build` must pass. Upstream builds the `FormalConjectures` library with
`warn.sorry = false` and these linters on: `ams_attribute`, `category_attribute`,
`conditional_formal_proof`, `moduleDocstring`, `latex_docstring`, `imports`, `privateModule`, plus
package-wide `copyright.formalConjectures`, `namespace`, `stubs`, `openClassical`.
`scripts/check_draft.sh` passes exactly these options with `warningAsError=true`.

## 2. formal-papers (formalized papers + PaperLib)

**Two kinds of PR.**
- Formalizing a paper: PR against `google-deepmind/formal-papers-<period>` (e.g.
  `formal-papers-2026`), never against `formal-papers`. Layout for 2000 onward:
  `{arxiv,journals,books,other}/<id-or-slug>/` with `Papers/<mod_id>/*.lean` (no umbrella file),
  `formalization.yaml` (v0.4), `README.md` (`arXiv:<id>vN`, `## Source & Attribution`, section
  map, `## Formalization Notes`).
- Extending `PaperLib/` or proving an open `megatheorem`: PR against `formal-papers` main, with a
  companion annotation in `annotations/PaperLib/.../<Module>.jsonl`.

**Hard rules (AGENTS.md).**
- **0 `sorry`**, 0 warnings, only the standard Lean axioms (`propext`, `Classical.choice`,
  `Quot.sound`) plus documented PaperLib `megatheorem`s (checked by `lake exe axioms`).
- **Unrefereed results and open conjectures must be explicit `Prop` hypotheses.** Only deep,
  cited, *peer-reviewed published* theorems may become `megatheorem`s, and only in `PaperLib/`;
  never the target paper's own results, never arXiv-only preprints. For us: anything resting on
  OpenAI family 381 is a hypothesis (`[COND-OAI381]` in the ledger), never an axiom.
- Search before defining (`scripts/search_paper_lib.py`); extend existing PaperLib modules before
  adding leaves; no duplication of Mathlib/TauCeti/cslib.
- PaperLib airgap: PaperLib work takes only a theorem name + citation or a textbook-general
  description, never paper-specific glue.
- Namespaces: `namespace PaperLib` / `namespace Papers.<mod_id>` for 100% of declarations; plain
  `public section` (no blanket `@[expose]`); no global notation/instances hygiene violations; no
  leftover `#print/#check/#eval`.
- Non-vacuity witnesses for headline theorems with custom predicates; guard Mathlib totalizations.
- Lines ≤ 100 columns, files ≤ 1500 lines; Apache header line
  `Released under Apache 2.0 license as described in the file LICENSE.` on new `.lean` files.
- Never commit raw manuscripts; stage them in gitignored `.source/`.
- Pre-PR gates: `fix_lean_lint.py --check`, `lake build`, `lake exe runLinter`,
  `lake exe module-system`, `lake exe axioms --root Papers`, `check_source_options.py`,
  `formalization_yaml.py validate`, `doctor.py check-pr`.

**Toolchain.** Lean `v4.36.0`, Mathlib `v4.36.0` (`fc4f59e5`), TauCeti `v4.36.0`, cslib,
cslib-frontier; work packages require `PaperLib` at tag `v4.36.0`. This conflicts with
formal-conjectures (Lean `v4.33.1`, Mathlib `0df444a3`), so ProofBot keeps two Lake projects:
`lean/` and `lean-paperlib/`.

## 3. How ProofBot maps onto these rules

| Upstream rule | ProofBot tool |
|---|---|
| Linters, `--wfail`, axioms | `scripts/check_draft.sh` (JSON report; fails on unexpected axioms) |
| File skeleton, docstrings, references, no placeholders | `scripts/lint_style.py` (fast, no Lean) |
| Don't duplicate existing files/PRs/issues | `scripts/dup_check.py` (read-only greps + `gh search prs/issues`) |
| formal-papers: verified computations, honest scope | `schemas/certificate.schema.json` + `scripts/cert_check.py` |
| Unrefereed = hypothesis; status discipline | `schemas/claim-ledger.schema.json` (`COND-OAI381`, `CANDIDATE-PENDING-HUMAN`, ...) |
| House style | `templates/lean/FormalConjecturesProblem.lean`, `templates/lean/FormalPapersWork.lean` |
