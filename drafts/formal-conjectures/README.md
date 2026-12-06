# DRAFT Lean statements for google-deepmind/formal-conjectures — NOT SUBMITTED

Prepared by ProofBot (model-assisted). **Nothing here has been submitted, proposed, or discussed with the google-deepmind/formal-conjectures maintainers.** No issue or PR was opened there. CONTRIBUTING.md of that repo asks for a GitHub issue first and a signed Google CLA; any submission is the repository owner's decision.

| File | Statement | Upstream status |
| --- | --- | --- |
| `SmoothSchoenflies.lean` | Smooth Schoenflies for `S³ ⊂ S⁴` (generic `SmoothSchoenfliesFor n`) | not in formal-conjectures |
| `SliceRibbon.lean` | Slice–ribbon conjecture | not in formal-conjectures |

## Compile status

Checked 2026-12-06 with `lake env lean <file>` from a clone of formal-conjectures (Lean `v4.33.1`, Mathlib `v4.33.1` cache, `FormalConjecturesUtil` built):

- `SmoothSchoenflies.lean`: compiles, 1 warning (`declaration uses sorry`).
- `SliceRibbon.lean`: compiles, 1 warning (`declaration uses sorry`).

Reproduce:

```bash
git clone --depth 1 https://github.com/google-deepmind/formal-conjectures && cd formal-conjectures
lake exe cache get && lake build FormalConjecturesUtil
lake env lean /path/to/proofbot/drafts/formal-conjectures/SmoothSchoenflies.lean
```

## Caveats

- Compiling shows well-typedness only. Whether the definitions capture the intended mathematics (convention for “smooth ball”, transversality, Morse non-degeneracy) is **unreviewed**; mis-encodings are the main risk for formal statements.
- No sanity/unit-test lemmas (e.g. exhibiting the unknot as slice and ribbon) were written. Doing so would be the first thing to add before any submission.
- The Andrews–Curtis conjecture was not drafted: it already exists upstream (`FormalConjectures/Wikipedia/AndrewsCurtis.lean`). See `docs/formal-conjectures-map.md`.
