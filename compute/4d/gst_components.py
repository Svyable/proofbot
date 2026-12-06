import warnings; warnings.filterwarnings('ignore')
import snappy, sympy as sp
from spherogram import Link
t=sp.symbols('t')
def alex_from_seifert(L):
    V=sp.Matrix(L.seifert_matrix()); return sp.factor(sp.expand((V-t*V.T).det()))
def torus(p,q):  # braid closure of (s1...s_{p-1})^q
    word=[i for _ in range(abs(q)) for i in range(1,p)]
    if q<0: word=[-i for i in word]
    return Link(braid_closure=word)
cases={'Q = T(2,3)#T(2,-3)':(2,3),'V_2 = T(2,3)#-T(2,3)':(2,3),'V_3 = T(3,4)#-T(3,4)':(3,4),'V_4 = T(4,5)#-T(4,5)':(4,5)}
for name,(p,q) in cases.items():
    A=torus(p,q); B=torus(p,-q); K=A.connected_sum(B)
    H=K.knot_floer_homology()
    print(name,'| crossings',len(K.crossings),'| fibered',H['fibered'],'genus',H['seifert_genus'],'tau',H['tau'],'| Alexander',alex_from_seifert(K))
