# ProofBot method upgrade, after OpenAI's family-381 release (2026-12-06, America/Chicago)

Purpose: bring ProofBot's 4D work up to the packaging and verification standard of `openai/math`. Make our outputs drop-in compatible with
google-deepmind/formal-conjectures (open-problem *statements*) and google-deepmind/formal-papers (formalized *published papers*).
Everything here is a working standard for our own artifacts. Nothing has been submitted anywhere.

## A. What we copy from openai/math (VERIFIED in repo files at commit 231fff3)
1. **One directory per manuscript**, holding `README.md` (plain-language summary, links to companions), `paper.pdf`, `build/` TeX sources, exact rebuild
   commands (`latexmk -pdf ...`), and a BibTeX block. Our equivalent: `problems/other/<slug>/` with `statement.md`, `dossier.md`, `ledger.md`,
   `compute/`, `certs/`, and `lean/`.
2. **Edition dating plus an append-only history.** Their `history.md` logs additions, fixes and *withdrawals* (Oct 7, 2026: three Hodge papers withdrawn for a
   sign error; old versions kept). Ours: `HISTORY.md` at the repo root, with a dated entry per verdict change. Never silently rewrite a verdict;
   add a dated "Update" section instead (done for 04/05/06/09 today).
3. **A machine-checkable headline with an explicit scope note.** Their `lean/docs/381.md` states exactly what Lean covers and says "The formalized proof differs
   from the arguments in the accompanying papers." Every ProofBot Lean artifact gets a `SCOPE.md` with the same honesty: which claims are formal and which
   are prose only.
4. **Comparator split.** OpenAI separates a *challenge* file (statement plus `sorry`) from a *solution* module, with a JSON config listing permitted axioms
   (`propext`, `Quot.sound`, `Classical.choice`). We adopt this layout even before running leanprover/comparator. Their challenge statement is copied
   verbatim from formal-conjectures; we do the same and cite the source commit.
5. **Recorded computational evidence plus an independent checker.** history.md, Oct 26: for the MUB result they "restored the C++ source and saved numerical
   records ... A Python checker verifies the consistency and coverage of the saved records." This is our model for every SnapPy or search run.
6. **AI disclosure.** OpenAI: "produced by an unnamed internal OpenAI model", "raw research data", and they defer on credit and precedence. formal-papers:
   AI tools must not be commit authors or co-authors, and the origin of material must not be misrepresented. formal-conjectures PR #9386 states which
   AI assisted. Ours: each artifact header says "model-assisted (ProofBot); not refereed; human review required", and commits carry no AI co-author trailers.

What we do *not* copy: the absence of computation certificates for the Khovanov route. The papers cite no software, so there is nothing to re-run.
OpenAI's PR also merged without running Lean or Comparator ("Lean and Comparator were not run as part of preparing this PR"). We will never label
anything "Lean-checked" unless *we* ran `lake build` plus `#print axioms` and logged the output.

## B. Claim ledger format (mandatory for every dossier from now on)
One row per atomic claim, in `ledger.md` (or a YAML twin `ledger.yaml`):

| id | claim (one sentence) | status | source (file:line / arXiv id + thm no.) | checked how | date |
|---|---|---|---|---|---|

`status` ∈
- `VERIFIED-PRIMARY`: read in the primary source this session (give file:line or theorem number);
- `VERIFIED-COMPUTE`: reproduced by our script, with a certificate in `certs/` that the checker accepts;
- `VERIFIED-LEAN`: `lake build` passed on our box, and `#print axioms` shows only the standard axioms plus any declared megatheorems (log attached);
- `DERIVED`: our own argument from verified facts (needs human review);
- `CLAIMED-PREPRINT`: stated in an unrefereed preprint, not checked by us;
- `COND-OAI381`: a conclusion that holds only if OpenAI family 381 is correct (see the conditional tag below);
- `REACTION`: expert or press opinion, never evidence;
- `UNREAD` / `UNVERIFIED`: explicitly not checked.
Verdict lines in dossiers may only rest on `VERIFIED-*` rows. A `DERIVED` row must be flagged for human review.

### Conditional tag `[COND-OAI381]`
- In prose: append `[COND-OAI381]` to any statement that depends on the Dec 4, 2026 OpenAI preprints (exotic S^4, 4.18, smooth unknotting, etc.).
- In Lean (formal-papers convention, AGENTS.md §5: "Open conjectures and unrefereed preprints must be explicit `Prop` hypotheses"): never
  axiomatize an OpenAI result. Write `theorem foo (hOAI : ¬ SmoothConjectureFor 4) : ...`. The one exception is if we *import* OpenAI's Lean proof and
  ourselves verify it builds; then the row becomes `VERIFIED-LEAN` with the OpenAI commit pinned.
- Revisit every `COND-OAI381` row when (a) someone reports building OpenAI's Lean, (b) a referee report or withdrawal appears in `openai/math/history.md`,
  or (c) formal-conjectures PR #9386 is merged or closed.

## C. Certificate-producing computations
Every script in `compute/` must:
1. pin versions (`snappy.__version__`, Python, OS) and record the input (PD code / isometry signature / DT code) **verbatim plus its SHA-256**;
2. write `certs/<run>.json` containing inputs, versions, seeds, raw outputs and a claimed conclusion;
3. ship a separate `check_<run>.py` that re-derives the conclusion from the certificate alone (e.g. re-runs `M.identify()` / `is_isometric_to`
   / `verify_hyperbolicity()` from the stored signature, re-checks that a stored handle-slide sequence maps the link to the unlink move by move);
4. prefer *exact or verified* methods (SnapPy `verify_hyperbolicity`, interval arithmetic, exact isometry signatures) over floating-point "looks amphicheiral". Numerical-only
   outcomes are logged as `UNVERIFIED-NUMERIC`.
Backfill now: `compute/compute_18nh601.py` (genus-5 / fibered / Alexander factorization), `compute/gst_components.py` (K13n469 identification),
`compute/kb_search.py` (handle-slide search). Each needs a cert plus a checker before anything goes into the PR.
Search *misses* are logged as "no witness found within <bounds>", never as evidence of non-existence.

## D. Lean deliverables, aligned to the two DeepMind targets

### D1. google-deepmind/formal-conjectures (statements of open problems)
- Format (VERIFIED from `FormalConjectures/Millennium/Poincare.lean`): Apache header, `module`, `@[category research open|solved, AMS ..]`,
  body `sorry`, and docstring references. Depends on Mathlib only (lakefile: mathlib plus internal util libs), so **no PaperLib or TauCeti**.
- Pitfalls the repo has already hit (PR titles, VERIFIED via search): #5462 "require Hausdorff in SmoothConjectureFor", #5951 "fix universe issue in
  poincare conjecture". Every manifold statement of ours must carry `[T2Space M]` and get its universe levels checked.
- **Do not duplicate #9386** (smooth 4D Poincaré → solved; open, by VictorLiwentao).
- Gaps worth drafting (none found in the repo by grep or PR/issue search for Schoenflies, Kirby, "skein lasagna", "slice ribbon", "Property R"):
  - *Smooth 4D Schoenflies* (still open even if OpenAI holds, per X §1). Statement: every smooth embedding S^3 ↪ S^4 has the closure of each
    complementary component diffeomorphic to the closed 4-ball. Feasibility: medium. Needs smooth embeddings and the closed ball as a manifold with boundary;
    check what Mathlib alone provides before drafting.
  - *Slice–ribbon (Fox)* and *Generalized Property R*: need knots/links and ribbon disks. Mathlib has no knot theory, so these are **low feasibility** without
    new definitions. Defer.
  - *Smooth unknotting of 2-knots* and *Kirby 4.18*: now `CLAIMED-PREPRINT` false. If drafted, use `research solved` only after the build is verified, and
    otherwise flag them as candidates for maintainer judgment. Both need complements' π1 or handle decompositions, which are not in Mathlib. Low feasibility.
- Andrews–Curtis is already there (`FormalConjectures/Wikipedia/AndrewsCurtis.lean`). Link it from dossier 07 rather than re-drafting.

### D2. google-deepmind/formal-papers (formalizations of published papers) — see §E

## E. formal-papers: status and fit (VERIFIED from README.md, CONTRIBUTING.md and AGENTS.md at commit 91adefe, Dec 5, 2026)
- **Exists.** Hub repo `google-deepmind/formal-papers` holds the shared Lean library **PaperLib** (built on Mathlib, TauCeti, cslib, cslib-frontier).
  The formalized works live in sharded repos `formal-papers-<period>` (2000–2026 yearly, decades before that, `pre1500`); `formal-papers-2026` has about
  4,900 `arxiv/` work directories. Each work is a standalone Lake package with `formalization.yaml`, `README.md` (`## Formalization Notes`) and `Papers/<mod_id>/`.
- Scope: "machine-checked mathematical and computer science formalizations in Lean 4". The formalizations are AI-generated ("we expect there to be mistakes").
- **Megatheorems:** deep *published, peer-reviewed* theorems may be stated as `@[megatheorem]` backed by private axioms that are tracked per paper. Never
  the target paper's own results, open conjectures, or arXiv-only preprints. "Open conjectures and unrefereed preprints must be explicit `Prop` hypotheses."
- Gates: no `sorry`; only the standard axioms plus declared megatheorems (`lake exe axioms`); non-vacuity witnesses; totalization guards; binders matched
  1-to-1 to the compiled `.tex`; linters; module-system check; `doctor.py check-pr`.
- Licensing: only permissively licensed sources (CC BY/CC0/Apache-2.0/MIT/BSD/PD), or your *own* arXiv-1.0 paper. **Third-party arXiv-1.0 papers are excluded.**
  Raw sources are never committed. A Google CLA is required, and signing it is a human-only step for Svyable.
- PR routing: paper formalizations go to `formal-papers-<period>`; PaperLib extensions or *proving an open megatheorem* go to `formal-papers`.
- **4D/low-dim content already in PaperLib (VERIFIED by file listing):** `LowDimTopology/FourManifold/` (Freedman classification and Donaldson diagonalizability
  megatheorems; `SmoothFourDimensionalPoincareConjecture` defined as a `Prop`, "never a megatheorem"; Gay–Kirby trisection existence;
  Bauer–Furuta; Kronheimer–Mrowka Property P), `Topology/Manifold/FourManifoldBounds.lean` (Furuta 10/8 megatheorem), `LowDimTopology/Cork/Basic.lean`,
  `KirbyCalculus/`, `MorseHandle/HandleSlideCancellation/`, Heegaard Floer, bordered Floer, and small Khovanov pieces (`KnotTheory/FloerHomology/KhovanovLee.lean`,
  `TrefoilKhovanov.lean`, `QuantumInvariant/DottedCobordism/`). **No skein lasagna module, no 2-knot theory** (grep).
- Feasibility for us: formalizing a *published, permissively licensed* low-dim paper is in scope. Candidates must be screened with
  `scripts/doctor.py check --arxiv <id>` (license plus duplicate check) before any work. OpenAI's preprints are Apache-2.0 (repo LICENSE), so licensing may
  not block them. But they are unrefereed, so they cannot become megatheorems, and whether maintainers accept non-arXiv corporate preprints as works is
  **UNVERIFIED**. Our dossier 11/8 material lines up with the existing `furuta_ten_eighths_bound` megatheorem, so a non-vacuity or corollary contribution there is plausible.
- Contribution path, prepared but **not executed**: fork → `new_work.py`/`doctor.py scaffold` → formalize → gates → PR. It needs Svyable's CLA and explicit go-ahead.

## F. Top 3 changes, effective now
1. **Claim ledger with mandatory status tags, including `[COND-OAI381]`**: verdicts rest only on `VERIFIED-*` rows, and every OpenAI-dependent
   statement is tagged and in Lean becomes an explicit `Prop` hypothesis.
2. **Certificate plus independent checker for every computation**, with pinned versions, input hashes and a JSON cert; misses logged with their bounds.
   Backfill the 18nh_00000601 / GST / handle-slide runs before the proofbot PR.
3. **Lean in formal-conjectures style with a Comparator-style challenge/solution split and a SCOPE.md**: copy upstream statements verbatim, check T2 and universe
   pitfalls, and never claim "Lean-checked" without our own `lake build` + `#print axioms` log. First draft target: the smooth 4D Schoenflies statement.
