import json, numpy as np
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
d = json.load(open("davis_pi1.json")); n = d["ngens"]; rels = d["rels"]
A = np.zeros((len(rels), n), dtype=int)
for i, w in enumerate(rels):
    for g, s in w: A[i, g] += s
S = smith_normal_form(Matrix(A), domain=ZZ)
diag = [S[i, i] for i in range(min(S.shape)) if S[i, i] != 0]
print("rank of relation matrix", len(diag), "nontrivial invariant factors", [x for x in diag if abs(x) != 1])
print("H1(Davis) = Z^%d" % (n - len(diag)), "+ torsion" if any(abs(x) != 1 for x in diag) else "(torsion-free)")
np.save("relmat.npy", A)
