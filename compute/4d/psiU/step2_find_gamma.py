"""Step 2: in Z_B = S^3_0(K_B) (realized as exterior(K_B ∪ U) with K_B filled (0,1)
and U filled by its meridian (1,0)), find dual curves gamma whose drilling gives a
manifold homeomorphic to S^3 \\ K_G (K_G = 18nh_00000601)."""
import warnings; warnings.filterwarnings('ignore')
import json, snappy
from spherogram import Link
KG_PD=[[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
EG=Link(KG_PD).exterior()
ZG=EG.copy(); ZG.dehn_fill((0,1))
print('K_G exterior vol',EG.volume(),' Z_G vol',ZG.volume(),' Z_G core',ZG.cusp_info(0)['core_length'])
D=json.load(open('compute/psiU/KBU.json'))
for name,d in D.items():
    Q=Link(d['KU_PD']).exterior(); Ui=d['U_index']; Ki=1-Ui
    fill=[None,None]; fill[Ki]=(0,1); fill[Ui]=(1,0); Q.dehn_fill(fill)
    print(name,'Z_B vol',Q.volume(),'iso Z_G:',Q.is_isometric_to(ZG))
    curves=Q.dual_curves(max_segments=8)
    hits=[]
    for i,c in enumerate(curves):
        if abs(c['complete_length'].real()-ZG.cusp_info(0)['core_length'].real())<1e-3 if False else True:
            pass
    for i,c in enumerate(curves):
        try:
            N=Q.drill(i,max_segments=8)
            NF=N.filled_triangulation()
            ok=NF.is_isometric_to(EG)
        except Exception as e:
            ok='ERR '+repr(e)[:60]
        if ok is True: hits.append(i)
        print('  curve',i,c['filled_length'],'->', ok)
    print(' hits',hits,flush=True)
