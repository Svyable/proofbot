"""Step 3: for each drilled manifold N (cusps: K_B filled (0,1), U filled (1,0), gamma),
P := N with K_B filling made permanent and U unfilled  (= Z_B \\ (U ∪ gamma)).
Find slope s on gamma's cusp with P(U: meridian) ≅ S^3 \\ K_G sending s to the K_G
meridian (via combinatorial isometry; 'True' is rigorous).  Then fill U by (1,0) and
gamma by s and run exterior_to_link (rigorous when check_answer/careful_perturbation)
to get a diagram of K_G ∪ psi(U).  Save PD codes."""
import warnings; warnings.filterwarnings('ignore')
import pickle, json, snappy, sys
from spherogram import Link
exec(open('compute/psiU/kg_pd.py').read())
EG=Link(KG_PD).exterior()
res=pickle.load(open('compute/psiU/gamma_d.pkl','rb'))
out=[]
for name,hits in res.items():
    for (word,Nstr,Ki,Ui) in hits[:3]:
        N=snappy.Manifold(Nstr)
        fills=[N.cusp_info(i)['filling'] for i in range(N.num_cusps())]
        g=N.num_cusps()-1
        P=N.filled_triangulation([Ki])        # remaining cusps: U, gamma (in order)
        iU = 0 if Ui<Ki else Ui-1; ig = P.num_cusps()-1
        assert P.num_cusps()==2
        P1=P.copy(); f=[None,None]; f[iU]=(1,0); f[ig]=(0,0); P1.dehn_fill(f)
        P1F=P1.filled_triangulation([iU])
        isos=P1F.is_isometric_to(EG, return_isometries=True)
        slopes=set(); lon=set()
        for iso in isos:
            A=iso.cusp_maps()[0]
            a,b,c,d=int(A[0,0]),int(A[0,1]),int(A[1,0]),int(A[1,1])
            det=a*d-b*c
            # inverse applied to EG meridian (1,0): A^{-1} = (1/det)[[d,-b],[-c,a]]
            s=(d*det, -c*det); s=tuple(x//1 for x in s)
            slopes.add(s if s[0]>0 or (s[0]==0 and s[1]>0) else (-s[0],-s[1]))
            lon.add((a,c))   # image of gamma meridian in EG coords
        print(name,word,'fillings',fills,'#isos',len(isos),'slope s on gamma:',slopes,'image of gamma-meridian in K_G coords:',lon,flush=True)
        for s in slopes:
            P2=P.copy(); f=[None,None]; f[iU]=(1,0); f[ig]=s; P2.dehn_fill(f)
            try:
                L=P2.exterior_to_link(seed=1)
                print('   exterior_to_link OK: comps',len(L.link_components),'crossings',len(L.crossings),'PD',L.PD_code(),flush=True)
                out.append({'friend':name,'word':word,'slope':s,'PD':L.PD_code(),'cusp_order_U_gamma':(iU,ig)})
            except Exception as e:
                print('   exterior_to_link ERR',repr(e)[:300],flush=True)
json.dump(out,open('compute/psiU/psiU_links.json','w'))
