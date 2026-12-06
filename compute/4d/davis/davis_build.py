"""Build the Davis hyperbolic 4-manifold combinatorially (120-cell, opposite facets
identified by translation, per Lin-Martelli arXiv:2503.08536 Sec 1.1 / Davis 1985),
and write a presentation of pi_1 from ridge cycles (dual cell structure).
Facets of the 120-cell <-> 120 unit quaternions of the binary icosahedral group I*
(vertices of the dual 600-cell). 120-cell vertices <-> 600-cell tetrahedra,
120-cell edges <-> 600-cell triangles, ridges <-> 600-cell edges."""
import itertools, json, numpy as np
phi = (1 + 5**0.5) / 2
def even_perms(v):
    out = []
    for p in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i+1, 4) if p[i] > p[j])
        if inv % 2 == 0:
            out.append(tuple(v[p[i]] for i in range(4)))
    return out
Q = set()
for i in range(4):
    for s in (1, -1):
        v = [0, 0, 0, 0]; v[i] = s; Q.add(tuple(v))
for s in itertools.product((0.5, -0.5), repeat=4): Q.add(s)
for s in itertools.product((1, -1), repeat=3):
    base = (0.0, s[0]*0.5, s[1]*phi/2, s[2]/(2*phi))
    for v in even_perms(base): Q.add(tuple(round(x, 12) for x in v))
Q = np.array(sorted(Q)); assert len(Q) == 120, len(Q)
G = Q @ Q.T
adj = np.isclose(G, phi/2)
edges = [(i, j) for i in range(120) for j in range(i+1, 120) if adj[i, j]]
assert len(edges) == 720
tris = [t for t in itertools.combinations(range(120), 3) if adj[t[0],t[1]] and adj[t[0],t[2]] and adj[t[1],t[2]]] if False else None
nbr = [set(np.nonzero(adj[i])[0]) for i in range(120)]
tris = sorted({tuple(sorted((i, j, k))) for (i, j) in edges for k in nbr[i] & nbr[j]})
tets = sorted({tuple(sorted(t + (l,))) for t in tris for l in nbr[t[0]] & nbr[t[1]] & nbr[t[2]]})
assert len(tris) == 1200 and len(tets) == 600, (len(tris), len(tets))
V = np.array([Q[list(t)].mean(0) for t in tets])            # 120-cell vertices
facet_verts = [[v for v, t in enumerate(tets) if q in t] for q in range(120)]
assert all(len(f) == 20 for f in facet_verts)
key = {tuple(np.round(V[v], 8)): v for v in range(600)}
antip = {q: int(np.argmin(((Q + Q[q])**2).sum(1))) for q in range(120)}
# translation pairing F_q -> F_{-q}: vertex map
vmap = {}
for q in range(120):
    cq = V[facet_verts[q]].mean(0); cm = V[facet_verts[antip[q]]].mean(0)
    m = {}
    for v in facet_verts[q]:
        w = key[tuple(np.round(V[v] + cm - cq, 8))]
        assert w in facet_verts[antip[q]]
        m[v] = w
    vmap[q] = m
# ridges: 600-cell edge (i,j) <-> pentagon with vertices = tets containing i and j
ridge_verts = {e: frozenset(v for v, t in enumerate(tets) if e[0] in t and e[1] in t) for e in edges}
vert2ridge = {vs: e for e, vs in ridge_verts.items()}
# edges of 120-cell <-> triangles; vertex set of edge = tets containing triangle
edge_verts = {t: frozenset(v for v, T in enumerate(tets) if set(t) <= set(T)) for t in tris}
# equivalence classes of cells under pairing maps
def classes(cells):  # cells: dict id->frozenset of vertices
    inv = {vs: c for c, vs in cells.items()}
    parent = {c: c for c in cells}
    def f(c):
        while parent[c] != c: parent[c] = parent[parent[c]]; c = parent[c]
        return c
    for q in range(120):
        fv = set(facet_verts[q])
        for c, vs in cells.items():
            if vs <= fv:
                img = frozenset(vmap[q][v] for v in vs)
                parent[f(c)] = f(inv[img])
    return len({f(c) for c in cells})
nv = classes({v: frozenset([v]) for v in range(600)})
ne = classes(edge_verts); nr = classes(ridge_verts)
chi = nv - ne + nr - 60 + 1
print("cells: vertices", nv, "edges", ne, "ridges", nr, "facets 60, 4-cell 1; chi =", chi)
# ridge cycles -> relators. generator index: pair p = min(q, antip q); x_q = gen p ^ (+1 if q==p else -1)
pair = {q: min(q, antip[q]) for q in range(120)}
gens = sorted(set(pair.values())); gidx = {p: i for i, p in enumerate(gens)}
def letter(q): return (gidx[pair[q]], 1 if q == pair[q] else -1)
seen = set(); rels = []
for e in edges:
    for F in e:
        if (e, F) in seen: continue
        word = []; R, Fc = e, F
        while (R, Fc) not in seen:
            seen.add((R, Fc)); word.append(letter(Fc))
            img = frozenset(vmap[Fc][v] for v in ridge_verts[R])
            R2 = vert2ridge[img]; Fm = antip[Fc]
            assert Fm in R2
            seen.add((R2, Fm))
            Fc = R2[0] if R2[1] == Fm else R2[1]; R = R2
        rels.append(word)
print("generators", len(gens), "relators", len(rels), "relator lengths", sorted(set(map(len, rels))))
json.dump({"ngens": len(gens), "rels": rels, "gens_quat": [list(Q[p]) for p in gens],
           "Q": Q.tolist(), "pair_of_gen": gens, "antip": antip}, open("davis_pi1.json", "w"))
