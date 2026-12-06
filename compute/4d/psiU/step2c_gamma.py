"""Step 2c: Z_B (K_B filled (0,1), U filled (1,0)), randomized to a geometric
triangulation; enumerate geodesics (length_spectrum_alt) of real length ~2.2194
(the K_G filling core length in Z_G); drill each and test drilled manifold
(with remaining fillings made permanent) against S^3 \\ K_G."""
import warnings; warnings.filterwarnings('ignore')
import json, snappy, pickle
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
D=json.load(open('compute/psiU/KBU.json'))
res={}
for name,d in D.items():
    Q0=Link(d['KU_PD']).exterior(); Ui=d['U_index']; Ki=1-Ui
    fill=[None,None]; fill[Ki]=(0,1); fill[Ui]=(1,0); Q0.dehn_fill(fill)
    Q=Q0.copy()
    for t in range(200):
        if Q.solution_type()=='all tetrahedra positively oriented': break
        Q.randomize()
    print(name,'solution',Q.solution_type(),'vol',Q.volume())
    try:
        geos=Q.length_spectrum_alt(max_len=2.3)
    except Exception as e:
        print("   alt failed:",type(e).__name__,"; using high precision"); Q=Q.high_precision(); geos=Q.length_spectrum_alt(max_len=2.3)
    for g in geos:
        print('   geo',g['length'],'core',g['core_curve'],'word',g['word'])
    res[name]=[]
    for g in geos:
        if abs(g['length'].real()-2.21943387691)<1e-5:
            try:
                N=Q.drill_word(g['word'])
                fills=[N.cusp_info(i)['filling'] for i in range(N.num_cusps())]
                NF=N.filled_triangulation()
                iso=NF.is_isometric_to(EG)
                print('   drilled',g['word'],'core',g['core_curve'],'fillings',fills,'-> S^3\\K_G?',iso)
                res[name].append((g['word'],str(g['core_curve']),iso,N._to_string()))
            except Exception as e:
                print('   drill ERR',g['word'],repr(e)[:150])
    print(flush=True)
pickle.dump(res,open('compute/psiU/gamma.pkl','wb'))
