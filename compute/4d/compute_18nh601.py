import warnings; warnings.filterwarnings('ignore')
import snappy, time
PD=[[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
K=snappy.Link(PD); print('link',K,'components',len(K.link_components))
E=K.exterior()
print('volume',E.volume(), 'solution_type',E.solution_type())
try: print('verified hyperbolic:', E.verify_hyperbolicity()[0])
except Exception as e: print('verify err',e)
print('symmetry group',E.symmetry_group(), 'amphicheiral?', E.symmetry_group().is_amphicheiral())
print('isosig',E.triangulation_isosig())
print('alexander',K.alexander_polynomial())
print('alexander (exterior)',E.alexander_polynomial())
print('signature',K.signature())
print('determinant',K.determinant())
try: print('jones',K.jones_polynomial())
except Exception as e: print('jones err',e)
t=time.time(); H=K.knot_floer_homology(); print('HFK keys',list(H.keys()))
for k in ['seifert_genus','fibered','L_space_knot','tau','nu','epsilon','total_rank']:
    print(k,H.get(k))
print('HFK ranks',H.get('ranks')); print('time',time.time()-t)
Z=E.copy(); Z.dehn_fill((0,1)); print('0-surgery vol',Z.volume(), Z.solution_type())
print('fundamental group', E.fundamental_group())
for attr in ['slice_obstruction_HKL','exterior_to_link']:
    print(attr, hasattr(K,attr) or hasattr(E,attr))
