import warnings; warnings.filterwarnings('ignore')
import snappy, time, sympy as sp
PD=[[12,2,13,1],[2,31,3,32],[32,3,33,4],[4,33,5,34],[34,5,35,6],[15,7,16,6],[7,15,8,14],[8,35,9,36],[26,9,27,10],[10,25,11,26],[18,11,19,12],[13,16,14,17],[36,18,1,17],[19,25,20,24],[27,21,28,20],[21,29,22,28],[29,23,30,22],[23,31,24,30]]
K=snappy.Link(PD); E=K.exterior()
def tryp(label,f):
    try: print(label, f())
    except Exception as e: print(label,'ERR',type(e).__name__,str(e)[:120])
tryp('signature',K.signature)
tryp('determinant',K.determinant)
tryp('seifert_matrix shape',lambda: K.seifert_matrix().shape)
t=time.time(); H=K.knot_floer_homology()
for k in sorted(H): 
    if k!='ranks': print('HFK',k,H[k])
print('HFK ranks',H['ranks']); print('hfk time',round(time.time()-t,2))
Z=E.copy(); Z.dehn_fill((0,1)); print('0-surgery vol',Z.volume(), Z.solution_type())
G=E.fundamental_group(); print('pi1 gens',G.generators(),'rels',len(G.relators()))
print('homology',E.homology())
S=E.symmetry_group(); print('symmetry',S, 'amphi',S.is_amphicheiral(), 'invertible', S.is_invertible_knot() if hasattr(S,'is_invertible_knot') else None, 'full',S.is_full_group())
# Alexander via Fox calculus
gens=G.generators(); rels=G.relators()
t_=sp.symbols('t')
ab={g:(1 if True else 0) for g in gens}
# abelianization map: each generator -> t^{e}, compute exponents from peripheral meridian
H1=[]
import itertools
def phi(letter):
    g=letter.lower(); s=1 if letter.islower() else -1
    return t_**(s*ab_exp[g])
# determine exponents: abelianize relators -> solve

M=sp.zeros(len(rels),len(gens))
for i,r in enumerate(rels):
    for c in r:
        j=gens.index(c.lower()); M[i,j]+= 1 if c.islower() else -1
ns=M.nullspace(); v=ns[0]; v=v/ sp.gcd(list(v)) if len(ns)==1 else v
ab_exp={g:int(v[j]) for j,g in enumerate(gens)}
print('abelianization exps',ab_exp)
def fox(r,g):
    total=0; pref=sp.Integer(1)
    for c in r:
        if c.lower()==g:
            total+= pref if c.islower() else -pref*phi(c)
        pref=sp.expand(pref*phi(c))
    return total
J=sp.Matrix([[fox(r,g) for g in gens] for r in rels])
# delete column of a generator mapping to t^{±1}
j0=[j for j,g in enumerate(gens) if abs(ab_exp[g])==1][0]
Jm=J[:, [j for j in range(len(gens)) if j!=j0]]
if Jm.shape[0]>Jm.shape[1]: Jm=Jm[:Jm.shape[1],:]
d=sp.factor(sp.cancel(Jm.det()))
print('Fox det raw factor',d)
p=sp.Poly(sp.expand(sp.cancel(d*t_**40)),t_); c=p.all_coeffs()
while c and c[-1]==0: c.pop()
p=sp.Poly(c,t_); 
if p.LC()<0: p=-p
print('Alexander (normalized up to ±t^k):',p.as_expr()); print('factor:',sp.factor(p.as_expr()))
print('Delta(1)=',p.eval(1),' Delta(-1)=',p.eval(-1))
V=sp.Matrix(K.seifert_matrix()); print('Seifert matrix size',V.shape)
A=sp.expand((V - t_*V.T).det()); print('det(V - tV^T) factor:',sp.factor(A))
S=V+V.T; ev=S.eigenvals(multiple=True) if S.shape[0]<=12 else None
import mpmath
Sn=mpmath.matrix([[float(x) for x in S.row(i)] for i in range(S.rows)])
E_,_=mpmath.eig(Sn); evs=[mpmath.re(e) for e in E_]
print('signature',sum(1 for e in evs if e>1e-9)-sum(1 for e in evs if e<-1e-9),'det |Delta(-1)|',abs(S.det()))
# Levine-Tristram signatures at a few roots of unity
import cmath
for k in range(1,12):
    w=cmath.exp(2j*cmath.pi*k/24)
    Mw=(1-w)*V+(1-w.conjugate())*V.T
    Mm=mpmath.matrix([[complex(Mw[i,j]) for j in range(Mw.cols)] for i in range(Mw.rows)])
    e,_=mpmath.eighe(Mm) if hasattr(mpmath,'eighe') else mpmath.eig(Mm)
    s=sum(1 for x in e if mpmath.re(x)>1e-7)-sum(1 for x in e if mpmath.re(x)<-1e-7)
    print(f'LT sigma at e^(2pi i {k}/24): {s}')
