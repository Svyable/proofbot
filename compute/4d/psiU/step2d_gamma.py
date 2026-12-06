"""Step 2d (fast path): geometric randomized Z_B triangulation; classical
length_spectrum words of real length ~2.2194; try the word and conjugates/variants
produced by several randomizations (to catch both geodesics of multiplicity 2);
drill_word and test vs S^3 \\ K_G. Saves drilled manifolds that match."""
import warnings; warnings.filterwarnings('ignore')
import json, snappy, pickle, sys
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
D=json.load(open('compute/psiU/KBU.json'))
res={}
for name,d in D.items():
    Q0=Link(d['KU_PD']).exterior(); Ui=d['U_index']; Ki=1-Ui
    fill=[None,None]; fill[Ki]=(0,1); fill[Ui]=(1,0); Q0.dehn_fill(fill)
    res[name]=[]; seen=0
    for trial in range(12):
        Q=Q0.copy()
        for t in range(300):
            Q.randomize()
            if Q.solution_type()=='all tetrahedra positively oriented': break
        try:
            spec=Q.length_spectrum(2.3, include_words=True)
        except Exception as e:
            print(name,'spec ERR',e); continue
        for g in spec:
            if abs(g['length'].real()-2.21943387691)<1e-5:
                try:
                    N=Q.drill_word(g['word'])
                    NF=N.filled_triangulation()
                    iso=NF.is_isometric_to(EG)
                except Exception as e:
                    iso='ERR '+repr(e)[:100]; N=None
                print(name,'trial',trial,'len',g['length'],'mult',g['multiplicity'],'word',g['word'],'-> S^3\\K_G?',iso,flush=True)
                if iso is True: res[name].append((g['word'],N._to_string(),Ki,Ui))
        if len(res[name])>=4: break
pickle.dump(res,open('compute/psiU/gamma_d.pkl','wb'))
