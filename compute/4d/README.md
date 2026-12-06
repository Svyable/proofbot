# compute/4d — scripts behind the 4D-topology triage

Model-assisted exploratory computations (SnapPy / spherogram, numpy, sympy). Outputs are **evidence for triage, not proofs**; see the review text for what each result does and does not show.

| Path | Purpose | Review |
| --- | --- | --- |
| `compute_18nh601.py`, `compute2.py`, `extra.py`, `probe.py` | Invariants of the census knot `18nh_00000601` (fibered, genus 5, Alexander polynomial factorisation, amphicheirality check) | `01-slice-ribbon.md` |
| `kb_search.py`, `kb_verify.py`, `ribbon_search.py` | One-band ribbon-disk searches / certificate checks for the Dunfield–Gong 0-friends | `01-slice-ribbon.md` |
| `gst_components.py` | Component data for GST links (HFK via SnapPy) | `07-gst-gpr.md` |
| `psiU/` | Rebuild of Oliveira-Smith's 2-component R-link K_G ∪ ψ(U); second component identified as `K13n469` in 7 runs | `07-gst-gpr.md` Addendum B |
| `slides/` | **Work in progress snapshot** (2026-12-06 13:xx CST): handle-slide / band-search scripts and partial outputs; a traceback in `slide_K4.out` is real and unfixed. More may follow. | `07-gst-gpr.md` |
| `davis/` | Combinatorial Davis 120-cell manifold: π₁ presentation, H₁ = ℤ²⁴, 3113 orbits of double covers with b₁ table. Large `relmat.npy` was omitted (regenerate with `davis_h1.py`). | `03-hyperbolic-symplectic.md` §5 |
| `data/` | 3-row CC0 extract (`18nh_00000601` rows) of Dunfield–Gong's `unknown_with_0-friend_final.csv` | — |
| `*.out` | Raw outputs (absolute paths replaced by `<workdir>`) | — |

## Data provenance

Dunfield–Gong's archive, Harvard Dataverse, doi:10.7910/DVN/YBDTBT, is licensed **CC0 1.0** per its Dataverse record (checked 2026-12-06) but is ~1 GB, so it is **not vendored**: only the 3 rows used are in `data/`. Their `code/` folder and the arXiv/paper PDFs used for the reviews are not vendored either. Fetch papers by the arXiv ids cited in the reviews.

## Running

Scripts were run in a venv with `snappy` (3.3.x, includes spherogram), `sympy`, `numpy`, from the `compute/4d/` directory (data paths are relative to it; `psiU` scripts need `PYTHONPATH=psiU`):

```bash
python -m venv .venv && .venv/bin/pip install snappy sympy numpy
PYTHONPATH=psiU .venv/bin/python psiU/step1_KBU.py   # reproduced on 2026-12-06 from this layout
```

Only `psiU/step1_KBU.py` was re-run after reorganising paths for this repo; the others were not re-run (they may need small path edits). No Sage was available, so signature-type filters are replaced by linking-number filters in the band searches.
