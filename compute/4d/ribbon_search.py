import warnings; warnings.filterwarnings('ignore')
import sys, time, csv, ast, random
import snappy, spherogram
from spherogram.links.bands import search as S
from spherogram import Link
# no-Sage filter: linking numbers only (signature needs Sage)
S.could_be_strongly_slice = lambda L: S.linking_nums_all_zero(L)
mode=sys.argv[1]
if mode=='sanity':
    for name in ['K6a3','K8a8' ,'K10a1']:
        t=time.time(); L=Link(name)
        ans=S.ribbon_concordant_links(L,max_bands=1,max_twists=2,certify=True,use_ribbon_link_cache=True)
        print(name,'found unknot' if 'unknot' in ans else 'not found', ans.get('unknot',[None])[1:] , round(time.time()-t,1),'s')
elif mode=='kb':
    rows=list(csv.DictReader(open('data/unknown_with_0-friend_final.18nh_00000601_rows.csv')))
    for r in rows:
        if r['base_knot']!='18nh_00000601': continue
        PD=ast.literal_eval(r['PD_code']); cert=ast.literal_eval(r['ribbon_to'])['unknot']
        KB=Link(PD); EB=KB.exterior()
        print(r['name'],'crossings',len(KB.crossings),'vol',EB.volume(),'cert',cert,
              'verify:',S.verify_ribbon_to_unknot(KB,[[tuple(c) for c in PD],cert,'unknot']))
elif mode=='kg':
    PD=[[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
    K=Link(PD); budget=float(sys.argv[2]); t0=time.time(); random.seed(1)
    diagrams=[K]
    try:
        diagrams += list(K.many_diagrams() if hasattr(K,'many_diagrams') else [])[:int(sys.argv[3])]
    except Exception as e: print('many_diagrams err',e)
    print('diagrams',len(diagrams),[len(D.crossings) for D in diagrams][:20]); sys.stdout.flush()
    tried=0
    for D in diagrams:
        if time.time()-t0>budget: break
        t=time.time()
        ans=S.ribbon_concordant_links(D,max_bands=1,max_twists=2,certify=True)
        tried+=1
        print(f'diagram {tried} ({len(D.crossings)} cr): 1-band results {len(ans)-1 if D in ans else len(ans)}; unknot found: {"unknot" in ans}; {time.time()-t:.1f}s'); sys.stdout.flush()
        if 'unknot' in ans: print('CERT',ans['unknot']); break
    print('done; diagrams tried',tried,'elapsed',round(time.time()-t0,1))
