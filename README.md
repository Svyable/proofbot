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
templates/          New problem + full review package templates
docs/METHOD.md      Workflow and verdict vocabulary
AGENTS.md           Rules for ProofBot and collaborators
```

## Getting started

1. Pick or add a problem under `problems/`.
2. Freeze theorem text, candidate proof, definitions, and accepted background.
3. Copy `templates/review-package.md` into `reviews/<problem-id>/`.
4. Run convert → forward → reverse; fill the ledgers without inventing support.
5. Escalate any “solved” claim to a human before publishing.

## Status

Scaffolding for ProofBot on [Svyable](https://github.com/Svyable). Problem stubs are placeholders until statements and sources are locked.
