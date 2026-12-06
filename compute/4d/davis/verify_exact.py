import json, numpy as np, random
from sympy import Matrix
exec(open("davis_double_covers.py").read().split("rng = np.random")[0])  # reuse setup (B, vec_of, rels)
def fox_Q(phi):
    M = np.zeros((len(rels), n), dtype=np.int64)
    for i, w in enumerate(rels):
        par = 0
        for g, s in w:
            if s == 1: M[i, g] += -1 if par else 1; par ^= int(phi[g])
            else: par ^= int(phi[g]); M[i, g] -= -1 if par else 1
    return M
def vec_of(code): return (np.array([(code >> i) & 1 for i in range(k)], dtype=np.uint8) @ B) % 2
res = json.load(open("double_cover_orbits.json"))["orbits"]
random.seed(1)
chk = [r for r in res if r[2] >= 27] + random.sample([r for r in res if r[2] < 27], 15)
bad = 0
for code, size, b1 in chk:
    rk = Matrix(fox_Q(vec_of(code))).rank()
    ex = 24 + (n - 1 - rk); bad += ex != b1
print("exact-rank rechecks:", len(chk), "mismatches:", bad)
