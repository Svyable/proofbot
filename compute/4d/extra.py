import warnings; warnings.filterwarnings('ignore')
import csv, ast, sympy as sp, snappy
from spherogram import Link
PD=[[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
K=Link(PD); E=K.exterior()
V=sp.Matrix(K.seifert_matrix())
from sympy.matrices.normalforms import smith_normal_form
D=smith_normal_form(V+V.T, domain=sp.ZZ)
print('H1(double branched cover) invariant factors:', [abs(D[i,i]) for i in range(D.rows) if abs(D[i,i])!=1])
C=E.covers(2,cover_type='cyclic')[0]; print('2-fold cyclic cover of exterior homology', C.homology())
Z=E.copy(); Z.dehn_fill((0,1))
rows=[r for r in csv.DictReader(open('data/unknown_with_0-friend_final.18nh_00000601_rows.csv')) if r['base_knot']=='18nh_00000601']
for r in rows:
    KB=Link(ast.literal_eval(r['PD_code'])); ZB=KB.exterior(); ZB.dehn_fill((0,1))
    print(r['name'],'0-surgeries isometric (numerical, SnapPy):', Z.is_isometric_to(ZB), ' K_B exterior vol', KB.exterior().volume())
M=K.mirror().exterior(); print('exterior isometric to mirror exterior:', E.is_isometric_to(M))
print('HFK delta-thin:', all(a==m for (a,m) in K.knot_floer_homology()['ranks']))
