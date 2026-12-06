# Davis manifold computations (ProofBot, 2026-12-06)
- davis_build.py: 120-cell model; translation gluing; pi1 presentation -> davis_pi1.json (60 gens, 144 rels)
- davis_h1.py: H1 = Z^24 (Smith form); relmat.npy
- davis_double_covers.py: H^1(D;F2) = F2^24; orbits under the order-7200 action on facet pairs (3113); b1 for each orbit -> double_cover_orbits.json [code, orbit size, b1]
- verify_exact.py: exact rank over Q, rechecking 44 orbits
Run: python3 -m venv .venv-davis && .venv-davis/bin/pip install numpy sympy; then run each script with .venv-davis/bin/python in the order above.
