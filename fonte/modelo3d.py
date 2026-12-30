"""Ronaldo Home: modelo do 3D, no mesmo formato de peças do 3D da V25. Paredes, vãos e ambientes saem de planta_b3.py.
x 0..20 da esquerda para a direita, y 0..24 da rua para o fundo, z 0 = calçada. Metros."""
import json,sys
from planta_b3 import *
V25=json.load(open('/home/user/isousax/my-home/model.json'))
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
box(0,.15,-.4,.15,24,MA,'muro','muros'); box(19.85,.15,-.4,20,DEP[1],MA,'muro','muros'); box(19.85,DEP[3],-.4,20,24,MA,'muro','muros'); box(.15,23.85,-.4,19.85,24,MA,'muro','murof')      # muros por dentro da divisa
for a in((-.02,.17,.17,24.02),(19.83,.17,20.02,DEP[1]-.02),(19.83,DEP[3]+.02,20.02,24.02)): box(a[0],a[1],MA,a[2],a[3],MA+.05,'concreto','muros')
box(.17,23.83,MA,19.83,24.02,MA+.05,'concreto','murof')
# muro da frente: portão de pessoas na linha da porta, portão do carro na linha da garagem
g='frente'; PG=(5.25,6.45); PC=(16.45,19.7)
for a,b in((0,PG[0]-.3),(PG[1]+.3,PC[0]-.3)): box(a,0,-.3,b,.15,MA-.2,'fach',g); box(a,-.02,MA-.2,b,.17,MA-.13,'concreto',g)
for x in(PG[0]-.3,PG[1],PC[0]-.3,PC[1]): box(x,-.05,-.1,x+.3,.25,MA,'pedra',g); box(x-.02,-.07,MA,x+.32,.27,MA+.06,'concreto',g)
for a,b in(PG,PC):
    for x in(a+.01,b-.06)+((((a+b)/2-.025),) if b-a>2 else ()): box(x,.07,.05,x+.05,.12,2.02,'preto',g)
    for i in range(11): z=.09+i*.175; box(a,.1,z,b,.15,z+.12,'madeira',g)
box(7.1,-.012,1.2,7.32,0,1.42,'preto',g); box(7.13,-.02,1.33,7.29,-.012,1.36,'led',g)          # interfone
box(7.55,-.012,1.12,7.89,0,1.38,'preto',g); box(7.58,-.02,1.31,7.86,-.012,1.345,'inox',g)      # correio
for x in(1.4,3.5,8.6,11.0,13.4,15.4): box(x-.06,.15,1.5,x+.06,.24,1.72,'preto',g); box(x-.05,.16,1.495,x+.05,.235,1.5,'led',g)
box(PG[0],.15,-.01,PG[1],5,.02,'paver','cam'); box(PC[0]-.1,.15,-.01,PC[1]+.15,5,.02,'paver','cam'); box(PG[0]-.05,4.55,0,PG[1]+.05,5,.09,'piso','cam')
# jardim
for x,y,r in((1.0,4.5,.36),(1.7,4.55,.3),(2.5,4.5,.38),(3.3,4.55,.3),(4.1,4.5,.36),(7.6,.6,.3),(8.4,.62,.36),(9.3,.6,.3),(10.2,.62,.34),(11.1,.6,.3)): sph(x,y,r*.75,r,'folha','jard')
arvore(2.2,2.3,3.4,'jard'); arvore(12.4,2.6,3.7,'jard','folha'); arvore(18.6,21.8,3.6,'jard'); arvore(.75,21.9,3.0,'jard','folha')
for x in(3.0,4.6,8.6,10.4): folha(x,21.4,0,.8,.42,18,.07,'fescura','jard')
for x in(18.0,18.9): folha(x,14.2,0,.95,.45,20,.08,'folha','jard')
# ================= CASA: base, paredes, forro, pisos
for e,(x0,y0,x1,y1) in(('1',(1.5,5,7,14.9)),('1',(1.5,14.9,6.65,19.85)),('2',(6.65,14.9,16.95,19.85))): box(x0+.005,y0+.005,-.02,x1-.005,y1-.005,F-.01,'base','base'+e)
box(DEP[0]+.005,DEP[1]+.005,-.02,19.995,DEP[3]-.005,F-.01,'base','base1')
PISO={'q':('madeirapiso','Piso com cara de madeira'),'b':('cinza','Porcelanato antiderrapante'),'v':('cinza','Porcelanato'),'s':('porcelanato','Porcelanato'),'c':('porcelanato','Porcelanato')}
CHV={'Sala, jantar e cozinha':'sala','Serviço':'serv','Circ.':'circ','Banho externo':'be','Circulação':'circ','Quarto 1':'q1','Banho social':'bs','Quarto 2':'q2','Banho suíte':'bb','Suíte':'sui','Closet':'clo','Hall':'circ','Depósito':'dep'}
NOME={'Circ.':'Passagem','Banho externo':'Banheiro do lazer','Banho social':'Banheiro social','Banho suíte':'Banheiro da suíte','Hall':'Entrada da suíte'}
OBS={'Sala, jantar e cozinha':'Ambiente aberto. A porta de vidro de 3,40 m abre para a varanda.','Serviço':'Tanque e máquina, com janela.','Banho externo':'Porta só para a varanda. Serve o lazer sem passar por dentro da casa.',
 'Closet':'Armário de 3,30 m na parede inteira.','Suíte':'Janela alta do lado do sol da tarde.','Depósito':'Encostado na divisa, com porta para o pátio.'}
Dd=dados(); ROOMS=[]; RC=[]
IDS=list(dict.fromkeys(CHV.values()))
for n,x0,y0,x1,y1,k,f in Dd['R']:
    m='branco' if False else ('madeirapiso' if n=='Closet' else PISO[k][0]); box(x0-.03,y0-.03,F-.01,x1+.03,y1+.03,F,m,f'piso{f}'); box(x0-.03,y0-.03,C-.03,x1+.03,y1+.03,C,'laje',f'forro{f}'); RC.append([x0,y0,x1,y1,IDS.index(CHV[n])])
for n,x0,y0,x1,y1,k in B3['rooms']+[('Depósito',*DEPI,'v')]:
    ROOMS.append(dict(n=NOME.get(n,n),lv=0,r=[x0,y0,x1,y1],p='Piso com cara de madeira' if n=='Closet' else PISO[k][1],o=OBS.get(n,''),h='2,80 m',e=fase((x0+x1)/2,(y0+y1)/2) if n!='Depósito' else 1))
for x0,y0,z0,x1,y1,z1,f in Dd['W']:
    m='pedraclara' if y1<=5.16 and x1<=7.01 else 'branco'; box(x0,y0,z0+(F if z0 else 0),x1,y1,z1+F,m,f'par{f}')
box(6.5,15.05,F,6.65,16.15,C,'branco','prov')              # parede provisória enquanto só existe a 1ª etapa
# ================= PORTAS E JANELAS
DB={(2.8,12.85):'b+',(3.9,16.15):'b+',(5.3,16.15):'b+',(6.8,16.15):'a+',(11.5,15.2):'a+',(11.5,16.7):'b-',(11.8,16.15):'b+'}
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
# ================= TELHADO COM BEIRAL: cada braço com uma água, caindo para fora do L
za=lambda x:C+.16+(x-1)*.1; zq=lambda y:C+.06+(20.35-y)*.1; T1=.07
g='tb1'; py(4.5,20.35,[[1,za(1)-T1],[1,za(1)],[7.5,za(7.5)],[7.5,za(7.5)-T1]],'telhax',g)
for y in(5,19.7): py(y,y+.15,[[1.5,C],[7,C],[7,za(7)-T1],[1.5,za(1.5)-T1]],'pedraclara' if y==5 else 'branco',g)
px(1.5,1.65,[[5.15,C],[19.7,C],[19.7,za(1.5)-T1],[5.15,za(1.5)-T1]],'branco',g); px(6.85,7,[[5.15,C],[19.7,C],[19.7,za(6.85)-T1],[5.15,za(6.85)-T1]],'branco',g)
py(4.44,4.5,[[.96,za(1)-.15],[.96,za(1)+.02],[7.54,za(7.5)+.02],[7.54,za(7.5)-.15]],'moldura',g); py(20.35,20.41,[[.96,za(1)-.15],[.96,za(1)+.02],[7.54,za(7.5)+.02],[7.54,za(7.5)-.15]],'moldura',g)
box(7.5,4.44,za(7.5)-.15,7.55,20.41,za(7.5)+.02,'moldura',g); box(.86,4.44,za(1)-.17,.98,20.41,za(1)-.05,'moldura',g)      # calha do lado esquerdo
g='tb2'; px(7.02,17.45,[[14.4,zq(14.4)-T1],[14.4,zq(14.4)],[20.35,zq(20.35)],[20.35,zq(20.35)-T1]],'telhay',g)
for y in(14.9,19.7): box(7,y,C,16.95,y+.15,zq(y+.15)-T1,'branco',g)
px(16.8,16.95,[[15.05,C],[19.7,C],[19.7,zq(19.7)-T1],[15.05,zq(15.05)-T1]],'branco',g)
px(17.45,17.5,[[14.36,zq(14.4)-.15],[14.36,zq(14.4)+.02],[20.39,zq(20.35)+.02],[20.39,zq(20.35)-.15]],'moldura',g); box(7.55,14.34,zq(14.4)-.15,17.5,14.4,zq(14.4)+.02,'moldura',g); box(7.02,20.35,zq(20.35)-.17,17.5,20.47,zq(20.35)-.05,'moldura',g)
# ================= DEPÓSITO, GARAGEM, VARANDA E PASSARELA
ZG=lambda x:C-.28+(x-16.05)*.095
def aba(y0,y1,g): py(y0,y1,[[16.05,ZG(16.05)+.25],[16.05,ZG(16.05)+.32],[19.98,ZG(19.98)+.32],[19.98,ZG(19.98)+.25]],'telhax',g); [py(q,q+.05,[[16.0,ZG(16.05)+.14],[16.0,ZG(16.05)+.34],[19.98,ZG(19.98)+.34],[19.98,ZG(19.98)+.14]],'moldura',g) for q in(y0-.05,y1)]
aba(10.35,12.95,'tb1'); box(15.92,10.3,ZG(16.05)+.12,16.05,13.0,ZG(16.05)+.24,'moldura','tb1')
for y in(10.5,12.5): py(y,y+.15,[[16.35,C],[20,C],[20,ZG(20)+.25],[16.35,ZG(16.35)+.25]],'branco','tb1')
g='gar'; box(16.35,5,-.02,20,10.5,.04,'paver','garp')
for x,y in((16.4,5.05),(16.4,10.3),(19.8,5.05),(19.8,10.3)): box(x,y,0,x+.12,y+.12,ZG(x)+.1,'preto',g)
for y in(5.05,7.65,10.3): py(y,y+.1,[[16.1,ZG(16.1)+.05],[16.1,ZG(16.1)+.24],[19.95,ZG(19.95)+.24],[19.95,ZG(19.95)+.05]],'preto',g)
py(4.7,10.32,[[16.05,ZG(16.05)+.25],[16.05,ZG(16.05)+.32],[19.98,ZG(19.98)+.32],[19.98,ZG(19.98)+.25]],'telhax',g); py(4.64,4.7,[[16.0,ZG(16.05)+.1],[16.0,ZG(16.05)+.36],[19.98,ZG(19.98)+.36],[19.98,ZG(19.98)+.1]],'preto',g); box(15.97,4.64,ZG(16.05)+.1,16.05,10.32,ZG(16.05)+.36,'preto',g)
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
box(1.66,5.6,F+.15,2.05,7.6,F+.5,'madeira2',m); box(1.66,5.9,F+.85,1.71,7.3,F+1.65,'preto',m)
box(4.05,5.5,F+.08,4.95,7.7,F+.42,'sofa',m); box(4.75,5.5,F+.42,4.95,7.7,F+.82,'sofa',m); [box(4.05,y,F+.42,4.95,y+.18,F+.6,'sofa',m) for y in(5.5,7.52)]
box(2.75,6.1,F+.3,3.35,7.1,F+.36,'madeira2',m)
for x in(2.8,3.26):
    for y in(6.15,7.01): box(x,y,F+.012,x+.04,y+.04,F+.3,'preto',m)
box(4.0,8.3,F+.72,5.8,9.2,F+.77,'madeira2',m)
for x in(4.12,5.6):
    for y in(8.38,9.04): box(x,y,F,x+.08,y+.08,F+.72,'preto',m)
for x in(4.35,4.9,5.45): chair(x,8.1,'d',m); chair(x,9.4,'u',m)
# cozinha: despensa, fogão, cuba embaixo da janela, geladeira; ilha com 3 bancos
arm(1.66,8.4,2.25,9.6,2.4,m,'r',2,'madeira2')
box(1.66,9.6,F+.08,2.22,12.05,F+.86,'madeira2',m); box(1.66,9.6,F+.86,2.27,12.05,F+.9,'tampo',m); box(1.66,9.6,F,2.17,12.05,F+.08,'preto',m)
for y in(10.42,11.0,11.6): box(2.22,y-.003,F+.1,2.225,y+.003,F+.84,'preto',m)
box(2.22,9.74,F+.2,2.235,10.34,F+.8,'eletro',m); box(2.235,9.8,F+.7,2.255,10.28,F+.72,'inox',m); box(1.72,9.74,F+.9,2.2,10.34,F+.91,'preto',m)
box(1.66,9.74,F+1.55,2.12,10.34,F+1.67,'eletro',m); box(1.68,9.97,F+1.67,1.84,10.12,C-.03,'eletro',m)
box(1.78,10.95,F+.895,2.15,11.55,F+.905,'inox',m); box(1.7,11.23,F+.9,1.73,11.26,F+1.2,'inox',m); box(1.7,11.23,F+1.18,1.92,11.26,F+1.2,'inox',m)
box(1.67,12.1,F+.02,2.33,12.8,F+1.8,'eletro',m); box(2.33,12.1,F+1.18,2.335,12.8,F+1.19,'preto',m); box(2.335,12.16,F+1.25,2.355,12.18,F+1.6,'inox',m); box(1.66,12.07,F+1.9,2.25,12.83,F+2.4,'madeira2',m)
box(3.35,9.95,F+.08,3.82,11.85,F+.88,'madeira2',m); box(3.3,9.9,F+.88,3.98,11.9,F+.93,'tampo',m); box(3.4,10,F,3.78,11.8,F+.08,'preto',m)
for y in(10.58,11.22): box(3.345,y-.003,F+.12,3.35,y+.003,F+.86,'preto',m)
for y in(10.25,10.9,11.55): cyl(4.25,y,F+.62,F+.68,.17,'preto',m); cyl(4.25,y,F,F+.62,.022,'preto',m); cyl(4.25,y,F,F+.02,.17,'preto',m)
# serviço e banheiro do lazer
box(1.68,14.24,F,2.28,14.86,F+.88,'eletro',m); cyl(1.98,14.55,F+.88,F+.885,.2,'preto',m); box(2.34,14.3,F+.3,2.9,14.86,F+.88,'louca',m); box(2.4,14.36,F+.875,2.84,14.8,F+.885,'cinza',m); box(1.66,13.1,F+1.5,1.98,13.35,F+2.2,'branco',m)
vaso(5.17,13.57,5.75,13.95,m); pia(5.17,13.05,5.55,13.45,m,'deco1'); box_(5.17,14.08,6.83,14.88,m)
# quarto 1 e banheiro social
bed(1.72,17.1,3.65,18.6,'l',m); arm(4.27,17.6,4.84,19.65,2.3,m,'l',4); box(1.68,18.75,F,2.08,19.15,F+.5,'madeira2',m)
vaso(5.02,17.95,5.62,18.33,m); pia(5.02,17.0,5.47,17.65,m,'deco1'); box_(5.02,18.75,6.48,19.68,m)
m='mob2'
bed(7.9,17.2,9.8,18.7,'r',m); arm(6.67,17.7,7.24,19.65,2.3,m,'r',4); box(9.43,18.85,F,9.83,19.25,F+.5,'madeira2',m)
vaso(10.02,17.75,10.62,18.13,m); pia(10.02,16.4,10.47,17.15,m,'deco2'); box_(10.02,18.75,11.48,19.68,m)
arm(12.77,16.34,13.33,19.66,2.4,m,'l',6); box(11.68,18.6,F,12.1,19.6,F+.95,'madeira2',m)
bed(14.75,17.15,16.72,18.75,'r',m); [box(16.35,y,F,16.77,y+.4,F+.5,'madeira2',m) for y in(16.65,18.85)]
box(14.6,15.08,F+.35,16.7,15.48,F+.75,'madeira2',m); box(14.95,15.06,F+1.0,16.35,15.1,F+1.75,'preto',m)
# varanda e garagem
m='mobv'; z=F-.03
box(8.0,7.4,z+.72,8.9,9.2,z+.77,'madeira2',m); [box(x,y,z,x+.08,y+.08,z+.72,'preto',m) for x in(8.08,8.74) for y in(7.5,9.02)]
for y in(7.75,8.3,8.85): chair(7.76,y,'l',m,z); chair(9.14,y,'r',m,z)
box(9.3,10.4,z,9.86,13.4,z+.86,'pedraclara',m); box(9.24,10.36,z+.86,9.92,13.44,z+.9,'tampo',m); box(9.32,12.5,z+.9,9.86,13.38,z+1.75,'branco',m); box(9.3,12.6,z+.98,9.33,13.28,z+1.5,'preto',m); box(9.42,12.75,z+1.75,9.76,13.15,z+2.3,'branco',m)
box(9.4,10.8,z+.895,9.76,11.3,z+.905,'inox',m); box(9.8,11.03,z+.9,9.83,11.06,z+1.2,'inox',m); box(9.6,11.03,z+1.18,9.83,11.06,z+1.2,'inox',m)
for y in(10.8,11.5,12.1): cyl(8.95,y,z+.62,z+.68,.17,'preto',m); cyl(8.95,y,z,z+.62,.022,'preto',m)
g='carro'; X0,X1=17.15,18.87; yb=5.75; e=.04
px(X0,X1,[[yb,.3+e],[yb,.72+e],[yb+.5,.86+e],[yb+3.3,.92+e],[yb+4.15,.78+e],[yb+4.2,.3+e]],'carro',g)
px(X0+.1,X1-.1,[[yb+.35,.85+e],[yb+.95,1.4+e],[yb+2.35,1.43+e],[yb+3.15,.9+e]],'vidroesc',g); box(X0+.14,yb+1.0,1.41+e,X1-.14,yb+2.3,1.46+e,'carro',g)
for x in(X0-.02,X1-.17):
    for y in(yb+.8,yb+3.4): P_.append(['w',x,y,.32+e,.32,.19,'preto',g]); P_.append(['w',x-.005,y,.32+e,.18,.2,'inox',g])
box(X0+.1,yb-.02,.64,X0+.45,yb+.01,.74,'cama',g); box(X1-.45,yb-.02,.64,X1-.1,yb+.01,.74,'cama',g)
box(16.53,12.02,F,16.95,12.48,F+2,'metal','mob1'); [box(17.2,12.05,F+h,19.8,12.48,F+h+.03,'madeira2','mob1') for h in(.5,1.0,1.5,2.0)]; [box(x,12.05,F,x+.04,12.48,F+2.03,'preto','mob1') for x in(17.2,18.5,19.76)]; [box(x,12.12,F+h+.03,x+.45,12.42,F+h+.03+k,q,'mob1') for x,h,k,q in((17.35,.5,.3,'arte4'),(18.0,.5,.22,'arte2'),(18.7,1.0,.3,'arte1'),(17.5,1.5,.25,'arte3'),(19.1,1.5,.3,'arte4'))]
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
box(2.25,5.35,F,4.4,7.85,F+.012,'tapete',g); box(3.7,7.75,F,6.1,9.75,F+.008,'tapete2',g)
box(1.655,5.35,F+.02,1.668,7.85,F+2.35,'painel',g)
for i in range(17): y=5.35+i*.156; 
livros('y',1.72,5.68,F+.5,6,g); cyl(1.85,7.4,F+.5,F+.66,.05,'louca',g)
for y,m_ in((5.72,'almof'),(6.2,'almof2'),(7.05,'almof')): box(4.55,y,F+.42,4.75,y+.42,F+.8,m_,g)
box(2.85,6.3,F+.36,3.1,6.55,F+.385,'livro2',g); box(2.87,6.32,F+.385,3.08,6.53,F+.405,'arte4',g); cyl(3.05,6.88,F+.36,F+.47,.05,'vaso',g); folha(3.05,6.88,F+.46,.16,.11,14,.03,'fclara',g)
cyl(4.55,8.75,F+.77,F+.83,.14,'dourado',g); [cyl(4.55+a,8.75+b,F+.8,F+.87,.036,'fruta',g) for a,b in((-.05,.02),(.05,.03),(0,-.05))]; cyl(5.25,8.75,F+.77,F+.99,.065,'louca',g); folha(5.25,8.75,F+.97,.32,.2,16,.05,'folha2',g)
for x in(4.45,5.35): pend(x,8.75,g)
for y in(10.3,10.9,11.5): pend(3.6,y,g,F+1.72,.075)
cyl(1.98,7.98,F,F+.42,.17,'vaso',g); folha(1.98,7.98,F+.4,1.0,.4,20,.08,'folha',g)
cortina('y',5.15,2.2,4.4,1,g); quadro('y',12.85,5.3,6.4,F+1.2,F+1.95,'arte1','arte3',-1,g)
cyl(3.6,10.15,F+.93,F+.99,.13,'madeira',g); [cyl(3.6+a,10.15+b,F+.96,F+1.03,.036,'fruta',g) for a,b in((-.05,.02),(.05,.03),(0,-.05))]
box(1.75,10.5,F+.9,2.1,10.8,F+.92,'madeira2',g); box(1.72,11.68,F+.9,1.98,11.98,F+1.24,'preto',g)
box(1.95,16.75,F,4.1,18.9,F+.01,'tapete2',g); quadro('x',1.65,17.4,18.3,F+1.45,F+2.0,'arte2','arte4',1,g); cortina('y',19.7,2.3,4.1,-1,g); cyl(1.88,18.95,F+.5,F+.52,.06,'preto',g); cyl(1.88,18.95,F+.52,F+.66,.012,'dourado',g); cyl(1.88,18.95,F+.64,F+.82,.09,'led',g)
g='deco2'
box(7.35,16.85,F,9.6,19.0,F+.01,'tapete2',g); quadro('x',9.85,17.5,18.4,F+1.45,F+2.0,'arte3','arte1',-1,g); cortina('y',19.7,7.4,9.2,-1,g); cyl(9.63,19.05,F+.5,F+.52,.06,'preto',g); cyl(9.63,19.05,F+.52,F+.66,.012,'dourado',g); cyl(9.63,19.05,F+.64,F+.82,.09,'led',g)
box(13.9,16.8,F,16.2,19.1,F+.01,'tapete2',g); cortina('y',19.7,14.3,16.1,-1,g)
for y in(16.85,19.05): cyl(16.56,y,F+.5,F+.52,.06,'preto',g); cyl(16.56,y,F+.52,F+.66,.012,'dourado',g); cyl(16.56,y,F+.64,F+.82,.09,'led',g)
for y in(17.25,18.2): box(15.95,y,F+.59,16.15,y+.45,F+.92,'almof2',g)
cyl(13.85,19.35,F,F+.42,.17,'vaso',g); folha(13.85,19.35,F+.4,1.0,.38,20,.08,'folha',g); livros('x',14.75,15.2,F+.75,7,g); quadro('y',16.15,8.4,9.4,F+1.3,F+1.95,'arte2','arte3',-1,g)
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
b1=[cx(1.5,7,4.8,.2),cy(1.3,5,19.85,.2),cx(16.35,20,10.3,.2)]; b2=[cx(6.65,16.95,20.1,.2),cy(17.2,14.9,19.85,.2)]
COT={0:[cx(0,20,-.4,.1),cy(20.4,0,24,.1),cy(9,0,5,.1),cx(0,1.5,9,.1),cx(16.95,20,17.5,.1),cy(12,19.85,24,.1),cx(1.5,7,5,.1),cy(1.5,5,19.85,.1),cx(1.5,16.95,19.85,.1),cy(16.95,14.9,19.85,.1)],
 1:b1,2:[[1.3,5,F,1.3,5,C,'2,80'],cx(1.65,6.85,9,C+.05),cy(4.4,5.15,12.85,C+.05),cx(1.65,4.85,18.5,C+.05),cy(3,16.3,19.7,C+.05),cy(5.9,15.05,16.15,C+.05)],
 3:[[.9,4.5,0,.9,4.5,round(za(1)-T1,2),f2(za(1)-T1)],[7.7,4.5,0,7.7,4.5,round(za(7.5),2),f2(za(7.5))],cx(1,1.5,4.3,3.0,'beiral 0,50')],4:[],5:[cx(PG[0],PG[1],-.3,.1),cx(PC[0],PC[1],-.3,.1),[9,-.2,0,9,-.2,MA-.13,f2(MA-.13)]],
 6:b2+[cx(6.65,9.85,18.2,C+.05),cx(11.65,13.35,18.2,C+.05),cx(13.5,16.8,18.2,C+.05),cy(15,15.05,19.7,C+.05)],7:[[17.7,20.35,0,17.7,20.35,round(zq(20.35),2),f2(zq(20.35))],[17.7,14.4,0,17.7,14.4,round(zq(14.4),2),f2(zq(14.4))]],8:[],
 9:[cx(7,10,4.6,.3),cy(10.6,5,14,.3),cx(16.35,19.85,4.4,.3),cy(16.1,5,10.5,.3),cx(10,16.35,6.6,.3)],10:[cx(a,c,b-.9,.2),cy(c+1.1,b,d,.2),cx(10,a,9,.2),cx(c,16.35,10.7,.2)]}
for n,r,p,o,h,e in(('Garagem',[16.35,5,19.85,10.5],'Bloco intertravado','Um carro coberto. Cabe outro na frente, sem cobertura.','de 2,60 a 2,90 m',3),('Varanda',[7,5,10,14],'Cerâmica de fora','Mesa, bancada e churrasqueira, ao lado da cozinha.','de 2,40 a 2,70 m',3),('Passarela',[10,5,16.35,6.3],'Cerâmica de fora','Liga a garagem à casa sem tomar chuva. É uma sugestão.','2,45 m',3),('Piscina',list(B3['pool']),'','Prevista para o futuro. Tamanho sugerido de 3 × 6 m.','',4)): ROOMS.append(dict(n=n,lv=0,r=r,p=p,o=o,h=h,e=e))
M=dict(V25['M'],telhax='d9dcdd',telhay='d9dcdd',estrada='b08c66',mato='85a45f',moldura='4a4d4f'); M['carro']='8c2f25'
json.dump(dict(P=P_,R=ROOMS,C=COT,M=M,RC=RC,IDS=IDS),open(sys.argv[1] if len(sys.argv)>1 else 'w/model.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    e=confere(B3); print('confere',e or 'ok',len(P_),'peças',IDS,sorted({p[-2] for p in P_}-set(M)))
