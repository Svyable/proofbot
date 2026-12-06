import warnings; warnings.filterwarnings('ignore')
import csv, ast
from spherogram import Link
from spherogram.links.bands.core import Band, add_one_band, normalize_crossing_labels
from spherogram.links.bands.search import is_unlink_exterior
rows=[r for r in csv.DictReader(open('data/unknown_with_0-friend_final.18nh_00000601_rows.csv')) if r['base_knot']=='18nh_00000601']
for r in rows:
    PD=ast.literal_eval(r['PD_code']); cert=ast.literal_eval(r['ribbon_to'])['unknot']
    for variant in ['raw','normalized']:
        L=Link(PD)
        if variant=='normalized': normalize_crossing_labels(L)
        try:
            R=add_one_band(L,Band(cert)); ok=False
            for _ in range(5):
                R.simplify('global'); R.unlinked_unknot_components=0
                if len(R.link_components)==0 or is_unlink_exterior(R.exterior()): ok=True; break
            print(r['name'],variant,'band',cert,'-> result',R,'unlink:',ok)
        except Exception as e: print(r['name'],variant,'ERR',type(e).__name__)
