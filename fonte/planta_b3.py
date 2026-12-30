"""Estudo 03: planta B com a frente ao norte (13 graus a leste, medido no print, a conferir). Fonte unica da planta e do 3D."""
import copy,json
from planta_b2 import *
B3=copy.deepcopy(B2)
RUMO_FRENTE=13.2          # azimute para onde a frente olha
def tr(k,a,b): assert B3[k].count(a)==1,(k,a); B3[k][B3[k].index(a)]=b
OP_ALTA=(16.8,16,16.95,17.5,'j')        # janela da suite a oeste: vira faixa alta, por causa do sol da tarde
# banheiros completos: box, vaso e pia; cozinha com geladeira, fogao e cuba
for m in((5.05,17.4,5.55,18,'a'),(10.95,17.6,11.45,18.2,'a'),(5.2,13.1,5.7,13.6,'a'),(1.65,9.6,2.25,12.8,'t')): B3['mov'].remove(m)
B3['mov']+=[(5.02,17.0,5.47,17.65,'pia'),(5.02,17.95,5.62,18.33,'vaso'),(10.02,16.4,10.47,17.15,'pia'),(10.02,17.75,10.62,18.13,'vaso'),
 (5.17,13.03,5.57,13.45,'pia'),(5.17,13.57,5.75,13.95,'vaso'),(1.65,9.75,2.25,12.05,'t'),(1.67,12.1,2.35,12.8,'gel')]
# revisão 05: sofá mais perto da frente, mesa solta (0,94 m até o sofá), bancada com torre, fogão, cuba e geladeira; janela da cozinha e porta do quarto 2 ajustadas
for m in((2.1,5.2,4.2,5.5,'m'),(2.0,7.2,4.3,8.1,'m'),(4.5,8.4,5.4,10.2,'m'),(1.65,8.4,2.25,9.6,'m')): B3['mov'].remove(m)
for m in[m for m in B3['mov'] if m[4] in 'tm' and 3.2<m[0]<3.5 and 9<m[1]<11 and m[2]<4.1]: B3['mov'].remove(m)
B3['mov']+=[(1.65,5.4,2.05,7.4,'m'),(3.95,5.35,4.85,7.35,'m'),(3.2,8.7,4.8,9.55,'m'),(1.65,8.35,2.25,9.15,'m'),(1.65,9.15,2.25,9.75,'m'),(3.3,10.35,3.98,11.95,'t')]
B3['ops'][[o[:4] for o in B3['ops']].index((1.5,10.4,1.65,12))]=(1.5,10.75,1.65,12.05,'j')
B3['ops'][[o[:4] for o in B3['ops']].index((6.8,16.15,7.6,16.3))]=(7.0,16.15,7.8,16.3,'d')
AL={(1.65,8.35,2.25,9.15,'m'):2.4,(1.65,9.15,2.25,9.75,'m'):2.4,(4.3,17.6,4.8,19.6,'m'):2.3,(6.7,17.7,7.2,19.6,'m'):2.3,(12.75,16.35,13.33,19.65,'m'):2.4,(1.65,5.4,2.05,7.4,'m'):.5,(14.6,15.1,16.7,15.5,'m'):.8}
TIPO={(3.95,5.35,4.85,7.35,'m'):'sofa',(3.2,8.7,4.8,9.55,'m'):'mesa',(8,7.4,8.9,9.2,'m'):'mesa',(5.05,18.8,6.45,19.65,'a'):'box',(10.05,18.8,11.45,19.65,'a'):'box',(5.2,14.05,6.1,14.85,'a'):'box',(1.7,14.1,2.9,14.85,'a'):'tanque'}
def altura(o):
    if o==OP_ALTA: return 1.6,2.1
    w=max(o[2]-o[0],o[3]-o[1]); k=o[4]
    if k=='o': return 0,2.5
    if k in'dec': return 0,2.1
    return (1.5,2.1) if w<=.81 else (.9,2.1)
PD=2.8
def solidos(poly,rooms,ops):
    """paredes = contorno menos ambientes menos vaos, em blocos (x0,y0,z0,x1,y1,z1)"""
    X=sorted({round(v,3) for v in [p[0] for p in poly]+[r[i] for r in rooms for i in(1,3)]+[o[i] for o in ops for i in(0,2)]+[6.65]})
    Y=sorted({round(v,3) for v in [p[1] for p in poly]+[r[i] for r in rooms for i in(2,4)]+[o[i] for o in ops for i in(1,3)]})
    out=[]
    for y0,y1 in zip(Y,Y[1:]):
        run=None
        for x0,x1 in zip(X,X[1:]):
            x,y=(x0+x1)/2,(y0+y1)/2; k=None
            if dentro(poly,x,y) and not any(r[1]<x<r[3] and r[2]<y<r[4] for r in rooms):
                o=next((o for o in ops if o[0]<x<o[2] and o[1]<y<o[3]),None); a,b=altura(o) if o else (0,0); k=(a,b)
            if run and run[2]==k and abs(run[1]-x0)<1e-6 and x0!=6.65: run[1]=x1
            else:
                if run and run[2]: out.append((run[0],y0,run[1],y1,run[2]))
                run=[x0,x1,k] if k else None
        if run: out.append((run[0],y0,run[1],y1,run[2]))
    res=[]
    for x0,y0,x1,y1,(a,b) in out:
        if a==b==0: res.append([x0,y0,0,x1,y1,PD])
        else:
            if a: res.append([x0,y0,0,x1,y1,a])
            res.append([x0,y0,b,x1,y1,PD])
    return res
def fase(x,y): return 1 if any(q[0]-.01<=x<=q[2]+.01 and q[1]-.01<=y<=q[3]+.01 for q in B3['f1']) else 2
def dados():
    f=lambda b:fase((b[0]+b[3])/2,(b[1]+b[4])/2)
    W_=[b+[f(b)] for b in solidos(B3['poly'],B3['rooms'],B3['ops'])]
    dop=(16.35,11.2,16.5,12.0,'e'); W_+=[b+[1] for b in solidos([(DEP[0],DEP[1]),(DEP[2],DEP[1]),(DEP[2],DEP[3]),(DEP[0],DEP[3])],[('Depósito',*DEPI,'v')],[dop])]
    O=[[*o[:4],o[4],*altura(o),fase((o[0]+o[2])/2,(o[1]+o[3])/2)] for o in B3['ops']]+[[*dop,0,2.1,1]]
    M=[]
    for m in B3['mov']:
        if m[2]-m[0]<.01 or m[3]-m[1]<.01: continue
        k=TIPO.get(m) or {'m':'movel','t':'bancada','b':'cama','a':'pia'}.get(m[4],m[4]); x,y=(m[0]+m[2])/2,(m[1]+m[3])/2
        fz=3 if k=='carro' or 7<x<10 and y<14 else fase(x,y); M.append([*m[:4],k,AL.get(m,0),fz])
    R=[[r[0],*r[1:5],r[5],fase((r[1]+r[3])/2,(r[2]+r[4])/2)] for r in B3['rooms'] if r[0]!='Circulação']+[['Circulação',1.65,15.05,6.65,16.15,'c',1],['Circulação',6.65,15.05,11.5,16.15,'c',2]]+[['Depósito',*DEPI,'v',1]]
    return dict(W=W_,O=O,M=M,R=R,poly=B3['poly'],var=B3['var'],car=B3['car'],pool=B3['pool'],pas=PAS,dep=DEP,rumo=RUMO_FRENTE,pd=PD)
if __name__=='__main__':
    e=confere(B3); [print('  !',x) for x in e]
    D=dados(); print({k:len(v) for k,v in D.items() if hasattr(v,'__len__')},{k:round(v,1) for k,v in res(B3).items()})
    json.dump(D,open('site/casa.json','w'),ensure_ascii=False,separators=(',',':'))
