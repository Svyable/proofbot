"""Step 2b: find gamma in Z_B by length spectrum (geodesic of complex length matching
the core of the K_G filling in Z_G, ~2.2194), drill it via drill_word, and test
whether the drilled manifold is homeomorphic (combinatorial isometry) to S^3 \\ K_G."""
import warnings; warnings.filterwarnings('ignore')
import json, snappy
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
ZG=EG.copy(); ZG.dehn_fill((0,1)); core=ZG.cusp_info(0)['core_length']; print('Z_G core',core)
print('Z_G spectrum <2.5:',[(g['length'],g['multiplicity']) for g in ZG.length_spectrum(2.5)])
D=json.load(open('compute/psiU/KBU.json'))
for name,d in D.items():
    Q=Link(d['KU_PD']).exterior(); Ui=d['U_index']; Ki=1-Ui
    fill=[None,None]; fill[Ki]=(0,1); fill[Ui]=(1,0); Q.dehn_fill(fill)
    spec=Q.length_spectrum(2.5, include_words=True)
    for g in spec:
        if abs(g['length'].real()-core.real())<1e-6:
            w=g['word']
            try:
                N=Q.drill_word(w)
                print(name,'word',w,'len',g['length'],'drilled cusps',N.num_cusps(),[N.cusp_info(i)['filling'] for i in range(N.num_cusps())])
                NF=N.filled_triangulation()
                print('   filled_tri cusps',NF.num_cusps(),'iso S^3\\K_G:',NF.is_isometric_to(EG))
            except Exception as e:
                print(name,'word',w,'ERR',repr(e)[:200])
