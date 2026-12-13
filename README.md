# ProofBot

Workspace for applying [WWresearch/lamport-proof](https://github.com/WWresearch/lamport-proof) concepts to **Erdős problems** and other mathematical question sets.

ProofBot organizes and audits *submitted proofs* with Lamport-style hierarchy review. Outputs are **model-assisted review artifacts**, not machine-checked proofs. A broken proof does not make a theorem false.

This project uses the method independently. It is not affiliated with or endorsed by Leslie Lamport or WWresearch.

## Pipeline

```text
proof you provide
    ↓  convert (optional)
frozen source-mapped hierarchy + gap register
    ↓  forward audit
step / scope / witness findings
    ↓  reverse audit
conclusion-first obligation graph
```

| Stage | Intent |
| --- | --- |
| **Convert** | Organize an existing prose proof without filling gaps. Traceability verdicts: `SOURCE-MAPPED`, `PARTIALLY SOURCE-MAPPED`, `NOT SOURCE-MAPPABLE`. |
| **Forward** | Check the hierarchy from assumptions to conclusion. Verdicts: `PASS`, `PASS WITH MINOR ISSUES`, `FAIL`, `INCOMPLETE`, `NOT AUDITABLE`. |
| **Reverse** | Trace the route supporting the conclusion. Verdicts: `FOLLOWS`, `NOT ESTABLISHED BY THIS PROOF`, `DOES NOT FOLLOW FROM THE STATED ASSUMPTIONS`, `INDETERMINATE FROM THE PROVIDED MATERIAL`. |

Report all three outcomes separately. Never invent lemmas, hypotheses, witnesses, cases, citations, or repairs during conversion.

Upstream skills (install or read from the reference repo):

- [`convert-lamport`](https://github.com/WWresearch/lamport-proof/tree/main/skills/convert-lamport)
- [`forward-lamport`](https://github.com/WWresearch/lamport-proof/tree/main/skills/forward-lamport)
- [`reverse-lamport`](https://github.com/WWresearch/lamport-proof/tree/main/skills/reverse-lamport)

See [docs/METHOD.md](docs/METHOD.md) and [AGENTS.md](AGENTS.md).

## Layout

```text
problems/erdos/     Erdős problem stubs (statement + status + review pointers)
problems/other/     Additional question sets
reviews/            Completed convert / forward / reverse packages
templates/          New problem + full review package templates; templates/lean/ Lean templates
drafts/             Lean drafts for DeepMind repos (formal-conjectures/, formal-papers/)
lean/, lean-paperlib/  Lake projects pinned to the upstream toolchains
scripts/, schemas/  Draft checking, lint, dup-check, certificates
backlog/            Scored formalization targets
docs/               Public Pages site (index.html) + METHOD.md
AGENTS.md           Rules for ProofBot and collaborators
```

## Getting started

1. Pick or add a problem under `problems/`.
2. Freeze theorem text, candidate proof, definitions, and accepted background.
3. Copy `templates/review-package.md` into `reviews/<problem-id>/`.
4. Run convert → forward → reverse; fill the ledgers without inventing support.
5. Escalate any “solved” claim to a human before publishing.

## Contributing to DeepMind formalization repos

ProofBot prepares Lean statements for
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)
(open problems) and [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers)
(PaperLib + `formal-papers-<year>` work packages). It only prepares: nothing is submitted upstream
by ProofBot. The user opens issues/PRs under their own account after signing the
[Google CLA](https://cla.developers.google.com/). Rules: [docs/CONTRIBUTING-UPSTREAM.md](docs/CONTRIBUTING-UPSTREAM.md).

```text
backlog/formal-targets.md          pick a target (scored; dup-checked)
  -> scripts/dup_check.py "<kw>"   re-check: upstream files, open/closed PRs and issues
  -> templates/lean/*.lean         copy the house-style template
  -> drafts/formal-conjectures/    (or drafts/formal-papers/) write the statement
  -> scripts/lint_style.py         fast static checks (header, docstrings, refs, attributes)
  -> scripts/check_draft.sh        build against the pinned upstream, axioms -> JSON report
  -> claim ledger + certificates   schemas/*.json, scripts/cert_check.py for computations
  -> CI (.github/workflows/lean.yml) re-runs all of the above on every PR
  -> human review of the encoding  (a topologist / group theorist; type-checking is not fidelity)
  -> user: issue + PR upstream     (CLA, own account, AI-assistance disclosed)
```

| Path | What |
|---|---|
| `lean/` | Lake project depending on formal-conjectures at a pinned commit (Lean v4.33.1); `scripts/bump_fc_pin.sh` moves the pin |
| `lean-paperlib/` | Separate Lake project mirroring a formal-papers work package (Lean v4.36.0, PaperLib `v4.36.0`); toolchains conflict, so not merged with `lean/` |
| `scripts/check_draft.sh` | Builds one draft with upstream's linters and `--wfail`, prints `#print axioms` for every declaration, fails on unexpected axioms, writes JSON |
| `scripts/lint_style.py` | Static style checks per upstream conventions (fc and fp modes) |
| `scripts/dup_check.py` | Read-only duplicate search: local upstream checkouts + `gh search prs/issues` |
| `scripts/cert_check.py` | Validates computation certificates and claim ledgers against `schemas/`, re-runs checkers |
| `schemas/` | `certificate.schema.json`, `claim-ledger.schema.json` |
| `templates/lean/` | formal-conjectures problem template; formal-papers conditional-result template |
| `backlog/formal-targets.md` | Scored targets with dup-check evidence in `backlog/dup-check/` |

Quick start (Linux/macOS with [elan](https://github.com/leanprover/elan)):

```bash
cd lean && lake exe cache get && lake build && cd ..
python3 scripts/lint_style.py drafts/formal-conjectures
scripts/check_draft.sh drafts/formal-conjectures/SmoothSchoenflies.lean --out reports/schoenflies.json
python3 scripts/dup_check.py "Schoenflies"
python3 scripts/cert_check.py --ledgers
```

## Website

Public landing site lives in [`docs/`](docs/) (GitHub Pages).

**Enable Pages (one-time):** GitHub → **Settings** → **Pages** → Build and deployment → Source **Deploy from a branch** → Branch **`main`** / folder **`/docs`** → Save.

The site will be at `https://svyable.github.io/proofbot/` once the repository is public (or with GitHub Pro private Pages).

**Local preview:** open `docs/index.html` in a browser, or from the repo root:

```bash
python -m http.server 8080 --directory docs
```

## Status

Scaffolding for ProofBot on [Svyable](https://github.com/Svyable). Problem stubs are placeholders until statements and sources are locked.
