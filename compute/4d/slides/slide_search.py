"""Handle-slide search on the 2R-link L = U ∪ K_G (U = K13n469), done in 3-manifold form.

Fact used: sliding B over A (0-framed, lk 0) gives a link A ∪ B' with B' isotopic to B in
S^3_0(A).  Equivalently S^3 \\ (A ∪ B') ≅ S^3_0(A) \\ (B ∪ c) where c is a knot in
S^3_0(A) \\ B isotopic (in S^3_0(A)) to the surgery core of A.  So we enumerate closed
geodesics c in Y = S^3_0(A) \\ B, drill c, and keep those for which
  (a) Y\\c with B's meridian filled is homeomorphic to S^3 \\ A (combinatorial isometry,
      rigorous when True) with c's meridian -> ±longitude of A;
then with s = slope on c corresponding to the meridian of A,
  (b) X = (Y \\ c)(c: s) is S^3 \\ B'; test whether pi_1(X) = Z  (=> B' unknot,
      by the loop theorem/Dehn's lemma).
Every kept c gives a genuine 2R-link A ∪ B' (same 0-surgery).  Note: if the homeomorphism
Z -> Z sending c to the core is not isotopic to the identity, A ∪ B' is a "symmetry
variant" rather than a slide; it is still a 2R-link, which is all GST Prop 3.2 needs.

Usage: slide_search.py DIR link_index max_len time_limit
 DIR = U : slide U over K_G (A = K_G, B = U);  DIR = K : slide K_G over U (A = U, B = K_G)."""
import warnings; warnings.filterwarnings('ignore')
import sys, json, time, snappy, pickle
from spherogram import Link
DIR, idx, maxlen, T = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
t0=time.time()
def log(*a): print(f'[{time.time()-t0:7.1f}s]', *a, flush=True)
d=json.load(open('compute/psiU/psiU_links.json'))[idx]
L=Link([tuple(c) for c in d['PD']])
iU, iK = 0, 1   # verified in step4: comp 0 = K13n469, comp 1 = K_G
E=L.exterior()
iA, iB = (iK, iU) if DIR=='U' else (iU, iK)
EA=L.sublink([iA]).exterior()
volA=EA.volume()
Y=E.copy(); Y.dehn_fill((0,1), iA)
for _ in range(200):
    if Y.solution_type()=='all tetrahedra positively oriented': break
    Y.randomize()
log('DIR',DIR,'link',idx,'Y solution',Y.solution_type(),'vol',Y.volume())
spec=None
for attempt in range(20):
    try:
        spec=Y.length_spectrum(maxlen, include_words=True); break
    except Exception as e:
        log('spectrum ERR',e); Y.randomize()
log('geodesics up to',maxlen,':',len(spec))
seen={}; kept=0; results=[]
for k,g in enumerate(spec):
    if time.time()-t0>T: log('TIME LIMIT at geodesic',k); break
    try:
        D=Y.drill_word(g['word'])
        F=D.filled_triangulation([iA])          # cusps: B, c
        Fa=F.copy(); Fa.dehn_fill([(1,0),(0,0)])
        Fa1=Fa.filled_triangulation([0])        # cusp: c
        if abs(Fa1.volume()-volA)>1e-4: continue
        isos=Fa1.is_isometric_to(EA, return_isometries=True)
        if not isos: continue
        slopes=set(); okmer=True
        for iso in isos:
            A=iso.cusp_maps()[0]; a,b,c_,dd=int(A[0,0]),int(A[0,1]),int(A[1,0]),int(A[1,1])
            if not (a==0 and abs(c_)==1): okmer=False
            det=a*dd-b*c_; s=(dd*det,-c_*det)
            slopes.add(s if (s[0],s[1])>(0,0) else (-s[0],-s[1]))
        if not okmer: log(k,'iso does not send c-meridian to longitude; skip'); continue
        for s in slopes:
            X=F.copy(); X.dehn_fill([(0,0),s]); X1=X.filled_triangulation([1])
            G=X1.fundamental_group()
            unknot = G.num_generators()==1 and len(G.relators())==0
            vol=X1.volume()
            try: ident=[str(m) for m in X1.identify()]
            except Exception: ident=[]
            key=(round(float(vol),5),tuple(ident))
            kept+=1
            new = key not in seen
            seen.setdefault(key,0); seen[key]+=1
            if new or unknot:
                log('geodesic',k,'len',g['length'],'slope',s,"B' vol %.5f"%vol,'identify',ident,'pi1 gens/rels',G.num_generators(),len(G.relators()),'UNKNOT!' if unknot else '')
            if unknot:
                pickle.dump({'DIR':DIR,'idx':idx,'word':g['word'],'slope':s,'F':F._to_string()},open(f'compute/slides/HIT_slide_{DIR}_{idx}_{k}.pkl','wb'))
    except Exception as e:
        continue
log('done. kept (valid 2R-link variants):',kept,'distinct B\' types:',len(seen))
for k_,v in sorted(seen.items(), key=lambda x:-x[1]): log('  type',k_,'count',v)
