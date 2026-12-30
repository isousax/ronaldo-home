"""Estudo 03: planta B com a frente ao norte (13 graus a leste, medido no print, a conferir). Fonte unica da planta e do 3D."""
import copy,json
from planta_b2 import *
B3=copy.deepcopy(B2)
RUMO_FRENTE=13.2          # azimute para onde a frente olha
def tr(k,a,b): assert B3[k].count(a)==1,(k,a); B3[k][B3[k].index(a)]=b
OP_ALTA=(14.3,14.9,16.1,15.05,'j')      # faixa alta do closet, para o patio: luz sem tirar parede
# banheiros completos: box, vaso e pia; cozinha com geladeira, fogao e cuba
for m in((5.05,17.4,5.55,18,'a'),(10.95,17.6,11.45,18.2,'a'),(5.2,13.1,5.7,13.6,'a'),(1.65,9.6,2.25,12.8,'t')): B3['mov'].remove(m)
B3['mov']+=[(5.02,17.0,5.47,17.65,'pia'),(5.02,17.95,5.62,18.33,'vaso'),(14.95,17.77,15.75,18.22,'pia'),(14.31,17.77,14.69,18.37,'vaso'),
 (5.17,13.03,5.57,13.45,'pia'),(5.17,13.57,5.75,13.95,'vaso'),(1.65,9.75,2.25,12.05,'t'),(1.67,12.1,2.35,12.8,'gel')]
# revisão 05: sofá mais perto da frente, mesa solta (0,94 m até o sofá), bancada com torre, fogão, cuba e geladeira; janela da cozinha e porta do quarto 2 ajustadas
for m in((2.1,5.2,4.2,5.5,'m'),(2.0,7.2,4.3,8.1,'m'),(4.5,8.4,5.4,10.2,'m'),(1.65,8.4,2.25,9.6,'m')): B3['mov'].remove(m)
for m in[m for m in B3['mov'] if m[4] in 'tm' and 3.2<m[0]<3.5 and 9<m[1]<11 and m[2]<4.1]: B3['mov'].remove(m)
B3['mov']+=[(1.65,5.4,2.05,7.4,'m'),(3.95,5.35,4.85,7.35,'m'),(3.2,8.7,4.8,9.55,'m'),(1.65,8.35,2.25,9.15,'m'),(1.65,9.15,2.25,9.75,'m'),(3.3,10.35,3.98,11.95,'t')]
B3['ops'][[o[:4] for o in B3['ops']].index((1.5,10.4,1.65,12))]=(1.5,10.75,1.65,12.05,'j')
B3['ops'][[o[:4] for o in B3['ops']].index((6.8,16.15,7.6,16.3))]=(7.0,16.15,7.8,16.3,'d')
# estudo 07: na suíte, closet e banheiro lado a lado, cada um com porta para o quarto; serviço ao lado do depósito, e o lugar antigo vira despensa
LAV=(17.95,12.65,20,15.3); LAVI=(18.1,12.65,19.85,15.15); LAVO=[(17.95,13.65,18.1,14.45,'e'),(18.4,15.15,19.6,15.3,'j')]
def sai(k,*v): [B3[k].remove(x) for x in v]
sai('rooms',('Banho suíte',10,16.3,11.5,19.7,'b'),('Suíte',13.5,15.05,16.8,19.7,'q'),('Closet',11.65,16.3,13.35,19.7,'v'),('Hall',11.65,15.05,13.35,16.15,'c'))
B3['rooms']=[(*r[:3],9.85,*r[4:]) if r[0]=='Circulação' else r for r in B3['rooms']]+[('Suíte',10,15.05,13.3,19.7,'q'),('Closet',13.45,15.05,16.8,17.6,'v'),('Banho suíte',13.45,17.75,16.8,19.7,'b')]
SV_=[o for o in B3['ops'] if 13<o[1]<14 and o[0]<3.5]; assert len(SV_)==1,SV_; B3['rooms']=[('Despensa',*r[1:]) if r[0]=='Serviço' else r for r in B3['rooms']]
B3['ops']=[o for o in B3['ops'] if (o[2]<10 or o[1]<14.8) and o not in SV_]+[(7.5,14.9,9.5,15.05,'j'),(9.85,15.2,10,16,'d'),(13.3,15.3,13.45,16,'d'),(13.3,17.85,13.45,18.55,'d'),(10.6,14.9,12.6,15.05,'j'),(11.4,19.7,13.2,19.85,'j'),(14.2,19.7,15,19.85,'j'),(15.95,19.7,16.65,19.85,'j'),OP_ALTA,(1.5,13.55,1.65,14.35,'j')]
B3['mov']=[m for m in B3['mov'] if not(m[0]>9.9 and m[1]>14.9 and m[4] in 'abm') and m[:4]!=(1.7,14.1,2.9,14.85)]+[(18.2,12.68,19.45,13.28,'a'),(19.4,13.6,19.83,15.1,'m'),(1.67,14.35,3.73,14.88,'m'),(10.05,16.95,12.05,18.55,'b'),(12.98,16.2,13.28,17.7,'m'),(13.47,17.0,16.78,17.58,'m'),(15.85,17.8,16.75,19.65,'a')]
# estudo 08, auditoria: portas de 0,90 m (0,80 livre), cama de casal de 1,38 m nos quartos 1 e 2, janela do banheiro social de 0,90, veneziana no depósito, carro de 1,85 x 4,60
def muda(k,i,novo):
    j=[n for n,o in enumerate(B3[k]) if tuple(o[:2])==i]; assert len(j)==1,(k,i,j); B3[k][j[0]]=novo
muda('ops',(3.9,16.15),(3.9,16.15,4.8,16.3,'d')); muda('ops',(5.3,16.15),(5.3,16.15,6.2,16.3,'d')); muda('ops',(7.0,16.15),(7.0,16.15,7.9,16.3,'d')); muda('ops',(9.85,15.2),(9.85,15.17,10,16.07,'d'))
muda('ops',(13.3,17.85),(13.3,17.85,13.45,18.65,'d')); muda('ops',(6.85,13.2),(6.85,13.1,7,13.9,'e')); muda('ops',(5.4,19.7),(5.3,19.7,6.2,19.85,'j'))
muda('mov',(1.7,17.2),(1.72,17.15,3.6,18.53,'b')); muda('mov',(7.9,17.2),(7.9,17.15,9.78,18.53,'b')); muda('mov',(17.2,5.6),(17.11,5.45,18.96,10.05,'carro')); muda('mov',(4.3,17.6),(4.27,17.6,4.84,19.65,'m')); muda('mov',(6.7,17.7),(6.67,17.7,7.24,19.65,'m')); muda('mov',(5.2,14.05),(5.17,14.08,6.83,14.88,'a'))
VEN=(16.65,12.5,17.45,12.65,'j')          # veneziana do depósito, para o quintal
GARC=[(16.25,5.05),(16.25,9.55),(19.70,5.05),(19.70,9.55)]; GARL=.12      # colunas da garagem, por dentro da divisa e fora da fundação do depósito
NOMES={'Circ.':'Passagem','Banho externo':'Banheiro do lazer','Banho social':'Banheiro social','Banho suíte':'Banheiro da suíte'}
# piso de cada ambiente, uma lista só para o 3D e o caderno: (cor no 3D, nome)
_p=('porcelanato','60 × 60, PEI 4'); _u=('cinza','antiderrapante'); PISOS={'Sala, jantar e cozinha':_p,'Circ.':_p,'Circulação':_p,'Despensa':_p,'Closet':('madeirapiso','60 × 60 ou cara de madeira'),'Suíte':('madeirapiso','60 × 60 ou cara de madeira'),'Quarto 1':('madeirapiso','60 × 60 ou cara de madeira'),'Quarto 2':('madeirapiso','60 × 60 ou cara de madeira'),'Banho externo':_u,'Banho social':_u,'Banho suíte':_u,'Serviço':_u,'Depósito':('concreto','cimento liso')}
ABRE={(2.8,12.85):'b+',(3.9,16.15):'b+',(5.3,16.15):'b+',(7.0,16.15):'a+',(9.85,15.17):'a+',(13.3,15.3):'a+',(13.3,17.85):'a+',(17.95,13.65):'b-',(5.4,5):'a+',(6.85,13.1):'a-',(16.35,11.2):'b+'}      # lado da dobradiça e para onde abre
def pronta(r):
    """medida livre depois do reboco de 1,5 cm: o bloco de 14 cm fica no meio da parede de 15; na parede da esquerda o bloco entra 3 cm"""
    return r[3]-r[1]-(.05 if r[1]<1.7 else .03),r[4]-r[2]-.03
AL={(19.4,13.6,19.83,15.1,'m'):.9,(1.67,14.35,3.73,14.88,'m'):2.2,(1.65,8.35,2.25,9.15,'m'):2.4,(1.65,9.15,2.25,9.75,'m'):2.4,(4.27,17.6,4.84,19.65,'m'):2.3,(6.67,17.7,7.24,19.65,'m'):2.3,(13.47,17.0,16.78,17.58,'m'):2.4,(1.65,5.4,2.05,7.4,'m'):.5,(12.98,16.2,13.28,17.7,'m'):.8}
TIPO={(3.95,5.35,4.85,7.35,'m'):'sofa',(3.2,8.7,4.8,9.55,'m'):'mesa',(8,7.4,8.9,9.2,'m'):'mesa',(5.05,18.8,6.45,19.65,'a'):'box',(15.85,17.8,16.75,19.65,'a'):'box',(5.17,14.08,6.83,14.88,'a'):'box',(18.2,12.68,19.45,13.28,'a'):'tanque'}
def altura(o):
    if o==OP_ALTA: return 1.6,2.1
    w=max(o[2]-o[0],o[3]-o[1]); k=o[4]
    if k=='o': return 0,2.5
    if k in'dec': return 0,2.1
    return (1.5,2.1) if w<=.91 else (.9,2.1)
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
    dop=(16.35,11.2,16.5,12.0,'e'); W_+=[b+[1] for b in solidos([(DEP[0],DEP[1]),(DEP[2],DEP[1]),(DEP[2],DEP[3]),(DEP[0],DEP[3])],[('Depósito',*DEPI,'v')],[dop,VEN])]
    W_+=[b+[1] for b in solidos([(LAV[0],LAV[1]),(LAV[2],LAV[1]),(LAV[2],LAV[3]),(LAV[0],LAV[3])],[('Serviço',*LAVI,'v')],LAVO)]
    O=[[*o[:4],o[4],*altura(o),fase((o[0]+o[2])/2,(o[1]+o[3])/2)] for o in B3['ops']]+[[*dop,0,2.1,1],[*VEN,*altura(VEN),1]]+[[*o,*altura(o),1] for o in LAVO]
    M=[]
    for m in B3['mov']:
        if m[2]-m[0]<.01 or m[3]-m[1]<.01: continue
        k=TIPO.get(m) or {'m':'movel','t':'bancada','b':'cama','a':'pia'}.get(m[4],m[4]); x,y=(m[0]+m[2])/2,(m[1]+m[3])/2
        fz=3 if k=='carro' or 7<x<10 and y<14 else (1 if y>10 and x>17.9 and y<15.4 else fase(x,y)); M.append([*m[:4],k,AL.get(m,0),fz])
    R=[[r[0],*r[1:5],r[5],fase((r[1]+r[3])/2,(r[2]+r[4])/2)] for r in B3['rooms'] if r[0]!='Circulação']+[['Circulação',1.65,15.05,6.65,16.15,'c',1],['Circulação',6.65,15.05,9.85,16.15,'c',2]]+[['Depósito',*DEPI,'v',1],['Serviço',*LAVI,'v',1]]
    return dict(W=W_,O=O,M=M,R=R,poly=B3['poly'],var=B3['var'],car=B3['car'],pool=B3['pool'],pas=PAS,dep=DEP,rumo=RUMO_FRENTE,pd=PD)
if __name__=='__main__':
    e=confere(B3); [print('  !',x) for x in e]
    D=dados(); print({k:len(v) for k,v in D.items() if hasattr(v,'__len__')},{k:round(v,1) for k,v in res(B3).items()})
    json.dump(D,open('site/casa.json','w'),ensure_ascii=False,separators=(',',':'))
