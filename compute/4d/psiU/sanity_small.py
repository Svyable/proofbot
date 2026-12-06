"""Sanity test of the U construction on small knots: for a fission band b*
taking K to a 2-component link K', with U the meridian of the dual band,
check (i) deleting U recovers K, (ii) S^3_{0,0}(K ∪ U) ≅ S^3_{0,0}(K')
(handle-slide fact: slide K over U across the band)."""
import warnings; warnings.filterwarnings('ignore')
import sys; sys.path.insert(0,'compute/psiU')
from build_KBU import add_band_with_U
import snappy
from spherogram import Link
from spherogram.links.bands.core import add_one_band, min_len_bands, normalize_crossing_labels
for name in ['K6a3','K8n1','K9a27']:
    L=Link(name); normalize_crossing_labels(L)
    for b in min_len_bands(L,1)[:12]:
        Kp=add_one_band(L,b); KU=add_band_with_U(L,b)
        if not KU.is_planar(): print(name,b.compressed_spec(),'NONPLANAR'); continue
        # (i) K component
        i_U = [i for i,c in enumerate(KU.link_components) if len(c)==4 or True]
        comps=KU.link_components
        # identify U as the component with 4 crossings total (it meets only P1..P4)
        Ui=min(range(2),key=lambda i: len(comps[i]))
        Ki=1-Ui
        Kc=KU.sublink([Ki]); same=Kc.exterior().is_isometric_to(L.exterior()) if L.exterior().solution_type().startswith('all') else None
        A=Kp.exterior(); A.dehn_fill([(0,1),(0,1)])
        B=KU.exterior(); B.dehn_fill([(0,1),(0,1)])
        hA,hB=A.homology(),B.homology()
        try: iso=A.is_isometric_to(B)
        except Exception as e: iso='n/a'
        gA=A.fundamental_group(); gB=B.fundamental_group()
        print(name,b.compressed_spec(),'K-comp same:',same,'H:',hA,hB,'iso:',iso,'pi1 gens/rels',(gA.num_generators(),gA.num_relators()),(gB.num_generators(),gB.num_relators()), 'vols %.4f %.4f'%(A.volume(),B.volume()))
