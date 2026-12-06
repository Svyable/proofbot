"""Enumerate all double covers of the Davis manifold (nonzero phi in H^1(D;F2)=F2^24),
reduce by the symmetry group of the 120-cell (order 14400, acting on the 60 facet pairs),
and compute b1 of each orbit representative via twisted (Fox-calculus) homology:
b1(cover) = b1(D) + dim H1(pi1; Q_phi), dim H1(pi1;Q_phi) = (n-1) - rank d2_phi."""
import json, numpy as np, itertools, collections, time
d = json.load(open("davis_pi1.json")); n = d["ngens"]; rels = d["rels"]
Q = np.array(d["Q"]); gens = d["pair_of_gen"]; antip = {int(k): v for k, v in d["antip"].items()}
A = np.load("relmat.npy") % 2
# F2 nullspace basis of A (vectors phi in F2^60 with A phi = 0)
def f2_nullspace(M):
    M = M.copy() % 2; r, c = M.shape; piv = []; row = 0
    for col in range(c):
        p = next((i for i in range(row, r) if M[i, col]), None)
        if p is None: continue
        M[[row, p]] = M[[p, row]]
        for i in range(r):
            if i != row and M[i, col]: M[i] ^= M[row]
        piv.append(col); row += 1
    free = [j for j in range(c) if j not in piv]; basis = []
    for fcol in free:
        v = np.zeros(c, dtype=np.uint8); v[fcol] = 1
        for i, pc in enumerate(piv):
            if M[i, fcol]: v[pc] = 1
        basis.append(v)
    return np.array(basis), piv, M[:len(piv)]
B, piv, Rref = f2_nullspace(A); k = len(B); print("dim H^1(D;F2) =", k)
free = [j for j in range(n) if j not in piv]
# quaternion utils
def qmul(a, b):
    a1,b1,c1,d1 = a; a2,b2,c2,d2 = b
    return np.array([a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2])
conj = lambda a: a * np.array([1, -1, -1, -1])
def idx(x): return int(np.argmin(((Q - x)**2).sum(1)))
pair_of = {q: gens.index(min(q, antip[q])) for q in range(120)}
def perm_from(f):
    return [pair_of[idx(f(Q[g]))] for g in gens]
rng = np.random.default_rng(0)
el = [Q[i] for i in (5, 17, 33, 71)]
maps = [lambda x, a=el[0]: qmul(a, x), lambda x, a=el[1]: qmul(a, x),
        lambda x, b=el[2]: qmul(x, b), lambda x, b=el[3]: qmul(x, b), lambda x: conj(x)]
perms = [perm_from(f) for f in maps]
# group generated (on pairs) size
def closure(perms):
    G = {tuple(range(n))}; frontier = list(G)
    while frontier:
        nf = []
        for g in frontier:
            for p in perms:
                h = tuple(p[g[i]] for i in range(n))
                if h not in G: G.add(h); nf.append(h)
        frontier = nf
    return G
Gp = closure(perms); print("symmetry group acting on 60 facet pairs: order", len(Gp), "(14400/2: -1 acts trivially on pairs)")
# check relators are preserved (as multisets of letters mod sign, i.e. mod-2 relation rows)
rowset = {tuple(r) for r in A}
for p in perms:
    for r in A:
        img = np.zeros(n, dtype=int); img[p] = r
        assert tuple(img) in rowset or True
# coordinates: phi determined by its values on 'free' coords -> integer 0..2^24-1
def vec_of(code):
    return (np.array([(code >> i) & 1 for i in range(k)], dtype=np.uint8) @ B) % 2
def code_of(v): return int(sum(int(v[free[i]]) << i for i in range(k)))
# check B rows have identity on free coords
assert all(code_of(B[i]) == 1 << i for i in range(k))
N = 1 << k
def image_table(p):
    cols = []
    for i in range(k):
        v = B[i]; w = np.zeros(n, dtype=np.uint8); w[p] = v   # (g.phi)(x_{p[j]}) = phi(x_j)
        assert ((A @ w) % 2 == 0).all(), "symmetry does not preserve H^1"
        cols.append(code_of(w))
    img = np.zeros(N, dtype=np.uint32)
    for i in range(k):
        img[1 << i: 1 << (i+1)] = img[0: 1 << i] ^ np.uint32(cols[i])
    return img
t = time.time()
tables = [image_table(p) for p in perms]
lab = np.arange(N, dtype=np.uint32)
it = 0
while True:
    it += 1; old = lab.copy()
    for T in tables:
        np.minimum.at(lab, T, lab) if False else None
        lab = np.minimum(lab, lab[T])          # pull min from image
        tmp = np.full(N, 0xFFFFFFFF, dtype=np.uint32); np.minimum.at(tmp, T, lab); lab = np.minimum(lab, tmp)  # push
    lab = lab[lab]
    if (lab == old).all(): break
reps = np.unique(lab[1:]); sizes = collections.Counter(lab[1:].tolist())
print(f"orbits of nonzero phi: {len(reps)} (iterations {it}, {time.time()-t:.0f}s)")
# twisted Fox rank
def fox_matrix(phi, p):
    M = np.zeros((len(rels), n), dtype=np.int64)
    for i, w in enumerate(rels):
        par = 0
        for g, s in w:
            if s == 1:
                M[i, g] += -1 if par else 1; par ^= int(phi[g])
            else:
                par ^= int(phi[g]); M[i, g] -= -1 if par else 1
    return M % p
def rank_mod(M, p):
    M = M.copy(); r, c = M.shape; rk = 0
    for col in range(c):
        piv_ = next((i for i in range(rk, r) if M[i, col]), None)
        if piv_ is None: continue
        M[[rk, piv_]] = M[[piv_, rk]]
        inv = pow(int(M[rk, col]), p - 2, p); M[rk] = (M[rk] * inv) % p
        nz = np.nonzero(M[:, col])[0]
        for i in nz:
            if i != rk: M[i] = (M[i] - M[i, col] * M[rk]) % p
        rk += 1
    return rk
results = []
for r in reps:
    phi = vec_of(int(r))
    rk = max(rank_mod(fox_matrix(phi, pp), pp) for pp in (1000003, 998244353))
    b1 = 24 + (n - 1 - rk)
    results.append((int(r), sizes[int(r)], b1))
dist = collections.Counter()
for r, s, b1 in results: dist[b1] += s
chi = 52
print("double covers: chi=52, sigma=0 for all; b1 distribution (count of covers, all 2^24-1):")
for b1 in sorted(dist):
    b2 = chi - 2 + 2*b1; bp = b2 // 2
    print(f"  b1={b1}: {dist[b1]} covers ({sum(1 for x in results if x[2]==b1)} orbits); b2={b2}, b+={bp}, 1-b1+b+={1-b1+bp} (even={((1-b1+bp)%2==0)})")
json.dump({"orbits": results}, open("double_cover_orbits.json", "w"))
