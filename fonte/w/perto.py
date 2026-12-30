import sys; sys.path.insert(0,'.')
import projeto as Z,math
from planta_b3 import *
print('conf',Z.conflitos(),Z.quedas())
def seg(P): return list(zip(P,P[1:]))
def dist(s,t,n=60):
    # distancia entre segmentos por programacao simples
    import itertools
    (a,b),(c,d)=s,t
    u=[b[i]-a[i] for i in range(3)]; v=[d[i]-c[i] for i in range(3)]; w=[a[i]-c[i] for i in range(3)]
    D=lambda p,q:sum(x*y for x,y in zip(p,q)); A,B,C,E,F=D(u,u),D(u,v),D(v,v),D(u,w),D(v,w); den=A*C-B*B
    cl=lambda x:max(0,min(1,x)); best=9
    cand=[]
    if den>1e-9: cand.append((cl((B*F-C*E)/den),None))
    for s0 in [c_[0] for c_ in cand]+[0,1]:
        t0=cl((s0*B+F)/C) if C>1e-9 else 0; s1=cl((t0*B-E)/A) if A>1e-9 else 0
        for q in(s0,s1):
            p1=[a[i]+u[i]*q for i in range(3)]; p2=[c[i]+v[i]*t0 for i in range(3)]; best=min(best,math.dist(p1,p2))
    return best
tp=lambda m:'e' if m[0]=='e' and m!='esg' else 'a' if m[:4]=='agua' else 's' if m in('esg','pia','chuva') else 'o'
O=set()
for i,r in enumerate(Z.RUN):
    for q in Z.RUN[i+1:]:
        if tp(r['m'])==tp(q['m']) or 'o' in(tp(r['m']),tp(q['m'])): continue
        lim=(r['dn']+q['dn'])/2000+.003
        m=min((dist(s,t),s,t) for P in r['P'] for s in seg(P) for T in q['P'] for t in seg(T))
        if m[0]<lim: O.add((r['k_'],q['k_'],round(m[0],3),m[1],m[2]))
for o in sorted(O,key=str): print(o)
