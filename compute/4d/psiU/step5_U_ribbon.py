"""Step 5 (side data): is the recovered psi(U) representative (identified as K13n469)
ribbon by one band? Also confirm identification via rigorous combinatorial isometry
with SnapPy's K13n469 exterior, and record its Alexander polynomial (sympy)."""
import warnings; warnings.filterwarnings('ignore')
import snappy, time
from spherogram import Link
from spherogram.links.bands import search as S
S.could_be_strongly_slice = lambda L: S.linking_nums_all_zero(L)
PD=[(20, 8, 21, 7), (8, 20, 9, 19), (5, 25, 6, 24), (13, 23, 14, 22), (21, 15, 22, 14), (15, 19, 16, 18), (25, 5, 0, 4), (10, 3, 11, 4), (2, 9, 3, 10), (1, 16, 2, 17), (23, 13, 24, 12), (6, 11, 7, 12), (17, 0, 18, 1)]
K=Link(PD)
print('iso to census K13n469:',K.exterior().is_isometric_to(snappy.Manifold('K13n469')))
print('HFK',{k:v for k,v in K.knot_floer_homology().items() if k!='ranks'})
t=time.time()
ans=S.ribbon_concordant_links(K,max_bands=1,max_twists=2,certify=True)
print('1-band search: unknot reached:', 'unknot' in ans, ans.get('unknot',[None])[1:], f'{time.time()-t:.1f}s')
if 'unknot' in ans: print('verify',S.verify_ribbon_to_unknot(K,ans['unknot']))
