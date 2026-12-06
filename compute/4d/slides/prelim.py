"""Preliminaries: (a) what does drilling the *other* length-2.2194 geodesic of Z_G give?
(b) symmetry group of Z_G = S^3_0(K_G) and of S^3 \\ K_G."""
import warnings; warnings.filterwarnings('ignore')
import snappy, json
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
D=json.load(open('compute/psiU/KBU.json'))
EB={n:Link(d['cert'][0]).exterior() for n,d in D.items()}
ZG=EG.copy(); ZG.dehn_fill((0,1))
for t in range(8):
    Z=ZG.copy()
    for _ in range(100):
        Z.randomize()
        if Z.solution_type()=='all tetrahedra positively oriented': break
    try: spec=Z.length_spectrum(2.3,include_words=True)
    except Exception as e: continue
    for g in spec:
        if abs(g['length'].real()-2.21943387691)<1e-5:
            try:
                N=Z.drill_word(g['word']).filled_triangulation()
                r={'K_G':N.is_isometric_to(EG)}
                for n,E in EB.items(): r[n]=N.is_isometric_to(E)
                print('word',g['word'],'drilled ->',r,'vol',N.volume())
            except Exception as e: print('ERR',repr(e)[:80])
for name,M in [('S3-K_G',EG)]:
    try: G=M.symmetry_group(); print(name,'symmetry group',G,'order',G.order(), 'amphicheiral',G.is_amphicheiral(),'invertible',G.is_invertible_knot())
    except Exception as e: print(name,'ERR',e)
try: G=ZG.symmetry_group(); print('Z_G symmetry group',G,'order',G.order())
except Exception as e: print('Z_G symmetry ERR',repr(e)[:100])
