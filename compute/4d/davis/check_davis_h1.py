#!/usr/bin/env python3
"""Independent checker: H1(Davis manifold) = Z^24, torsion-free.

Stdlib only (exact Python integers), sharing no code with davis_h1.py (which uses sympy's
smith_normal_form). Reads the recorded pi1 presentation davis_pi1.json, abelianises it, and
computes the Smith normal form of the relation matrix by exact integer elimination.
Usage: python3 compute/4d/davis/check_davis_h1.py [path/to/davis_pi1.json] [--expect-rank 24]
Exit 0 iff H1 = Z^expect-rank with no torsion.
"""
import json
import pathlib
import sys


def smith_diagonal(A):
    """Nonzero invariant factors of an integer matrix (list of lists), exact."""
    A = [row[:] for row in A]
    m, n = len(A), len(A[0]) if A else 0
    diag, t = [], 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        i, j = piv
        A[t], A[i] = A[i], A[t]
        for row in A:
            row[t], row[j] = row[j], row[t]
        while True:
            p = A[t][t]
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // p
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                if A[i][t]:
                    done = False
            for j in range(t + 1, n):
                q = A[t][j] // p
                if q:
                    for row in A:
                        row[j] -= q * row[t]
                if A[t][j]:
                    done = False
            if done:
                # divisibility condition d_t | all remaining entries
                bad = next(((i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % p), None)
                if bad is None:
                    break
                A[t] = [a + b for a, b in zip(A[t], A[bad[0]])]
                continue
            # move the smallest nonzero entry of row/col t to the pivot
            cands = [(abs(A[i][t]), i, t) for i in range(t, m) if A[i][t]] + \
                    [(abs(A[t][j]), t, j) for j in range(t, n) if A[t][j]]
            _, i, j = min(cands)
            A[t], A[i] = A[i], A[t]
            for row in A:
                row[t], row[j] = row[j], row[t]
        diag.append(abs(A[t][t]))
        t += 1
    return diag


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = pathlib.Path(args[0]) if args else pathlib.Path(__file__).with_name("davis_pi1.json")
    expect = 24
    if "--expect-rank" in sys.argv:
        expect = int(sys.argv[sys.argv.index("--expect-rank") + 1])
    d = json.loads(path.read_text())
    n, rels = d["ngens"], d["rels"]
    A = [[0] * n for _ in rels]
    for i, w in enumerate(rels):
        for g, s in w:
            A[i][g] += s
    diag = smith_diagonal(A)
    rank_h1 = n - len(diag)
    torsion = [x for x in diag if x != 1]
    print(f"generators={n} relators={len(rels)} relation-matrix rank={len(diag)}")
    print(f"H1 = Z^{rank_h1}" + (f" + torsion {torsion}" if torsion else " (torsion-free)"))
    ok = rank_h1 == expect and not torsion
    print("CHECK", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
