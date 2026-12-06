"""Step 4: identify components of each recovered link K_G ∪ psi(U).
For each link: lk; (0,0)-surgery pi_1; which component is K_G (combinatorial isometry
with S^3\\K_G); the other component U'': diagram simplification, HFK (genus, fibered,
tau, total rank), SnapPy identify, volume."""
import warnings; warnings.filterwarnings('ignore')
import json, snappy
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
D=json.load(open('compute/psiU/psiU_links.json'))
for d in D:
    L=Link([tuple(c) for c in d['PD']])
    print('==',d['friend'],d['word'],'crossings',len(L.crossings),'lk',L.linking_matrix())
    E=L.exterior(); E.dehn_fill([(0,1),(0,1)]); G=E.fundamental_group()
    print('  pi1 (0,0)-surgery:',G.num_generators(),'gens, relators',G.relators())
    for i in range(2):
        K=L.sublink([i]); K.simplify('global')
        X=K.exterior()
        isKG = X.is_isometric_to(EG) if X.solution_type().startswith('all') else 'n/a'
        print('  comp',i,'simplified crossings',len(K.crossings),'is K_G:',isKG)
        if isKG is not True:
            for t in range(20):
                if len(K.crossings)==0: break
                K.simplify('global')
            print('    after more simplify:',len(K.crossings),'crossings')
            if len(K.crossings)>0:
                h=K.knot_floer_homology()
                print('    HFK: genus',h['seifert_genus'],'fibered',h['fibered'],'tau',h['tau'],'total rank',h['total_rank'],'L-space',h['L_space_knot'])
                print('    vol',X.volume(),'solution',X.solution_type(),'identify',X.identify())
                print('    PD',K.PD_code())
