# compara os móveis da planta com as peças de móvel do 3D
import json,sys; sys.path.insert(0,'.')
from planta_b3 import *
P=json.load(open('site/model.json'))['P']; from collections import Counter
print(Counter(p[-1] for p in P).most_common(30))
R=[]
for p in P:
    if p[0]=='b' and p[-1] in('mob1','mob2','var','pat','quin') and p[3]<2.3 and p[6]>.3: R.append((p[1],p[2],p[4],p[5]))
def inter(a,b): return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
K='F' if 'F' in B3 else [k for k in B3 if k not in 'ORW']; print(list(B3)); 
import re
G=('mob1','mob2','mobv')
def bb(p): return (p[1],p[2],p[4],p[5]) if p[0]=='b' else (p[1]-p[5],p[2]-p[5],p[1]+p[5],p[2]+p[5])
R=[bb(p) for p in P if p[0] in 'bc' and p[-1] in G]
for m in B3['mov']:
    r=m[:4]; pts=[(r[0]+(r[2]-r[0])*(i+.5)/12,r[1]+(r[3]-r[1])*(j+.5)/12) for i in range(12) for j in range(12)]
    c=sum(any(q[0]<=x<=q[2] and q[1]<=y<=q[3] for q in R) for x,y in pts)/144
    if c<.85: print('planta sem 3D',m,round(c,2))
M=[m[:4] for m in B3['mov']]
for p in P:
    if p[0]=='b' and p[-1] in G and (p[3]<1.2):
        q=bb(p); a=(q[2]-q[0])*(q[3]-q[1])
        if a>.2 and sum(inter(q,m) for m in M)/a<.8: print('3D sem planta',p)
