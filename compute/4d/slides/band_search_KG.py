"""Cheap route: 1-band ribbon search on many randomized diagrams of K_G (18nh_00000601),
and a partial fusion-number-2 search (band -> 2-comp lk-0 link -> second band).
Usage: band_search_KG.py mode worker nworkers time_limit_s
 mode=one : 1-band search (max_twists=2) over randomized diagrams (seed % nworkers == worker)
 mode=two : fusion-2 search: first-band links from the standard diagram, split among workers."""
import warnings; warnings.filterwarnings('ignore')
import sys, time, random, json
from spherogram import Link
from spherogram.links.bands import search as S
from spherogram.links.bands.core import banded_links, normalize_crossing_labels
S.could_be_strongly_slice = lambda L: S.linking_nums_all_zero(L)
exec(open('compute/psiU/kg_pd.py').read())
mode, w, nw, T = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
t0 = time.time()
def log(*a): print(f'[{time.time()-t0:7.1f}s]', *a, flush=True)
if mode == 'one':
    for seed in range(w, 400, nw):
        if time.time()-t0 > T: break
        random.seed(seed)
        L = Link(KG_PD)
        L.backtrack(steps=random.randint(5, 60), prob_type_1=0.3, prob_type_2=0.3)
        target = random.randint(18, 26)
        for _ in range(30):
            if len(L.crossings) <= target: break
            L.simplify('basic')
            if len(L.crossings) > target: L.simplify('level')
        L.simplify('basic')
        n = len(L.crossings)
        if n > 30: L.simplify('global')
        ans = S.ribbon_concordant_links(L, max_bands=1, max_twists=2, certify=True)
        hit = 'unknot' in ans
        log('seed', seed, 'crossings', len(L.crossings), '1-band results', len(ans), 'UNKNOT/RIBBON-LINK HIT' if hit else 'no hit')
        if hit:
            json.dump({'seed': seed, 'cert': ans['unknot']}, open(f'compute/slides/HIT_band_{seed}.json', 'w'))
            log('cert', ans['unknot'][1:])
elif mode == 'two':
    L = Link(KG_PD); normalize_crossing_labels(L)
    firsts = []
    for B, spec in banded_links(L, max_twists=1):
        if not S.linking_nums_all_zero(B): continue
        firsts.append((B, spec))
    log('first bands with lk 0:', len(firsts))
    for i, (B, spec) in enumerate(firsts):
        if i % nw != w: continue
        if time.time()-t0 > T: log('time limit at', i); break
        B.simplify('global'); normalize_crossing_labels(B); B.unlinked_unknot_components = 0
        if len(B.link_components) == 0 or len(B.crossings) > 40: continue
        try:
            ans = S.ribbon_concordant_links(B, max_bands=1, max_twists=1, certify=True)
        except Exception as e:
            log(i, spec, 'ERR', repr(e)[:80]); continue
        hit = 'unknot' in ans
        log(i, 'first band', spec, 'link crossings', len(B.crossings), 'comps', len(B.link_components), 'second-band results', len(ans), 'HIT' if hit else '')
        if hit:
            json.dump({'first': spec, 'first_PD': B.PD_code(), 'cert2': ans['unknot']}, open(f'compute/slides/HIT_fusion2_{i}.json', 'w'))
