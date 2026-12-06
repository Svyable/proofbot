"""Step 1: re-find verified ribbon (fission-to-unlink) bands for the three 0-friends
K_B = 18nh_00000601_{0,1,2}, build K_B ∪ U, and check:
 (a) U-deleted component is isometric (combinatorial iso) to K_B exterior;
 (b) lk = 0; (c) pi_1 of (0,0)-surgery on K_B ∪ U simplifies to free group of rank 2
     (=> #2 S^1xS^2 by Kneser + Perelman), as required for OS's R-link argument."""
import warnings; warnings.filterwarnings('ignore')
import sys, ast, json; sys.path.insert(0,'compute/psiU')
from build_KBU import add_band_with_U, rows
import snappy
from spherogram import Link
from spherogram.links.bands import search as S
S.could_be_strongly_slice = lambda L: S.linking_nums_all_zero(L)
out={}
for r in rows():
    KB0=Link(ast.literal_eval(r['PD_code']))
    ans=S.ribbon_concordant_links(KB0,max_bands=1,max_twists=1,certify=True)
    cert=ans['unknot']; print(r['name'],'cert band',cert[1],'verify',S.verify_ribbon_to_unknot(KB0,cert),flush=True)
    KB=Link(cert[0])
    KU=add_band_with_U(KB,cert[1])
    comps=KU.link_components; Ui=min(range(2),key=lambda i: len(comps[i])); Ki=1-Ui
    print('  planar',KU.is_planar(),'lk',KU.linking_matrix(),'U crossings',len(comps[Ui]))
    print('  K-comp iso K_B:',KU.sublink([Ki]).exterior().is_isometric_to(KB0.exterior()))
    E=KU.exterior(); E.dehn_fill([(0,1),(0,1)])
    G=E.fundamental_group(); print('  pi1 (0,0):',G.num_generators(),'gens',G.relators())
    out[r['name']]={'cert':cert,'KU_PD':KU.PD_code(),'U_index':Ui}
json.dump(out,open('compute/psiU/KBU.json','w'))
