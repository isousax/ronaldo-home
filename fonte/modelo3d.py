"""Ronaldo Home: modelo do 3D, Paredes, vãos e ambientes saem de planta_b3.py.
x 0..20 da esquerda para a direita, y 0..24 da rua para o fundo, z 0 = calçada. Metros."""
import json,sys,math
from planta_b3 import *
import projeto as Z
CORES=json.load(open('base/cores-3d.json'))
P_=[];F=.15;C=F+2.8
def box(x0,y0,z0,x1,y1,z1,m,g):
    a=[min(x0,x1),min(y0,y1),min(z0,z1),max(x0,x1),max(y0,y1),max(z0,z1)]
    if min(a[3]-a[0],a[4]-a[1],a[5]-a[2])>.0009: P_.append(['b']+[round(v,3) for v in a]+[m,g])
def cyl(x,y,z0,z1,r,m,g,sx=1,sy=1): P_.append(['c',x,y,z0,z1,r,sx,sy,m,g])
def sph(x,y,z,r,m,g): P_.append(['s',x,y,z,r,m,g])
def px(x0,x1,pts,m,g): P_.append(['p',x0,x1,pts,m,g])       # perfil (y,z) esticado em x
def py(y0,y1,pts,m,g): P_.append(['q',y0,y1,pts,m,g])       # perfil (x,z) esticado em y
def folha(x,y,z,h,r,n,w,m,g): P_.append(['v',x,y,z,h,r,n,w,m,g])
E_=lambda x,y:str(fase(x,y))
# ================= TERRENO, RUA E VIZINHANÇA
box(.01,0,-.9,20,24,-.02,'terra','terr'); box(0,0,-.02,20,24,0,'grama','terr')
box(-60,-1.6,-.16,80,0,0,'calcada','terr'); box(-60,-8,-.16,80,-1.6,-.11,'estrada','terr')
box(-60,-60,-.2,80,-8,-.05,'mato','terr'); box(-60,0,-.2,0,70,-.03,'mato','terr'); box(20,0,-.2,80,70,-.03,'mato','terr'); box(0,24,-.2,20,70,-.03,'mato','terr')
def arvore(x,y,h,g,m='folha2'):
    cyl(x,y,0,h*.62,.035*h,'tronco',g)
    for dx,dy,dz,r in((0,0,.76,.21),(.13,.07,.66,.15),(-.14,-.05,.67,.155),(.02,.13,.86,.135)): sph(x+dx*h,y+dy*h,dz*h,r*h,m,g)
for i,(x,y,h) in enumerate(((24,28,7),(28,20,6.4),(26,12,6),(31,30,8),(19,30,7.2),(12,29,6.2),(6,31,7.6),(-1,29,6.6),(-7,26,7),(33,16,7),(36,24,8.4),(-9,34,8),(14,35,8.2),(24,36,8.6))): arvore(x,y,h,'arv','folha' if i%2 else 'folha2')
MA=2.2                                                     # muros: altura proposta
box(0,.15,-.02,.15,24,MA,'muro','muros'); box(19.85,.15,-.02,20,DEP[1],MA,'muro','muros'); box(19.85,LAV[3],-.02,20,24,MA,'muro','muros'); box(.15,23.85,-.02,19.85,24,MA,'muro','murof')      # muros por dentro da divisa
for a in((-.02,.17,.17,24.02),(19.83,.17,20.02,DEP[1]-.02),(19.83,LAV[3]+.02,20.02,24.02)): box(a[0],a[1],MA,a[2],a[3],MA+.05,'concreto','muros')
box(.17,23.83,MA,19.83,24.02,MA+.05,'concreto','murof')
# muro da frente: portão de pessoas na linha da porta, portão do carro na linha da garagem
g='frente'; PG=(5.25,6.45); PC=(16.45,19.7)
for a,b,z in((0,.15,-.02),(.15,.35,.12),(.35,PG[0]-.3,-.02),(PG[1]+.3,PC[0]-.3,-.02)): box(a,0,z,b,.15,MA-.2,'fach',g)
for a,b in((0,PG[0]-.3),(PG[1]+.3,PC[0]-.3)): box(a,-.02,MA-.2,b,.17,MA-.13,'concreto',g)
for x in(PG[0]-.3,PG[1],PC[0]-.3,PC[1]): box(x,0,-.1,x+.3,.30,MA,'pedra',g); box(x-.02,-.02,MA,x+.32,.32,MA+.06,'concreto',g)
for a,b in(PG,PC):
    dy=.24 if b-a>2 else 0                                  # o portão do carro corre por dentro, atrás dos pilares
    for x in(a+.01,b-.06)+((((a+b)/2-.025),) if b-a>2 else ()): box(x,.07+dy,.05,x+.05,.12+dy,2.02,'preto',g)
    for i in range(11): z=.09+i*.175; box(a,.1+dy,z,b,.15+dy,z+.12,'madeira',g)
box(13.0,.34,-.01,PC[1],.38,.03,'metal',g)               # trilho
box(7.1,-.012,1.2,7.32,0,1.42,'preto',g); box(7.13,-.02,1.33,7.29,-.012,1.36,'led',g)          # interfone
box(7.55,-.012,1.12,7.89,0,1.38,'preto',g); box(7.58,-.02,1.31,7.86,-.012,1.345,'inox',g)      # correio
for x in(1.4,3.5,8.6,10.6,12.4): box(x-.06,.15,1.5,x+.06,.24,1.72,'preto',g); box(x-.05,.16,1.495,x+.05,.235,1.5,'led',g)
box(PG[0],.15,-.01,PG[1],5,.02,'paver','cam'); box(PC[0]-.1,.15,-.01,PC[1]+.15,5,.02,'paver','cam'); box(PG[0]-.05,4.55,0,PG[1]+.05,5,.09,'piso','cam')
def basemuro(pts,g,ga,h):
    for x0,y0,x1,y1 in pts:
        L=max(x1-x0,y1-y0); ax=x1-x0>y1-y0; n=max(1,math.ceil((L-.3)/2.6)); box(x0,y0,-.30,x1,y1,-.02,'balc',g)
        for i in range(n+1):
            t=.15+(L-.3)*i/n; x,y=(x0+t,(y0+y1)/2) if ax else ((x0+x1)/2,y0+t); cyl(x+(.055 if x<.1 else -.055 if x>19.9 else 0),y+(.055 if y<.1 else -.055 if y>23.9 else 0),-1.5,-.30,.125,'sapc',g)
            box(x-(.1 if ax else .079),y-(.079 if ax else .1),-.02,x+(.1 if ax else .079),y+(.079 if ax else .1),h,'pilc',ga)
        d=.004; box(x0-d*(not ax),y0-d*ax,h-.10,x1+d*(not ax),y1+d*ax,h,'cinc',ga)
basemuro([(0,.15,.15,24),(19.85,.15,20,DEP[1]),(19.85,LAV[3],20,24),(.15,23.85,19.85,24)],'mbr','mpil',MA)
basemuro([(0,0,PG[0],.15),(PG[1],0,PC[0],.15)],'mbrf','mbrf',MA-.2)
for a,b in((.02,1.05),(14.9,15.9)): box(a,-.004,-.74,b,.154,-.44,'balc','mbrf')          # a viga desce onde o cano da chuva passa
# valeta da água do morro, com saída só dela
for a in((19.5,15.5,19.8,23.8),(.35,23.5,19.8,23.8)): box(a[0],a[1],-.02,a[2],a[3],.012,'concreto','fost'); box(a[0]+.05,a[1]+.05,.012,a[2]-.05,a[3]-.05,.016,'agua','fost')
box(.15,-.3,-.02,.35,23.8,.012,'concreto','fost'); box(.19,-.3,.012,.31,23.75,.016,'agua','fost')
box(8.06,-.012,1.12,8.54,.12,1.7,'metal',g); box(8.12,-.018,1.4,8.48,-.012,1.62,'cristal',g); box(15.7,-.012,.35,16.2,.1,.75,'metal',g)        # medidor de energia e hidrômetro
# jardim
for x,y,r in((1.75,4.55,.3),(1.75,4.55,.29),(2.5,4.5,.38),(3.3,4.55,.3),(4.1,4.5,.36),(7.6,.6,.3),(8.4,.62,.36),(9.3,.6,.3),(10.2,.62,.34),(11.1,.6,.3)): sph(x,y,r*.75,r,'folha','jard')
arvore(18.4,18.4,2.6,'jard'); arvore(8.0,22.4,2.2,'jard','folha'); arvore(12.6,22.4,2.2,'jard')       # pequenas: raiz forte fica longe de cano, tanque e muro
for x in(11.75,12.35): folha(x,1.2,0,.8,.42,18,.07,'fescura','jard')
for x in(3.0,4.6,8.6,10.4): folha(x,21.4,0,.8,.42,18,.07,'fescura','jard')
for x in(18.3,19.2): folha(x,20.6,0,.95,.45,20,.08,'folha','jard')
# ================= CASA: base, paredes, forro, pisos
for e,(x0,y0,x1,y1) in(('1',(1.5,5,7,14.9)),('1',(1.5,14.9,6.65,19.85)),('2',(6.65,14.9,16.95,19.85))): box(x0+.005,y0+.005,-.02,x1-.005,y1-.005,F-.01,'base','base'+e)
box(DEP[0]+.005,DEP[1]+.005,-.02,19.995,DEP[3]-.005,F-.01,'base','base1'); box(LAV[0]+.005,LAV[1],-.02,19.995,LAV[3]-.005,F-.01,'base','base1'); box(16.98,12.7,-.02,17.95,15.3,.02,'paver','base1')
CHV={'Sala, jantar e cozinha':'sala','Serviço':'serv','Despensa':'serv','Circ.':'circ','Banho externo':'be','Circulação':'circ','Quarto 1':'q1','Banho social':'bs','Quarto 2':'q2','Banho suíte':'bb','Suíte':'sui','Closet':'clo','Depósito':'dep'}
NOME=NOMES
OBS={'Sala, jantar e cozinha':'Ambiente aberto. A porta de vidro de 3,40 m abre para a varanda.','Serviço':'Tanque, máquina e bancada para passar roupa. Porta só para o pátio.','Despensa':'Prateleiras no fundo e tomada para freezer. Porta para a cozinha.','Banho externo':'Porta só para a varanda. Serve o lazer sem passar por dentro da casa.',
 'Closet':'Armário de 3,30 m na parede inteira. Porta para o quarto.','Suíte':'Banheiro e closet têm cada um a sua porta. Uma janela para o pátio e outra para o fundo.','Depósito':'Encostado na divisa, com porta para o pátio.'}
Dd=dados(); ROOMS=[]; RC=[]
IDS=list(dict.fromkeys(CHV.values()))
for n,x0,y0,x1,y1,k,f in Dd['R']:
    m=PISOS[n][0]; box(x0-.03,y0-.03,F-.01,x1+.03,y1+.03,F,m,f'piso{f}'); n in('Depósito','Serviço') or box(x0-.03,y0-.03,C-.03,x1+.03,y1+.03,C,'laje',f'forro{f}'); RC.append([x0,y0,x1,y1,IDS.index(CHV[n])])
for n,x0,y0,x1,y1,k in B3['rooms']+[('Depósito',*DEPI,'v'),('Serviço',*LAVI,'v')]:
    ROOMS.append(dict(n=NOME.get(n,n),lv=0,r=[x0,y0,x1,y1],p=PISOS[n][1][0].upper()+PISOS[n][1][1:],o=OBS.get(n,''),h={'Depósito':'3,83 m','Serviço':'de 2,87 a 3,13 m'}.get(n,'2,80 m'),e=fase((x0+x1)/2,(y0+y1)/2) if n not in('Depósito','Serviço') else 1))
for x0,y0,z0,x1,y1,z1,f in Dd['W']:
    m='pedraclara' if y1<=5.16 and x1<=7.01 else 'branco'; box(x0,y0,z0+(F if z0 else 0),x1,y1,z1+F,m,f'par{f}')
box(6.5,15.05,F,6.65,16.15,C,'branco','prov')              # parede provisória enquanto só existe a 1ª etapa
# ================= PORTAS E JANELAS
DB=ABRE
for x0,y0,x1,y1,k,a,b,f in Dd['O']:
    g=f'esq{f}'; ax='x' if x1-x0>y1-y0 else 'y'; p,q,c=(x0,x1,y0) if ax=='x' else (y0,y1,x0); a+=F; b+=F
    def bx(s,t,u,v,m,o,w):
        if ax=='x': box(s,c+o,u,t,c+o+w,v,m,g)
        else: box(c+o,s,u,c+o+w,t,v,m,g)
    if k in'jc':
        bx(p,q,a,b,'vidro',.065,.02); n=max(1,round((q-p)/(1.0 if k=='c' else .95)))
        for i in range(n+1): s=p+(q-p-.05)*i/n; bx(s,s+.05,a,b,'preto',.045,.06)
        bx(p,q,a,a+.05,'preto',.045,.06); bx(p,q,b-.05,b,'preto',.045,.06)
        if k=='j':                                          # pingadeira do lado de fora
            s=-.03 if (ax=='x' and y0<6) or (ax=='y' and x0<2) or (ax=='x' and y0<15) else .11; bx(p-.03,q+.03,a-.04,a,'concreto',s,.07)
    if k=='e':
        bx(p,q,a,b,'porta',.05,.05); s=q-.12 if y0<6 else p+.08
        for o in(.02,.10): bx(s,s+.03,a+.85,a+1.25,'inox',o,.03)
        for s in(p,q-.04): bx(s,s+.04,a,b,'preto',.03,.09)
        bx(p,q,b-.04,b,'preto',.03,.09)
    if k=='d':
        h,l=DB[(x0,y0)]; w=q-p; hg=p if h=='a' else q-.04; u0=c+.15 if l=='+' else c-w
        if ax=='x': box(hg,u0,F,hg+.04,u0+w,b,'porta',g); box(hg-.012,u0+w-.12,F+1,hg+.052,u0+w-.05,F+1.03,'inox',g)
        else: box(u0,hg,F,u0+w,hg+.04,b,'porta',g); yy=u0+w-.12 if l=='+' else u0+.05; box(yy,hg-.012,F+1,yy+.07,hg+.052,F+1.03,'inox',g)
        for s in(p,q-.025): bx(s,s+.025,F,b,'porta',-.01,.17)
        bx(p,q,b-.025,b,'porta',-.01,.17)
# painel de correr da passagem, aberto, do lado da sala
box(3.88,12.79,F+2.12,6.2,12.835,F+2.18,'preto','esq1'); box(5.03,12.80,F+.01,6.17,12.835,F+2.13,'porta','esq1'); box(5.1,12.775,F+.9,5.13,12.80,F+1.25,'inox','esq1')
# ================= TELHADO COM BEIRAL: cada braço com uma água, caindo para fora do L
za,zq,T1=Z.za,Z.zq,Z.T1; A_=Z.TL1; B_=Z.TL2; X0,XS,XQ,Y0,YM,Y1=(A_[k] for k in('x0','xs','xq','y0','ym','y1'))
g='tb1'; W_=lambda x:za(x)-T1
for y0,y1,xf in((Y0,YM,XS),(YM,Y1,XQ)): py(y0,y1,[[X0,W_(X0)],[X0,za(X0)],[xf,za(xf)],[xf,W_(xf)]],'telhax',g)
py(5,5.15,[[1.5,C],[7,C],[7,W_(7)],[1.5,W_(1.5)]],'pedraclara',g); py(19.7,19.85,[[1.5,C],[6.65,C],[6.65,W_(6.65)],[1.5,W_(1.5)]],'branco',g)
px(1.5,1.65,[[5.15,C],[19.7,C],[19.7,W_(1.5)],[5.15,W_(1.5)]],'branco',g); px(6.85,7,[[5.15,C],[15.05,C],[15.05,W_(6.85)],[5.15,W_(6.85)]],'branco',g); px(6.5,6.65,[[15.05,C],[19.7,C],[19.7,W_(6.5)],[15.05,W_(6.5)]],'branco',g); py(14.9,15.05,[[6.5,C],[6.85,C],[6.85,W_(6.5)],[6.5,W_(6.5)]],'branco',g)
for y0,y1,xf in((Y0-.06,Y0,XS+.04),(Y1,Y1+.06,XQ+.04)): py(y0,y1,[[X0-.04,za(X0)-.15],[X0-.04,za(X0)+.02],[xf,za(xf)+.02],[xf,za(xf)-.15]],'moldura',g)
box(XS,Y0-.06,za(XS)-.15,XS+.05,YM,za(XS)+.02,'moldura',g); box(XQ,YM,za(XQ)-.15,XQ+.05,Y1+.06,za(XQ)+.02,'moldura',g); box(X0-.14,Y0-.06,za(X0)-.17,X0-.02,Y1+.06,za(X0)-.05,'moldura',g)
zb=za(X0)-.17
for y in(5.35,12.6,19.3): box(1.40,y-.05,0,1.49,y+.05,zb-.3,'moldura',g); box(1.0,y-.05,zb-.35,1.49,y+.05,zb-.27,'moldura',g); box(.96,y-.05,zb-.35,1.05,y+.05,zb,'moldura',g)
# rufo no encontro: preso na parede da 1ª etapa, solto em cima da telha nova
g='tb2'; px(6.655,6.675,[[15.1,zq(15.1)],[15.1,zq(15.1)+.18],[19.85,zq(19.85)+.18],[19.85,zq(19.85)]],'moldura',g); px(6.655,6.88,[[15.1,zq(15.1)+.004],[15.1,zq(15.1)+.014],[20.0,zq(20.0)+.014],[20.0,zq(20.0)+.004]],'moldura',g); px(7.0,7.02,[[14.48,zq(14.48)],[14.48,zq(14.48)+.18],[15.1,zq(15.1)+.18],[15.1,zq(15.1)]],'moldura',g)
XA,XB,X1,Y2,Y3=(B_[k] for k in('xa','xb','x1','y0','y1')); px(XA,X1,[[Y2,zq(Y2)-T1],[Y2,zq(Y2)],[15.1,zq(15.1)],[15.1,zq(15.1)-T1]],'telhay',g); px(XB,X1,[[15.1,zq(15.1)-T1],[15.1,zq(15.1)],[Y3,zq(Y3)],[Y3,zq(Y3)-T1]],'telhay',g)
box(7.02,14.9,C,16.95,15.05,zq(15.05)-T1,'branco',g); box(6.67,19.7,C,16.95,19.85,zq(19.85)-T1,'branco',g)
px(16.8,16.95,[[15.05,C],[19.7,C],[19.7,zq(19.7)-T1],[15.05,zq(15.05)-T1]],'branco',g)
px(X1,X1+.05,[[Y2-.04,zq(Y2)-.15],[Y2-.04,zq(Y2)+.02],[Y3+.04,zq(Y3)+.02],[Y3+.04,zq(Y3)-.15]],'moldura',g); box(XA,Y2-.06,zq(Y2)-.15,X1+.05,Y2,zq(Y2)+.02,'moldura',g); box(XB,Y3,zq(Y3)-.17,X1+.05,Y3+.12,zq(Y3)-.05,'moldura',g)
for x in(16.7,7.1): box(x-.05,19.86,0,x+.05,19.95,2.75,'moldura',g); box(x-.05,19.86,2.67,x+.05,20.38,2.75,'moldura',g); box(x-.05,20.29,2.67,x+.05,20.38,zq(Y3)-.17,'moldura',g)
# serviço: telha apoiada na parede do depósito, caindo para o fundo
ZS=lambda y:C+.14+(15.3-y)*.1; g='tb1'
px(17.6,19.98,[[12.65,ZS(12.65)-T1],[12.65,ZS(12.65)],[15.65,ZS(15.65)],[15.65,ZS(15.65)-T1]],'telhay',g); px(17.55,17.6,[[12.65,ZS(12.65)-.15],[12.65,ZS(12.65)+.02],[15.69,ZS(15.65)+.02],[15.69,ZS(15.65)-.15]],'moldura',g); box(17.55,15.65,ZS(15.65)-.15,19.98,15.7,ZS(15.65)+.02,'moldura',g)
for a,b in((17.95,18.1),(19.85,20)): px(a,b,[[12.65,C],[15.3,C],[15.3,ZS(15.3)-T1],[12.65,ZS(12.65)-T1]],'branco',g)
box(18.1,15.15,C,19.85,15.3,ZS(15.3)-T1,'branco',g); box(17.6,13.95,ZS(14.0)-T1-.12,19.98,14.01,ZS(14.0)-T1,'madeira','tbm1')
# madeira do telhado
g='tbm1'
HB=.25; DX=[y for y in(5.075,12.925,14.975,16.225,19.775)]
for i,(x,a,b) in enumerate(Z.TER1):
    h=Z.APO[i][1]; zt=W_(x-.03); box(x-.03,a,zt-h,x+.03,b,zt,'madeira',g)
    if i in(1,2): [box(x-.03,y-.06,C,x+.03,y+.06,zt-h,'madeira2',g) for y in DX if y<16 or y>16]       # pontalete em cima de cada parede atravessada
for y in Z.VTR:
    for d in(-.065,.005): box(1.66,y+d,C,6.99,y+d+.06,C+HB,'madeira2',g); box(1.5,y+d,C,1.66,y+d+.06,C+.2,'madeira2',g)
    for i in(1,2): x=Z.TER1[i][0]; box(x-.03,y-.065,C+HB,x+.03,y+.065,W_(x-.03)-Z.APO[i][1],'madeira',g) if W_(x-.03)-Z.APO[i][1]>C+HB+.001 else None
# cinta de cima: acompanha a queda em cima da empena e corre reta embaixo da terça nas laterais
w_=.005
for y in(5,19.7): py(y-w_,y+.15+w_,[[1.5,W_(1.5)-.13],[1.5,W_(1.5)-.02],[7 if y<9 else 6.65,W_(7 if y<9 else 6.65)-.02],[7 if y<9 else 6.65,W_(7 if y<9 else 6.65)-.13]],'cinc',g)
box(1.5-w_,5,C+.03,1.65+w_,19.85,C+Z.APO[0][2],'cinc',g); z=C+Z.APO[3][2]; box(6.85-w_,5,z-.15,7+w_,15.05,z,'cinc',g); z=C+Z.APO[4][2]; box(6.5-w_,15.05,z-.15,6.65+w_,19.85,z,'cinc',g)
g='tbm2'
for i,y in enumerate(Z.TER2):
    h,hb=Z.APO[5+i][1:]; e=.03 if i<3 else .05; box(6.67,y-e,C+hb,17.45 if i<3 else 16.95,y+e,C+hb+h,'madeira',g)
    if i and i<3: [box(x-.06,y-.03,C,x+.06,y+.03,C+hb,'madeira2',g) for x in(6.75,9.925,13.375,16.875) if hb>.03]
z=C+Z.APO[5][2]; box(6.67,14.9-w_,z-.15,16.95,15.05+w_,z,'cinc',g)
# ================= ESTRUTURA
for k,p in Z.PIL.items():
    e=p[4]; x0,y0,x1,y1=p[0],p[1],p[0]+p[2],p[1]+p[3]; dp=k[0]=='D'; top=3.98 if k in('D1','D2','D3','D4') else C-.2; w=.004
    if x0<1.6: x0=1.5
    if p[2]<p[3]: x1=x0+.15 if x0<19.8 else 20; x0=x0 if x0<19.8 else 19.85; x0-=w; x1+=w
    else: y1=y0+.15 if abs(y0-19.71)>.02 else 19.85; y0=y0 if abs(y0-19.71)>.02 else 19.70; y0-=w; y1+=w
    if k in('P8','P9') and p[2]>p[3]: y0,y1=12.846,13.004
    ns=k in Z.SOBE_NAO; ns or box(x0,y0,F,x1,y1,top,'pilc',f'pil{e}'); box(x0+w,y0+w,-.55,x1-w,y1-w,F,'pilc',f'toco{e}')
    for u in(x0+.035,x1-.045):
        for v in(y0+.035,y1-.045): box(u,v,-.75,u+.01,v+.01,.09 if ns else F+.75,'ferro',f'arr{e}')
    for i in range(0 if ns else 6): z=F+.02+i*.12; [box(*q,'ferro',f'arr{e}') for q in((x0+.03,y0+.03,z,x1-.03,y0+.036,z+.006),(x0+.03,y1-.036,z,x1-.03,y1-.03,z+.006),(x0+.03,y0+.03,z,x0+.036,y1-.03,z+.006),(x1-.036,y0+.03,z,x1-.03,y1-.03,z+.006))]
for k,v in Z.SAP.items():
    a,b,c,d=v['r']; e=v['e']; box(a,b,-.8,c,d,-.55,'sapc',f'sap{e}'); box(a-.05,b-.05,-.85,c+.05 if c<20 else 20,d+.05,-.8,'mfraca',f'sap{e}')
    n=max(2,round((c-a-.1)/.20)); [box(a+.05+(c-a-.11)*i/n,b+.05,-.555,a+.06+(c-a-.11)*i/n,d-.05,-.545,'ferro',f'arr{e}') for i in range(n+1)]; n=max(2,round((d-b-.1)/.20)); [box(a+.05,b+.05+(d-b-.11)*i/n,-.553,c-.05,b+.06+(d-b-.11)*i/n,-.543,'ferro',f'arr{e}') for i in range(n+1)]
for n,ax,c,a,b,e,w in Z.BAL: box(*((a,c,-.18,b,c+.15,.12) if ax=='x' else (c,a,-.18,c+.15,b,.12)),'balc',f'bal{e}')
w=.004
for n,ax,c,a,b,e in Z.CIN: c=1.5 if c==1.525 else c; box(*((a,c-w,C-.2,b,c+.15+w,C) if ax=='x' else (c-w,a,C-.2,c+.15+w,b,C)),'cinc',f'cin{e}')
for q in((16.35,10.5,20,10.65),(16.35,12.5,20,12.65),(16.35,10.5,16.5,12.65),(19.85,10.5,20,12.65)): box(q[0]-w,q[1]-w,C-.2,min(20,q[2]+w),q[3]+w,C,'cinc','cin1'); box(q[0],q[1],C,q[2],q[3],3.98,'branco','cx1')
q=Z.VID['r']; box(q[0]-w,q[1],Z.VID['z'][0],q[2]+w,q[3],Z.VID['z'][1],'cinc','cin1')
VERGA=[]
for x0,y0,x1,y1,k,a,b,e in Dd['O']:
    ax=x1-x0>y1-y0; L=(x1-x0) if ax else (y1-y0)
    if L>3: continue
    h=.20 if L>1.5 else .10; t=max(.30,round(.2*L/.05)*.05); vb=lambda z0,z1: box(*((x0-t,y0-w,z0,x1+t,y1+w,z1) if ax else (x0-w,y0-t,z0,x1+w,y1+t,z1)),'vgc',f'vg{e}')
    vb(b+F,min(b+F+h,C-.2)); VERGA.append((L,h,t,e,a>0)); a and vb(a+F-.10,a+F)
box(16.35,10.5,3.98,20,12.65,4.10,'conc','cx1'); box(16.30,10.45,4.10,20,12.70,4.13,'cinza','cx1')
cx,cy_=Z.CX; cyl(cx,cy_,4.14,4.95,.74,'caixa','cx1'); cyl(cx,cy_,4.95,5.02,.79,'caixa','cx1'); cyl(cx,cy_,5.02,5.10,.6,'caixa','cx1'); cyl(cx,cy_,5.10,5.14,.25,'caixa','cx1')
for i,z in((1,-1.55),(2,-.86),(3,-2.45)): box(-.05,0,z-.05,20,24.05,z,'areia',f'pit{i}'); box(-.06,0,z,-.05,24.05,-.02,'areia',f'pit{i}'); box(0,24.05,z,20,24.06,-.02,'areia',f'pit{i}')
# gabarito da obra: estacas, tábuas e linhas
for q in((1.0,4.4,7.6,4.4),(1.0,4.4,1.0,20.5),(1.0,20.5,17.5,20.5),(17.5,14.3,17.5,20.5),(7.6,4.4,7.6,14.3),(7.6,14.3,17.5,14.3),(15.8,10.0,19.7,10.0),(15.8,10.0,15.8,13.2),(15.8,13.2,17.4,13.2),(17.4,13.2,17.4,15.9),(17.4,15.9,19.7,15.9)):
    L=max(abs(q[2]-q[0]),abs(q[3]-q[1])); n=max(1,round(L/1.8)); ax=q[1]==q[3]; box(q[0]-.012,q[1]-.012,.5,q[2]+.012,q[3]+.012,.62,'tabua','gab')
    for i in range(n+1): x=q[0]+(q[2]-q[0])*i/n; y=q[1]+(q[3]-q[1])*i/n; box(x-.03,y-.03,-.3,x+.03,y+.03,.64,'madeira','gab')
for n,ax,c,a,b,e,_ in Z.BAL: o=.6; c+=.07; box(*((a-o,c-.006,.6,min(b+o,19.8),c+.006,.612) if ax=='x' else (c-.006,a-o,.6,c+.006,b+o,.612)),'linha','gab')
# ================= TANQUE, SUMIDOURO, CAIXAS, POÇO, GÁS, QUADRO, PONTOS
g='fos'; x,y,rr=Z.TQ; zt=Z.RUN[Z.ID['e_sum']]['P'][0][0][2]
cyl(x,y,zt-1.55,zt+.22,rr-.02,'tanq',g); cyl(x,y,zt+.22,-.02,.32,'tanq',g); cyl(x,y,-.04,.012,.36,'concreto',g)
for (x,y,rr),g in((Z.SU,'fos'),(Z.SU2,'inst2')): cyl(x,y,zt-1.8,zt+.12,rr,'tijolo',g); cyl(x,y,zt+.12,zt+.22,rr+.08,'concreto',g); cyl(x,y,zt+.22,.012,.3,'concreto',g)
g='fos'
for n,(x,y,z,t) in Z.CXS.items(): k_=.2 if n=='CA' else .25; box(x-k_,y-k_,z-.1,x+k_,y+k_,-.03,'base',g); box(x-k_-.02,y-k_-.02,-.03,x+k_+.02,y+k_+.02,.015,'metal' if n=='CP' else 'concreto','fost')
for n,(x,y) in Z.RALOS.items(): e='2' if n=='Banheiro da suíte' else '1'; cyl(x,y,-.20,F-.01,.075,'pia','inst'+e); cyl(x,y,F,F+.004,.07,'inox','mob'+e)      # caixa sifonada e grelha
cyl(Z.TQ[0],Z.TQ[1],-.03,.014,.34,'concreto','fost'); cyl(Z.SU[0],Z.SU[1],-.03,.014,.34,'concreto','fost')
x,y=Z.PO; cyl(x,y,-2.6,.45,.10,'aguap','poco'); box(x-.35,y-.35,-.02,x+.35,y+.35,.12,'concreto','poco'); cyl(x,y,.45,.5,.13,'aguap','poco')
g='gas'; a,b,c,d=Z.GAS['casa']; box(a,b,0,c,d,.08,'concreto',g); box(a,b,.08,c,b+.05,1.0,'muro',g); box(a,d-.05,.08,c,d,1.0,'muro',g); box(a-.04,b-.04,1.0,c,d+.04,1.06,'concreto',g); [box(a,b+.05+i*.065,.1,a+.02,b+.07+i*.065,1.0,'preto',g) for i in range(9)]; box(a,b+.05,.5,a+.02,d-.05,.53,'preto',g)
cyl((a+c)/2,(b+d)/2,.09,.52,.17,'botijao',g); cyl((a+c)/2,(b+d)/2,.52,.6,.09,'botijao',g)
g='gast'; T_=Z.GAS['tubo']
for u,v in zip(T_,T_[1:]): box(min(u[0],v[0])-.009,min(u[1],v[1])-.009,min(u[2],v[2])-.009,max(u[0],v[0])+.009,max(u[1],v[1])+.009,max(u[2],v[2])+.009,'gasam',g)
x,y,z=Z.QD; box(3.892,y-.19,z-.22,3.915,y+.19,z+.22,'quadro','ele1')
box(3.898,y-.2,z-.23,3.912,y+.2,z+.23,'movel','mob1')
for k,v in Z.NO.items():
    if k=='Q': continue
    x,y,z=v['p']; e=f"ele{v['et']}"
    if v['t']=='luz': cyl(x,y,C-.04,C+.02,.07,'eluz',e)
    else: h=.055; box(x-h,y-h,z-h,x+h,y+h,z+h,{'int':'eint','tom':'etom','are':'eluz','chu':'echu','ar':'ear'}[v['t']] if min(v['c'])!=14 else 'efor',e)
for x,y,z in((16.42,12.3,F+1.1),(18.4,12.45,.45)): box(x-.055,y-.055,z-.055,x+.055,y+.055,z+.055,'efor','ele1')
for x,z in((3.5,1.55),(8.6,1.55),(12.4,1.55),(7.2,1.35),(16.3,.45)): box(x-.05,.15,z-.05,x+.05,.25,z+.05,'efor','elef')
# ar-condicionado: máquina de dentro e de fora
for k,a in Z.ARS.items():
    q=a['d']; g=f"mob{a['et']}"; box(q[0],q[2],F+2.28,q[1],q[3],F+2.56,'movel',g); f_=a['f']; box(*f_,'movel',g); fx,fy,fz=(f_[0]+f_[3])/2,(f_[1]+f_[4])/2,(f_[2]+f_[5])/2
    if k=='q1': box(f_[0]-.008,f_[1]+.12,f_[2]+.06,f_[0],f_[4]-.22,f_[5]-.06,'preto',g)
    elif k!='q1': box(f_[0]+.12,f_[4],f_[2]+.06,f_[3]-.22,f_[4]+.008,f_[5]-.06,'preto',g)
    else: box(f_[3],f_[1]+.12,f_[2]+.06,f_[3]+.008,f_[4]-.22,f_[5]-.06,'preto',g)
    [box(*((f_[0],y,f_[2]-.05,1.5,y+.05,f_[2]) if k=='q1' else (y,19.85,f_[2]-.05,y+.05,f_[4],f_[2])),'preto',g) for y in((f_[1]+.12,f_[4]-.17) if k=='q1' else (f_[0]+.12,f_[3]-.17))]
x,y,z=Z.NET; box(x,y-.16,z-.02,x+.05,y+.16,z+.12,'movel','mob1'); [box(x,y+d-.008,z+.12,x+.02,y+d+.008,z+.32,'preto','mob1') for d in(-.13,.13)]; box(x-.004,y-.02,z+.04,x,y+.02,z+.06,'led','mob1')      # roteador
x,y,z=Z.VENTOSA; box(x-.03,y-.03,z-.1,x+.03,y+.03,z+.02,'registro','inst1')
# ================= DEPÓSITO, GARAGEM, VARANDA E PASSARELA
ZG=lambda x:C-.28+(x-16.05)*.095
g='gar'; box(16.35,5,-.02,20,10.5,.04,'paver','garp'); gl=GARL
for x,y in GARC: box(x,y,0,x+gl,y+gl,ZG(x)+.05,'preto',g)
for y in(5.06,7.31,9.56): py(y,y+.1,[[16.1,ZG(16.1)+.05],[16.1,ZG(16.1)+.24],[19.95,ZG(19.95)+.24],[19.95,ZG(19.95)+.05]],'preto',g)
for x in(16.26,19.71): box(x,4.72,ZG(x)-.05,x+.1,10.30,ZG(x)+.05,'preto',g)
py(4.7,10.32,[[16.05,ZG(16.05)+.25],[16.05,ZG(16.05)+.32],[19.98,ZG(19.98)+.32],[19.98,ZG(19.98)+.25]],'telhax',g); py(4.64,4.7,[[16.0,ZG(16.05)+.1],[16.0,ZG(16.05)+.36],[19.98,ZG(19.98)+.36],[19.98,ZG(19.98)+.1]],'preto',g); box(15.92,4.60,ZG(16.05)+.12,16.05,10.32,ZG(16.05)+.24,'moldura',g); box(16.07,4.57,.0,16.17,4.67,2.45,'moldura',g)
for y in(6.4,9.1): cyl(18.1,y,ZG(18.1)+.2,ZG(18.1)+.24,.09,'led',g)
g='var'; ZV=lambda x:C-.06-(x-7)*.1
box(7,5,-.02,10.05,14.0,F-.03,'deckc',g); box(10.05,5,-.02,16.35,6.3,F-.06,'deckc',g)
for y in(5.05,8.0,11.0,13.8): box(9.85,y,F-.03,9.99,y+.14,ZV(9.9)-.2,'madeira',g)
g='vart'; box(9.85,4.75,ZV(9.9)-.24,9.99,14.25,ZV(9.9)-.08,'madeira',g)
for i in range(11): y=4.8+i*.93; py(y,y+.06,[[7,ZV(7)-.24],[7,ZV(7)-.09],[10.3,ZV(10.3)-.09],[10.3,ZV(10.3)-.24]],'madeira',g)
py(4.7,14.35,[[7,ZV(7)-.08],[7,ZV(7)-.01],[10.4,ZV(10.4)-.01],[10.4,ZV(10.4)-.08]],'telhax',g)
for q in(4.65,14.35): py(q,q+.05,[[7,ZV(7)-.2],[7,ZV(7)+.02],[10.42,ZV(10.4)+.02],[10.42,ZV(10.4)-.2]],'moldura',g)
box(10.4,4.65,ZV(10.4)-.17,10.5,14.4,ZV(10.4)-.05,'moldura',g)
g='var'
for x in(11.9,13.9,15.9):
    for y in(5.03,6.1): box(x,y,F-.06,x+.12,y+.12,2.36,'madeira',g)
g='vart'
for y in(5.03,6.1): box(10.5,y,2.36,16.0,y+.12,2.5,'madeira',g)
px(10.5,16.0,[[4.8,2.52],[4.8,2.59],[6.5,2.72],[6.5,2.65]],'telhay',g); px(10.5,16.0,[[4.74,2.42],[4.74,2.61],[4.8,2.61],[4.8,2.42]],'moldura',g)
box(10.5,4.66,2.40,16.0,4.76,2.50,'moldura',g); box(15.79,4.67,0,15.89,4.77,2.42,'moldura',g); box(9.87,4.67,0,9.97,4.77,2.2,'moldura',g); box(9.87,4.67,2.16,10.5,4.77,2.24,'moldura',g); box(10.4,4.67,2.16,10.5,4.77,ZV(10.4)-.17,'moldura',g)
g='cob'; X0,X1,Z0,Z1=10.0,16.35,F-.05,2.36; n=32; st=(X1-X0)/n; nz=11; sz=(Z1-Z0)/nz; t=.032      # cobogó da passarela
for i in range(n+1): x=min(max(X0+i*st-t/2,X0),X1-t); box(x,5.02,Z0,x+t,5.12,Z1,'cobogo',g)
for k in range(nz+1): z=min(max(Z0+k*sz-t/2,Z0),Z1-t); box(X0,5.024,z,X1,5.116,z+t,'cobogo',g)
for i in range(n):
    for k in range(nz): x=X0+(i+.5)*st; z=Z0+(k+.5)*sz; box(x-.075,5.03,z-.007,x+.075,5.11,z+.007,'cobogo',g); box(x-.007,5.031,z-sz/2+.016,x+.007,5.109,z+sz/2-.016,'cobogo',g)
# ================= PISCINA
g='pisc'; a,b,c,d=B3['pool']
for q in((a-.9,b-.7,c+.9,b),(a-.9,d,c+.9,d+.9),(a-.9,b,a,d),(c,b,c+.9,d)): box(q[0],q[1],-.02,q[2],q[3],.08,'deck',g)
for q in((a-.02,b-.02,c+.02,b+.12),(a-.02,d-.12,c+.02,d+.02),(a-.02,b+.12,a+.12,d-.12),(c-.12,b+.12,c+.02,d-.12)): box(q[0],q[1],-.02,q[2],q[3],.10,'piso',g)
box(a+.12,b+.12,-.01,c-.12,d-.12,.03,'agua',g)
for y in(8.0,10.0):
    x=15.55-.55; box(c+.2,y,.25,c+.8,y+1.8,.31,'madeira2',g); box(c+.22,y+.02,.31,c+.78,y+1.2,.37,'manta',g); px(c+.22,c+.78,[[y+1.2,.31],[y+1.2,.37],[y+1.78,.75],[y+1.78,.69]],'manta',g)
    for u in(.05,1.7):
        for v in(.22,.74): box(c+v,y+u,.08,c+v+.04,y+u+.04,.25,'preto',g)
# ================= MÓVEIS
def chair(x,y,d,m,z=F):
    box(x-.21,y-.21,z+.42,x+.21,y+.21,z+.47,'preto',m)
    if d in'lr': s=.17 if d=='r' else -.21; box(x+s,y-.21,z+.47,x+s+.04,y+.21,z+.9,'preto',m)
    else: s=.17 if d=='u' else -.21; box(x-.21,y+s,z+.47,x+.21,y+s+.04,z+.9,'preto',m)
    for a in(-.19,.16):
        for b in(-.19,.16): box(x+a,y+b,z,x+a+.03,y+b+.03,z+.42,'preto',m)
def bed(x0,y0,x1,y1,hd,m,z=F):
    box(x0,y0,z+.05,x1,y1,z+.3,'madeira2',m); box(x0+.03,y0+.03,z+.3,x1-.03,y1-.03,z+.55,'cama',m); w=y1-y0
    if hd=='l':
        box(x0-.05,y0-.05,z,x0,y1+.05,z+1.1,'madeira2',m); box(x0+.75,y0-.01,z+.32,x1+.01,y1+.01,z+.59,'manta',m)
        for k in(0,1): box(x0+.08,y0+.08+k*w/2,z+.54,x0+.5,y0+w/2-.06+k*w/2,z+.68,'branco',m)
    else:
        box(x1,y0-.05,z,x1+.05,y1+.05,z+1.1,'madeira2',m); box(x0-.01,y0-.01,z+.32,x1-.75,y1+.01,z+.59,'manta',m)
        for k in(0,1): box(x1-.5,y0+.08+k*w/2,z+.54,x1-.08,y0+w/2-.06+k*w/2,z+.68,'branco',m)
def vaso(x0,y0,x1,y1,m): box(x0,y0-.02,F,x0+.17,y1+.02,F+.75,'louca',m); box(x0+.17,y0,F,x1,y1,F+.4,'louca',m)
def pia(x0,y0,x1,y1,m,g2): box(x0,y0,F+.42,x1,y1,F+.82,'madeira2',m); box(x0,y0-.02,F+.82,x1+.02,y1+.02,F+.87,'louca',m); box(x0+.03,(y0+y1)/2-.015,F+.87,x0+.06,(y0+y1)/2+.015,F+1.05,'inox',m); box(x0-.015,y0,F+1.1,x0+.01,y1,F+1.9,'cristal',g2); box(x0-.018,y0-.02,F+1.08,x0-.008,y1+.02,F+1.92,'led',g2)
def box_(x0,y0,x1,y1,m): box(x0,y0,F,x1,y1,F+.012,'louca',m); box(x0,y0-.02,F,x1-.62,y0,F+1.95,'vidro',m); box(x0,y0-.025,F+1.93,x1,y0+.005,F+1.96,'inox',m); cyl((x0+x1)/2,y1-.25,F+2.05,F+2.08,.11,'inox',m); box((x0+x1)/2-.012,y1-.25,F+2.06,(x0+x1)/2+.012,y1,F+2.08,'inox',m)
def arm(x0,y0,x1,y1,h,m,frente,n,mt='armario'):
    box(x0,y0,F,x1,y1,F+h,mt,m)
    for i in range(1,n): y=y0+(y1-y0)*i/n; x=x1 if frente=='r' else x0-.005; box(x,y-.004,F+.06,x+.005,y+.004,F+h-.05,'preto',m)
    for i in range(n): y=y0+(y1-y0)*(i+(.88 if i%2==0 else .12))/n; x=x1 if frente=='r' else x0-.02; box(x,y-.008,F+.95,x+.02,y+.008,F+1.25,'inox',m)
m='mob1'
# sala
box(1.66,5.4,F+.15,2.05,7.4,F+.5,'madeira2',m); box(1.66,5.7,F+.85,1.71,7.1,F+1.65,'preto',m)
box(3.95,5.35,F+.08,4.85,7.35,F+.42,'sofa',m); box(4.65,5.35,F+.42,4.85,7.35,F+.82,'sofa',m); [box(3.95,y,F+.42,4.85,y+.18,F+.6,'sofa',m) for y in(5.35,7.17)]
box(2.7,5.9,F+.3,3.25,6.8,F+.36,'madeira2',m); [box(x,y,F+.012,x+.04,y+.04,F+.3,'preto',m) for x in(2.74,3.17) for y in(5.94,6.72)]
box(3.2,8.7,F+.72,4.8,9.55,F+.77,'madeira2',m); [box(x,y,F,x+.07,y+.07,F+.72,'preto',m) for x in(3.3,4.63) for y in(8.78,9.4)]
for x in(3.62,4.38): chair(x,8.5,'d',m); chair(x,9.75,'u',m)
# cozinha: despensa, torre do micro-ondas, fogão com bancada dos dois lados, cuba embaixo da janela, geladeira; ilha com 3 bancos
arm(1.66,8.35,2.25,9.15,2.4,m,'r',2,'madeira2')
box(1.66,9.15,F,2.25,9.75,F+.95,'madeira2',m); box(1.66,9.15,F+.95,1.7,9.75,F+1.95,'madeira2',m); [box(1.66,9.15,F+z,2.25,9.75,F+z+.03,'madeira2',m) for z in(.95,1.4,1.95)]; [box(1.66,y,F+.95,2.25,y+.02,F+1.95,'madeira2',m) for y in(9.15,9.73)]; box(1.66,9.15,F+1.95,2.25,9.75,F+2.4,'madeira2',m)
box(1.75,9.22,F+1.43,2.18,9.68,F+1.71,'eletro',m); box(2.18,9.25,F+1.46,2.185,9.55,F+1.68,'preto',m); box(1.8,9.28,F+.98,2.12,9.6,F+1.3,'preto',m); box(2.12,9.36,F+1.03,2.17,9.52,F+1.06,'inox',m)
box(1.66,9.75,F+.08,2.22,12.05,F+.86,'madeira2',m); box(1.66,9.75,F+.86,2.27,12.05,F+.9,'tampo',m); box(1.66,9.75,F,2.17,12.05,F+.08,'preto',m); box(1.655,9.75,F+.9,1.665,10.75,F+1.55,'porcelanato',m)
for y in(9.98,10.63,11.1,11.75): box(2.22,y-.003,F+.1,2.225,y+.003,F+.84,'preto',m)
box(2.22,10.0,F+.2,2.235,10.6,F+.8,'eletro',m); box(2.235,10.06,F+.7,2.255,10.54,F+.72,'inox',m); box(1.72,10.0,F+.9,2.2,10.6,F+.91,'preto',m); [cyl(x,y,F+.91,F+.925,.055,'metal',m) for x in(1.84,2.08) for y in(10.15,10.45)]
box(1.66,10.0,F+1.55,2.12,10.6,F+1.67,'eletro',m); box(1.68,10.2,F+1.67,1.86,10.4,C-.03,'eletro',m); [box(1.66,a,F+1.55,1.98,b,F+2.3,'madeira2',m) for a,b in((9.76,9.99),)]
box(1.78,11.15,F+.895,2.15,11.7,F+.905,'inox',m); box(1.7,11.41,F+.9,1.73,11.44,F+1.2,'inox',m); box(1.7,11.41,F+1.18,1.92,11.44,F+1.2,'inox',m)
box(1.67,12.1,F+.02,2.33,12.8,F+1.8,'eletro',m); box(2.33,12.1,F+1.18,2.335,12.8,F+1.19,'preto',m); box(2.335,12.16,F+1.25,2.355,12.18,F+1.6,'inox',m); box(1.66,12.07,F+1.9,2.25,12.83,F+2.4,'madeira2',m)
box(3.35,10.4,F+.08,3.75,11.9,F+.88,'madeira2',m); box(3.3,10.35,F+.88,3.98,11.95,F+.93,'tampo',m); box(3.4,10.45,F,3.71,11.85,F+.08,'preto',m)
for y in(10.9,11.4): box(3.345,y-.003,F+.12,3.35,y+.003,F+.86,'preto',m)
for y in(10.65,11.15,11.65): cyl(4.25,y,F+.62,F+.68,.17,'preto',m); cyl(4.25,y,F,F+.62,.022,'preto',m); cyl(4.25,y,F,F+.02,.17,'preto',m)
# serviço, despensa e banheiro do lazer
box(18.2,12.68,F,18.8,13.28,F+.88,'eletro',m); cyl(18.5,12.98,F+.88,F+.885,.2,'preto',m); box(18.88,12.68,F+.3,19.44,13.24,F+.88,'louca',m); box(18.94,12.74,F+.875,19.38,13.18,F+.885,'cinza',m); box(18.2,12.66,F+1.5,19.44,12.98,F+2.1,'madeira2',m)
box(19.4,13.6,F+.86,19.84,15.1,F+.9,'madeira2',m); box(19.42,13.6,F,19.84,13.64,F+.86,'madeira2',m); box(19.42,15.06,F,19.84,15.1,F+.86,'madeira2',m); [box(19.45,y,F+.02,19.8,y+.5,F+.42,'cama',m) for y in(13.75,14.45)]
[box(1.66,14.47,F+h,3.74,14.89,F+h+.03,'madeira2',m) for h in(.45,.95,1.4,1.85)]; [box(x,14.47,F,x+.04,14.89,F+2.1,'preto',m) for x in(1.67,2.68,3.69)]; [box(x,14.55,F+h+.03,x+.35,14.82,F+h+.03+k,q,m) for x,h,k,q in((1.8,.45,.25,'arte4'),(2.25,.95,.22,'arte2'),(2.85,.45,.3,'arte1'),(3.25,1.4,.22,'arte3'),(1.85,1.4,.2,'arte4'),(2.9,.95,.18,'fruta'))]
vaso(5.17,13.57,5.75,13.95,m); pia(5.17,13.05,5.55,13.45,m,'deco1'); box_(5.17,14.08,6.83,14.88,m)
# quarto 1 e banheiro social
bed(1.72,17.15,3.6,18.53,'l',m); arm(4.27,17.6,4.84,19.65,2.3,m,'l',2); box(1.68,18.75,F,2.08,19.15,F+.5,'madeira2',m)
vaso(5.02,17.95,5.62,18.33,m); pia(5.02,17.0,5.47,17.65,m,'deco1'); box_(5.02,18.75,6.48,19.68,m)
m='mob2'
bed(7.9,17.15,9.78,18.53,'r',m); arm(6.67,17.7,7.24,19.65,2.3,m,'r',2); box(9.43,18.85,F,9.83,19.25,F+.5,'madeira2',m)
# banheiro da suíte, com as peças na parede do closet
box(14.29,17.77,F,14.71,17.94,F+.75,'louca',m); box(14.31,17.94,F,14.69,18.37,F+.4,'louca',m)
box(14.95,17.77,F+.42,15.75,18.22,F+.82,'madeira2',m); box(14.93,17.77,F+.82,15.77,18.24,F+.87,'louca',m); box(15.335,17.8,F+.87,15.365,17.83,F+1.05,'inox',m); box(14.95,17.755,F+1.1,15.75,17.775,F+1.9,'cristal','deco2'); box(14.93,17.752,F+1.08,15.77,17.762,F+1.92,'led','deco2')
box(15.87,17.77,F,16.78,19.68,F+.012,'louca',m); box(15.86,17.77,F,15.88,18.95,F+1.95,'vidro',m); box(15.855,17.77,F+1.93,15.885,19.68,F+1.96,'inox',m); cyl(16.3,18.05,F+2.05,F+2.08,.11,'inox',m); box(16.288,17.77,F+2.06,16.312,18.05,F+2.08,'inox',m)
# closet e quarto da suíte
box(13.47,17.02,F,16.78,17.58,F+2.4,'armario',m)
for i in range(1,6): x=13.47+3.31*i/6; box(x-.004,17.015,F+.06,x+.004,17.02,F+2.35,'preto',m)
for i in range(6): x=13.47+3.31*(i+(.88 if i%2==0 else .12))/6; box(x-.008,17.0,F+.95,x+.008,17.02,F+1.25,'inox',m)
box(14.4,15.07,F,16.0,15.47,F+.9,'madeira2',m); [box(x-.003,15.47,F+.06,x+.003,15.475,F+.86,'preto',m) for x in(14.93,15.47)]
bed(10.08,16.95,12.05,18.55,'l',m); [box(10.03,y,F,10.43,y+.38,F+.5,'madeira2',m) for y in(16.48,18.64)]
box(12.98,16.2,F+.35,13.28,17.7,F+.7,'madeira2',m); box(13.25,16.3,F+1.0,13.29,17.6,F+1.73,'preto',m)
# varanda e garagem
m='mobv'; z=F-.03
box(8.0,7.4,z+.72,8.9,9.2,z+.77,'madeira2',m); [box(x,y,z,x+.08,y+.08,z+.72,'preto',m) for x in(8.08,8.74) for y in(7.5,9.02)]
for y in(7.75,8.3,8.85): chair(7.76,y,'l',m,z); chair(9.14,y,'r',m,z)
box(9.3,10.4,z,9.86,13.4,z+.86,'pedraclara',m); box(9.24,10.36,z+.86,9.92,13.44,z+.9,'tampo',m); box(9.32,12.5,z+.9,9.86,13.38,z+1.75,'branco',m); box(9.3,12.6,z+.98,9.33,13.28,z+1.5,'preto',m); box(9.42,12.75,z+1.75,9.76,13.15,z+2.3,'branco',m)
box(9.4,10.8,z+.895,9.76,11.3,z+.905,'inox',m); box(9.8,11.03,z+.9,9.83,11.06,z+1.2,'inox',m); box(9.6,11.03,z+1.18,9.83,11.06,z+1.2,'inox',m)
for y in(10.8,11.5,12.1): cyl(8.95,y,z+.62,z+.68,.17,'preto',m); cyl(8.95,y,z,z+.62,.022,'preto',m)
g='carro'; X0,X1=17.11,18.96; yb=5.45; e=.04; k_=4.6/4.2
px(X0,X1,[[yb,.3+e],[yb,.72+e],[yb+.5*k_,.86+e],[yb+3.3*k_,.92+e],[yb+4.15*k_,.78+e],[yb+4.2*k_,.3+e]],'carro',g)
px(X0+.1,X1-.1,[[yb+.35*k_,.85+e],[yb+.95*k_,1.4+e],[yb+2.35*k_,1.43+e],[yb+3.15*k_,.9+e]],'vidroesc',g); box(X0+.14,yb+1.0*k_,1.41+e,X1-.14,yb+2.3*k_,1.46+e,'carro',g)
for x in(X0-.02,X1-.17):
    for y in(yb+.8*k_,yb+3.4*k_): P_.append(['w',x,y,.32+e,.32,.19,'preto',g]); P_.append(['w',x-.005,y,.32+e,.18,.2,'inox',g])
box(X0+.1,yb-.02,.64,X0+.45,yb+.01*k_,.74,'cama',g); box(X1-.45,yb-.02,.64,X1-.1,yb+.01*k_,.74,'cama',g)
box(16.53,12.02,F,16.95,12.48,F+2,'metal','mob1'); [box(17.55,12.05,F+h,19.8,12.48,F+h+.03,'madeira2','mob1') for h in(.5,1.0,1.5,2.0)]; [box(x,12.05,F,x+.04,12.48,F+2.03,'preto','mob1') for x in(17.55,18.6,19.76)]; [box(x,12.12,F+h+.03,x+.45,12.42,F+h+.03+k,q,'mob1') for x,h,k,q in((17.7,.5,.3,'arte4'),(18.25,.5,.22,'arte2'),(18.7,1.0,.3,'arte1'),(17.7,1.5,.25,'arte3'),(19.1,1.5,.3,'arte4'))]
# ================= DECORAÇÃO
def quadro(ax,q,a,b,z0,z1,c1,c2,s,g):
    def f(u0,u1,v0,v1,z0,z1,m):
        u0,u1=sorted((u0,u1)); box(q+u0,v0,z0,q+u1,v1,z1,m,g) if ax=='x' else box(v0,q+u0,z0,v1,q+u1,z1,m,g)
    f(0,.025*s,a,b,z0,z1,'preto'); f(.025*s,.03*s,a+.02,b-.02,z0+.02,z1-.02,'arte4'); w,h=b-a,z1-z0
    f(.03*s,.033*s,a+w*.18,a+w*.62,z0+h*.16,z0+h*.58,c1); f(.033*s,.036*s,a+w*.42,a+w*.82,z0+h*.38,z0+h*.80,c2)
def cortina(ax,q,a,b,s,g,z0=F+.02,z1=F+2.35):
    for u,v in((a-.28,a+.06),(b-.06,b+.28)):
        n=5; w=(v-u)/n
        for i in range(n):
            d=.05 if i%2 else .085; u0,u1=sorted((q+.02*s,q+d*s)); box(u0,u+i*w,z0,u1,u+(i+1)*w,z1,'cortina',g) if ax=='x' else box(u+i*w,u0,z0,u+(i+1)*w,u1,z1,'cortina',g)
    u0,u1=sorted((q+.04*s,q+.06*s)); box(u0,a-.32,z1-.02,u1,b+.32,z1+.01,'preto',g) if ax=='x' else box(a-.32,u0,z1-.02,b+.32,u1,z1+.01,'preto',g)
def livros(ax,x,y,z,n,g):
    t=0
    for i in range(n):
        e=.022+.008*((i*7)%3); hh=.17+.02*((i*5)%4); m=('livro1','livro2','livro3','arte4')[(i*3)%4]
        box(x+t,y,z,x+t+e,y+.14,z+hh,m,g) if ax=='x' else box(x,y+t,z,x+.14,y+t+e,z+hh,m,g); t+=e+.002
def pend(x,y,g,z=F+1.62,r=.09): cyl(x,y,z+.2,C-.03,.004,'preto',g); cyl(x,y,z,z+.2,r,'preto',g); cyl(x,y,z-.015,z,r*.8,'led',g)
g='deco1'
box(2.2,5.35,F,4.3,7.6,F+.012,'tapete',g); box(1.655,5.25,F+.02,1.668,7.6,F+2.35,'painel',g)
livros('y',1.72,5.48,F+.5,6,g); cyl(1.85,7.2,F+.5,F+.66,.05,'louca',g)
for y,m_ in((5.57,'almof'),(6.05,'almof2'),(6.72,'almof')): box(4.45,y,F+.42,4.65,y+.42,F+.8,m_,g)
box(2.78,6.05,F+.36,3.03,6.3,F+.385,'livro2',g); box(2.8,6.07,F+.385,3.01,6.28,F+.405,'arte4',g); cyl(2.98,6.6,F+.36,F+.47,.05,'vaso',g); folha(2.98,6.6,F+.46,.16,.11,14,.03,'fclara',g)
cyl(4.0,9.12,F+.77,F+.99,.065,'louca',g); folha(4.0,9.12,F+.97,.32,.2,16,.05,'folha2',g); cyl(3.55,9.12,F+.77,F+.83,.13,'dourado',g); [cyl(3.55+a,9.12+b,F+.8,F+.87,.036,'fruta',g) for a,b in((-.05,.02),(.05,.03),(0,-.05))]
for x in(3.65,4.35): pend(x,9.12,g)
for y in(10.65,11.15,11.65): pend(3.64,y,g,F+1.72,.075)
cyl(1.98,7.95,F,F+.42,.17,'vaso',g); folha(1.98,7.95,F+.4,1.0,.4,20,.08,'folha',g)
cortina('y',5.15,2.2,4.4,1,g)
cyl(3.64,10.6,F+.93,F+.99,.13,'madeira',g); [cyl(3.64+a,10.6+b,F+.96,F+1.03,.036,'fruta',g) for a,b in((-.05,.02),(.05,.03),(0,-.05))]
box(1.8,10.72,F+.9,2.12,11.02,F+.92,'madeira2',g); box(1.72,11.76,F+.9,2.1,12.0,F+.93,'inox',g); [box(1.74+i*.05,11.78,F+.93,1.75+i*.05,11.98,F+1.09,'louca',g) for i in range(5)]
box(1.95,16.75,F,4.1,18.9,F+.01,'tapete2',g); quadro('x',1.65,17.4,18.3,F+1.45,F+2.0,'arte2','arte4',1,g); cortina('y',19.7,2.3,4.1,-1,g); cyl(1.88,18.95,F+.5,F+.52,.06,'preto',g); cyl(1.88,18.95,F+.52,F+.66,.012,'dourado',g); cyl(1.88,18.95,F+.64,F+.82,.09,'led',g)
g='deco2'
box(7.35,16.85,F,9.6,19.0,F+.01,'tapete2',g); quadro('x',9.85,17.5,18.4,F+1.45,F+2.0,'arte3','arte1',-1,g); cortina('y',19.7,7.4,9.2,-1,g); cyl(9.63,19.05,F+.5,F+.52,.06,'preto',g); cyl(9.63,19.05,F+.52,F+.66,.012,'dourado',g); cyl(9.63,19.05,F+.64,F+.82,.09,'led',g)
box(10.7,16.7,F,12.7,18.8,F+.01,'tapete2',g); cortina('y',19.7,11.4,13.0,-1,g)
for y in(16.67,18.83): cyl(10.24,y,F+.5,F+.52,.06,'preto',g); cyl(10.24,y,F+.52,F+.66,.012,'dourado',g); cyl(10.24,y,F+.64,F+.82,.09,'led',g)
for y in(17.08,17.95): box(10.62,y,F+.59,10.82,y+.45,F+.92,'almof2',g)
cyl(13.02,15.3,F,F+.42,.15,'vaso',g) if 0 else None; livros('y',13.08,16.3,F+.7,7,g); quadro('y',16.15,8.4,9.4,F+1.3,F+1.95,'arte2','arte3',-1,g)
g='decov'
cyl(8.45,8.3,F+.74,F+.92,.07,'louca',g); folha(8.45,8.3,F+.9,.3,.2,16,.05,'folha2',g)
for x,y in((7.35,5.4),(9.55,5.5),(7.35,12.6)): cyl(x,y,F-.03,F+.4,.18,'vaso',g); folha(x,y,F+.38,1.0,.44,20,.08,'folha',g)
for y in(7.8,8.8,11.2): pend(8.45 if y<10 else 9.2,y,g,F+1.6,.1)
for x in(12.6,14.6): cyl(x,6.0,.1,.45,.16,'vaso',g); folha(x,6.0,.43,.7,.34,18,.07,'fclara',g)
# ================= COTAS POR FASE, NOMES
MM=[('Limpeza e gabarito',)]
f2=lambda v:f'{v:.2f}'.replace('.',',')
def cx(x0,x1,y,z,t=None): return [x0,y,z,x1,y,z,t or f2(x1-x0)]
def cy(x,y0,y1,z,t=None): return [x,y0,z,x,y1,z,t or f2(y1-y0)]
b1=[cx(1.5,7,4.6,.2),cy(1.2,5,19.85,.2),cx(16.35,20,10.1,.2)]; b2=[cx(6.67,16.95,20.4,.2),cy(17.3,14.9,19.85,.2)]
b,d=B3['pool'][1],B3['pool'][3]; a,c=B3['pool'][0],B3['pool'][2]
COT={0:[cx(0,20,-.4,.1),cy(20.4,0,24,.1),cy(9,0,5,.1),cx(0,1.5,9,.1),cx(16.95,20,17.5,.1),cy(12,19.85,24,.1),cx(1.5,7,5,.1),cy(1.5,5,19.85,.1),cx(1.5,16.95,19.85,.1),cy(16.95,14.9,19.85,.1)],
 1:[[.3,23.6,0,.3,23.6,MA,f2(MA)],cy(.3,.15,24,MA),cx(0,20,23.7,MA),[3,24.1,-1.5,3,24.1,-.3,'broca 1,20'],cx(5.1,7.6,23.6,.1)],
 2:b1+[[1.0,5,-.8,1.0,5,0,'0,80']]+[[(v['r'][0]+v['r'][2])/2,v['r'][1],-.5]*2+[k] for k,v in Z.SAP.items() if v['e']==1],3:[[7.3,6,0,7.3,6,F,'0,15'],cy(.5,4.6,20.5,.1),cx(1.8,3.4,2.5,.1,'tanque 1,60'),cx(9.05,10.55,2.5,.1,'sumidouro 1,50')],
 4:[[1.3,5,F,1.3,5,C-.2,'2,60'],cx(1.65,6.85,9,C-.1),cy(4.4,5.15,12.85,C-.1),cx(1.65,4.85,18.5,C-.1),cy(3,16.3,19.7,C-.1),cy(5.9,15.05,16.15,C-.1)],
 5:[[1.3,5,F,1.3,5,C,'2,80'],[1.3,9,C-.2,1.3,9,C,'cinta 0,20'],[16.1,12.65,0,16.1,12.65,4.1,'4,10'],cx(16.35,20,12.9,4.1)],
 6:[[.9,4.5,0,.9,4.5,round(za(1.08)-T1,2),f2(za(1.08)-T1)],[7.6,4.5,0,7.6,4.5,round(za(7.42),2),f2(za(7.42))],cx(Z.TL1['x0'],1.5,4.3,3.2,'beiral 0,42'),cy(3.25,7.05,8.95,3.7),cx(1.58,3.25,4.4,3.5),cx(3.25,4.92,4.4,3.7)],7:[],8:[],
 9:[cx(PG[0],PG[1],-.3,.1),cx(PC[0],PC[1],-.3,.1),[9,-.2,0,9,-.2,MA-.13,f2(MA-.13)]],
 10:b2+[cx(6.65,9.85,18.2,C+.05),cx(10,13.3,18.2,C+.05),cx(13.45,16.8,18.4,C+.05),cy(15,15.05,17.6,C+.05),cy(15,17.75,19.7,C+.05)]+[[(v['r'][0]+v['r'][2])/2,v['r'][1],-.5]*2+[k] for k,v in Z.SAP.items() if v['e']==2],11:[[17.7,20.28,0,17.7,20.28,round(zq(20.28),2),f2(zq(20.28))],[17.7,14.48,0,17.7,14.48,round(zq(14.48),2),f2(zq(14.48))]],12:[],13:[],
 14:[cx(7,10,4.6,.3),cy(10.6,5,14,.3),cx(16.35,19.85,4.4,.3),cy(16.1,5,10.5,.3),cx(10,16.35,6.6,.3)],15:[cx(a,c,b-.9,.2),cy(c+1.1,b,d,.2),cx(10,a,9,.2),cx(c,16.35,10.7,.2),[Z.SU2[0],Z.SU2[1],.1,Z.PO[0],Z.PO[1],.1,f2(math.hypot(Z.SU2[0]-Z.PO[0],Z.SU2[1]-Z.PO[1]))]]}
for n,r,p,o,h,e in(('Garagem',[16.35,5,19.85,10.5],'Bloco intertravado','Um carro coberto. Cabe outro na frente, sem cobertura.','de 2,60 a 2,90 m',3),('Varanda',[7,5,10,14],'Cerâmica de fora','Mesa, bancada e churrasqueira, ao lado da cozinha.','de 2,40 a 2,70 m',3),('Passarela',[10,5,16.35,6.3],'Cerâmica de fora','Liga a garagem à casa sem tomar chuva. É uma sugestão.','2,45 m',3),('Piscina',list(B3['pool']),'','Prevista para o futuro. Tamanho sugerido de 3 × 6 m.','',4)): ROOMS.append(dict(n=n,lv=0,r=r,p=p,o=o,h=h,e=e))
M=dict(CORES,telhax='d9dcdd',telhay='d9dcdd',estrada='b08c66',mato='85a45f',moldura='4a4d4f'); M['carro']='8c2f25'
M.update(arcu='b8692e',ardr='5b8f8f',areia='bda27c',ferro='b5382e',sapc='cdc6b8',balc='b3b6b8',pilc='c3beb5',vgc='d8d3c8',cinc='cfcbc2',conc='c9c5bd',tabua='c89a62',linha='ffd21f',movel='f3f1ec')
for x,y in((9.92,5.12),(9.92,8.07),(9.92,11.07),(9.92,13.87),)+tuple((x+.06,y+.06) for x in(11.9,13.9,15.9) for y in(5.03,6.1)): k_=.25 if x<10 else .2; box(x-k_,y-k_,-.6,x+k_,y+k_,-.05,'sapc','sapv')
for x,y in GARC: box(x-.14,y-.265,-.6,x+.26,y+.385,-.05,'sapc','sapv')
T2={e:[[*Z.cen(p),4.2 if k in('D1','D2','D3','D4') else .1 if k in Z.SOBE_NAO else 3.15,Z.rot(k)] for k,p in Z.PIL.items() if p[4]<=e] for e in(1,2)}
for e in(1,2): T2[e]+=[[1.5,7,-.05,'Baldrame'],[1.5,10.5,2.95,'Cinta'],[7,8.2,2.45,'Viga V1'],[18.2,10.5,4.25,'Lajinha da caixa'],[4.0,7.05,3.4,'Viga de madeira']]
cs=lambda n,x,y,z:[x,y,z,n]
A1=[cs("Caixa-d'água, 2.000 L",*Z.CX,5.3),cs('Tanque séptico',*Z.TQ[:2],.1),cs('Sumidouro',*Z.SU[:2],.1),cs('Valeta do morro',12,23.65,.2),cs('Ralo do pátio',15.4,6.7,.2),cs('Hidrômetro',15.95,0,.9),cs('Caixa de gordura',1.2,12.05,.15),cs('Caixa de areia',.55,.6,.2),cs('Poço, no futuro',*Z.PO,.6),cs('Respiro do esgoto',4.92,18.6,4.1),cs('Torneira da frente',1.58,4.93,.8),cs('Torneira do pátio',16.2,10.62,.8),cs('Torneira dos fundos',6.28,19.92,.8),cs('Registro geral',16.28,12.45,1.6),cs('Botijão de gás',1.27,7.3,1.2)]+[cs('Ladrão da caixa',18.98,12.74,.5),cs('Respiro do lazer',5.11,14.2,4.15),cs('Válvula de ar',6.93,14.12,3.3)]+[cs('Caixa '+k[2:],q[0],q[1],.15) for k,q in Z.CXS.items() if k[:2]=='CE']
L1=[cs('Quadro',3.83,14.35,2.3),cs('Medidor',8.3,0,1.8),cs('Chuveiro elétrico',5.75,19.66,2.6),cs('Ar do quarto 1',2.5,16.35,2.75),cs('Internet',Z.NET[0],Z.NET[1],2.75),cs('Interfone',7.2,.2,1.6),cs('Motor do portão',16.3,.45,.7),cs('Câmera',6.45,4.95,2.75),cs('Câmera',7.05,14.6,2.7),cs('Máquina de lavar',18.35,12.7,1.6)]
TI=dict(agua1=A1,agua2=A1+[cs('Respiro da suíte',13.95,17.71,3.7),cs('Segundo sumidouro',*Z.SU2[:2],.1),cs('Dreno do ar',10.37,19.87,.4)],luz1=L1,luz2=L1+[cs('Ar do quarto 2',9.35,19.66,2.75),cs('Ar da suíte',10.5,19.66,2.75)])
N=[{k:v for k,v in r.items() if k!='k_'} for r in Z.RUN]
cr=lambda c:[str(c),1,str(c)]
Q=dict(QD=dict(n='Quadro de luz',p=list(Z.QD),l=[[['Geral',1,0],['DPS',2,0],['DR 1',2,0],*[cr(i) for i in Z.DR1]],[['DR 2',2,0],*[cr(i) for i in Z.DR2]]],e=0,f=Z.PG['quad']))
CR={str(k):v for k,v in Z.CR.items()}
json.dump(dict(P=P_,R=ROOMS,C=COT,M=M,RC=RC,IDS=IDS,N=N,Q=Q,CR=CR,TI=TI,T2=T2),open(sys.argv[1] if len(sys.argv)>1 else 'w/model.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    e=confere(B3); print('confere',e or 'ok',len(P_),'peças',IDS,sorted({p[-2] for p in P_}-set(M)))
