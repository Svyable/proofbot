# formal-papers drafts

Drafts aimed at google-deepmind/formal-papers (PaperLib) or a `formal-papers-<period>` work
package go here, one subfolder per work (`<arxiv-id or slug>/Papers/<mod_id>/*.lean`).

- Checked with `scripts/check_draft.sh --project lean-paperlib <file>` (Lean v4.36.0, Mathlib
  v4.36.0, TauCeti, cslib, PaperLib at tag `v4.36.0`). PaperLib-free files can be checked cheaply
  with `--mode fp` in the `lean/` project.
- Rules: no `sorry`; only standard Lean axioms plus PaperLib megatheorems; unrefereed results and
  open conjectures are explicit `Prop` hypotheses. See `docs/CONTRIBUTING-UPSTREAM.md`.
- Nothing here has been submitted upstream. Submitting needs the user's Google CLA.

Empty for now.
