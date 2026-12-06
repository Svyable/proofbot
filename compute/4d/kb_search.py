import warnings; warnings.filterwarnings('ignore')
import csv, ast, time
from spherogram import Link
from spherogram.links.bands import search as S
S.could_be_strongly_slice = lambda L: S.linking_nums_all_zero(L)
rows=[r for r in csv.DictReader(open('data/unknown_with_0-friend_final.18nh_00000601_rows.csv')) if r['base_knot']=='18nh_00000601']
for r in rows:
    t=time.time(); L=Link(ast.literal_eval(r['PD_code']))
    ans=S.ribbon_concordant_links(L,max_bands=1,max_twists=1,certify=True)
    print(r['name'],len(L.crossings),'cr; unknot found:', 'unknot' in ans, ans.get('unknot',[None])[1:], f'{time.time()-t:.1f}s', flush=True)
    if 'unknot' in ans:
        print(' independent verify:', S.verify_ribbon_to_unknot(L, ans['unknot']), flush=True)
