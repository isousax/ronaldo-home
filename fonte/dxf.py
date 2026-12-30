"""Planta em DXF R2000: linhas, arcos e textos, em milimetros."""
import math,ezdxf
from planta_b3 import *
from ezdxf.enums import TextEntityAlignment as AL_
D=dados(); d=ezdxf.new('R2000'); m=d.modelspace(); K=1000; OY=3; OX=2
for n,c in(('LOTE',1),('MUROS',8),('PAREDES',7),('PORTAS',30),('JANELAS',5),('MOVEIS',8),('COBERTURAS',6),('PISCINA',4),('TEXTO',3),('COTAS',2)): d.layers.add(n,color=c)
def ln(a,b,c,e,l): m.add_line(((a+OX)*K,(b+OY)*K),((c+OX)*K,(e+OY)*K),dxfattribs={'layer':l})
def rect(a,b,c,e,l): [ln(*p,*q,l) for p,q in(((a,b),(c,b)),((c,b),(c,e)),((c,e),(a,e)),((a,e),(a,b)))]
def txt(s,x,y,h=.16,l='TEXTO',rot=0): m.add_text(s,height=h*K,rotation=rot,dxfattribs={'layer':l}).set_placement(((x+OX)*K,(y+OY)*K),align=AL_.MIDDLE_CENTER)
def cota(a,b,at,ax):
    h=ax=='x'; P=(lambda u,v:(u,v)) if h else (lambda u,v:(v,u)); ln(*P(a,at),*P(b,at),'COTAS')
    for p in(a,b): x,y=P(p,at); ln(x-.08,y-.08,x+.08,y+.08,'COTAS')
    x,y=P((a+b)/2,at); txt(f'{b-a:.2f}',x if h else x-.18,y+.18 if h else y,.15,'COTAS',0 if h else 90)
rect(0,0,20,24,'LOTE')
for q in((0,.15,.15,24),(19.85,.15,20,10.5),(19.85,15.3,20,24),(.15,23.85,19.85,24),(0,0,5.25,.15),(6.45,0,16.45,.15),(19.7,0,20,.15)): rect(*q,'MUROS')
txt('PORTAO 1,20',5.85,.45,.14); txt('PORTAO DO CARRO 3,25',18.0,.45,.14)
# paredes: contorno da uniao dos blocos cheios (vaos abertos)
def linhas(poly,rooms,ops):
    X=sorted({round(v,3) for v in [p[0] for p in poly]+[r[i] for r in rooms for i in(1,3)]+[o[i] for o in ops for i in(0,2)]}); Y=sorted({round(v,3) for v in [p[1] for p in poly]+[r[i] for r in rooms for i in(2,4)]+[o[i] for o in ops for i in(1,3)]})
    def ch(x,y): return dentro(poly,x,y) and not any(r[1]<x<r[3] and r[2]<y<r[4] for r in rooms) and not any(o[0]<x<o[2] and o[1]<y<o[3] for o in ops)
    G=[[ch((a+b)/2,(c+e)/2) for a,b in zip(X,X[1:])] for c,e in zip(Y,Y[1:])]; g=lambda i,j:0<=i<len(X)-1 and 0<=j<len(Y)-1 and G[j][i]
    for i,x in enumerate(X):
        s=None
        for j in range(len(Y)):
            on=j<len(Y)-1 and g(i-1,j)!=g(i,j)
            if on and s is None: s=Y[j]
            if not on and s is not None: ln(x,s,x,Y[j],'PAREDES'); s=None
    for j,y in enumerate(Y):
        s=None
        for i in range(len(X)):
            on=i<len(X)-1 and g(i,j-1)!=g(i,j)
            if on and s is None: s=X[i]
            if not on and s is not None: ln(s,y,X[i],y,'PAREDES'); s=None
linhas(B3['poly'],B3['rooms'],B3['ops']); dop=(16.35,11.2,16.5,12.0,'e'); veni=VEN; linhas([(DEP[0],DEP[1]),(DEP[2],DEP[1]),(DEP[2],DEP[3]),(DEP[0],DEP[3])],[('Deposito',*DEPI,'v')],[dop,VEN]); linhas([(LAV[0],LAV[1]),(LAV[2],LAV[1]),(LAV[2],LAV[3]),(LAV[0],LAV[3])],[('Servico',*LAVI,'v')],LAVO)
for o in D['O']:
    a,b,c,e,k=o[:5]; hz=c-a>e-b
    if k in'jc':
        rect(a,b,c,e,'JANELAS'); ln(*((a,(b+e)/2,c,(b+e)/2) if hz else ((a+c)/2,b,(a+c)/2,e)),'JANELAS')
    elif k in'de':
        rect(a,b,c,e,'PORTAS'); hh,l=ABRE[(a,b)]; s_=1 if l=='+' else -1; w=max(c-a,e-b); u=(b if hz else a)+(.15 if s_>0 else 0); p_,q_=(a,c) if hz else (b,e); hg,ot=(p_,q_) if hh=='a' else (q_,p_); sg=1 if ot>hg else -1
        ar=[(hg+sg*w*math.cos(t*math.pi/24),u+s_*w*math.sin(t*math.pi/24)) for t in range(13)]+[(hg,u)]
        for g_,h_ in zip(ar,ar[1:]): ln(*(g_+h_ if hz else (g_[1],g_[0],h_[1],h_[0])),'PORTAS')
for x in D['M']:
    a,b,c,e,k=x[:5]
    if TIPO.get(tuple(x[:5]))=='box' or k=='box': rect(a,b,c,e,'MOVEIS'); ln(a,b,c,e,'MOVEIS')
    else: rect(a,b,c,e,'MOVEIS')
for n,q in(('VARANDA',D['var']),('GARAGEM',D['car']),('PASSARELA',PAS)): rect(*q,'COBERTURAS'); txt(f'{n} {q[2]-q[0]:.2f} x {q[3]-q[1]:.2f}',(q[0]+q[2])/2,q[1]+.65 if n!='GARAGEM' else 10.1,.14)
q=D['pool']; rect(*q,'PISCINA'); txt('PISCINA FUTURA',(q[0]+q[2])/2,10.2,.18); txt('3.00 x 6.00',(q[0]+q[2])/2,9.85,.15)
import unicodedata; sa=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().upper(); NM={k:sa(v) for k,v in NOMES.items()}; circ=0
for r in D['R']:
    if r[0]=='Circulação':
        if circ: continue
        circ=1; r=['Circulação',1.65,15.05,9.85,16.15]
    x,y=(r[1]+r[3])/2,(r[2]+r[4])/2; h=.17 if r[3]-r[1]>2.5 else .12
    if r[0].startswith('Sala'): x,y=3.3,8.2
    txt(NM.get(r[0],sa(r[0])),x,y+h*.8,h); txt(f'{r[3]-r[1]:.2f} x {r[4]-r[2]:.2f}',x,y-h*.9,h*.85)
for a in((0,20,25.0,'x'),(0,24,-.9,'y'),(1.5,7,4.45,'x'),(0,1.5,8.0,'x'),(1.5,16.95,20.4,'x'),(16.95,20,17.4,'x'),(5,14.9,11.0,'y'),(14.9,19.85,17.5,'y'),(19.85,24,18.2,'y'),(0,5,4.2,'y'),(10,16.35,14.3,'x'),(12.65,15.3,17.6,'y'),(16.95,17.95,15.7,'x'),(0,5.25,-.45,'x'),(5.25,6.45,-.45,'x'),(6.45,16.45,-.45,'x'),(16.45,19.7,-.45,'x')): cota(*a)
txt('RUA',10,-1.2,.35); txt('RONALDO HOME',10,26.3,.45); txt('ESTUDO PRELIMINAR 08, 30/12/2026. DESENHO EM MILIMETROS, COTAS EM METROS.',10,25.7,.18)
# estrutura, canos e energia: camadas proprias, para ligar e desligar
import projeto as Z
for n,c in(('SAPATAS',9),('BALDRAMES',140),('PILARES',1),('APOIOS',8),('AR_CONDICIONADO',94),('AGUA',5),('ESGOTO',34),('CHUVA',134),('ELETRICA',40),('TUBO_VAZIO',6),('GAS',2),('EQUIPAMENTOS',4)): d.layers.add(n,color=c)
circ_=lambda x,y,r,l:m.add_circle(((x+OX)*K,(y+OY)*K),r*K,dxfattribs={'layer':l})
for k,v in Z.SAP.items(): r=v['r']; rect(*r,'SAPATAS'); txt(k,(r[0]+r[2])/2,r[1]-.12,.13,'SAPATAS')
for b in Z.BAL: rect(*((b[3],b[2],b[4],b[2]+.15) if b[1]=='x' else (b[2],b[3],b[2]+.15,b[4])),'BALDRAMES')
for k,q in Z.PIL.items():
    l='PILARES' if k in Z.PILS else 'APOIOS'; rect(q[0],q[1],q[0]+q[2],q[1]+q[3],l); txt(Z.rot(k),q[0]+q[2]+.16,q[1]+q[3]+.1,.11,l)
    if l=='PILARES': ln(q[0],q[1],q[0]+q[2],q[1]+q[3],l)
for r in Z.RUN:
    l={'aguaf':'AGUA','aguar':'AGUA','aguap':'AGUA','esg':'ESGOTO','pia':'ESGOTO','chuva':'CHUVA','evaz':'TUBO_VAZIO','arcu':'AR_CONDICIONADO','ardr':'AR_CONDICIONADO'}.get(r['m'],'ELETRICA')
    for P in r['P']:
        for a,b in zip(P,P[1:]):
            if math.dist(a[:2],b[:2])>.02: ln(*a[:2],*b[:2],l)
            elif abs(a[2]-b[2])>.3: circ_(a[0],a[1],.05,l)
for a,b in zip(Z.GAS['tubo'],Z.GAS['tubo'][1:]): ln(*a[:2],*b[:2],'GAS')
rect(*Z.GAS['casa'][:4],'GAS')
for (x,y,r),t in(((*Z.TQ[:2],.8),'TANQUE 3000 L'),((*Z.SU[:2],.75),'SUMIDOURO 1'),((*Z.SU2[:2],.75),'SUMIDOURO 2, 2a ETAPA'),((*Z.PO[:2],.15),'POCO FUTURO'),((*Z.CX,.79),'CAIXA 2000 L')): circ_(x,y,r,'EQUIPAMENTOS'); txt(t,x,y+r+.15,.14,'EQUIPAMENTOS')
for k,(x,y,z,t) in Z.CXS.items(): rect(x-.25,y-.25,x+.25,y+.25,'EQUIPAMENTOS'); txt(k,x,y,.13,'EQUIPAMENTOS')
for x,y in GARC: rect(x,y,x+GARL,y+GARL,'COBERTURAS')
for x,y in((9.85,5.05),(9.85,8.0),(9.85,11.0),(9.85,13.8)): rect(x,y,x+.14,y+.14,'COBERTURAS')
for x in(11.9,13.9,15.9):
    for y in(5.03,6.1): rect(x,y,x+.12,y+.12,'COBERTURAS')
for a,b in zip(Z.VAL['P'],Z.VAL['P'][1:]): ln(*a,*b,'CHUVA')
for k,(x,y) in Z.RALOS.items(): circ_(x,y,.075,'ESGOTO')
for k,v in Z.NO.items():
    circ_(*v['p'][:2],.09,'ELETRICA')
# frente olha para RUMO_FRENTE a leste do norte: o norte fica para o lado da rua, girado
nx,ny=math.sin(math.radians(RUMO_FRENTE)),-math.cos(math.radians(RUMO_FRENTE))
bx,by=2.0,2.6; tx_,ty=bx+1.4*nx,by+1.4*ny; ln(bx,by,tx_,ty,'TEXTO'); [ln(tx_,ty,tx_-.35*(nx*math.cos(a)-ny*math.sin(a)),ty-.35*(nx*math.sin(a)+ny*math.cos(a)),'TEXTO') for a in(.45,-.45)]; txt('N',tx_+.3*nx,ty+.3*ny,.25)
d.header['$INSUNITS']=4; d.header['$MEASUREMENT']=1; d.header['$EXTMIN']=(0,0,0); d.header['$EXTMAX']=(24*K,30*K,0); d.header['$LIMMIN']=(0,0); d.header['$LIMMAX']=(24*K,30*K)
d.saveas('site/planta-ronaldo-home.dxf'); a=ezdxf.readfile('site/planta-ronaldo-home.dxf').audit(); print('dxf',len(m),'erros',len(a.errors))
