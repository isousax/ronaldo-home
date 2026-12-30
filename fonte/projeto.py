"""Ronaldo Home: estrutura, água, esgoto, chuva, energia e gás. Fonte única do 3D e do caderno. kN, m. Pré-dimensionamento (NBR 6118, 6120, 6122, 7190, 10844, 7229 e 5410)."""
import math
from planta_b3 import *
F=.15; C=2.95
# ================= PILARES (x, y, dx, dy, etapa)
_p1=[(1.53,5,.14,.3),(4.75,5,.3,.14),(6.86,5,.14,.3),(6.86,6.28,.14,.3),(1.53,8.9,.14,.3),(6.86,10.02,.14,.3),(1.53,12.78,.14,.3),(3.6,12.86,.3,.14),(6.86,12.78,.14,.3),(1.53,14.75,.14,.3),(3.6,14.9,.3,.14),(6.7,14.9,.3,.14),(1.53,16.05,.14,.3),(4.85,16.15,.3,.14),(6.35,16.15,.3,.14),(1.53,19.55,.14,.3),(4.7,19.71,.3,.14),(6.5,19.55,.14,.3)]
_p2=[(7.02,14.9,.3,.14),(9.85,14.9,.3,.14),(13.3,14.9,.3,.14),(16.65,14.9,.3,.14),(6.67,16.15,.3,.14),(9.85,16.15,.14,.3),(13.3,17.52,.14,.3),(16.8,17.52,.14,.3),(6.67,19.71,.3,.14),(9.8,19.71,.3,.14),(13.3,19.71,.3,.14),(16.65,19.71,.3,.14)]
_pd=[(16.35,10.5,.14,.3),(19.86,10.5,.14,.3),(16.35,12.35,.14,.3),(19.86,12.35,.14,.3),(17.95,15.16,.3,.14),(19.86,15.0,.14,.3),(17.95,12.51,.3,.14)]
PIL={f'P{i+1}':(*p,1) for i,p in enumerate(_p1)}; PIL.update({f'P{i+19}':(*p,2) for i,p in enumerate(_p2)}); PIL.update({f'D{i+1}':(*p,1) for i,p in enumerate(_pd)})
# pontos que têm sapata e pé até o baldrame, mas em cima a parede segue inteira: outra parede já trava ali (revisão 06)
SOBE_NAO={'P8','P11','P14','P17','P24','P25','P26','P28','D7'}
PILS={k:p for k,p in PIL.items() if k not in SOBE_NAO}
rot=lambda k:'A'+k[1:] if k in SOBE_NAO and k[0]=='P' else k
cen=lambda p:(p[0]+p[2]/2,p[1]+p[3]/2)
# baldrames: (nome, eixo, face de fora ou da esquerda, começo, fim, etapa, carga em cima kN/m)
W0=7.2+1.1                      # parede de 3,10 m com reboco e o próprio baldrame
BAL=[('B1','y',1.525,5,19.85,1,W0+1.7),('B2','y',6.85,5,15.05,1,W0+2.6),('B3','x',5,1.5,7,1,W0+.6),('B4','x',12.85,1.5,7,1,W0+1),('B5','x',14.9,1.5,7,1,W0+1),('B6','x',16.15,1.5,6.65,1,W0+1),('B7','x',19.7,1.5,6.65,1,W0+.6),('B8','y',6.5,16.15,19.85,1,W0+1),('B9','y',4.85,16.15,19.85,1,W0+1),('B10','y',3.75,12.85,15.05,1,W0),('B11','y',5.0,12.85,15.05,1,W0),
('B12','x',14.9,7.02,16.95,2,W0+.9),('B13','x',16.15,6.67,10,2,W0+1.2),('B14','x',19.7,6.67,16.95,2,W0+.9),('B15','y',9.85,14.9,19.85,2,W0+1),('B16','y',13.3,14.9,19.85,2,W0+1),('B17','x',17.6,13.3,16.95,2,W0+.6),('B18','y',16.8,14.9,19.85,2,W0+1)]
WD=.14*13*3.9+1.6+1.1
BAL+=[('B19','x',10.5,16.35,20,1,WD),('B20','x',12.5,16.35,20,1,WD),('B21','y',16.35,10.5,12.65,1,WD),('B22','y',19.85,10.5,12.65,1,WD),('B23','x',15.15,17.95,20,1,W0+.7),('B24','y',17.95,12.5,15.3,1,W0+.7),('B25','y',19.85,12.5,15.3,1,W0+.7)]          # 23 a 25: serviço
def apoios(b):
    n,ax,c,a,e,et,w=b; o=[]
    for k,p in PIL.items():
        if p[4]!=et or (k[0]=='D')!=(int(n[1:])>18): continue
        u0,u1,v0,v1=(p[0],p[0]+p[2],p[1],p[1]+p[3]) if ax=='x' else (p[1],p[1]+p[3],p[0],p[0]+p[2])
        if v0<c+.15 and v1>c and u1>a-.02 and u0<e+.02: o.append(((u0+u1)/2,k))
    return sorted(o)
R={k:.14*.3*25*3.9 for k in PIL}; fcd=25e3/1.4; fyd=500e3/1.15
def aco(Md,b,h,cob=.05):
    d=h-cob; k=Md/(b*d*d*fcd); assert k<.25,(Md,b,h,k); x=1.25*(1-math.sqrt(1-2*k)); return max(Md/((1-.4*x)*d*fyd)*1e4,.0015*b*h*1e4)
FOLGA=1.00                                                  # folga extra do baldrame e da sapata: 1,00 por escolha da família. A auditoria sugeria 1,15
BAR=[('2 de 10',1.57),('3 de 10',2.36),('3 de 12,5',3.68),('4 de 12,5',4.91)]
VAO={}
def distr(b):
    n,ax,c,a,e,et,w=b; q=apoios(b); g=[]
    if len(q)<2:                                            # B11: apoia nos baldrames B4 e B5
        L=e-a; g=[L]; fr=[(k,w*L/4) for k in('P8','P9','P11','P12')]
        for k,v in fr: R[k]+=v
    else:
        for (u,i),(v,j) in zip(q,q[1:]): g.append(v-u); R[i]+=w*(v-u)/2; R[j]+=w*(v-u)/2
        R[q[0][1]]+=w*max(0,q[0][0]-a); R[q[-1][1]]+=w*max(0,e-q[-1][0])
    L=max(g); M=w*L*L/8; As=aco(1.4*M,.15,.30); fer=next(t for t,s in BAR if s>=FOLGA*As); Vd=1.4*w*L/2; assert Vd<.27*.9*fcd*.15*.25*.5
    VAO[n]=dict(L=L,M=M,As=As,fer=fer,comp=e-a)
for b in BAL:
    try: distr(b)
    except AssertionError as e: print(b,apoios(b)); raise
# caixa-d'água de 2.000 L em cima do depósito, em lajinha de 12 cm
LJ=(16.35,10.5,20,12.65); QCX=20.6+(3.65*2.15)*(.12*25+1.0+1.0)
for k in('D1','D2','D3','D4'): R[k]+=QCX/4+.14*.3*25*1.0
_q=20.6/(math.pi*.785**2)+.12*25+1; ML=1.4*_q*2.0**2/8; ASL=ML/(.9*.09*fyd)*1e4; assert ASL<=.503/.15,ASL          # ferro de 8 a cada 15
SP_=100.; SP15=150.                                         # tensão do solo adotada: 1,0 kgf/cm2; quadro alternativo com 1,5
r5=lambda v:math.ceil(round(v*20,4))/20
def lado(N,q): return max(.6,r5(math.sqrt(1.08*FOLGA*N/q)))
SAP={}; HS=.25; PF_=.80                                      # altura da sapata e fundo abaixo da calçada
JUN={'P7':0}
for k,p in PIL.items():
    if k in('D2','D4'): continue
    x,y=cen(p); s=lado(R[k],SP_); x=min(x,20-s/2); SAP[k]=dict(p=[k],r=[x-s/2,y-s/2,x+s/2,y+s/2],N=R[k],s15=lado(R[k],SP15),e=p[4])
Nd=(R['D2']+R['D4'])*1.07; b_=r5(1.08*FOLGA*Nd/SP_/2.45); SAP['D2 e D4']=dict(p=['D2','D4'],r=[20-b_,10.35,20,12.80],N=Nd,s15=r5(1.08*FOLGA*Nd/SP15/2.45),e=1)
# sapatas que encostam uma na outra viram uma só
def funde(a,b):
    A,B=SAP.pop(a),SAP.pop(b); N=A['N']+B['N']; ca=[cen(PIL[k]) for k in A['p']+B['p']]; w=[R[k] for k in A['p']+B['p']]; gx=sum(u*c[0] for u,c in zip(w,ca))/sum(w); gy=sum(u*c[1] for u,c in zip(w,ca))/sum(w)
    dx=max(abs(c[0]-gx) for c in ca)*2+.4; dy=max(abs(c[1]-gy) for c in ca)*2+.4; ar=lambda q:1.08*FOLGA*N/q
    if dx>dy: bx=r5(max(dx,.6)); by=max(.6,r5(ar(SP_)/bx)); s15=max(.6,r5(ar(SP15)/bx)); 
    else: by=r5(max(dy,.6)); bx=max(.6,r5(ar(SP_)/by)); s15=max(.6,r5(ar(SP15)/by))
    SAP[a+' e '+b]=dict(p=A['p']+B['p'],r=[gx-bx/2,gy-by/2,gx+bx/2,gy+by/2],N=N,s15=s15,e=min(A['e'],B['e']),junta=A['e']!=B['e'],long=max(bx,by))
def pega(a,b,f=.05): return a[0]<b[2]+f and b[0]<a[2]+f and a[1]<b[3]+f and b[1]<a[3]+f
while 1:
    q=next(((a,b) for a in SAP for b in SAP if a<b and pega(SAP[a]['r'],SAP[b]['r'])),None)
    if not q: break
    funde(*sorted(q,key=lambda s:int(s.split(' ')[0][1:])))
ordem=lambda k:(k[0]=='D',int(k.split(' ')[0][1:])); SAP={f'S{i+1}':dict(v,n=k) for i,(k,v) in enumerate(sorted(SAP.items(),key=lambda t:ordem(t[0])))}
for v in SAP.values():                                      # sapata rígida: o balanço não passa de 1,5 vez a altura
    v['bal']=max((v['r'][2]-v['r'][0]-(.3 if PIL[v['p'][0]][2]>.2 else .14))/2 if len(v['p'])==1 else 0,(v['r'][3]-v['r'][1]-(.3 if PIL[v['p'][0]][3]>.2 else .14))/2 if len(v['p'])==1 else 0); assert v['bal']<=1.5*HS+.01,v
CRUZ=[(a,b) for a in SAP for b in SAP if a<b and pega(SAP[a]['r'],SAP[b]['r'],0)]      # 2a etapa encostada na 1a
# ================= CINTA (15 x 20, topo na altura do forro) em cima de todas as paredes; vigas só na porta de vidro
CIN=[(b[0].replace('B','C'),*b[1:6]) for b in BAL if not 18<int(b[0][1:])<23]
VID=dict(n='V1',r=(6.85,6.28,7.0,10.32),z=(2.25,2.75),L=3.74); _w=1.8+1.3+1.5; VID['M']=_w*3.74**2/8+2*.0; VID['As']=aco(1.4*VID['M'],.14,.50,.04); assert VID['As']<1.57
# ================= TELHADO: terças e apoios
ALTO=.20                                                     # 1a etapa sobe uma fiada: deixa 21 a 24 cm para o rufo no encontro dos dois telhados
za=lambda x:C+.16+ALTO+(x-1)*.1; zq=lambda y:C+.06+(20.35-y)*.1; T1=.07
TL1=dict(x0=1.08,xs=7.42,xq=6.90,y0=4.5,ym=15.1,y1=20.35); TL2=dict(xa=7.02,xb=6.67,x1=17.45,y0=14.48,ym=15.1,y1=20.28)      # beiradas das telhas: até 0,50 m depois da última terça
RF=.30; RQ=.25; fmd=.56*30/1.4; Ee=.56*14.5e6
def madeira(L,w,b,h,n=1):
    W=n*b*h*h/6; I=n*b*h**3/12; M=w*L*L/8; s=1.4*M/W/1e3; f=5*w*L**4/(384*Ee*I)*1e3; return dict(M=M,s=s,f=f,ok=s<fmd and f<L*1000/250)
TER1=[(1.58,4.5,20.35),(3.25,4.5,20.35),(4.92,4.5,20.35),(6.92,4.5,15.1),(6.57,15.1,20.35)]           # x, de y a y
VTR=[7.05,8.95,10.9]                                                                              # vigas de madeira na sala, de parede a parede
TER2=[14.98,16.22,18.0,19.78]                                                                      # y, de x 6,67 a 17,45
CK={'terca':madeira(2.1,(RF+RQ)*1.85,.06,.12),'viga':madeira(5.35,(RF+RQ)*1.95+.12*.25*8,.06,.25,2),'terca2':madeira(3.5,(RF+RQ)*1.8,.06,.16),'terca q1':madeira(3.55,(RF+RQ)*1.7,.06,.16)}
assert all(v['ok'] for v in CK.values()),CK
FLU={k:v['f']*(1+.8*RF/(RF+RQ)) for k,v in CK.items()}; assert FLU['viga']<5350/250,FLU                                     # flecha com a deformação lenta da madeira
HT=lambda i:TER1[i][2]                                      # (não usado no cálculo)
# altura de cada terça acima da cinta, no meio dela: (peça, altura da peça, folga até a cinta)
APO=[(f'T{i+1}',.12 if i not in(1,2) else .16,round(za(x-.03)-T1-(.12 if i not in(1,2) else .16)-C,3)) for i,(x,_,_) in enumerate(TER1)]+[(f'T{i+6}',.16 if i<3 else .04,round(zq(y+(.03 if i<3 else .05))-T1-(.16 if i<3 else .04)-C,3)) for i,y in enumerate(TER2)]
# vento: sucção de 30 m/s com fatores, telha de 0,12 kN/m2
VK=30*.95; QV=.613*VK**2/1e3; SUC=1.2*QV-.12; AMAR=SUC*1.4*1.95*1.85                                # kN em cada amarração
# ================= ÁGUA, ESGOTO E CHUVA
TQ=(2.6,2.5,.80); SU=(9.8,2.5,.75); SU2=(14.3,2.5,.75); PO=(18.0,22.3); CX=(18.17,11.57); PES=5; C_=130; VT=1000+PES*(C_*1+217); ESG=PES*C_
assert math.hypot(SU[0]-PO[0],SU[1]-PO[1])-.75-.1>15 and math.hypot(SU2[0]-PO[0],SU2[1]-PO[1])-.75-.1>15 and SU2[0]-SU[0]-1.5>=3 and math.hypot(SU[0]-7,SU[1]-5)-.75>=2.99 and TQ[1]-TQ[2]>=1.5 and 5-TQ[1]-TQ[2]>=1.5
fundura=lambda t:(ESG/(490/(t+2.5))-math.pi*.75**2)/(math.pi*1.5)       # t em minutos por cm; altura útil do sumidouro de 1,50 m
INT_=173/60; CAL1=6.5*15.85*INT_; CAL2=10.43*5.95*INT_
RUN=[]; ID={}
def run(k,n,g,m,dn,P,o,f,kk=None,mid=0):
    P=[P] if not isinstance(P[0][0],(list,tuple)) else P; P=[[tuple(round(v,3) for v in q) for q in s] for s in P]
    L=sum(math.dist(a,b) for s in P for a,b in zip(s,s[1:])); ID[k]=len(RUN); RUN.append(dict(k_=k,n=n,g=g,m=m,dn=dn,L=round(L,2),P=P,o=o,f=f,mid=mid,**({'k':kk} if kk else {})))
def liga(k,seq,o,d):
    """caminho inteiro: seq de chaves na ordem em que a água (ou o fio) anda"""
    P=[];v={};L=0;s=[]
    for q in seq:
        r=RUN[ID[q]]; T=r['P'][0]
        if P and math.dist(P[-1],T[0])>.002: P.append(T[0])
        if P: v[len(P)-1]=[r['n'],ID[q]]; P+=T[1:]
        else: P=list(T)
        s.append(ID[q])
    RUN[ID[k]]['W']=dict(o=o,d=d,P=P,v=v,L=round(sum(math.dist(a,b) for a,b in zip(P,P[1:])),2),s=s)
import paginas as PP
PG=dict(agua=PP.N['agua'],esg=PP.N['esgoto'],fossa=PP.N['tanque'],luz=PP.N['luz1'],quad=PP.N['quadro'],coz=PP.N['coz'],fora=PP.N['frente'],ar=PP.N['ar'])
A_='aguaf'
ZL=3.02                                                     # canos de água por cima do forro
ZE=3.12                                                     # conduítes, 10 cm acima da água
Tg=4.22                                                     # saída da caixa
def agua():
    f=PG['agua']
    run('rua',"Água da rua até a caixa",'inst1','aguar',25,[(15.95,.1,.7),(15.95,.1,-.36),(15.95,.3,-.36),(15.95,.3,-.27),(15.72,.3,-.27),(15.72,10.35,-.3),(16.28,10.35,-.3),(16.28,10.35,5.02),(17.45,10.35,5.02),(17.45,11.57,5.02)],'Enterrado a 30 cm',f); liga('rua',['rua'],'Rua','Caixa-d’água')
    run('desce','Água que desce da caixa','inst1',A_,50,[(17.32,11.57,Tg),(16.28,11.57+.95,Tg),(16.28,12.52,-.3)][0:0] or [(17.32,11.57,Tg),(17.32,12.45,Tg),(16.28,12.45,Tg),(16.28,12.45,-.3)],'Em pé, por fora do depósito',f)
    run('patio','Água que corre no pátio','inst1',A_,50,[(16.28,12.45,-.3),(16.28,13.7,-.3),(16.28,13.7,-.17),(16.28,14.45,-.17),(16.28,14.45,-.3),(16.28,14.6,-.3),(6.93,14.6,-.3)],'Enterrado a 30 cm',f)
    run('sobe','Água que sobe até o forro','inst1',A_,40,[(6.93,14.6,-.3),(6.93,14.12,-.3),(6.93,14.12,ZL),(6.93,14.6,ZL)],'Dentro da parede',f)
    run('forro','Água por cima do forro','inst1',A_,32,[(6.93,14.6,ZL),(5.25,14.6,ZL),(5.05,14.6,ZL)],'Por cima do forro',f)
    B=['desce','patio','sobe','forro']
    def pt(k,n,P,dn=25,b=B,g='inst1',o='Desce na parede'): run(k,n,g,A_,dn,P,o,f); liga(k,b+[k],'Caixa-d’água',n)
    z=lambda h:F+h; J=(5.05,14.6,ZL)
    pt('lz1','Chuveiro do lazer',[(6.93,14.6,ZL),(6.93,14.97,ZL),(6.0,14.97,ZL),(6.0,14.97,z(2.1)),(6.0,14.86,z(2.1))],b=B[:3])
    run('lz0','Água do vaso e da pia do lazer','inst1',A_,25,[J,(5.05,13.76,ZL),(5.05,13.76,z(.6))],'Desce na parede',f); 
    pt('lz2','Vaso do lazer',[(5.05,13.76,z(.6)),(5.05,13.76,z(.2)),(5.2,13.76,z(.2))],b=B+['lz0']); pt('lz3','Pia do lazer',[(5.05,13.76,z(.6)),(5.05,13.24,z(.6)),(5.2,13.24,z(.6))],b=B+['lz0'])
    run('oeste','Água por cima da despensa','inst1',A_,32,[J,(1.58,14.6,ZL)],'Por cima do forro',f); O=B+['oeste']; K=(1.58,14.6,ZL)
    run('serv0','Água do serviço','inst1',A_,25,[(17.32,11.57,Tg),(17.45,12.57,Tg),(18.5,12.57,Tg),(18.5,12.57,z(1.1))],'Saída própria da caixa, dentro da parede',f)
    pt('maq','Máquina de lavar',[(18.5,12.57,z(1.1)),(18.5,12.7,z(1.1))],b=['serv0']); pt('tan','Tanque',[(18.5,12.57,z(1.1)),(19.17,12.57,z(1.1)),(19.17,12.7,z(1.1))],b=['serv0'])
    run('coz0','Água da cozinha','inst1',A_,25,[K,(1.58,12.4,ZL),(1.58,12.4,z(.6))],'Desce na parede',f)
    pt('cuba','Pia da cozinha',[(1.58,12.4,z(.6)),(1.58,11.42,z(.6)),(1.72,11.42,z(.6))],b=O+['coz0']); pt('gel','Ponto da geladeira e do filtro',[(1.58,12.4,z(.6)),(1.72,12.4,z(.6))],b=O+['coz0'])
    run('norte','Água por cima do corredor','inst1',A_,32,[J,(5.05,16.22,ZL)],'Por cima do forro',f); N_=B+['norte']; Q=(5.05,16.22,ZL)
    run('bs0','Água do banheiro social','inst1',A_,25,[Q,(4.92,16.22,ZL),(4.92,17.3,ZL),(4.92,17.3,z(.6))],'Desce na parede',f)
    pt('bs1','Pia do banheiro social',[(4.92,17.3,z(.6)),(5.05,17.3,z(.6))],b=N_+['bs0']); pt('bs2','Vaso do banheiro social',[(4.92,17.3,z(.6)),(4.92,18.14,z(.6)),(4.92,18.14,z(.2)),(5.05,18.14,z(.2))],b=N_+['bs0'])
    pt('bs3','Chuveiro do banheiro social',[Q,(6.57,16.22,ZL),(6.57,19.1,ZL),(6.57,19.1,z(2.1)),(6.46,19.1,z(2.1))],b=N_)
    g='inst2'
    run('bb0','Água para a 2ª etapa',g,A_,32,[Q,(6.57,16.22,ZL),(13.41,16.22,ZL),(13.41,17.64,ZL)],'Por cima do forro',f); N2=N_+['bb0']; U=(13.41,17.64,ZL)
    run('bb4','Água do banheiro da suíte',g,A_,25,[U,(15.35,17.64,ZL),(15.35,17.64,z(.6))],'Desce na parede',f)
    pt('bb1','Pia da suíte',[(15.35,17.64,z(.6)),(15.35,17.8,z(.6))],b=N2+['bb4'],g=g); pt('bb2','Vaso da suíte',[(15.35,17.64,z(.6)),(14.5,17.64,z(.6)),(14.5,17.64,z(.2)),(14.5,17.8,z(.2))],b=N2+['bb4'],g=g)
    pt('bb3','Chuveiro da suíte',[U,(16.3,17.64,ZL),(16.3,17.64,z(2.1)),(16.3,17.8,z(2.1))],b=N2,g=g)
    pt('jd1','Torneira do pátio e da garagem',[(16.28,12.45,-.3),(16.28,10.62,-.3),(16.28,10.62,.6),(16.2,10.62,.6)],b=B[:1],o='Enterrado a 30 cm')
    pt('jd2','Torneira do jardim dos fundos',[Q,(6.28,16.22,ZL),(6.28,19.78,ZL),(6.28,19.78,.6),(6.28,19.92,.6)],b=N_)
    pt('jd3','Torneira da frente',[K,(1.58,14.6,-.22),(1.46,14.6,-.22),(1.46,4.93,-.22),(1.58,4.93,-.22),(1.58,4.93,.6)],b=O,o='Desce na parede e segue enterrado')
    pt('chu','Pia da churrasqueira',[(9.55,14.6,-.3),(9.55,14.6,-.2),(9.55,11.3,-.2),(9.55,11.3,.7)],b=B[:2],g='inst3',o='Enterrado a 20 cm, por cima do esgoto')
    run('poco','Poço até a caixa','instp','aguap',32,[(PO[0],PO[1],-.3),(17.7,PO[1],-.3),(17.7,12.75,-.3),(17.0,12.75,-.3),(17.0,12.75,5.02),(17.0,11.57,5.02),(17.4,11.57,5.02)],'Enterrado a 30 cm, deixar pronto',PG['fossa']); liga('poco',['poco'],'Poço, no futuro','Caixa-d’água')
    run('lad','Ladrão e limpeza da caixa','inst1',A_,40,[(18.75,11.57,4.93),(18.98,11.57,4.93),(18.98,12.85,4.93),(18.98,12.85,3.45)],'Por fora do depósito, com a ponta à vista',f); liga('lad',['lad'],'Caixa-d’água','Telha do serviço')
run_sol=lambda:(run('sol','Água quente, para o aquecedor solar no futuro','inst1','aguap',25,[(6.46,19.3,F+2.1),(6.57,19.3,F+2.1),(6.57,19.3,ZL),(6.3,19.3,ZL)],'Na parede, com a ponta tampada em cima do forro',PG['agua']),liga('sol',['sol'],'Chuveiro do banheiro social','Aquecedor solar, no futuro'))
VENTOSA=(6.93,14.12,ZL+.10)
CXS={}                                                      # caixas de inspeção: nome -> (x,y,fundo,texto)
RALOS={}                                                    # caixas sifonadas de 150: nome -> (x,y)
VAL=dict(l=.30,le=.20,P=[(19.65,15.5),(19.65,23.65),(.25,23.65),(.25,0)],q=.005)       # valeta da água do morro, com saída só dela
def esgoto():
    f=PG['esg']; XM=.90; Z0=-.36; z_=lambda y,x=XM:Z0-.01*((14.5-x)+(20.5-y))
    CXS.update({'CE1':(XM,20.5,z_(20.5),'Curva dos fundos'),'CE2':(XM,14.2,z_(14.2),'Banheiro do lazer e serviço'),'CE3':(XM,11.2,z_(11.2),'Cozinha, depois da caixa de gordura'),'CE4':(XM,2.5,z_(2.5),'Antes do tanque')})
    CXS['CG']=(1.2,12.05,-.45,'Caixa de gordura')
    CXS['CE6']=(5.3,20.5,z_(20.5,5.3),'Banheiro social, com a espera da suíte')
    run('e_suite','Esgoto do banheiro da suíte','inst2','esg',100,[(14.5,18.08,-.05),(14.5,18.08,-.28),(14.5,20.5,z_(20.5,14.5)),(5.3,20.5,z_(20.5,5.3))],'Embaixo do piso',f)
    run('e_social','Esgoto do banheiro social','inst1','esg',100,[(5.3,18.14,-.05),(5.3,18.14,-.30),(5.3,20.5,z_(20.5,5.3))],'Embaixo do piso',f)
    run('e_fundo','Esgoto pelo fundo','inst1','esg',100,[(5.3,20.5,z_(20.5,5.3)),(XM,20.5,z_(20.5))],'Enterrado',f)
    run('e_lat1','Esgoto pela lateral, fundo até a despensa','inst1','esg',100,[(XM,20.5,z_(20.5)),(XM,14.2,z_(14.2))],'Enterrado',f)
    run('e_lat2','Esgoto pela lateral, despensa até a cozinha','inst1','esg',100,[(XM,14.2,z_(14.2)),(XM,11.2,z_(11.2))],'Enterrado',f)
    run('e_lat3','Esgoto pela lateral, cozinha até o tanque','inst1','esg',100,[(XM,11.2,z_(11.2)),(XM,2.5,z_(2.5)),(TQ[0]-.7,2.5,z_(2.5)-.01*(TQ[0]-.7-XM))],'Enterrado',f)
    zt=z_(2.5)-.06; XD=8.5; q1=lambda L:round(zt-.01*L,3)
    CXS['CD']=(XD,2.5,q1(XD-TQ[0]-.7),'Divide entre os dois sumidouros')
    run('e_sum','Tanque até o sumidouro','inst1','esg',100,[(TQ[0]+.7,2.5,zt),(XD,2.5,q1(XD-TQ[0]-.7)),(SU[0]-.7,2.5,q1(SU[0]-TQ[0]-1.4))],'Enterrado',PG['fossa'])
    run('e_sum2','Até o segundo sumidouro','inst2','esg',100,[(XD,2.5,q1(XD-3.3)),(XD,3.7,q1(XD-2.1)),(SU2[0],3.7,q1(SU2[0]-2.1)),(SU2[0],3.2,q1(SU2[0]-1.6))],'Enterrado, na 2ª etapa',PG['fossa']); liga('e_sum2',['e_sum2'],'Caixa CD','Segundo sumidouro')
    fim=['e_lat3','e_sum']; b=dict(e_suite=['e_suite','e_fundo','e_lat1','e_lat2'],e_social=['e_social','e_fundo','e_lat1','e_lat2'],e_fundo=['e_fundo','e_lat1','e_lat2'],e_lat1=['e_lat1','e_lat2'],e_lat2=['e_lat2'],e_lat3=[],e_sum=None)
    for k,s in b.items(): liga(k,(s+fim) if s is not None else ['e_sum'],RUN[ID[k]]['n'],'Sumidouro')
    run('e_laz','Esgoto do banheiro do lazer','inst1','esg',100,[(5.45,13.76,-.05),(5.45,13.76,-.40),(1.3,13.76,-.445),(XM,14.2,z_(14.2))],'Embaixo do piso',f); liga('e_laz',['e_laz','e_lat2']+fim,'Vaso do lazer','Sumidouro')
    def pia(k,n,P,dn,s,g='inst1',mais=()): run(k,n,g,'pia',dn,[P,*mais] if mais else P,'Embaixo do piso',f); liga(k,[k]+s+fim,n,'Sumidouro')
    CXS['CE5']=(17.4,14.1,-.265,'Serviço, no pátio')
    run('e_serv','Esgoto do serviço, pelo pátio','inst1','pia',100,[(17.4,14.1,-.265),(7.2,14.1,-.367),(5.45,13.76,-.385)],'Enterrado',f); liga('e_serv',['e_serv','e_laz','e_lat2']+fim,'Caixa CE5','Sumidouro')
    RALOS.update({'Serviço':(18.95,13.9),'Banheiro do lazer':(6.0,13.6),'Banheiro social':(5.85,17.9),'Banheiro da suíte':(15.2,18.8)})
    pia('p_serv','Tanque e máquina, pelo ralo do serviço',[(18.95,12.95,F+.4),(18.95,12.95,-.12),(18.95,13.9,-.14),(18.95,13.9,-.20),(17.4,14.1,-.235)],75,['e_serv','e_laz','e_lat2'])
    run('p_coz','Pia da cozinha até a caixa de gordura','inst1','pia',50,[(1.72,11.42,F+.45),(1.58,11.42,F+.45),(1.58,11.42,-.33),(1.2,12.05,-.35)],'Desce na parede',f); run('p_gor','Caixa de gordura até o esgoto','inst1','pia',75,[(1.2,12.05,-.39),(XM,11.2,-.45)],'Enterrado',f); liga('p_coz',['p_coz','p_gor']+fim,'Pia da cozinha','Sumidouro'); liga('p_gor',['p_gor']+fim,'Caixa de gordura','Sumidouro')
    pia('p_laz','Pia do lazer, pelo ralo',[(5.37,13.24,F+.45),(5.37,13.24,-.12),(6.0,13.6,-.135),(6.0,13.6,-.19),(5.45,13.76,-.21)],50,['e_laz','e_lat2'],mais=([(6.0,14.5,.10),(6.0,14.5,-.11),(6.0,13.6,-.135)],))
    pia('p_soc','Pia do banheiro social, pelo ralo',[(5.25,17.3,F+.45),(5.25,17.3,-.12),(5.85,17.9,-.137),(5.85,17.9,-.19),(5.3,18.14,-.21)],50,['e_social','e_fundo','e_lat1','e_lat2'],mais=([(5.85,19.2,.10),(5.85,19.2,-.11),(5.85,17.9,-.137)],))
    pia('p_sui','Pia do banheiro da suíte, pelo ralo',[(15.35,18.0,F+.45),(15.35,18.0,-.12),(15.2,18.8,-.137),(15.2,18.8,-.19),(14.5,19.0,-.27)],50,['e_suite','e_fundo','e_lat1','e_lat2'],'inst2',mais=([(16.3,19.0,.10),(16.3,19.0,-.11),(15.2,18.8,-.137)],))
    run('vent','Respiro do esgoto','calh1','esg',50,[(5.3,18.6,-.29),(4.92,18.6,-.27),(4.92,18.6,za(4.92)+.35)],'Sobe na parede e sai no telhado',f); liga('vent',['vent'],'Esgoto do banheiro social','Em cima do telhado')
    run('vent2','Respiro do banheiro do lazer','calh1','esg',50,[(5.3,13.76,-.40),(5.3,14.2,-.38),(5.11,14.2,-.37),(5.11,14.2,za(5.11)+.35)],'Sobe na parede e sai no telhado',f); liga('vent2',['vent2'],'Vaso do lazer','Em cima do telhado')
    run('vent3','Respiro do banheiro da suíte','calh2','esg',50,[(14.5,18.6,-.29),(13.95,18.6,-.27),(13.95,17.71,-.26),(13.95,17.71,zq(17.71)+.35)],'Sobe na parede e sai no telhado',f); liga('vent3',['vent3'],'Vaso da suíte','Em cima do telhado')
    XP=15.4; zp=lambda y:-.15-.005*(6.7-y)
    run('c_pat','Ralo do pátio até a rua','inst1','chuva',150,[(XP,6.7,.0),(XP,6.7,-.15),(XP,-.05,zp(-.05))],'Enterrado, raso',f); liga('c_pat',['c_pat'],'Pátio da piscina','Rua')
    CXS['CP']=(XP,6.7,-.15,'Grelha do pátio'); CXS['CC']=(XP,4.35,zp(4.35),'Chuva das coberturas')
    run('c_var','Descida da calha da varanda','inst3','chuva',100,[(10.45,4.75,2.36),(9.92,4.72,2.2),(9.92,4.72,-.10),(9.92,4.35,-.102),(XP,4.35,-.13)],'Na coluna e enterrado',f); liga('c_var',['c_var','c_pat'],'Calha da varanda','Rua')
    run('c_pas','Descida da calha da passarela','inst3','chuva',75,[(15.84,4.72,2.4),(15.84,4.72,-.10),(XP,4.35,-.12)],'Na coluna e enterrado',f); liga('c_pas',['c_pas','c_pat'],'Calha da passarela','Rua')
    run('c_gar','Descida da calha da garagem','inst3','chuva',100,[(15.98,4.6,2.55),(16.12,4.62,2.4),(16.12,4.62,-.10),(XP,4.35,-.12)],'Na coluna e enterrado',f); liga('c_gar',['c_gar','c_pat'],'Calha da garagem','Rua')
    run('p_chu','Pia da churrasqueira','inst3','pia',50,[(9.6,11.05,.55),(9.6,11.05,-.22),(9.4,11.25,-.23),(9.4,14.1,-.345)],'Embaixo do piso',f); liga('p_chu',['p_chu','e_serv','e_laz','e_lat2']+fim,'Pia da churrasqueira','Sumidouro')
    # chuva: calhas, descidas e cano de 150 até a rua
    XC=.55; YC=21.05; zc=lambda x,y:-.14-.005*((16.7-x)+(21.05-y))
    CXS['CA']=(XC,.6,zc(XC,.6)-.25,'Caixa de areia da chuva')
    run('c_lat','Chuva pela lateral até a rua','inst1','chuva',150,[(XC,YC,zc(XC,YC)),(XC,-.05,zc(XC,-.05))],'Enterrado',f); liga('c_lat',['c_lat'],'Fundo do lote','Rua')
    run('c_fun','Chuva pelo fundo','inst2','chuva',150,[(16.7,YC,-.14),(XC,YC,zc(XC,YC))],'Enterrado',f); liga('c_fun',['c_fun','c_lat'],'Fundo, à direita','Rua')
    zb=za(TL1['x0'])-.17
    for k,n,y in(('c1','Descida da calha, na frente',5.35),('c2','Descida da calha, no meio',12.6),('c3','Descida da calha, atrás',19.3)):
        run(k,n,'calh1','chuva',100,[(1.0,y,zb),(1.42,y,zb-.38),(1.42,y,-.08),(XC,y,-.1)],'Por fora da parede',f); liga(k,[k,'c_lat'],n,'Rua')
    for k,n,x in(('c4','Descida do telhado dos quartos, à direita',16.7),('c5','Descida do telhado dos quartos, à esquerda',7.1)):
        run(k,n,'calh2','chuva',100,[(x,20.35,2.86),(x,19.95,2.5),(x,19.95,-.08),(x,YC,-.12)],'Por fora da parede',f); liga(k,[k,'c_fun','c_lat'],n,'Rua')
agua(); run_sol(); esgoto()
def quedas():
    """trechos quase deitados de esgoto e chuva com queda menor que a pedida"""
    o=[]
    for q in RUN:
        if q['m'] not in('esg','pia','chuva') or q['k_'][:4]=='vent': continue
        m=.005 if q['m']=='chuva' else .01 if q['dn']>=100 else .02
        for P in q['P']:
            for a,b in zip(P,P[1:]):
                d=math.dist(a[:2],b[:2])
                if d>.05 and max(a[2],b[2])<.05 and (a[2]-b[2])/d<m-.0009: o.append((q['k_'],round((a[2]-b[2])/d*100,2),m*100))
    return o
# ================= ENERGIA
CR={1:['Luz da 1ª etapa','eluz','1,5','10'],2:['Tomadas da sala, quarto 1, corredor e despensa','etom','2,5','16'],3:['Tomadas da bancada e da ilha','etom','2,5','16'],4:['Geladeira, micro-ondas, coifa e fogão','etom','2,5','16'],5:['Serviço: máquina e tomadas','etom','2,5','16'],6:['Chuveiro elétrico','echu','6','32'],7:['Ar do quarto 1','ear','2,5','16'],8:['Frente: muro, portão e interfone','efor','2,5','16'],9:['Depósito e garagem','efor','4','20'],10:['Luz da 2ª etapa','eluz','1,5','10'],11:['Tomadas da 2ª etapa','etom','2,5','16'],12:['Ar do quarto 2','ear','2,5','16'],13:['Ar da suíte','ear','2,5','16'],14:['Varanda e churrasqueira','efor','2,5','16']}
DR1,DR2=(2,3,4,5,6,7,8),(1,9,10,11,12,13,14)                    # dois DRs: se o das tomadas cai, a luz fica, e o contrário também
assert sorted(DR1+DR2)==sorted(CR)
NET=(4.95,13.45,F+2.2)                                      # central da internet: parede da passagem, encostada no banheiro do lazer
QD=(3.83,14.35,F+1.6); QT=(3.83,14.35,ZE)
NO={'Q':dict(n='Quadro de luz',p=QT,pai=None,et=1,c=set())}
def cam(a,b,so='x'):
    """anda por cima do forro e desce até o ponto"""
    P=[a]; m=(b[0],a[1],ZE) if so=='x' else (a[0],b[1],ZE)
    for q in(m,(b[0],b[1],ZE),b):
        if math.dist(P[-1],q)>.004: P.append(q)
    if y_baixa(P): P=y_baixa(P)
    return P
def y_baixa(P):
    """no fundo da 2ª etapa a telha desce: depois de y = 17,90 o conduíte passa rente ao forro"""
    o=[]; Y=17.9; zb=2.985
    for u,v in zip(P,P[1:]):
        o.append(u)
        if abs(u[2]-ZE)<.001 and abs(v[2]-ZE)<.001 and v[1]>Y and u[0]>6.7 and u[1]<Y: o+=[(u[0],Y,ZE),(u[0],Y,zb)]
    o.append(P[-1]); f=0; r=[]
    for u in o:
        if u[2]==zb: f=1
        r.append((u[0],u[1],zb) if f and abs(u[2]-ZE)<.001 else u)
    return r
def teto(k,n,x,y,pai,c,et=1,so='x'): NO[k]=dict(n=n,p=(x,y,ZE if not(et==2 and y>17.9) else 2.985),pai=pai,et=et,c={c},so=so,t='luz')
def ponto(k,n,x,y,h,pai,c,et=1,t='tom',so='x'): NO[k]=dict(n=n,p=(x,y,F+h),pai=pai,et=et,c={c},so=so,t=t)
teto('Lp','Luz da passagem',4.45,14.35,'Q',1); teto('Lz','Luz da despensa',2.7,13.95,'Q',1); teto('Ll','Luz do banheiro do lazer',6.0,13.9,'Lp',1)
teto('Lk','Luz da cozinha',3.64,11.15,'Lp',1,so='y'); teto('Lj','Luz do jantar',4.0,9.12,'Lk',1); teto('Ls','Luz da sala',3.3,6.35,'Lj',1); teto('Lc','Luz do corredor',4.45,15.6,'Lp',1); teto('L1','Luz do quarto 1',3.25,18.0,'Lc',1); teto('Lb','Luz do banheiro social',5.75,17.6,'Lc',1)
S=lambda *a,**k:ponto(*a,t='int',**k)
S('i1','Interruptor da sala, na entrada',6.8,5.24,1.1,'Ls',1); S('i2','Interruptor do jantar e da cozinha',6.4,12.8,1.1,'Lk',1); S('i3','Interruptor da despensa',2.7,12.8,1.1,'Lz',1); S('i4','Interruptor da passagem e do corredor',4.95,13.2,1.1,'Lp',1) if 0 else S('i4','Interruptor da passagem e do corredor',4.95,14.75,1.1,'Lp',1); S('i5','Interruptor do quarto 1',3.78,16.35,1.1,'L1',1); S('i8','Interruptor paralelo do quarto 1, na cama',1.7,19.15,1.0,'L1',1); S('i6','Interruptor do banheiro social',5.1,16.36,1.1,'Lb',1); S('i7','Interruptor do banheiro do lazer',6.8,14.02,1.1,'Ll',1)
ponto('a1','Luz de fora, na entrada',5.15,4.97,2.2,'Ls',1,t='are'); ponto('a2','Luz de fora, na lateral',1.47,12.25,2.2,'Lk',1,t='are'); ponto('a3','Luz de fora, nos fundos',4.95,19.88,2.2,'Lb',1,t='are',so='y')
T=ponto
T('t1','Tomadas da TV',1.7,6.4,.45,'Ls',2); T('t2','Tomada do sofá',4.4,5.2,.3,'Ls',2); T('t3','Tomada da sala, perto da porta de vidro',6.8,6.1,.3,'Ls',2); T('t4','Tomada do jantar',6.8,10.45,.3,'Lj',2)
T('t5','Tomada do corredor',3.0,16.1,.3,'Lc',2); T('t6','Cabeceira do quarto 1, lado da janela',1.7,18.95,.65,'L1',2); T('t7','Cabeceira do quarto 1, lado da porta',1.7,16.8,.65,'L1',2); T('t8','Tomada do quarto 1, na parede do armário',4.8,17.3,1.1,'L1',2); T('t9','Tomada do banheiro social',5.05,16.75,1.1,'Lb',2); T('t11','Tomada da internet, na passagem',4.95,13.75,2.2,'Lp',2); T('t10','Tomada do banheiro do lazer',5.2,13.12,1.1,'Ll',2)
T('k1','Bancada, ao lado do fogão',1.7,10.72,1.1,'Lk',3); T('k2','Bancada, ao lado da cuba',1.7,11.9,1.1,'Lk',3); T('k3','Ilha',3.37,11.8,.5,'Lk',3)
T('g1','Geladeira',1.7,12.6,1.1,'Lk',4); T('g2','Micro-ondas, na torre',1.7,9.45,1.5,'Lk',4); T('g3','Coifa',1.7,10.3,2.2,'Lk',4); T('g4','Fogão',1.7,10.15,.6,'Lk',4)
T('d_','Tomada da despensa, para freezer',3.7,13.4,1.1,'Lz',2)
T('s1','Máquina de lavar',18.35,12.7,1.1,'Q',5); NO['s1']['rota']=[QT,(3.83,14.45,ZE),(6.95,14.45,ZE),(6.95,13.93,ZE),(6.95,13.93,-.5),(7.2,13.93,-.5),(7.2,14.4,-.5),(18.35,14.4,-.5),(18.35,12.53,-.5),(18.35,12.53,F+1.1),(18.35,12.7,F+1.1)]
T('s2','Tomada do ferro de passar, no serviço',19.8,14.3,1.1,'s1',5); NO['s2']['rota']=[(18.35,12.53,F+1.1),(18.35,12.53,F+1.4),(19.8,12.53,F+1.4),(19.8,12.72,F+1.4),(19.92,12.72,F+1.4),(19.92,14.3,F+1.4),(19.92,14.3,F+1.1),(19.8,14.3,F+1.1)]
T('s3','Tomada livre, no serviço',19.8,14.95,1.1,'s2',5); NO['s3']['rota']=[(19.8,14.3,F+1.1),(19.92,14.3,F+1.1),(19.92,14.95,F+1.1),(19.8,14.95,F+1.1)]
T('ch','Chuveiro elétrico do banheiro social',5.75,19.66,2.25,'Q',6,t='chu',so='y'); T('ac1','Ar do quarto 1',2.5,16.35,2.3,'Q',7,t='ar',so='y')
# 2a etapa
teto('M1','Luz do corredor dos quartos',8.3,15.6,'Lc',10,2); teto('M2','Luz do quarto 2',8.25,18.0,'M1',10,2); teto('M6','Luz da suíte',11.65,17.4,'M1',10,2); teto('M5','Luz do closet',15.1,16.2,'M6',10,2,'y'); teto('M3','Luz do banheiro da suíte',15.1,18.7,'M6',10,2,'y')
for a in(('j1','Interruptor do quarto 2',8.02,16.36,1.1,'M2'),('j2','Interruptor do banheiro da suíte',13.5,18.77,1.1,'M3'),('j3','Interruptor do closet',13.5,16.1,1.1,'M5'),('j4','Interruptor da suíte',10.05,16.29,1.1,'M6'),('j6','Interruptor paralelo da suíte, na cama',10.05,19.05,1.0,'M6'),('j7','Interruptor paralelo do quarto 2, na cama',9.8,19.3,1.0,'M2'),('j8','Interruptor paralelo do corredor, na porta da suíte',9.68,15.1,1.1,'M1'),('j5','Interruptor do corredor dos quartos',7.4,15.1,1.1,'M1')): S(*a,10,et=2)
ponto('a4','Luz de fora, nos fundos, na suíte',13.45,19.88,2.2,'M6',10,2,t='are')
for a in(('u1','Cabeceira do quarto 2, lado da janela',9.8,19.05,.65,'M2'),('u2','Cabeceira do quarto 2, lado da porta',9.8,16.95,.65,'M2'),('u3','Tomada do quarto 2, na parede do armário',6.7,17.45,1.1,'M2'),('u4','Tomada do banheiro da suíte',14.85,17.8,1.1,'M3'),('u5','Tomada do closet',13.5,16.4,.3,'M5'),('u6','TV da suíte',13.25,16.95,1.1,'M6'),('u7','Cabeceira da suíte, lado da porta',10.05,16.7,.65,'M6'),('u8','Cabeceira da suíte, lado da janela',10.05,18.8,.65,'M6'),('u10','Tomada da suíte, embaixo da janela do pátio',12.0,15.1,.3,'M6'),('u9','Tomada do corredor dos quartos',8.0,15.1,.3,'M1')): T(*a,11,et=2)
T('ac2','Ar do quarto 2',9.35,19.66,2.3,'Q',12,2,t='ar',so='y'); T('ac3','Ar da suíte',10.5,19.66,2.3,'Q',13,2,t='ar',so='y')
# varanda
teto('V1','Luz da varanda, na mesa',8.45,8.3,'Lj',14,3); teto('V2','Luz da varanda, na churrasqueira',8.6,11.9,'V1',14,3); teto('V3','Luz da passarela',13.2,5.65,'V1',14,3,'y')
S('v1','Interruptor da varanda',7.05,6.15,1.1,'V1',14,et=3); T('v2','Tomada da varanda, na parede',7.05,12.5,.45,'V2',14,3); T('v3','Tomada da churrasqueira',9.82,11.6,1.1,'V2',14,3)
for k in('V1','V2','V3'): NO[k]['z']=2.35
filhos=lambda k:[q for q,v in NO.items() if v['pai']==k]
def soma(k):
    for q in filhos(k): NO[k]['c']|=soma(q)
    return NO[k]['c']
soma('Q')
fio=lambda c:f'{c}. {CR[c][0]}, fio de {CR[c][2]}'
def dnc(cs): return 32 if 6 in cs or len(cs)>3 else 25
def energia():
    f=PG['luz']; seq={}
    run('q0','Tubos do forro até o quadro','ele1','eali',40,[(QD[0],QD[1],QD[2]+.2),QT],'Um tubo para cada linha, lado a lado na parede',PG['quad'],mid=1)
    for k,v in NO.items():
        if k=='Q': continue
        a=NO[v['pai']]['p']; P=cam((a[0],a[1],ZE),v['p'],v['so']); cs=sorted(v['c']); proprio=[c for c in cs]; m=CR[proprio[0] if v['t']!='luz' else proprio[0]][1]
        if v.get('rota'): P=v['rota']
        if v.get('z'): P=[(q[0],q[1],ZL+.10) for q in P]
        g={1:'ele1',2:'ele2',3:'ele3'}[v['et']]; f=PG['luz'] if v['et']==1 else PP.N['luz2']; seq[k]=(seq.get(v['pai'],['q0']))+['e_'+k if 'e_'+k not in ID else 'z_'+k]; kk=seq[k][-1]
        run(kk,v['n'],g,m,dnc(cs),P,'Por cima do forro',f,'; '.join(fio(c) for c in cs)); liga(kk,seq[k],'Quadro de luz',v['n'])
        if v.get('rota'): RUN[ID[kk]]['o']='Junto do tubo do depósito, enterrado' if k=='s1' else 'Na parede'
    # entrada, da rua até o quadro
    run('med','Do medidor até o quadro','ele1','eali',50,[(8.3,.1,1.4),(8.3,.1,-.5),(8.3,.35,-.5),(7.05,.35,-.5),(7.05,4.85,-.5),(6.75,4.85,-.5),(6.75,5.07,-.5),(6.75,5.07,ZE),(6.75,14.0,ZE),(QD[0]+.08,14.0,ZE),(QD[0]+.08,14.35,ZE),(QD[0]+.08,14.35,QD[2]+.2)],'Enterrado a 50 cm e depois por cima do forro',PG['quad'],'Entrada, três fios de 16'); liga('med',['med'],'Medidor','Quadro de luz')
    b=[(QT[0],QT[1],ZE)]
    run('f0','Do quadro até a frente','elef','efor',25,b+[(3.83,12.92,ZE),(6.6,12.92,ZE),(6.6,5.07,ZE),(6.6,5.07,-.35),(6.6,4.7,-.35),(7.35,4.7,-.35),(7.35,.45,-.35)],'Por cima do forro e enterrado',f,fio(8))
    fr=(7.35,.45,-.35); run('f1','Motor do portão do carro','elef','efor',25,[fr,(16.3,.45,-.35),(16.3,.45,.45)],'Enterrado',PG['fora'],fio(8)); run('f2','Interfone no portão','elef','efor',25,[fr,(7.2,.2,-.35),(7.2,.2,1.35)],'Enterrado',PG['fora'],fio(8))
    run('f3','Luzes do muro da frente','elef','efor',25,[fr,(8.6,.45,-.35),(8.6,.2,-.35),(8.6,.2,1.55)],'Enterrado',PG['fora'],fio(8)); run('f4','Luzes do muro, à esquerda','elef','efor',25,[fr,(3.5,.45,-.35),(3.5,.2,-.35),(3.5,.2,1.55)],'Enterrado',PG['fora'],fio(8)); run('f5','Luzes do muro, à direita','elef','efor',25,[fr,(12.4,.45,-.35),(12.4,.2,-.35),(12.4,.2,1.55)],'Enterrado',PG['fora'],fio(8))
    for k,n in(('f0','Frente'),('f1','Motor do portão do carro'),('f2','Interfone no portão'),('f3','Luzes do muro da frente'),('f4','Luzes do muro, à esquerda'),('f5','Luzes do muro, à direita')): liga(k,['q0','f0']+([k] if k!='f0' else []),'Quadro de luz',n)
    run('d0','Do quadro até o depósito','ele1','efor',32,b+[(6.93,14.35,ZE),(6.93,13.97,ZE),(6.93,13.97,-.5),(7.15,13.97,-.5),(7.15,14.3,-.5),(16.1,14.3,-.5),(16.1,12.3,-.5),(16.42,12.3,-.5),(16.42,12.3,F+1.1)],'Por cima do forro e enterrado',f,fio(9))
    dp=(16.42,12.3,F+1.1); run('d1','Luz do depósito','ele1','efor',25,[dp,(16.42,12.3,ZE),(18.1,12.3,ZE),(18.1,11.6,ZE)],'Na parede',f,fio(9)); run('d2','Tomadas do depósito','ele1','efor',25,[dp,(16.42,12.3,.45),(16.56,12.3,.45),(16.56,12.57,.45),(18.4,12.57,.45),(18.4,12.45,.45)],'Na parede',f,fio(9)); run('d3','Luz e tomada da garagem','ele3','efor',25,[dp,(16.42,12.3,2.5),(16.42,10.9,2.5),(16.3,10.9,2.5),(16.3,10.45,2.5),(18.1,10.45,2.5),(18.1,7.75,2.75)],'Na parede e na cobertura',f,fio(9))
    run('d6','Luz e interruptor do serviço','ele1','efor',25,[dp,(16.42,12.3,2.72),(16.56,12.3,2.72),(16.56,12.53,2.72),(18.98,12.53,2.72),(18.98,14.0,2.72),(18.98,14.62,2.72),(18.17,14.62,2.72),(18.17,14.62,F+1.1)],'Na parede e no teto',f,fio(9))
    run('d4','Bomba do poço, no futuro','instp','evaz',32,[(16.42,12.3,.35),(16.56,12.3,.35),(16.56,12.57,.35),(16.75,12.57,.35),(16.75,12.72,.35),(16.75,12.72,-.5),(17.5,12.72,-.5),(17.5,PO[1],-.5)],'Enterrado, tubo vazio',PG['fossa'],'Vazio: bomba do poço'); run('d5','Bomba da piscina, no futuro','instp','evaz',32,[(16.2,12.2,.45),(16.2,12.2,-.5),(15.6,12.2,-.5)],'Enterrado, tubo vazio',f,'Vazio: bomba e luz da piscina')
    for k,n in(('d0','Interruptor e tomada do depósito'),('d1','Luz do depósito'),('d2','Tomadas do depósito'),('d3','Luz e tomada da garagem'),('d6','Luz e interruptor do serviço')): liga(k,['q0','d0']+([k] if k!='d0' else []),'Quadro de luz',n)
    # internet: central na passagem, no meio do L, com um tubo só para cada ponto
    r0,r1=(*NET[:2],NET[2]),(*NET[:2],ZE); net=lambda k,n,P,g='ele1',o='Por cima do forro':run(k,n,g,'evaz',25,P,o,f,'Vazio: internet' if 'Câmera' not in n else 'Vazio: câmera')
    net('n0','Internet, da rua até a central',[(5.0,.12,1.4),(5.0,.12,-.3),(5.0,4.8,-.3),(5.25,4.8,-.3),(5.25,5.07,-.3),(5.25,5.07,ZE),(5.25,NET[1],ZE),r1,r0],o='Enterrado e por cima do forro')
    net('n4','Internet da TV da sala',[r0,r1,(NET[0],6.9,ZE),(1.58,6.9,ZE),(1.58,6.9,.6),(1.68,6.9,.6)])
    net('n1','Câmera da frente',[r0,r1,(5.1,NET[1],ZE),(5.1,5.35,ZE),(6.45,5.35,ZE),(6.45,4.95,ZE),(6.45,4.95,ZE-.3)])
    net('n2','Câmera do pátio',[r0,r1,(6.45,NET[1],ZE),(6.45,14.6,ZE),(7.05,14.6,ZE),(7.05,14.6,ZE-.4)])
    net('n3','Internet do quarto 1',[r0,r1,(4.65,NET[1],ZE),(4.65,16.9,ZE),(1.58,16.9,ZE),(1.58,16.9,F+.65),(1.68,16.9,F+.65)])
    net('n5','Internet da suíte',[r0,r1,(4.8,NET[1],ZE),(4.8,15.35,ZE),(13.34,15.35,ZE),(13.34,16.9,ZE),(13.34,16.9,F+1.1),(13.27,16.9,F+1.1)],'ele2')
    for k in('d4','d5','n0','n1','n2','n3','n4','n5'): liga(k,[k],{'d4':'Depósito','d5':'Depósito','n0':'Rua'}.get(k,'Central da internet, na passagem'),RUN[ID[k]]['n'] if k!='n0' else 'Central da internet, na passagem')
energia()
for r in RUN:
    if 'W' not in r: r['mid']=1; r['W']=dict(o=r['n'],d=r['n'],P=list(r['P'][0]),v={},L=r['L'],s=[ID[r['k_']]])
# cargas: (aparelho, W na 1a etapa, W na casa completa)
CARGA=[('Lâmpadas de LED',200,350),('TV, computador e carregadores',600,1000),('Geladeira e filtro',300,300),('Micro-ondas',1400,1400),('Panela elétrica ou liquidificador',1200,1200),('Coifa e fogão',250,250),('Máquina de lavar',500,500),('Ferro de passar',1200,1200),('Chuveiro elétrico',4600,4600),('Ar-condicionado de 9.000 BTU',820,2460),('Motor do portão',350,350),('Bomba do poço',0,750),('Varanda e churrasqueira',0,400)]
KW=[sum(c[i] for c in CARGA)/1000 for i in(1,2)]
# ================= AR-CONDICIONADO: máquina de dentro (x0,x1,y0,y1), máquina de fora (caixa), cobre e dreno
ARS={'q1':dict(n='quarto 1',et=1,d=(2.1,2.9,16.31,16.51),f=(1.12,16.55,2.15,1.48,17.35,2.70),c=[(2.1,16.42,F+2.30),(1.44,16.42,F+2.30),(1.44,16.62,F+2.30)],r=[(2.1,16.48,F+2.27),(1.42,16.48,F+2.22),(1.42,16.48,.12)]),
'q2':dict(n='quarto 2',et=2,d=(8.95,9.75,19.49,19.69),f=(9.3,19.88,1.70,10.1,20.24,2.25),c=[(9.68,19.6,F+2.30),(9.68,19.93,F+2.30),(9.68,19.93,2.25)],r=[(9.60,19.6,F+2.27),(9.60,19.87,F+2.25),(9.22,19.87,F+2.24),(9.22,19.87,.12)]),
'q3':dict(n='suíte',et=2,d=(10.1,10.9,19.49,19.69),f=(10.45,19.88,1.70,11.25,20.24,2.25),c=[(10.83,19.6,F+2.30),(10.83,19.93,F+2.30),(10.83,19.93,2.25)],r=[(10.75,19.6,F+2.27),(10.75,19.87,F+2.25),(10.37,19.87,F+2.24),(10.37,19.87,.12)])}
for k,a in ARS.items():
    g=f"inst{a['et']}"; run('cu_'+k,f"Cobre do ar, {a['n']}",g,'arcu',25,a['c'],'Atravessa a parede, com isolamento',PG['ar']); run('dr_'+k,f"Dreno do ar, {a['n']}",g,'ardr',25,a['r'],'Desce por fora até o jardim',PG['ar'])
    RUN[-2]['W']=dict(o='Máquina de dentro',d='Máquina de fora',P=RUN[-2]['P'][0],v={},L=RUN[-2]['L'],s=[len(RUN)-2]); RUN[-1]['W']=dict(o='Máquina de dentro',d='Jardim',P=RUN[-1]['P'][0],v={},L=RUN[-1]['L'],s=[len(RUN)-1])
# sala: só o caminho pronto
SALA=dict(d=(1.67,1.87,7.52,8.32),f=(1.12,9.25,2.15,1.48,10.05,2.70))
run('ar4','Ar da sala, no futuro: fio','ele1','evaz',25,[(QT[0],QT[1],ZE),(3.83,8.2,ZE),(1.58,8.2,ZE),(1.58,8.2,F+2.30),(1.68,8.2,F+2.30)],'Por cima do forro, tubo vazio',PG['ar'],'Vazio: ar da sala'); liga('ar4',['ar4'],'Quadro de luz','Ar da sala, no futuro')
run('ar5','Ar da sala, no futuro: furo e dreno','inst1','ardr',25,[(1.70,8.25,F+2.27),(1.33,8.25,F+2.21),(1.33,8.25,.12)],'Deixar pronto e tampado',PG['ar']); liga('ar5',['ar5'],'Ar da sala, no futuro','Jardim')
# ================= PRESSÃO: do fundo da caixa até cada chuveiro. Perda por Fair-Whipple-Hsiao (tubo liso), com 50% a mais pelas curvas
DI={50:44.0,40:35.2,32:27.8,25:21.6}
def perda(k,Q=.30):
    h=0
    for i in RUN[ID[k]]['W']['s']: r=RUN[i]; h+=8.69e6*(Q if i!=ID[k] else .20)**1.75*DI[r['dn']]**-4.75*r['L']*1.5/9.81
    return h
PRES={k:(round(Tg-(F+2.1),2),round(perda(k),2)) for k in('lz1','bs3','bb3')}; assert all(a-b>1.0 for a,b in PRES.values()),PRES
# queda de tensão no fim de cada circuito (cobre, 220 V, ida e volta)
def queda(P,L,s): return 2*.0193*L*(P/220)/s/220*100
# gás
GAS=dict(casa=(1.06,7.0,1.48,7.62),tubo=[(1.40,7.55,.75),(1.40,7.7,.75),(1.44,10.2,.75),(1.60,10.2,.75),(1.72,10.2,.75)])
def conflitos():
    o=[]; OP=dados()['O']
    for r in RUN:
        for S_ in r['P']:
            for a,b in zip(S_,S_[1:]):
                n=max(2,int(math.dist(a,b)/.04))
                for i in range(n+1):
                    x,y,z=[a[j]+(b[j]-a[j])*i/n for j in range(3)]
                    for k,p in PILS.items():
                        if p[0]-.005<x<p[0]+p[2]+.005 and p[1]-.005<y<p[1]+p[3]+.005 and -.6<z<C: o.append((r['k_'],k))
                    for q in OP:
                        if q[0]+.01<x<q[2]-.01 and q[1]+.01<y<q[3]-.01 and q[5]+F<z<q[6]+F: o.append((r['k_'],'vao',str(q[:4])))
                    for k,v in SAP.items():
                        u=v['r']
                        if u[0]<x<u[2] and u[1]<y<u[3] and -PF_<z<-PF_+HS: o.append((r['k_'],k))
    return sorted(set(o),key=str)
FUROS=[]
for r in RUN:
    for S_ in r['P']:
        for a,b in zip(S_,S_[1:]):
            if abs(a[0]-b[0])+abs(a[1]-b[1])<.02 and min(a[2],b[2])<-.25 and max(a[2],b[2])>.05:
                for q in BAL:
                    n,ax,c,u,e=q[:5]; v,w=(a[1],a[0]) if ax=='x' else (a[0],a[1])
                    if c-.01<v<c+.16 and u<w<e: FUROS.append((n,r['n'],a[0],a[1],r['dn']))
if __name__=='__main__':
    print('conflitos',conflitos()); print('furos',FUROS)
    print('pressao',PRES); print('pilares',len(PILS),'pontos',len(PIL),'sapatas',len(SAP),'soma kN',round(sum(R.values())))
    for k,v in SAP.items(): print(k,v['n'],[round(x,2) for x in v['r']],round(v['r'][2]-v['r'][0],2),round(v['r'][3]-v['r'][1],2),'N',round(v['N']),'s15',v['s15'],'e',v['e'])
    print('cruzam',CRUZ,'quedas',quedas(),'flecha lenta',FLU['viga'],'apoios',APO); print({k:(round(v['L'],2),v['fer']) for k,v in VAO.items()}); print({k:(round(v['s'],1),round(v['f'],1)) for k,v in CK.items()},'fmd',round(fmd,1)); print('laje',round(ASL,2),'V1',round(VID['As'],2),'amarracao kN',round(AMAR,2),'tanque',VT,'chuva',round(CAL1),round(CAL2),'fossa',[round(fundura(t),2) for t in(2,4,6,8)],'kW',KW,len(RUN))
