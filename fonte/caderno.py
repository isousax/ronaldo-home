"""Ronaldo Home: caderno do projeto, 34 páginas A3 deitadas, na ordem da obra. Tudo sai de planta_b3.py e projeto.py."""
import json,math,base64,io,os
from collections import defaultdict
from PIL import Image
import segno
import projeto as Z
from planta_b3 import *
F=.15;C=2.95; D=dados(); PAG=json.load(open('w/paginas.json')); FS=json.load(open('w/fases.json'))['FS']
V=lambda v,n=2:f'{v+(1e-7 if v>=0 else -1e-7):.{n}f}'.replace('.',','); PG_=[]
SITE='https://isousax.github.io/ronaldo-home/'
sz=lambda a,b:V(a) if abs(a-b)<.005 else f'{V(a)} × {V(b)}'
def pg(html,fase='',cls=''): PG_.append((html,fase,cls))
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
ol=lambda *a:'<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
chk=lambda *a:'<h3>Conferir</h3><ul class="ck">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def tab(h,rows,cls=''): return f'<table class="{cls}">'+('<tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr>' if h else '')+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</table>'
def bx(k,t,s): return f'<div class="bx {k}"><b>{t}</b><br>{s}</div>'
pronto=lambda s:bx('ok','Pronto antes de começar',s); at=lambda s,t='Atenção':bx('at',t,s); parada=lambda n,s:bx('pa',f'Parada {n}: assinar na página 3',s)
fz=lambda *a:'<h3>O que fazer</h3>'+ol(*a)
def cols(w,*c): return f'<div class="g" style="grid-template-columns:{w}">'+''.join(f'<div>{x}</div>' for x in c)+'</div>'
def foto(n,crop=None,w=1300,st=''):
    im=Image.open(f'w/p-{n}.jpg').convert('RGB'); im=im.crop([int(a*b) for a,b in zip(crop,(im.width,im.height)*2)]) if crop else im; im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=86); return f'<img style="width:100%;display:block;border-radius:1.5mm;{st}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'
# ================= DESENHO EM PLANTA
S=42
class Pl:
    def __init__(s,x0=0,y0=0,x1=20,y1=24,m=.9,esc=1): s.b=(x0-m,y0-m,x1+m,y1+m); s.o=[]; s.e=esc
    X=lambda s,x:round((x-s.b[0])*S,1); Y=lambda s,y:round((s.b[3]-y)*S,1)
    def r(s,x0,y0,x1,y1,f,st='none',w=1,e=''): s.o.append(f'<rect x="{s.X(x0)}" y="{s.Y(y1)}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" fill="{f}" stroke="{st}" stroke-width="{w}" {e}/>'); return s
    def c(s,x,y,r,f,st='none',w=1): s.o.append(f'<circle cx="{s.X(x)}" cy="{s.Y(y)}" r="{r*S:.1f}" fill="{f}" stroke="{st}" stroke-width="{w}"/>'); return s
    def l(s,P,c,w=2,d='',e=''): s.o.append('<path d="M'+'L'.join(f'{s.X(p[0])} {s.Y(p[1])}' for p in P)+f'" fill="none" stroke="{c}" stroke-width="{w*s.e:.1f}" stroke-linejoin="round" {"stroke-dasharray="+chr(34)+d+chr(34) if d else ""} {e}/>'); return s
    def t(s,x,y,t,z=14,c='#222',w=600,rot=0,a='middle',bg=0):
        z*=s.e; X,Y=s.X(x),s.Y(y)
        if bg: n=len(str(t))*z*.52+7; dx=-n/2 if a=='middle' else (-3 if a=='start' else 3-n); s.o.append(f'<rect x="{X+dx:.1f}" y="{Y-z*.68:.1f}" width="{n:.1f}" height="{z*1.36:.1f}" rx="3" fill="{bg}" transform="rotate({rot} {X} {Y})"/>')
        s.o.append(f'<text x="{X}" y="{Y+z*.35:.1f}" font-size="{z:.1f}" font-weight="{w}" fill="{c}" text-anchor="{a}" transform="rotate({rot} {X} {Y})">{t}</text>'); return s
    def cx(s,a,b,y,t=None,z=13):
        s.l([(a,y),(b,y)],'#b3261e',1.2); [s.l([(q-.07,y-.07),(q+.07,y+.07)],'#b3261e',2) for q in(a,b)]; return s.t((a+b)/2,y+.19*s.e,t or V(b-a),z,'#b3261e',600)
    def cy(s,x,a,b,t=None,z=13):
        s.l([(x,a),(x,b)],'#b3261e',1.2); [s.l([(x-.07,q-.07),(x+.07,q+.07)],'#b3261e',2) for q in(a,b)]; return s.t(x-.19*s.e,(a+b)/2,t or V(b-a),z,'#b3261e',600,-90)
    def lote(s,mu=1):
        s.r(0,0,20,24,'#f4f3ea','#777',2)
        if mu:
            for q in((0,.15,.15,24),(19.85,.15,20,10.5),(19.85,12.65,20,24),(0,23.85,20,24),(0,0,5.25,.15),(6.45,0,16.45,.15),(19.7,0,20,.15)): s.r(*q,'#8d857a')
        return s
    def par(s,f='#4a443c',vao=1,amb=1,et=9,dep=1):
        for x0,y0,z0,x1,y1,z1,e in D['W']:
            if z0==0 and z1>2.5 and e<=et and (dep or not(x0>16.2 and 10<y0<13)): s.r(x0,y0,x1,y1,f)
        for q in D['O']:
            if q[7]>et or not dep and q[0]>16.2 and 10<q[1]<13: continue
            s.r(*q[:4],{'j':'#8cc3dc','c':'#8cc3dc','e':'#e08a4a','d':'#fff','o':'#fff'}[q[4]] if vao else '#d9d4ca','#666' if vao else 'none',.7)
        return s
    def nomes(s,med=0,z=13,dep=1,bg=0):
        for r in D['R']:
            if not dep and r[0]=='Depósito': continue
            n=NM.get(r[0],r[0]); x,y=(r[1]+r[3])/2,(r[2]+r[4])/2; w=r[3]-r[1]
            if n=='Circulação' and r[6]==1: continue
            if n=='Circulação': x=9
            if n.startswith('Sala'): n,y='Sala, jantar e cozinha',y+.3
            if w<2.3 and ' ' in n and n!='Entrada da suíte' or n.startswith('Banheiro'):
                a=n.replace(' ','|',1).split('|'); s.t(x,y+.22,a[0],z*.9,bg=bg); s.t(x,y-.05,a[1],z*.9,bg=bg); y-=.05
            else: s.t(x,y,n,z*(.85 if w<2 else 1),bg=bg)
            if med: s.t(x,y-.32,f'{V(w)} × {V(r[4]-r[2])}' if n!='Circulação' else '9,85 × 1,10',z*.85,'#444',400)
        return s
    def eixo(s): return s
    def svg(s,st='max-height:246mm'):
        w=(s.b[2]-s.b[0])*S;h=(s.b[3]-s.b[1])*S; return f'<svg viewBox="0 0 {w:.0f} {h:.0f}" style="width:100%;{st};display:block">'+''.join(s.o)+'</svg>'
NM={'Circ.':'Passagem','Banho externo':'Banheiro do lazer','Banho social':'Banheiro social','Banho suíte':'Banheiro da suíte','Hall':'Entrada da suíte'}
def fora(p,x3=1):
    p.r(7,5,10,14,'#efe6d6','#b89c74',1,'stroke-dasharray="6 4"').r(10,5,16.35,6.3,'#f2ecf2','#a58aa8',1,'stroke-dasharray="6 4"').r(16.35,5,19.85,10.5,'#e6e4df','#999',1,'stroke-dasharray="6 4"').r(11.6,7,14.6,13,'#cfe8f1','#6aa5bd',1.5,'stroke-dasharray="8 4"'); return p
def movel(p):
    for m in D['M']: p.r(*m[:4],'#fff' if m[4] in('pia','vaso','box','tanque') else '#dcd2c0','#9a8f7d',.8)
    return p
def norte(p,x,y): a=math.radians(180+RUMO_FRENTE); 
def ros(p,x,y):
    X,Y=p.X(x),p.Y(y); p.o.append(f'<g transform="translate({X} {Y}) scale(1.25)"><circle r="24" fill="#fff" stroke="#777"/><g transform="rotate({(-(RUMO_FRENTE+180))%360})"><path d="M0-9L7 18 0 13-7 18Z" fill="#a8431f"/><text transform="translate(0 -16) rotate({RUMO_FRENTE+180})" y="4.5" text-anchor="middle" font-size="13" font-weight="800">N</text></g></g>'); return p
def ruas(p): return p.t(10,-.55,'RUA',16,'#555',700)
# ================= DESENHO EM CORTE, escala livre (cm)
class Ct:
    def __init__(s,w,h,k=1): s.w,s.h,s.k=w,h,k; s.o=[]
    def r(s,x0,z0,x1,z1,f,st='#6b645b',w=1.2,e=''): s.o.append(f'<rect x="{x0*s.k:.1f}" y="{(s.h-z1)*s.k:.1f}" width="{(x1-x0)*s.k:.1f}" height="{(z1-z0)*s.k:.1f}" fill="{f}" stroke="{st}" stroke-width="{w}" {e}/>'); return s
    def p(s,P,f,st='#6b645b',w=1.2): s.o.append('<polygon points="'+' '.join(f'{x*s.k:.1f},{(s.h-z)*s.k:.1f}' for x,z in P)+f'" fill="{f}" stroke="{st}" stroke-width="{w}"/>'); return s
    def l(s,P,c='#b5382e',w=3,d=''): s.o.append('<path d="M'+'L'.join(f'{x*s.k:.1f} {(s.h-z)*s.k:.1f}' for x,z in P)+f'" fill="none" stroke="{c}" stroke-width="{w}" {"stroke-dasharray="+chr(34)+d+chr(34) if d else ""}/>'); return s
    def c(s,x,z,r,f='#b5382e',st='none'): s.o.append(f'<circle cx="{x*s.k:.1f}" cy="{(s.h-z)*s.k:.1f}" r="{r}" fill="{f}" stroke="{st}"/>'); return s
    def t(s,x,z,t,y=13,c='#222',a='start',w=500,rot=0): X,Y=x*s.k,(s.h-z)*s.k; s.o.append(f'<text x="{X:.1f}" y="{Y+y*.35:.1f}" font-size="{y}" fill="{c}" text-anchor="{a}" font-weight="{w}" transform="rotate({rot} {X:.1f} {Y:.1f})">{t}</text>'); return s
    def n(s,x,z,x2,z2,t,y=13): return s.l([(x,z),(x2,z2)],'#777',1).t(x2+4/s.k,z2,t,y)
    def cx(s,a,b,z,t=None): s.l([(a,z),(b,z)],'#b3261e',1.2);[s.l([(q-3/s.k,z-3/s.k),(q+3/s.k,z+3/s.k)],'#b3261e',2) for q in(a,b)]; return s.t((a+b)/2,z+9/s.k,t or V(b-a),13,'#b3261e','middle',600)
    def cz(s,x,a,b,t=None): s.l([(x,a),(x,b)],'#b3261e',1.2);[s.l([(x-3/s.k,q-3/s.k),(x+3/s.k,q+3/s.k)],'#b3261e',2) for q in(a,b)]; return s.t(x-9/s.k,(a+b)/2,t or V(b-a),13,'#b3261e','middle',600,-90)
    def svg(s,st=''): return f'<svg viewBox="0 0 {s.w*s.k:.0f} {s.h*s.k:.0f}" style="width:100%;display:block;{st}">'+''.join(s.o)+'</svg>'
CO='#d9d5cb'; BL='#d99c73'; TE='#cdb99b'; MA_='#b98a5a'
SP=lambda e:[(k,v) for k,v in Z.SAP.items() if v['e']==e]; FASE=lambda i:f'Fase {i}'
q=res(B3); ncob=q['cob']+ra(DEP)+ra(PAS)
# ================= QUANTIDADES
Q=defaultdict(lambda:[0,0])
def ad(k,e,v): Q[k][min(e,2)-1]+=v
LB={e:sum(b[4]-b[3] for b in Z.BAL if b[5]==e) for e in(1,2)}
vS=lambda e:sum((v['r'][2]-v['r'][0])*(v['r'][3]-v['r'][1]) for k,v in SP(e))
for e in(1,2):
    a=vS(e); ad('magro',e,a*.05*1.1); ad('csap',e,a*.30); ad('cbal',e,LB[e]*.045); ad('impe',e,LB[e]*.75)
    ad('esc',e,sum((v['r'][2]-v['r'][0]+.2)*(v['r'][3]-v['r'][1]+.2)*.95 for k,v in SP(e))+LB[e]*.45*.2)
    n=sum(1 for k,p in Z.PIL.items() if p[4]==e and k[0]!='D'); nd=4 if e==1 else 0
    ad('cpil',e,(n*3.35+nd*4.55)*.042); ad('f10',e,(n*4*4.3+nd*4*5.5)*.617)
    ad('f5',e,((n*3.35+nd*4.55)/.12*.82+LB[e]/.15*.84+(LB[e]+(12 if e==1 else 0))/.2*.62)*.154)
    for k,v in SP(e): 
        w,h=v['r'][2]-v['r'][0],v['r'][3]-v['r'][1]; ad('f10',e,((round(w/.15)+1)*(h+.2)+(round(h/.15)+1)*(w+.2))*.617)
    for b in Z.BAL:
        if b[5]==e: nb,bi=Z.VAO[b[0]]['fer'].split(' de '); ad('f12' if bi=='12,5' else 'f10',e,2*int(nb)*(b[4]-b[3]+.4)*(.963 if bi=='12,5' else .617))
    Lc=LB[e]; ad('ccin',e,Lc*.03*1.03); ad('f8',e,Lc*4*1.1*.395)
    A=sum(max(x1-x0,y1-y0)*(z1-z0)*(1 if min(x1-x0,y1-y0)<.2 else 0) for x0,y0,z0,x1,y1,z1,ee in D['W'] if ee==e)
    g=(15.4*.55*2 if e==1 else 0); ad('par',e,A+({1:16,2:9}[e])); ad('reb',e,2*(A+({1:16,2:9}[e])))
    for o in D['O']:
        if o[7]==e and o[4]!='c': L=max(o[2]-o[0],o[3]-o[1]); t=max(.3,.2*L); h=.2 if L>1.5 else .1; nn=2 if o[4]=='j' else 1; ad('cver',e,(L+2*t)*.14*(h+(.1 if nn>1 else 0))); ad('f8',e,(L+2*t)*2*nn*.395*1.05)
ad('cpil',1,0); ad('claj',1,3.65*2.15*.12); ad('f8',1,(3.65/.15*2.3+2.15/.15*3.8)*.395); ad('cver',1,3.74*.056); ad('f10',1,4*4.1*.617)
ad('par',1,2*(3.65+1.85)*1.0)
piso={1:sum((r[3]-r[1])*(r[4]-r[2]) for r in D['R'] if r[6]==1),2:sum((r[3]-r[1])*(r[4]-r[2]) for r in D['R'] if r[6]==2)}
for e in(1,2): ad('piso',e,piso[e]); ad('cpiso',e,piso[e]*.06)
tel={1:15.85*6.5,2:10.6*5.95}
def LM(pred): return sum(r['L'] for r in Z.RUN if pred(r))
CIRC=defaultdict(float)
for r in Z.RUN:
    if 'k' in r:
        for t in r['k'].split('; '):
            if t[0].isdigit(): CIRC[int(t.split('.')[0])]+=r['L']
leg=lambda *a:'<div class="lg">'+''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c,t in a)+'</div>'
# ================= 1 CAPA
qr=segno.make(SITE,error='m').svg_inline(scale=5,border=0)
pg(f'''<div class="capa"><div class="cx">{foto("geral",(0,.02,1,.98),1700)}</div><div class="cl"><p class="k">Caderno do projeto</p><h1>Ronaldo Home</h1><p class="big">Casa térrea em L, sem laje, em 4 etapas.<br>Lote de 20 × 24 m, em Jaboatão dos Guararapes.</p>
<table><tr><td>Casa</td><td>{V(q["casa"],1)} m², 3 quartos, 3 banheiros</td></tr><tr><td>1ª etapa</td><td>{V(q["f1"],1)} m² mais o depósito. Já dá para morar</td></tr><tr><td>Área coberta, tudo pronto</td><td>{V(ncob,0)} m²</td></tr><tr><td>Estudo</td><td>05, preliminar, 30/12/2026</td></tr></table>
<div class="qr">{qr}<p><b>Casa em 3D</b><br>Aponte a câmera. No 3D dá para andar por dentro e tocar em cada cano e fio.</p></div></div></div>''',cls='sem')
# ================= 2 ÍNDICE
def it(a,b): return ''.join(f'<li><span>{PAG[i-1]}</span><b>{i}</b></li>' for i in range(a,b))
pg(cols('1fr 1fr 1fr',f'<h2>Índice</h2><h3>Antes de começar</h3><ul class="ix">{it(1,11)}</ul><h3>Fundação e muros</h3><ul class="ix">{it(11,15)}</ul>',f'<h3 style="margin-top:12mm">Paredes, cinta e telhado</h3><ul class="ix">{it(15,22)}</ul><h3>Água, energia e gás</h3><ul class="ix">{it(22,29)}</ul>',f'<h3 style="margin-top:12mm">Frente, 2ª etapa e lazer</h3><ul class="ix">{it(29,32)}</ul><h3>Materiais e sol</h3><ul class="ix">{it(32,35)}</ul><h3>Como usar</h3>'+ul('Seguir a ordem das fases da página 3. O selo azul no pé da página diz a fase.','As medidas estão em metros. Vale o número escrito, não a régua no papel.','<b>x</b> é a distância da divisa esquerda. <b>y</b> é a distância da rua. Quem olha está na rua, de frente para o lote.','As alturas contam da calçada, que é o zero. O piso pronto fica em 0,15.')+'<h3>De onde vem cada medida</h3>'+tab(None,[['<b>Informada</b>','O lote de 20 × 24 m e o terreno plano.'],['<b>Estimada</b>','O norte, tirado do mapa, e o solo de 1,0 kgf/cm².'],['<b>Proposta</b>','Todo o resto: ambientes, alturas, estrutura e canos.']])+at('Este caderno é um estudo preliminar. As contas são de pré-dimensionamento. O responsável pela obra confere e assina antes de executar.','Estudo preliminar')))
# ================= 3 MAPA DA OBRA
ET=[(0,9,'1ª etapa'),(9,10,'Frente'),(10,14,'2ª etapa'),(14,15,'3ª etapa'),(15,16,'4ª etapa')]
et=lambda i:next(t for a,b,t in ET if a<=i<b)
pg('<h2>Mapa da obra: 16 fases</h2><div class="mapa">'+''.join(f'<div>{foto(f"o{i}",(.12,.05,.95,.95),420)}<p><b>{i+1}. {f[0]}</b><br><span>{et(i)}. Páginas {", ".join(map(str,f[4]))}</span></p></div>' for i,f in enumerate(FS))+'</div>'+tab(['Parada','O que está pronto','Responsável','Data'],[['1','Fundo das cavas e ferragem da fundação (página 13)','',''],['2','Canos do chão cheios de água por uma hora (página 14)','',''],['3','Ferros da cinta e da lajinha da caixa (páginas 18 e 19)','',''],['4','Testes de água, esgoto, energia e gás (página 28)','',''],['5','Fundação e junta da 2ª etapa (página 30)','','']],'ass'))
# ================= 4 ESCOLHAS
pg(cols('1.25fr 1fr','<h2>Escolhas do projeto</h2>'+tab(['Assunto','Escolhido','Outra saída','Por que ficou assim'],[
['Posição do L','Quartos nos fundos','L espelhado ou de frente','Escolha da família, no estudo 01.'],
['Telhado','Telha sanduíche com beiral','Platibanda','Escolha da família. Menos calha escondida e menos infiltração.'],
['<b>Caixa-d\'água</b>','Em cima do depósito','Torre de metal, ou em cima do banheiro','Não pesa na casa, não fura o telhado e fica fácil de limpar. A água sai a cerca de 2 m acima do chuveiro.'],
['<b>Esgoto</b>','Tanque e sumidouro no jardim da frente','No fundo do lote','O caminhão alcança da rua, e o fundo fica livre para o poço.'],
['<b>Poço</b>','Fundo, à direita','Frente','É o ponto mais longe do sumidouro: '+V(math.hypot(Z.SU[0]-Z.PO[0],Z.SU[1]-Z.PO[1]),1)+' m.'],
['<b>Fundação</b>','Sapatas e baldrame','Radier','Casa térrea e leve. A 2ª etapa entra depois, com junta. O radier pede tudo concretado de uma vez.'],
['<b>Quadro de luz</b>','Corredor de passagem','Garagem','Fica no meio dos fios, seco e à mão.'],
['<b>Chuveiro elétrico</b>','Só no banheiro social','Nos três','Cada um soma 4,6 kW, e a entrada mais simples vai até 15 kW.'],
['Passarela com cobogó','Sugestão','Muro alto','Liga a garagem à casa e esconde o pátio da rua.']]),
'<h2>Medidas a conferir</h2>'+tab(['O que','Usado no projeto','Conferido'],[['Frente do lote','20,00 m, informada',''],['Fundo do lote','24,00 m, informada',''],['Diagonal do lote','31,24 m, calculada',''],['Recuo da frente','5,00 m, proposta. Confirmar na prefeitura',''],['Garagem e depósito na divisa direita','proposta. Confirmar na prefeitura',''],['Solo','1,0 kgf/cm², estimado (página 12)',''],['Água no solo','tempo por cm, no teste da página 24',''],['Muros que já existem','nenhum. Medir no local',''],['Rua de terra','calçada no zero. Medir a água que passa na rua',''],['Pé do morro','distância até o lote. Medir','' ],['Energia na rua','220 V, uma fase. Confirmar no pedido de ligação',''],['Rede de esgoto na rua','não. Confirmar','']],'conf')+'<h3>Pronto para o futuro</h3>'+ul('Lugar da piscina livre de cano e fio.','Tubos vazios para a bomba do poço, a bomba da piscina, câmeras, internet e interfone.','Esperas da 2ª etapa nas sapatas S12, S15 e S18.','Espaço para um segundo carro na frente da garagem.')))
# ================= 5 IMPLANTAÇÃO
p=ruas(ros(fora(Pl().lote()).par(vao=0),18.6,2.2)); movel
p.r(1.5,5,7,19.85,'none','#333',2).r(6.65,14.9,16.95,19.85,'none','#333',2)
p.c(*Z.TQ[:2],.8,'#a9c3dc','#3f6f9e',2).t(2.6,2.5,'Tanque',13).c(*Z.SU[:2],.75,'#e3b79a','#8a4f27',2).t(9.2,2.5,'Sumidouro',12).c(*Z.PO,.3,'#7fd0e8','#1c63b0',2).t(18.0,21.65,'Poço, no futuro',13).c(*Z.CX,.79,'#8fb3d6','#3f6f9e',2,).t(18.17,11.57,'Caixa',12.5)
p.t(4.2,9.5,'CASA',18).t(9.6,15.6,'QUARTOS',15).t(8.5,9.5,'Varanda',14).t(13.1,10,'Piscina',14).t(18.1,7.6,'Garagem',14).t(13.2,5.6,'Passarela',13).t(17.7,13.1,'Depósito',13)
p.l([(Z.SU[0],Z.SU[1]),Z.PO],'#1c63b0',1.4,'7 5').t(14.6,14.2,V(math.hypot(Z.SU[0]-Z.PO[0],Z.SU[1]-Z.PO[1]))+' m',14,'#1c63b0',700,bg='#fff')
p.cx(0,1.5,21).cx(16.95,20,17).cy(9.9+4,19.85,24).cy(4.6,0,5).cx(1.5,7,4.6).cy(.75,5,19.85).cx(6.65,16.95,20.2).cx(0,20,24.35).cy(-.35,0,24).cx(5.25,6.45,.4).cx(16.45,19.7,.4).cx(1.8,Z.SU[0]-.75,1.35).cx(10,16.35,13.4)
pg(cols('1.18fr 1fr',p.svg(),'<h2>A casa no lote</h2>'+tab(None,[['Lote','20,00 × 24,00 m, 480 m²'],['Área coberta, tudo pronto',f'{V(ncob,0)} m², {V(ncob/4.8,0)}% do lote'],['Recuo da frente','5,00 m'],['Lado esquerdo','1,50 m, corredor dos canos e do gás'],['Lado direito, nos quartos','3,05 m'],['Fundo','4,15 m']])+'<h3>O que fica onde</h3>'+ul('<b>Corredor da esquerda:</b> esgoto a 0,80 m da divisa, chuva a 0,42 m, casinha do gás e descidas da calha.','<b>Jardim da frente:</b> tanque e sumidouro, longe do caminho dos carros.','<b>Pátio:</b> água e energia do depósito passam por trás da piscina.','<b>Fundo:</b> jardim dos quartos e o lugar do poço.')+'<h3>Distâncias que mandaram na posição</h3>'+tab(['De','Até','Fica','Mínimo'],[['Tanque','divisa e casa',V(Z.TQ[1]-.8)+' m e '+V(5-Z.TQ[1]-.8)+' m','1,50 m'],['Sumidouro','divisa da frente',V(Z.SU[1]-.75)+' m','1,50 m'],['Sumidouro','poço',V(math.hypot(Z.SU[0]-Z.PO[0],Z.SU[1]-Z.PO[1]))+' m','15 a 20 m'],['Botijão','fogo, tomada e janela','mais de 1,50 m','1,50 m']])+'<p class="s">Mínimos tirados de material da UFPR sobre a NBR 7229 e da norma NPT 028, dos bombeiros do Paraná. O valor de Pernambuco pode ser outro: confirmar na prefeitura e nos bombeiros.</p>'+at('Conferir as medidas do lote antes de marcar. Se a frente real for menor que 20,00 m, avisar antes de cavar: a diferença sai do pátio.')))
# ================= 6 PLANTA
p=ruas(ros(movel(fora(Pl(0,3.6,20,20.6,.3,.95)).r(1.65,5.15,6.85,19.7,'#fff').r(6.6,15.05,16.8,19.7,'#fff').r(16.5,10.65,19.85,12.5,'#fff')).par().nomes(bg='#ffffffcc'),18.8,19.6))
p.t(8.5,13.2,'Varanda',14).t(13.1,10,'Piscina, no futuro',14).t(18.1,9.9,'Garagem',14).t(13.2,5.65,'Passarela coberta',13)
q1=[]
for r in D['R']:
    if r[0]=='Circulação' and r[6]==1: continue
    n=NM.get(r[0],r[0]); a=(r[3]-r[1])*(r[4]-r[2]); q1.append([n,f'{V(r[3]-r[1])} × {V(r[4]-r[2])}' if n!='Circulação' else '9,85 × 1,10',V(a if n!='Circulação' else 10.84,1),'1 e 2' if n=='Circulação' else r[6]])
pg(cols('1.75fr 1fr',p.svg(),'<h2>Planta da casa</h2>'+tab(['Ambiente','Largura × fundo','m²','Etapa'],sorted(q1,key=lambda r:str(r[3])))+'<h3>Sala, jantar e cozinha</h3>'+ul('A mesa é solta: 1,35 m até o sofá, 0,80 m até a ilha e 2,05 m até o vidro, que é a passagem principal.','A bancada segue a ordem de uso: despensa, micro-ondas, fogão, preparo, cuba e geladeira.','Um metro livre entre a bancada e a ilha, com a porta do forno aberta de um lado e gente passando do outro.')+'<h3>Cores</h3>'+ul('Laranja: porta de fora. Branco: porta de dentro. Azul: janela e vidro.')))
# ================= 7 MEDIDAS
p=Pl(1.5,4.7,16.95,19.85,1.2,.95); p.r(1.65,5.15,6.85,19.7,'#fff').r(6.6,15.05,16.8,19.7,'#fff').par(dep=0); p.nomes(1,12,dep=0)
p.cx(1.5,7,4.1).cx(1.5,2.2,4.6).cx(2.2,4.4,4.6).cx(4.4,5.4,4.6).cx(5.4,6.3,4.6).cx(6.3,7,4.6).cy(.95,5,19.85)
for a,b in((5,10.75),(10.75,12.05),(12.05,13.4),(13.4,14.4),(14.4,15.2),(15.2,16.0),(16.0,19.85)): p.cy(1.35,a,b,z=11.5)
for a,b in((5,6.6),(6.6,10.0),(10.0,10.6),(10.6,12.2),(12.2,13.2),(13.2,13.9),(13.9,14.9)): p.cy(7.45,a,b,z=11.5)
for a,b in((1.5,2.3),(2.3,4.1),(4.1,5.4),(5.4,6.1),(6.1,7.4),(7.4,9.2),(9.2,10.4),(10.4,11.1),(11.1,12.0),(12.0,12.8),(12.8,14.3),(14.3,16.1),(16.1,16.95)): p.cx(a,b,20.1,z=11.5)
p.cx(1.5,16.95,20.6).cx(7,8.2,14.55,z=11.5).cx(8.2,11.2,14.55).cx(11.2,16.95,14.55).cy(17.4,14.9,19.85).cx(7,16.95,14.1)
pg(cols('1.9fr 1fr',p.svg(),'<h2>Planta com medidas</h2><p>As medidas em volta vão de face a face da parede. As de dentro são livres, sem contar o reboco e o azulejo.</p>'+tab(['Porta ou janela','Vão da obra','Do piso'],[['Entrada','0,90 × 2,10','0'],['Vidro da sala','3,40 × 2,10','0'],['Serviço e lazer','0,80 e 0,70 × 2,10','0'],['Quartos','0,80 × 2,10','0'],['Banheiros e closet','0,70 × 2,10','0'],['Depósito','0,80 × 2,10','0'],['Janela da frente','2,20 × 1,20','0,90'],['Cozinha, esquerda','1,30 × 1,20','0,90'],['Cozinha, direita','1,60 × 1,20','0,90'],['Quartos 1 e 2','1,80 × 1,20','0,90'],['Suíte','1,80 × 1,20','0,90'],['Corredor dos quartos','3,00 × 1,20','0,90'],['Banheiros, closet e circulação','0,60 a 0,80 × 0,60','1,50'],['Suíte, alta','1,50 × 0,50','1,60']])+at('A parede desenhada tem 15 cm. Bloco de 14 cm com reboco dos dois lados fica com 17 a 18 cm. Marcar pelo eixo e medir o móvel depois do reboco.')))
# ================= 8 CORTES
za,zq=Z.za,Z.zq
def zr(x): return za(x)-Z.T1
c=Ct(21.4,7.5,44); o=.7; Xq=lambda x:x+o; B0=1.9
def bb(c,a,z0,b,z1,f,**k): return c.r(a+o,z0+B0,b+o,z1+B0,f,**k)
bb(c,0,-1.1,20,0,TE); bb(c,0,-.3,.15,2.2,'#bbb'); bb(c,1.5,-.18,7,F,CO)
for x in(1.5,6.85): bb(c,x-.27,-.9,x+.42,-.6,CO); bb(c,x,-.6,x+.15,-.18,CO); bb(c,x,F,x+.15,C-.2,BL); bb(c,x,C-.2,x+.15,C,CO); bb(c,x,C,x+.15,zr(x),BL)
bb(c,1.65,C-.02,6.85,C+.0,'#eee'); bb(c,1.5,C,7,C+.195,MA_)
for x,_,_ in Z.TER1[:4]: bb(c,x-.03,zr(x)-.12,x+.03,zr(x),MA_)
c.p([(1+o,zr(1)+B0),(1+o,za(1)+B0),(7.5+o,za(7.5)+B0),(7.5+o,zr(7.5)+B0)],'#8fa0ab')
bb(c,7,-.1,10,F-.03,CO); c.p([(7+o,2.81+B0),(7+o,2.88+B0),(10.4+o,2.54+B0),(10.4+o,2.47+B0)],'#8fa0ab'); bb(c,9.85,F,9.99,2.4,MA_); bb(c,9.67,-.6,10.17,-.05,CO)
bb(c,11.6,-1.0,14.6,0,'#cfe8f1'); bb(c,16.35,-.18,20,F,CO)
for x in(16.35,19.85): bb(c,x,F,x+.15,C-.2,BL); bb(c,x,C-.2,x+.15,C,CO); bb(c,x,C,x+.15,3.98,BL)
bb(c,16.05,-.9,16.8,-.6,CO); bb(c,19.5,-.9,20,-.6,CO); bb(c,16.35,-.6,16.5,-.18,CO); bb(c,19.85,-.6,20,-.18,CO); bb(c,16.35,3.98,20,4.1,CO); bb(c,17.4,4.13,18.95,5.05,'#7fa7cf')
for x,z,t in((4.2,1.2,'Sala'),(8.95,.8,'Varanda'),(13.1,-.5,'Piscina, no futuro'),(18.2,1.6,'Depósito'),(18.18,4.6,'2.000 L')): c.t(x+o,z+B0,t,15,a='middle')
c.cz(3+o,F+B0,C+B0).cz(1.1+o-.05,B0,zr(1)+B0).cz(7.75+o,B0,za(7.5)+B0).cz(16.1+o,B0,4.1+B0).cz(20.35+o,B0,5.1+B0).cx(o,1.5+o,.3).cx(1.5+o,7+o,.3).cx(10+o,16.35+o,.3).cx(16.35+o,20+o,.3)
ca=c.svg()
c=Ct(21.4,6.5,44); o=.2; yb=lambda y:y-4
def b2(y0,z0,y1,z1,f): return bb(c,yb(y0),z0,yb(y1),z1,f)
b2(4,-1.1,24,0,TE); b2(23.85,-.3,24,2.2,'#bbb'); b2(5,F-.33,14.9,F,'#e9e4d8')
b2(14.9,-.18,19.85,F,CO)
for y in(14.9,16.15,19.7): b2(y-.25,-.9,y+.4,-.6,CO); b2(y,-.6,y+.15,-.18,CO); b2(y,F,y+.15,C-.2,BL); b2(y,C-.2,y+.15,C,CO); y in(14.9,19.7) and b2(y,C,y+.15,zq(y+.15)-.07,BL)
b2(15.05,C-.02,19.7,C,'#eee')
for y in Z.TER2: b2(y-.03,zq(y)-.23,y+.03,zq(y)-.07,MA_)
c.p([(yb(14.4)+o,zq(14.4)-.07+B0),(yb(14.4)+o,zq(14.4)+B0),(yb(20.35)+o,zq(20.35)+B0),(yb(20.35)+o,zq(20.35)-.07+B0)],'#8fa0ab')
b2(7,-1.0,13,0,'#cfe8f1')
for y,z,t in((10,-.5,'Piscina, no futuro'),(15.6,1.2,'Corredor'),(18,1.2,'Quarto 2'),(21.8,.5,'Jardim'),(5.4,.6,'Pátio')): c.t(yb(y)+o,z+B0,t,12 if t=='Corredor' else 15,a='middle')
c.cz(yb(17)+o,F+B0,C+B0).cz(yb(14.2)+o,B0,zq(14.4)+B0).cz(yb(20.8)+o,B0,zq(20.35)+B0).cx(yb(14.9)+o,yb(19.85)+o,.3).cx(yb(19.85)+o,yb(24)+o,.3)
pg('<h2>Cortes e alturas</h2>'+cols('1fr','<h3>Corte A: pela sala, varanda, pátio e depósito, olhando da rua</h3>'+ca)+cols('2.35fr 1fr','<h3>Corte B: pelo pátio e pelo quarto 2. A rua fica à esquerda</h3>'+c.svg(),tab(['Altura','Da calçada'],[['Piso pronto','0,15'],['Fundo das sapatas','-0,90'],['Em cima da cinta e forro','2,95'],['Telha da sala, lado baixo',V(za(1))],['Telha da sala, lado alto',V(za(7.5))],['Telha dos quartos, pátio',V(zq(14.4))],['Telha dos quartos, fundo',V(zq(20.35))],['Lajinha da caixa','4,10'],['Em cima da caixa','5,10'],['Muros dos lados e do fundo','2,20'],['Muro da frente','2,07']])))
# ================= 9 FACHADAS
pg('<h2>Fachadas</h2>'+cols('1fr 1fr','<h3>Frente, ao norte</h3>'+foto('ff',(.17,.2,.87,.74))+'<h3>Lado esquerdo, a leste</h3>'+foto('fe',(.17,.2,.87,.74)),'<h3>Fundos, ao sul</h3>'+foto('fb',(.13,.2,.83,.74))+'<h3>Lado direito, a oeste</h3>'+foto('fd',(.13,.2,.83,.74)))+cols('1fr 1fr 1fr',ul('<b>Parede da frente da sala:</b> pedra clara ou textura. É a única com acabamento diferente.','<b>Outras paredes:</b> reboco liso com tinta clara, que esquenta menos.'),ul('<b>Beiral e calha:</b> cinza escuro.','<b>Janelas:</b> alumínio preto.','<b>Portas de fora:</b> madeira ou alumínio na cor madeira.'),ul('As cores podem ser trocadas no 3D, na aba Cores, que também copia a lista para a loja.','Os muros, o carro, o cobogó e o jardim foram tirados do desenho para a casa aparecer inteira.')))
# ================= 10 GABARITO
p=Pl(0,3.6,20,20.6,1.1,.95); p.r(-.5,3.4,20.6,21.6,'#fbfaf5')
for b in Z.BAL: n,ax,cc,a,e=b[:5]; p.r(*((a,cc,e,cc+.15) if ax=='x' else (cc,a,cc+.15,e)),'#cfcabf')
ev=sorted({round(b[2]+.075,3) for b in Z.BAL if b[1]=='y'}); eh=sorted({round(b[2]+.075,3) for b in Z.BAL if b[1]=='x'})
for i,x in enumerate(ev): h_=21.2 if i+1 in(4,6,11) else 20.65; p.l([(x,4.1),(x,h_-.24)],'#1f5d8c',.9,'9 4').c(x,h_,.24,'#1f5d8c').t(x,h_,str(i+1),13,'#fff')
for i,y in enumerate(eh): h_=-.1 if i==3 else .45; p.l([(h_+.24,y),(19.8,y)],'#1f5d8c',.9,'9 4').c(h_,y,.24,'#1f5d8c').t(h_,y,'ABCDEFG'[i],13,'#fff')
for k,pp in Z.PIL.items(): p.r(pp[0],pp[1],pp[0]+pp[2],pp[1]+pp[3],'#b5382e'); a=Z.cen(pp); dx,dy={'P15':(-.3,-.3),'P23':(.3,-.3),'P12':(-.35,-.3),'P19':(.35,.3),'P18':(-.42,0),'P27':(.35,.3)}.get(k,(.42,-.2) if pp[2]<.2 else (0,.3)); p.t(a[0]+dx,a[1]+dy,k,12,'#8a2018',800,bg='#fbfaf5')
p.t(10,3.2,'RUA, a 5,00 m do eixo A menos 7,5 cm',13,'#555')
pg(cols('1.8fr 1fr',p.svg(),'<h2>Gabarito e eixos</h2>'+pronto('Lote limpo e medido. Divisas marcadas.')+'<div class="g" style="grid-template-columns:1fr 1fr">'+tab(['Eixo','x, da divisa esquerda'],[[i+1,V(x,3)] for i,x in enumerate(ev)])+tab(['Eixo','y, da rua'],[['ABCDEFG'[i],V(y,3)] for i,y in enumerate(eh)])+'</div>'+fz('Montar as tábuas a 0,60 m para fora das paredes, todas no mesmo nível.','Marcar o eixo 1 a partir da divisa esquerda e o eixo A a partir da rua.','Pôr um prego em cada eixo e esticar as linhas.','Descer o prumo no cruzamento para achar cada pilar.')+chk('Diagonal da frente do L, de fora a fora, 5,00 a 14,90: <b>11,33 m</b> nas duas.','Diagonal dos quartos, 1,50 a 16,95: <b>16,22 m</b> nas duas.','Da divisa direita até os quartos: 3,05 m.')+'<p class="s">Os pilares de P19 em diante são da 2ª etapa, mas já entram no gabarito. O eixo é o meio da parede de 15 cm.</p>')+'',FASE(1))
# ================= 11 MUROS
c=Ct(3.6,4.4,100); G0=1.7
c.r(0,.0,3.6,G0,TE); 
for x in(.3,2.9): c.r(x+.075-.125+.025,G0-1.5,x+.075+.125+.025,G0-.3,CO).r(x,G0-.02,x+.2,G0+2.2,CO); [c.l([(x+d,G0-1.4),(x+d,G0+2.15)],w=2.5) for d in(.05,.15)]
c.r(.1,G0-.3,3.3,G0-.02,CO)
for i in range(10):
    z=G0+i*.2; [c.r(a,z,min(b,2.9),min(z+.19,G0+2.1),BL,'#a5633c',.8) for a,b in([(.5,.9),(.91,1.3),(1.31,1.7),(1.71,2.1),(2.11,2.5),(2.51,2.9)] if i%2 else [(.5,.7),(.71,1.1),(1.11,1.5),(1.51,1.9),(1.91,2.3),(2.31,2.7),(2.71,2.9)])]
c.r(.3,G0+2.08,3.1,G0+2.2,CO).l([(.32,G0+2.14),(3.08,G0+2.14)],w=2.5).l([(.12,G0-.08),(3.28,G0-.08)],w=2.5).l([(.12,G0-.25),(3.28,G0-.25)],w=2.5)
c.cz(3.5,G0,G0+2.2).cz(3.5,G0-1.5,G0-.3).cx(.4,3.0,G0+2.32,'até 2,60').t(1.7,G0-.16,'viga 15 × 28',14,a='middle').t(1.7,G0-.8,'brocas de 25 cm',14,a='middle').t(1.7,.1,'terra firme',13,'#6b5a40','middle')
p=Pl(0,0,20,24,.7,1.25).lote(); p.r(1.5,5,7,19.85,'#e6e2d8').r(6.65,14.9,16.95,19.85,'#e6e2d8').r(16.35,10.5,20,12.65,'#e6e2d8').t(4.2,10,'casa',15).t(10,23.3,'fundo: 19,70 m').t(.6,12,'esquerda: 23,85 m',rot=-90).t(19.35,18.3,'direita: 11,35 m',rot=-90).t(19.35,6,'direita: 10,35 m',rot=-90).t(10,.65,'frente, na fase 10: 15,25 m')
Lm=23.85+10.35+11.35+19.7; nb=4*1; import math as m_
nbr=sum(m_.ceil((L-.3)/2.6)+1 for L in(23.85,10.35,11.35,19.7))
pg(cols('1fr 1.05fr 1fr',p.svg()+tab(['Muro','Altura','Comprimento'],[['Lados e fundo','2,20 m',V(Lm)+' m'],['Frente','2,07 m','15,25 m']]),'<h3 style="margin-top:0">Muro, visto de frente</h3>'+c.svg('max-height:200mm')+'<p class="s">Os blocos são de 14 × 19 × 39 cm, trançados.</p>','<h2>Muros</h2>'+pronto('Divisas medidas. Conversa com os vizinhos sobre o que já existe.')+tab(['Peça','Medida e ferro'],[['Broca','25 cm, 1,20 m embaixo da viga, 4 ferros de 8, estribo de 5 a cada 20 cm'],['Viga','15 × 28 cm, 4 ferros de 8, estribo de 5 a cada 20 cm'],['Pilarete','15 × 20 cm, 4 ferros de 10 que nascem na broca'],['Cinta','canaleta com 2 ferros de 8 e pingadeira em cima'],['Junta','1 cm com isopor a cada 10 m, entre dois pilaretes']])+fz('Aproveitar o muro que estiver firme e no prumo.','Furar as brocas a cada 2,60 m ou menos. Concretar no mesmo dia.','Montar a viga e deixar os ferros do pilarete em pé.','Levantar os blocos e encher os pilaretes a cada 1,00 m.','Deixar no pé do muro dos fundos e da direita um caminho para a água do morro (página 23).')+f'<p><b>Lados e fundo:</b> {nbr} brocas, {V(Lm*2.0*12.5*1.05,0)} blocos e cerca de {V(nbr*(.0589+.066)+Lm*(.042+.012),1)} m³ de concreto.</p>'+at('Este muro fecha o lote. Ele não segura terra. Se o terreno do morro encostar mais alto que o lote, a parte de baixo vira arrimo e pede outra conta.')),FASE(2))
# ================= 12 SAPATAS
def funda(p,et=(1,2),lab=1):
    for k,v in Z.SAP.items():
        if v['e'] in et: p.r(*v['r'],'#ded8ca','#777',1)
    for b in Z.BAL:
        n,ax,cc,a,e,ee=b[:6]
        if ee in et: p.r(*((a,cc,e,cc+.15) if ax=='x' else (cc,a,cc+.15,e)),'#8fb0c6','#4d7690',.7)
    for k,pp in Z.PIL.items():
        if pp[4] in et or k in('P20','P24','P28'): p.r(pp[0],pp[1],pp[0]+pp[2],pp[1]+pp[3],'#b5382e')
    if lab:
        for k,v in Z.SAP.items():
            if v['e'] in et: r=v['r']; p.t((r[0]+r[2])/2,r[1]-.18,k,11.5,'#fff',700,bg='#222')
        for b in Z.BAL:
            n,ax,cc,a,e,ee=b[:6]
            if ee in et: x,y=((a+e)/2,cc+.075) if ax=='x' else (cc+.075,(a+e)/2+.35); p.t(x,y,n,11,'#1f4d6b',700,bg='#fff')
    return p
p=funda(Pl(1.5,5,20,19.85,1,.95)); p.cx(1.575,6.925,4.45).cy(1.0,5.075,12.925).cy(1.0,12.925,19.775).cx(6.925,16.875,20.45).l([(7.0,14.6),(7.0,20.2)],'#c4271b',2,'6 4').t(8.3,13.95,'junta das etapas',12,'#c4271b',700)
sr=[]
for k,v in Z.SAP.items():
    r=v['r']; w,h=r[2]-r[0],r[3]-r[1]; sr.append([f'<b>{k}</b>',v['n'],sz(w,h),(V(v['s15']) if len(v['p'])==1 else (f'{V(v["s15"])} × 2,45' if k=='S31' else 'igual')),V((r[0]+r[2])/2),V((r[1]+r[3])/2),V(v['N']/9.81,1)])
half=-(-len(sr)//2); hd=['','Pilar','Solo 1,0','Solo 1,5','x','y','t']
pg(cols('1.35fr 1fr',p.svg('max-height:178mm')+cols('1fr 1fr 1fr',pronto('Gabarito conferido. Cava de teste aberta. Canos que cruzam o baldrame à mão (página 14).')+'<p class="s">x é da divisa esquerda e y da rua, até o meio da sapata. t é o peso que chega, em toneladas. Uma medida só quer dizer sapata quadrada.</p>',fz('Abrir as cavas com 10 cm de folga de cada lado, até 0,90 m.','Bater o fundo. Magro de 5 cm.','Pôr a malha e os ferros do pilar.','Concretar a sapata com 30 cm de altura.'),chk('Chão firme em todas as cavas.','Meio da sapata embaixo do pilar.','S31 encostada na divisa: B19 e B20 inteiros até D1 e D3.')),'<h2>Sapatas e baldrames</h2><div class="g" style="grid-template-columns:1fr 1fr;gap:4mm">'+tab(hd,sr[:half],'pq')+tab(hd,sr[half:],'pq')+'</div>'+'<h3>Qual coluna usar</h3>'+tab(['Barra de ferro de 12,5 no fundo da cava, com o peso de uma pessoa','Usar'],[['Entra menos de 5 cm','Solo 1,5'],['Entra de 5 a 15 cm','Solo 1,0'],['Entra mais, ou o fundo tem água, lixo ou aterro','parar e rever']])+tab(['Baldrames','1ª etapa','2ª etapa'],[['Tamanho','15 × 30 cm','15 × 30 cm'],['Topo','0,12 m','0,12 m'],['Comprimento',V(LB[1],1)+' m',V(LB[2],1)+' m'],['Concreto, com as sapatas',V(Q['csap'][0]+Q['cbal'][0],1)+' m³',V(Q['csap'][1]+Q['cbal'][1],1)+' m³']])+'<p class="s">O teste da barra é uma triagem de obra. Uma sondagem dá o número certo e pode diminuir as sapatas. As sapatas S12, S15 e S18 servem as duas etapas.</p>'),FASE(3))
# ================= 13 ARMAÇÃO
c=Ct(3.75,2.35,140); c.r(0,0,3.75,1.5,TE,'none').r(.95,.15,1.75,.2,'#bfb8a8').r(1,.2,1.7,.5,CO).r(1.28,.5,1.42,1.12,CO).r(.55,1.02,2.2,1.32,CO).r(1.28,1.32,1.42,2.3,'#eee7da')
for x in(1.31,1.39): c.l([(x-.12 if x<1.35 else x+.12,.27),(x,.27),(x,2.2)],w=3)
c.l([(1.05,.4),(1.05,.25),(1.65,.25),(1.65,.4)],w=3); [c.c(1.1+i*.125,.268,3.4) for i in range(5)]; [c.l([(1.295,z),(1.405,z)],'#1f5d8c',2) for z in(.6,.72,.84,.96,1.4,1.52,1.64,1.76,1.88,2.0)]
[c.l([(.58,z),(2.17,z)],w=3) for z in(1.07,1.27)]
c.n(1.65,.33,2.05,.45,'malha de 10 a cada 15 cm, dobra de 10 cm').n(1.39,.8,2.05,.78,'4 ferros de 10, do pé da sapata ao pilar').n(1.4,1.64,2.05,1.7,'estribo de 5 a cada 12 cm').n(2.1,1.2,2.3,1.42,'baldrame').n(1.7,.17,2.05,.12,'concreto magro, 5 cm').cz(.88,.2,.5,'0,30').cz(.45,.2,1.1,'0,90 até a calçada').t(1.8,2.05,'espera de 60 cm acima do piso',13)
s1=c.svg()
def vg(n,top,bot,t,h=30,b=15):
    c=Ct(26,42,5.2); c.r(4,6,4+b,6+h,CO).r(4+3,6+3,4+b-3,6+h-3,'none','#1f5d8c',2)
    for k,z in((bot,6+4),(top,6+h-4)): [c.c(4+4+(b-8)*(i/(k-1)),z,4) for i in range(k)]
    c.t(4+b/2,2.3,t,13,a='middle',w=700); return c.svg('max-height:52mm')
bv=[[f'<b>{b[0]}</b>',f'{V(b[4]-b[3])}',V(Z.VAO[b[0]]["L"]),Z.VAO[b[0]]['fer'],Z.VAO[b[0]]['fer']] for b in Z.BAL]
pg(cols('1.25fr 1fr','<h3 style="margin-top:0">Sapata, baldrame e pé do pilar, em corte</h3>'+s1+'<h3>Baldrame cortado</h3><div class="g" style="grid-template-columns:1fr 1fr 1fr 2fr">'+vg(2,2,2,'2 e 2 de 10')+vg(3,3,3,'3 e 3 de 10')+vg(3,3,3,'3 e 3 de 12,5')+'<div>'+ul('O mesmo ferro embaixo e em cima, porque a parede empurra para baixo no meio do vão e para cima em cima do pilar.','Estribo de 5 mm a cada 15 cm.','Emenda: 50 cm no ferro de 10 e 65 cm no de 12,5. Embaixo, emendar perto do pilar. Em cima, no meio do vão.','No canto, dobrar 30 cm para dentro da outra viga.')+'</div></div>'+cols('1fr 1fr',tab(['Concreto em volta do ferro',''],[['Sapata','5 cm'],['Baldrame','4 cm'],['Pilar','3 cm'],['Cinta e viga','2,5 cm']]),parada(1,'Fundo das cavas, malhas, esperas dos pilares e furos dos canos, tudo antes do concreto.')),'<h2>Armação da fundação</h2>'+tab(['Baldrame','Comprimento','Maior vão','Ferro embaixo','Ferro em cima'],bv)+'<h3>Malha das sapatas</h3>'+tab(['Sapata de','Ferros de 10 em cada sentido'],[['0,60 e 0,65 m','5'],['0,70 e 0,75 m','6'],['0,80 e 0,85 m','6'],['S31, 0,50 × 2,45 m','4 no comprido e 17 no curto']])+chk('Malha apoiada em espaçador de 5 cm, não em pedra ou bloco.','4 ferros em cada pilar, no prumo e amarrados.','S12, S15 e S18 com os ferros dos dois pilares.','Baldrame com ferro de cima inteiro sobre os pilares.')),FASE(3))
#canos
COR={'aguaf':'#1c63b0','aguar':'#4b97cf','aguap':'#3fb0d0','esg':'#8a4f27','pia':'#8f9a2e','chuva':'#1fa39a','eluz':'#d99a00','etom':'#e0651a','echu':'#c4271b','ear':'#3f8a4a','efor':'#7a57a5','eali':'#3a1f5b','evaz':'#d6418f'}
def canos(p,sel,w=3.2,dn=0,off=0):
    for r in Z.RUN:
        if not sel(r): continue
        for P in r['P']:
            L=[P[0]]
            for a in P[1:]:
                if math.dist(L[-1][:2],a[:2])>.03: L.append(a)
            if len(L)>1: p.l([(x[0]+off,x[1]) for x in L],COR[r['m']],w*(1.25 if r['dn']>=100 else 1))
            for a,b in zip(P,P[1:]):
                if abs(a[0]-b[0])+abs(a[1]-b[1])<.02 and abs(a[2]-b[2])>.3: p.c(a[0],a[1],.065*p.e,'#fff',COR[r['m']],2)
    return p
def cxs(p,ks=None):
    for k,(x,y,z,t) in Z.CXS.items():
        if ks and k not in ks: continue
        p.r(x-.25,y-.25,x+.25,y+.25,'#fff','#333',1.5).t(x,y,k[2:] if k[:2]=='CE' else k[1],12,'#222',800)
    return p
def tanques(p): return p.c(*Z.TQ[:2],.8,'#cfdcea','#3f6f9e',2).t(2.6,2.75,'Tanque',12.5).t(2.6,2.35,'3.000 L',12,w=400).c(*Z.SU[:2],.75,'#edd0bd','#8a4f27',2).t(9.2,2.5,'Sumidouro',11.5)
# ================= 14 CANOS NO CHÃO
p=Pl(0,0,17,21.6,.4,1.0); p.r(0,0,17.4,22,'#fbfaf5').par('#cfcabf',0,dep=0); tanques(p); canos(p,lambda r:r['m'] in('esg','pia') and r['g']!='calh1'); cxs(p,['CE1','CE2','CE3','CE4','CG'])
p.cy(1.25,2.5,11.2,'8,70').cy(1.3,11.2,14.2).cy(1.25,14.2,20.5).cx(.8,5.3,21.0).cx(5.3,10.3,21.0).cx(0,.8,8,'0,80').cx(.8,1.8,1.4).cx(3.4,8.45,1.4)
fb={'B1':'esquerda','B2':'direita','B3':'da frente','B9':'do banheiro social','B21':'do depósito'}
fr=[[n.replace("Do ","do ",1) if 0 else n,f'{b}',V(x),V(y),f'{dn}'] for b,n,x,y,dn in Z.FUROS]
pg(cols('1.05fr 1fr',p.svg(),'<h2>Canos no chão e contrapiso</h2>'+leg(('#8a4f27','esgoto, 100 mm'),('#8f9a2e','pias, ralos e box, 50 e 75 mm'))+pronto('Baldrame concretado e impermeabilizado. Vasos escolhidos, para conferir a distância da parede.')+fz('Passar os canos por baixo do baldrame. Nenhum cano de 100 corta uma viga.','Pôr os tubos em pé que atravessam o baldrame, antes do concreto (tabela).','Aterrar em camadas de 15 cm.','Deitar os canos em cima de areia, com queda.','Fazer as caixas de inspeção com tampa.','Encher de água por uma hora.','Brita de 5 cm, lona, tela Q61 e contrapiso de 6 cm.')+cols('1fr 1fr','<h3>Caixas</h3>'+tab(['','x','y','Fundo do cano'],[[k[2:] if k[:2]=='CE' else 'Gordura',V(v[0]),V(v[1]),V(v[2])] for k,v in Z.CXS.items() if k!='CA'])+'<h3>Meio do ralo do vaso</h3>'+tab(['Vaso','x','y'],[['Social','5,30','18,14'],['Lazer','5,45','13,76'],['Suíte','10,30','17,94']]),'<h3>Tubos em pé no baldrame</h3>'+tab(['Tubo','Viga','x','y','mm'],fr,'pq')+'<p class="s">Um tubo por vez, no meio da viga, com o estribo afastado para os lados. Nunca dois juntos.</p>')+chk('Queda de 1 cm por metro no cano de 100 e 2 cm nos menores.','Nível da água parado por uma hora.','Contrapiso cortado com serra a cada 5 m na sala, com 2 cm de fundo.')+parada(2,'Canos cheios de água, antes do contrapiso.')),FASE(4))
# ================= 15 PAREDES
c=Ct(5.6,4.0,95); c.r(0,0,5.6,.4,CO)
for i in range(13):
    z=.4+i*.2; off_=0 if i%2 else -.2
    for j in range(-1,14):
        a=.3+off_+j*.4; b=a+.39; a=max(a,.3); b=min(b,5.3)
        if b-a<.05: continue
        if a<3.9 and b>1.9 and 1.3<=z-.4<2.5-.4: 
            if a<1.9: c.r(a,z,1.9,z+.19,BL,'#a5633c',.8)
            if b>3.9: c.r(3.9,z,b,z+.19,BL,'#a5633c',.8)
        elif z-.4<2.6: c.r(a,z,b,z+.19,BL,'#a5633c',.8)
c.r(1.9,1.3,3.9,2.5,'#d9ecf3').r(1.5,1.2,4.3,1.3,CO).r(1.5,2.5,4.3,2.7,CO).r(.0,.4,.3,3.0,CO).r(5.3,.4,5.6,3.0,CO).r(0,3.0,5.6,3.2,CO)
for z in(.8,1.2,1.6,2.0,2.4,2.8): c.l([(.05,z),(.8,z)],w=2).l([(5.55,z),(4.8,z)],w=2)
c.t(2.9,1.9,'janela',15,a='middle').t(2.9,2.6,'verga',14,a='middle').t(2.9,1.25,'contraverga',12,a='middle').t(2.8,3.1,'cinta',14,a='middle').t(2.8,.2,'baldrame',14,a='middle').t(.15,1.7,'pilar',13,rot=-90,a='middle').t(5.45,1.7,'pilar',13,rot=-90,a='middle').cx(1.5,1.9,3.35,'0,30 ou mais').cx(3.9,4.3,3.35,'0,30 ou mais').cx(1.9,3.9,3.6,'vão')
vr=[]
SEEN=set()
for o_ in D['O']:
    L=max(o_[2]-o_[0],o_[3]-o_[1]); k=(round(L,2),o_[5]>0,o_[4]=='c')
    if k in SEEN: continue
    SEEN.add(k); t=max(.3,math.ceil(.2*L/.05-1e-6)*.05); vr.append((L,V(L),'porta' if not o_[5] else 'janela','14 × 40, viga V1' if L>3 and not o_[5] else ('14 × 20, 2 de 10' if L>1.5 else '14 × 10, 2 de 8'),V(L+2*t),V(L+2*t) if o_[5] else '-'))
pg(cols('1.2fr 1fr','<h3 style="margin-top:0">Como a parede fecha</h3>'+c.svg()+cols('1fr 1fr',ul('Bloco cerâmico de vedação de 14 × 19 × 39 cm.','13 fiadas de 20 cm do piso até a cinta: 2,60 m.','Junta de 1 cm, cheia dos dois lados.'),ul('Primeira fiada em massa com impermeabilizante.','Meio bloco nas pontas, para as juntas não alinharem.','Parar a parede em degrau, nunca em dente.')),'<h2>Paredes, portas e janelas</h2>'+pronto('Contrapiso feito e baldrame pintado. Medidas das portas e janelas compradas ou fechadas.')+fz('Assentar a primeira fiada inteira e conferir os cômodos com a trena.','Subir os cantos, com prumo a cada 3 fiadas.','Deixar o vão do pilar e as pontas de ferro de 5 a cada 2 fiadas.','Parar no peitoril, pôr a contraverga e continuar.','Pôr as vergas e fechar até 2,60 m do piso.','Fechar o corredor em x = 6,50 com parede provisória.')+'<h3>Vergas e contravergas</h3>'+tab(['Vão','Tipo','Verga','Comprimento','Contraverga'],[r[1:] for r in sorted(vr)])+chk('Prumo e nível em todos os cantos.','Vãos com 1 cm de folga de cada lado.','Contraverga em todas as janelas.','Corredor com 1,10 m livres.')),FASE(5))
# ================= 16 TRINCAS
def mini(k):
    c=Ct(100,70,3.0)
    if k==0: c.r(5,8,95,62,BL).r(35,25,65,48,'#d9ecf3').r(22,20,78,25,CO).r(22,48,78,54,CO); c.l([(24,22.5),(76,22.5)]).l([(24,51),(76,51)]); [c.l([(a,b),(a+d,b+e)],'#222',1.5,'4 3') for a,b,d,e in((35,25,-9,-13),(65,25,9,-13),(35,48,-8,12),(65,48,8,12))]; c.t(50,36,'vão',14,a='middle').cx(22,35,58,'30')
    if k==1: c.r(8,8,18,60,BL).r(82,8,92,60,BL).r(45,8,55,60,BL).r(5,60,95,68,CO); [c.l([(6,z),(94,z)]) for z in(62,66)]; c.r(5,2,95,8,'#8fb0c6').t(50,40,'',12).t(30,30,'cinta em',13,a='middle').t(30,24,'cima de tudo',13,a='middle').t(70,30,'baldrame',13,a='middle').t(70,24,'embaixo de tudo',13,a='middle')
    if k==2: c.r(5,8,46,64,BL).r(50,8,95,60,BL).r(46,8,50,64,'#fff','#c4271b').r(5,2,46,8,CO).r(50,2,95,8,CO); c.t(25,36,'1ª etapa',14,a='middle').t(73,36,'2ª etapa',14,a='middle').t(48,67,'junta de 2 cm',12,'#c4271b','middle')
    if k==3: c.r(40,4,58,66,CO); [c.r(a,z,b,z+9,BL) for z in range(5,60,10) for a,b in((4,39),(59,96))]; [c.l([(18,z),(80,z)],w=2.5) for z in(14.5,34.5,54.5)]; c.t(49,62,'pilar',12,a='middle')
    if k==4: c.r(5,8,95,60,'#efe8da').r(46,8,54,60,CO); c.r(33,8,67,60,'none','#1f5d8c',1.5,'stroke-dasharray="3 3"'); [c.l([(33,z),(67,z)],'#1f5d8c',.8) for z in range(12,60,6)]; [c.l([(x,8),(x,60)],'#1f5d8c',.8) for x in range(37,67,6)]; c.t(50,65,'tela no reboco, 20 cm para cada lado',12,a='middle')
    if k==5: c.r(5,8,95,56,BL).r(5,56,95,64,CO); c.r(8,8,12,56,'#1c63b0').t(16,30,'em pé: certo',12).r(45,30,92,34,'#c4271b').t(68,40,'deitado: errado',12,a='middle')
    return c.svg()
T=[('Canto de porta e janela','A força da parede desvia do vão e abre trinca na diagonal.','Verga em cima e contraverga embaixo, passando 30 cm de cada lado, ou 20% do vão se for mais.','15'),('Parede que se mexe sozinha','O chão cede um pouco e cada parede desce de um jeito.','Baldrame embaixo e cinta em cima, sem parar em canto nenhum. A casa trabalha inteira.','12 e 18'),('Emenda da 1ª com a 2ª etapa','A parte velha já assentou. A nova ainda vai assentar.','Junta de 2 cm do baldrame ao telhado, com isopor, e mastique só na face. As sapatas da emenda são as mesmas.','30'),('Encontro do pilar com o bloco','Concreto e bloco encolhem diferente.','2 ferros de 5 a cada 2 fiadas, 50 cm dentro do bloco. Encher o pilar com a parede já pronta.','17'),('Reboco em cima de dois materiais','A massa racha na linha em que o material muda.','Tela galvanizada em cima de pilar, cinta, verga e corte de cano.','28'),('Corte na parede','O corte deitado tira a força do bloco.','Cano só em pé. Na horizontal, por cima do forro ou enterrado.','22 e 25')]
pg('<h2>Contra trincas: o que segura cada uma</h2><div class="tri">'+''.join(f'<div>{mini(i)}<h3>{a}</h3><p><b>Por que abre:</b> {b}</p><p><b>O que fazer:</b> {c_} <span class="s">Página {d}.</span></p></div>' for i,(a,b,c_,d) in enumerate(T))+'</div>'+cols('1fr 1fr 1fr',tab(['Tempo também evita trinca',''],[['Molhar o concreto','7 dias'],['Reboco depois da parede','28 dias'],['Piso depois do contrapiso','28 dias'],['Pintura depois do reboco','30 dias']]),ul('<b>Contrapiso:</b> tela Q61, lona embaixo e corte de serra a cada 5 m.','<b>Forro:</b> 1 cm solto da parede, com tabica. O telhado mexe com o calor.','<b>Muro:</b> junta a cada 10 m, solto da casa e do depósito.'),at('Trinca fina, mais estreita que um cartão, costuma ser só do reboco. Trinca que atravessa a parede, cresce ou deixa um lado mais alto: marcar com data, medir por um mês e chamar o responsável.','Se aparecer'))+'<p class="s">Passagem da verga: texto técnico da Sienge sobre vergas e contravergas. Nenhuma casa fica livre de toda fissura. Estas medidas evitam as que vêm de erro de obra.</p>',FASE(5))
# ================= 17 PILARES
c=Ct(48,26,8); c.r(4,6,34,20,CO).r(7,9,31,17,'none','#1f5d8c',2.5); [c.c(x,z,6) for x in(8.2,29.8) for z in(10.2,15.8)]; c.n(29.8,15.8,36,21,'4 de 10').n(31,12,36,13,'estribo').n(33,7,36,7,'3 cm').cx(4,34,2.5,'30 cm').cz(1.8,6,20,'14')
c2=Ct(2.6,4.1,95); c2.r(.2,0,2.2,.3,'#8fb0c6').r(.85,.3,1.15,2.9,CO).r(.2,2.9,2.2,3.1,CO); [c2.l([(x,.02),(x,3.05)]) for x in(.9,1.1)]; [c2.l([(.88,.35+i*.12),(1.12,.35+i*.12)],'#1f5d8c',1.6) for i in range(21)]; c2.l([(.93,0),(.93,.9)],'#222',2.5).l([(1.07,0),(1.07,.9)],'#222',2.5); c2.cz(.6,.3,2.9,'2,60').cz(1.5,.3,.9,'emenda 0,60').t(1.3,3.0,'cinta',14).t(1.3,.15,'baldrame',14).t(1.3,1.9,'encher em 2 vezes,',13).t(1.3,1.72,'batendo na forma',13)
pr=[[f'<b>{k}</b>',V(Z.cen(p_)[0]),V(Z.cen(p_)[1]),'na largura' if p_[2]>p_[3] else 'no fundo',V(Z.R[k]/9.81,1)] for k,p_ in Z.PIL.items()]
pl_=Pl(1.5,5,20,19.85,.5,1.15); [pl_.r(*((b[3],b[2],b[4],b[2]+.15) if b[1]=='x' else (b[2],b[3],b[2]+.15,b[4])),'#e0dbd0') for b in Z.BAL]
for k,pp in Z.PIL.items():
    pl_.r(pp[0],pp[1],pp[0]+pp[2],pp[1]+pp[3],'#b5382e' if pp[4]==1 else '#1f5d8c'); a=Z.cen(pp); dx,dy={'P15':(-.3,-.35),'P23':(.35,-.35),'P12':(-.4,-.35),'P19':(.4,.35),'P18':(-.5,-.1),'P27':(.4,.35)}.get(k,(.5,-.2) if pp[2]<.2 and pp[0]<19 else ((-.5,0) if pp[2]<.2 else (0,-.35))); pl_.t(a[0]+dx,a[1]+dy,k,12.5,'#222',800,bg='#fff')
PLP=pl_.svg('max-height:96mm;margin:2mm 0')+leg(('#b5382e','1ª etapa'),('#1f5d8c','2ª etapa'))
n3=12; T3=[pr[i:i+n3] for i in range(0,36,n3)]
pg(cols('.8fr 1.9fr .95fr','<h3 style="margin-top:0">Pilar, visto de cima</h3>'+c.svg()+'<h3>Pilar, de lado</h3>'+c2.svg('max-height:150mm'),'<h2>Pilares</h2><p>Todos de 14 × 30 cm. x e y vão até o meio do pilar.</p><div class="g" style="grid-template-columns:1fr 1fr 1fr;gap:4mm">'+''.join(tab(['','x','y','30 cm','t'],t,'pq') for t in T3)+'</div>'+ul('<b>P1 a P18 e D1 a D4:</b> 1ª etapa. <b>P19 a P32:</b> 2ª etapa.','<b>30 cm:</b> o lado comprido fica na largura do lote (paralelo à rua) ou no fundo (indo da rua para trás).','<b>D1 a D4:</b> sobem até a lajinha da caixa, com 3,83 m do piso.','<b>t:</b> peso que o pilar leva, em toneladas. Um pilar deste tamanho aguenta muito mais. O tamanho veio da parede e do vento.')+PLP+'<h3>Por que tantos</h3><p>Cada pilar trava um canto ou um encontro de paredes, com no máximo 4,20 m entre um e outro. É ele que impede a parede solta de balançar com o vento, já que a casa não tem laje.</p>',pronto('Paredes levantadas dos dois lados do pilar.')+fz('Limpar o pé do pilar e o arranque.','Montar 4 ferros de 10 com estribo de 5 a cada 12 cm.','Fechar a forma por fora e por dentro.','Molhar a forma e o bloco.','Encher até embaixo da cinta, em duas vezes.','Tirar a forma com 3 dias.')+chk('Ferro da parede entrando no pilar.','Espaçador de 3 cm.','Emenda de 60 cm com o arranque.','Ferro sobrando 50 cm para dobrar na cinta.','Nenhum cano dentro do pilar.')),FASE(5))
# ================= 18 CINTA
p=Pl(1.5,5,20,19.85,.7,1)
p.par('#e4dfd4',0)
for n,ax,cc,a,e,ee in Z.CIN: p.r(*((a,cc,e,cc+.15) if ax=='x' else (cc,a,cc+.15,e)),'#e6a06a' if ee==1 else '#f0cdb0','#a35a22',.8)
for a in((16.35,10.5,20,10.65),(16.35,12.5,20,12.65),(16.35,10.5,16.5,12.65),(19.85,10.5,20,12.65)): p.r(*a,'#e6a06a','#a35a22',.8)
p.r(*Z.VID['r'],'#b5382e').t(7.6,8.3,'V1',15,'#b5382e',800)
for pp in Z.PIL.values(): p.r(pp[0],pp[1],pp[0]+pp[2],pp[1]+pp[3],'#6b2a22')
p.t(4,9.5,'1ª etapa',15,'#a35a22').t(8.3,18,'2ª etapa',15,'#a35a22').t(18.2,11.5,'depósito',14,'#a35a22')
def sec(b,h,n,t,s_): 
    c=Ct(34,h+12,5); c.r(8,7,8+b,7+h,CO).r(10.5,9.5,8+b-2.5,7+h-2.5,'none','#1f5d8c',2); [c.c(x,z,4) for x in(12,8+b-4) for z in(11,7+h-4)]; c.cz(5,7,7+h,str(h)).cx(8,8+b,1.8,str(b)); return '<div>'+c.svg('max-height:44mm')+f'<p style="text-align:center"><b>{t}</b><br><span class="s">{s_}</span></p></div>'
c=Ct(120,60,4.2); c.r(10,0,25,60,'#e6a06a','#a35a22').r(10,44,120,59,'#e6a06a','#a35a22'); c.l([(13,2),(13,56),(60,56)],w=3).l([(22,2),(22,47),(60,47)],w=3).l([(118,56),(16,56),(16,20)],'#1f5d8c',3).l([(118,47),(19,47),(19,20)],'#1f5d8c',3); c.t(30,30,'cada ferro dobra 50 cm',24).t(30,20,'dentro da outra cinta',24)
pg(cols('1.15fr 1fr',p.svg('max-height:185mm')+cols('1fr 1fr 1fr 1.6fr',sec(15,20,4,'Cinta','4 de 8, estribo de 5 a cada 20 cm'),sec(14,40,4,'Viga V1','4 de 10, estribo de 5 a cada 15 cm'),sec(14,20,4,'Verga maior','2 de 10 e 2 de 8'),'<h3 style="margin-top:0">Canto da cinta, visto de cima</h3>'+c.svg()),'<h2>Cinta, vergas e viga</h2><p>A cinta de amarração é a viga fina que passa em cima de todas as paredes. Ela prende os pilares entre si, segura o telhado contra o vento e não deixa a parede abrir.</p>'+pronto('Pilares cheios até 2,60 m do piso, com os ferros para cima.')+fz('Pôr a V1 em cima da porta de vidro, de 2,10 a 2,50 m do piso, apoiada em P4 e P6. Escorar por 21 dias.','Fechar os blocos até 2,60 m do piso.','Montar a forma dos dois lados da parede.','Passar os 4 ferros de 8 direto por cima dos pilares.','Dobrar os ferros do pilar para dentro da cinta.','Deixar os ganchos do telhado: ferro de 6,3 em U, em cada apoio de madeira (página 20).','Concretar tudo no mesmo dia, em cada etapa.')+tab(['Peça','1ª etapa','2ª etapa'],[['Cinta, comprimento',V(LB[1]-11.6+12.4,1)+' m',V(LB[2],1)+' m'],['Topo','2,95 m da calçada','2,95 m da calçada'],['Viga V1','3,74 m entre pilares','não tem']])+chk('Cinta fechada em todos os cantos.','Ganchos do telhado no lugar.','Conduítes e canos por fora do concreto: passam em cima da cinta.','Topo no nível, para o forro.')+parada(3,'Ferros da cinta e da lajinha, antes do concreto.')),FASE(6))
# ================= 19 CAIXA
p=Pl(16.0,10.1,20.2,13.0,.35,.72); p.r(16.35,10.5,20,12.65,'#efece4','#444',2)
[p.l([(16.4,10.55+i*.15),(19.95,10.55+i*.15)],'#1f5d8c',.9) for i in range(15)]; [p.l([(16.45+i*.15,10.55),(16.45+i*.15,12.6)],'#b5382e',.9) for i in range(24)]
p.r(16.35,10.5,20,12.65,'none','#8a4f27',7).c(*Z.CX,.79,'#8fb3d6cc','#3f6f9e',3).t(*Z.CX,'caixa Ø 1,58',17).cx(16.35,20,13.0,z=17).cy(16.05,10.5,12.65,z=17)
for k in('D1','D2','D3','D4'): a=Z.PIL[k]; p.r(a[0],a[1],a[0]+a[2],a[1]+a[3],'#b5382e').t(Z.cen(a)[0]+(.35 if a[0]<18 else -.35),Z.cen(a)[1],k,16,'#8a2018',800,bg='#fff')
c=Ct(6.4,6.9,80); o=1.0; c.r(0,0,6.4,1.0,TE).r(o-.3,.1,o+.45,.4,CO).r(o+3.15,.1,o+3.65,.4,CO); [c.r(o+x,.4,o+x+.15,4.98,BL) for x in(0,3.5)]; c.r(o,.82,o+3.65,1.15,CO); [c.r(o+x,3.75,o+x+.15,3.95,CO) for x in(0,3.5)]; c.r(o,4.98,o+3.65,5.1,CO).r(o+1.04,5.13,o+2.6,6.1,'#8fb3d6'); 
c.l([(o+.9,5.4),(o+1.04,5.4)],'#1c63b0',5).l([(o+.9,5.4),(o-.12,5.4),(o-.12,.7),(0,.7)],'#1c63b0',5).l([(0,.55),(o-.3,.55),(o-.3,5.95),(o+1.04,5.95)],'#4b97cf',4).l([(o+2.6,5.85),(o+3.3,5.85),(o+3.3,5.2)],'#777',4)
c.t(o+1.82,5.6,'2.000 L',16,a='middle').t(o+1.8,2.5,'Depósito',16,a='middle').t(o+1.8,2.25,'3,83 m de altura',14,a='middle').t(o+3.36,5.6,'ladrão',13).t(o+3.05,6.3,'',12).cz(5.3,1.0,5.1,'4,10').cz(5.8,1.0,6.1,'5,10').t(.05,1.25,'',12)
alt=lambda t,s,a,b,c_:[f'<b>{t}</b>',s,a,b,c_]
pg(cols('1fr 1fr 1.15fr','<h3 style="margin-top:0">Lajinha, vista de cima</h3>'+p.svg()+ul('Laje maciça de 12 cm, apoiada nas 4 paredes.','Ferro de 8 a cada 15 cm nos dois sentidos, embaixo. O curto fica por baixo.','Em cima das paredes, ferro de 8 a cada 15 cm com 60 cm para dentro.','Queda de 1 cm para o pátio, impermeabilizada, com pingadeira.')+at('A caixa cheia pesa 2 toneladas. Ela fica inteira em cima da lajinha, em base lisa e no nível.'),'<h3 style="margin-top:0">Corte do depósito</h3>'+c.svg('max-height:190mm')+leg(('#1c63b0','desce para a casa'),('#4b97cf','vem da rua')),'<h2>Caixa-d\'água no depósito</h2>'+tab(['Lugar','A favor','Contra'],[['<b>Em cima do depósito (escolhido)</b>','Peso fora da casa. Telhado inteiro, sem furo. Fácil de alcançar com escada. Garante o depósito desde o começo.','Cano mais comprido até os banheiros. A caixa aparece no pátio.'],['Em cima do banheiro, no meio da casa','Cano curto.','Fura o telhado, pesa na casa e precisa de laje, que a casa não tem.'],['Torre de metal','Mais alta, mais força no chuveiro.','Peça a mais para comprar, base própria e ferrugem para cuidar.']])+tab(['Conta','']+[] ,[['Consumo','5 pessoas × 150 L por dia = 750 L'],['Caixa','2.000 L, mais de 2 dias'],['Altura até o chuveiro','cerca de 2,00 m com a caixa no meio'],['Força no chuveiro','fraca a média. Chuveiro grande pede bomba']])+fz('Subir as paredes do depósito até 3,83 m do piso.','Passar a cinta do depósito em 2,80 m, junto com a da casa.','Escorar e concretar a lajinha. Tirar a escora com 28 dias.','Impermeabilizar e proteger.','Pôr a caixa, os registros, a boia e o ladrão com tela.')+chk('Registro geral na descida, a 1,40 m do chão.','Tampa presa, contra vento e mosquito.','Escada fixa ou gancho para escada.')),FASE(6))
# ================= 20 MADEIRA
p=Pl(.8,4.3,17.6,20.5,.5,1.0); p.par('#d8d3c8',0,dep=0)
p.r(1,4.5,7.5,15.1,'none','#666',1.5).r(1,15.1,7.15,20.35,'none','#666',1.5).l([(7.02,15.1),(7.02,14.4),(17.45,14.4),(17.45,20.35),(6.67,20.35),(6.67,15.1)],'#666',1.5)
for i,(x,a,b) in enumerate(Z.TER1): p.r(x-.05,a,x+.05,b,'#b98a5a','#7a5227',.8).t(x,4.3 if x!=6.57 else 20.6,f'T{i+1}',13,'#7a5227',800)
for i,y in enumerate(Z.VTR): p.r(1.5,y-.07,7,y+.07,'#8a5a2c','#4f3214',1).t(5.9,y+.28,f'M{i+1}',14,'#4f3214',800,bg='#fff')
for i,y in enumerate(Z.TER2): p.r(6.67,y-.05,17.45,y+.05,'#b98a5a','#7a5227',.8).t(17.75,y,f'T{i+6}',13,'#7a5227',800)
p.cy(8.0,5.075,7.05).cy(8.0,7.05,8.95).cy(8.0,8.95,10.9).cy(8.0,10.9,12.925)
c=Ct(120,86,4.4); c.r(30,0,45,42,BL).r(30,42,45,62,CO).r(20,62,100,82,'#a56f3c').r(55,82,61,86,'#b98a5a'); c.l([(34,46),(34,83),(41,83),(41,46)],'#1f5d8c',3); c.l([(34,46),(34,44),(41,44),(41,46)],'#1f5d8c',3).t(50,54,'gancho de ferro 6,3, preso',18).t(50,72,'viga ou terça',18,'#fff').t(50,48,'na cinta e dobrado em cima',18).t(27,52,'cinta',17,a='end')
ck=Z.CK; mr=lambda n,k,t,v,m:[n,t,v,V(k['s'],1)+' de 12,0',V(k['f'],0)+' mm de '+m]
pg(cols('1.25fr 1fr',p.svg('max-height:215mm')+'<p class="s">Linha cinza: beirada da telha. T: terça. M: viga de madeira da sala.</p>','<h2>Madeira do telhado</h2>'+tab(['Peça','Tamanho','Vão','Força (MPa)','Desce'],[mr('T1 a T5, terças da 1ª etapa',ck['terca'],'6 × 12 cm','até 2,10 m','8'),mr('M1 a M3, vigas da sala',ck['viga'],'2 peças de 6 × 20 cm','5,35 m','21'),mr('T6 a T9, terças da 2ª etapa',ck['terca2'],'6 × 16 cm','até 3,45 m','14')])+ul(f'T1 a T5 no quarto 1, onde o vão passa de 2,10 m: usar 6 × 16 cm.','Madeira seca e dura, como maçaranduba ou angelim, tratada contra cupim. A conta usa a classe C30, que é mais fraca.','T3 fica 17 cm acima das vigas M: calçar com um toco de 6 × 13 cm, parafusado dos dois lados.')+'<h3>Prender na cinta</h3>'+c.svg('max-height:62mm')+f'<p>O vento puxa a telha para cima com até {V(Z.AMAR,1)} kN em cada apoio, perto de {V(Z.AMAR/9.81*1000,0)} kg. Todo apoio leva gancho. Peso não segura este telhado.</p>'+fz('Assentar M1, M2 e M3 em cima da cinta. As duas peças de cada viga ficam parafusadas a cada 50 cm.','Marcar a queda de 10 cm por metro com uma linha.','Assentar as terças, retas, e fechar os ganchos.','Emendar terça só em cima de apoio.')+chk('Gancho em todos os apoios.','Terças no mesmo plano, com a linha.','Madeira sem encostar em cimento molhado.')),FASE('7 e 12'))
# ================= 21 TELHAS
p=Pl(0,3.8,20,20.9,.3,.95); p.r(7.02,14.4,17.45,15.1,'#cbd4da','#444',1.5).r(6.67,15.1,17.45,20.35,'#cbd4da','#444',1.5).r(7.5,4.8,10.4,14.35,'#e6eaec','#888',1).r(10.5,4.8,16,6.5,'#e6eaec','#888',1).r(16.05,4.7,20,10.3,'#e6eaec','#888',1).r(16.35,10.5,20,12.65,'#efece4','#444',1.5)
p.r(1,4.5,7.5,15.1,'#dbe2e6','#444',1.5).r(1,15.1,7.15,20.35,'#dbe2e6','#444',1.5).r(1.01,15.05,7.14,15.15,'#dbe2e6')
for i in range(1,15): p.l([(1,4.5+i),(7.5 if 4.5+i<15.1 else 7.15,4.5+i)],'#a9b5bc',1)
for i in range(1,11): p.l([(6.67+i,14.4 if i else 15.1),(6.67+i,20.35)],'#a9b5bc',1)
p.r(.86,4.5,1,20.35,'#1fa39a').r(6.67,20.35,17.45,20.49,'#1fa39a').l([(7.15,15.1),(7.15,20.35)],'#c4271b',5).l([(7.02,14.4),(7.02,14.95)],'#c4271b',5)
for y in(5.35,12.6,19.3): p.c(.93,y,.13,'#fff','#1fa39a',3)
for x in(7.1,16.7): p.c(x,20.42,.13,'#fff','#1fa39a',3)
ar=lambda a,b,c_,d:(p.l([(a,b),(c_,d)],'#1d5f8a',3),p.o.append(f'<circle cx="{p.X(c_)}" cy="{p.Y(d)}" r="6" fill="#1d5f8a"/>'))
ar(6.3,9.7,2.2,9.7); ar(12.2,15.2,12.2,19.2); p.t(4.2,10.1,'cai 10 cm por metro',14,'#1d5f8a').t(14.4,17.2,'cai 10 cm por metro',14,'#1d5f8a').t(4.2,7.6,'6,50 × 10,60 m',14).t(4.1,17.6,'6,15 × 5,25 m',14).t(9.4,18.5,'5,95 × 10,78 m',14).t(9,9.4,'Varanda',13).t(18,7.4,'Garagem',13).t(18.2,11.5,'Lajinha',13).t(13.2,5.6,'Passarela',13)
c=Ct(150,84,3.6); c.r(20,0,35,60,BL).p([(5,60),(5,66),(95,75),(95,69)],'#8fa0ab').p([(35,30),(35,36),(150,30),(150,24)],'#8fa0ab').l([(35,52),(38,52),(38,40),(60,37)],'#c4271b',4).c(35,50,4,'#222').t(44,52,'rufo preso na parede de cima,',17).t(44,45,'solto sobre a telha nova',17).t(60,80,'telhado da 1ª etapa',17).t(80,19,'telhado da 2ª etapa',17).t(27.5,10,'parede',14,'#fff','middle')
pg(cols('1.3fr 1fr',p.svg('max-height:200mm')+leg(('#1fa39a','calha e descida de 100 mm'),('#c4271b','rufo')),'<h2>Telhas, calhas e rufos</h2>'+tab(None,[['Telha','Sanduíche: chapa, isopor de 30 mm e chapa'],['1ª etapa',f'{V(6.5*10.6+6.15*5.25,0)} m²: 11 folhas de 6,50 m e 6 de 6,15 m'],['2ª etapa',f'{V(5.95*10.78,0)} m²: 11 folhas de 5,95 m'],['Apoio','até 2,00 m entre terças. Conferir na ficha da telha comprada'],['Beiral','0,50 m, o máximo do catálogo Isoeste'],['Queda','10%. O mínimo do catálogo é 8%'],['Calha','15 cm de largura, com queda de 0,5 cm por metro'],['Descidas','3 na esquerda, 2 no fundo']])+'<h3>Encontro dos dois telhados</h3>'+c.svg('max-height:62mm')+fz('Pôr as folhas começando pelo lado contrário ao vento.','Um parafuso com vedação em cada onda alta nas beiradas e um sim, um não, no meio.','Fechar a ponta da telha com pingadeira, para a água não voltar por baixo.','Vedar o respiro do esgoto com colarinho de borracha.','Prender a calha a cada 60 cm.')+chk('Jogar água de mangueira por 15 minutos em cada emenda.','Nenhum parafuso torto ou apertado demais.','Folha amarrada no chão quando ventar. Ninguém no telhado com chuva ou vento.')+'<p class="s">As folhas têm 1,00 m de largura útil. Medir na ficha antes de comprar.</p>'),FASE('7 e 12'))
# ================= 22 ÁGUA
ag=lambda r:r['m'] in('aguaf','aguar','aguap')
p=Pl(0,0,20,23.2,.35,1.05); p.r(0,0,20,23.4,'#fbfaf5','#aaa',1).par('#cfcabf',0).c(*Z.CX,.79,'#8fb3d6','#3f6f9e',2).t(18.3,11.57,'Caixa',12); canos(p,ag); p.c(*Z.PO,.25,'#3fb0d0').t(17.6,22.7,'Poço, no futuro',13)
PT=[(k,r) for k,r in((r['k_'],r) for r in Z.RUN) if ag(r) and r['W'] and r['W']['d']==r['n'] and k not in('lz0','oeste','serv0','coz0','norte','bs0','bb0','bb4','desce','patio','sobe','forro')]
wr=[]
for i,(k,r) in enumerate(PT):
    e=r['P'][0][-1]; b=e[2]; a='do chão' if k in('jd1','jd2','jd3','chu') else 'do piso'; h=b if a=='do chão' else b-F; x,y=e[0],e[1]; p.t(x+(.32 if k not in('jd3','jd1') else -.3),y+(.12 if k not in('jd2',) else .3),i+1,11,'#fff',800,bg='#1c63b0'); wr.append([i+1,r['n'],V(h)+' '+a,'25 mm',V(r['W']['L'],1)])
dnL=defaultdict(float)
for r in Z.RUN:
    if r['m']=='aguaf': dnL[r['dn']]+=r['L']
pg(cols('1.1fr 1fr',p.svg()+leg(('#1c63b0','da caixa para a casa'),('#4b97cf','da rua para a caixa'),('#3fb0d0','poço, tubo pronto')),'<h2>Água</h2>'+tab(['','Ponto','Altura','Cano','Da caixa (m)'],wr,'pq')+'<h3>O caminho</h3>'+ol('Desce da caixa por fora do depósito, em 50 mm, com o registro geral a 1,40 m.','Corre enterrada a 30 cm no pátio, em y = 14,60, atrás da piscina, até a parede do banheiro do lazer.','Sobe na parede em 40 mm, em y = 14,12, e vai para cima do forro.','Por cima do forro em 32 mm, com um registro para cada banheiro e um para a cozinha.','Desce em pé, em 25 mm, até cada ponto. Torneiras com saída de 1/2.')+tab(['Material','Metros'],[[f'Cano marrom de {d} mm',V(dnL[d]*1.1,0)] for d in sorted(dnL,reverse=True)]+[['Cano de 25 mm, da rua até a caixa',V(LM(lambda r:r['m']=='aguar')*1.1,0)],['Cano de 32 mm, do poço',V(LM(lambda r:r['m']=='aguap')*1.1,0)]])+chk('Encher a rede e deixar 24 horas, com as pontas tampadas.','Cano de água a mais de 20 cm do esgoto e de 10 cm do conduíte.','Cano enterrado em areia, com fita de aviso 15 cm acima.','Cano que toma sol pintado ou coberto.')+'<p class="s">Os metros já têm 10% a mais. Toque no cano no 3D para ver o caminho passo a passo.</p>'),FASE('8 e 13'))
# ================= 23 ESGOTO E CHUVA
p=Pl(0,0,17.6,21.8,.4,1.05); p.r(0,0,17.9,22,'#fbfaf5','#aaa',1).par('#cfcabf',0,dep=0); tanques(p); canos(p,lambda r:r['m'] in('esg','pia','chuva')); cxs(p)
p.t(1.0,-.2,'chuva: sai na rua',12.5,'#157a73',700,a='start').t(5.5,18.75,'respiro',11.5,'#8a4f27',700,bg='#fff').l([(12.5,21.5),(16.9,21.5)],'#1fa39a',2,'6 4').t(13.5,21.65+.15,'valeta da água do morro',12.5,'#157a73')
pg(cols('1.05fr 1fr',p.svg()+leg(('#8a4f27','esgoto'),('#8f9a2e','pias, ralos e box'),('#1fa39a','chuva')),'<h2>Esgoto e chuva</h2><h3>Esgoto: tudo vai para o tanque</h3>'+ul('O projeto conta com rua de terra, sem rede de esgoto e sem sarjeta. Por isso as pias e os banhos também vão para o tanque.','A pia da cozinha passa antes pela caixa de gordura.','O cano principal corre a 0,80 m da divisa esquerda, com 1 cm de queda por metro.','O respiro sobe dentro da parede do banheiro social e sai 35 cm acima da telha, com tela.')+tab(['Trecho','Cano','Comprimento'],[[r['n'],f"{r['dn']} mm",V(r['L'],1)+' m'] for r in Z.RUN if r['m'] in('esg','pia') and r['k_']!='vent'],'pq')+'<h3>Chuva: separada, até a rua</h3>'+tab(['Telhado','Área','Chuva forte'],[['1ª etapa','103 m²',V(Z.CAL1,0)+' L por minuto'],['2ª etapa','62 m²',V(Z.CAL2,0)+' L por minuto'],['Total no cano da lateral','165 m²',V(Z.CAL1+Z.CAL2,0)+' L por minuto']])+ul('Cano de 150 mm a 0,42 m da divisa, com 0,5 cm de queda por metro.','Caixa de areia perto do portão, com tampa que abre.','Na 1ª etapa, só a calha da esquerda. A do fundo entra na 2ª.')+'<h3>Água que desce do morro</h3>'+ul('Valeta aberta no pé do muro do fundo e da direita, com 30 cm de largura e fundo de concreto, levando até o cano de 150.','O tamanho final depende de ver uma chuva forte no lote. Se passar muita água, ela precisa de saída só dela.')+chk('Chuva nunca entra no tanque.','Água sai na rua sem fazer buraco na frente do vizinho: pôr pedra na saída.')+'<p class="s">Chuva usada na conta: 173 mm por hora, em Olinda, tabela da NBR 10844.</p>'),FASE('4, 8 e 13'))
# ================= 24 TANQUE
c=Ct(9.6,4.0,100); G0=3.35; zi=G0-.62
c.r(0,0,9.6,G0,TE,'none'); c.r(.9,zi-1.55,2.5,zi+.35,'#cfdcea','#3f6f9e',2).r(1.4,zi+.35,2.0,G0,'#cfdcea','#3f6f9e',2).r(1.3,G0-.02,2.1,G0+.06,CO).r(.7,zi-1.67,2.7,zi-1.55,CO)
c.r(6.4,.25,7.9,zi+.3,'#f3e0d2','#8a4f27',2).r(6.25,zi+.3,8.05,zi+.4,CO).r(6.9,zi+.4,7.4,G0+.03,'#f3e0d2','#8a4f27',1.5).r(6.8,G0,7.5,G0+.06,CO); [c.r(6.4,.3+i*.2,6.5,.42+i*.2,'#b4694a') for i in range(11)]; [c.r(7.8,.3+i*.2,7.9,.42+i*.2,'#b4694a') for i in range(11)]; c.r(6.5,.25,7.8,.6,'#bbb3a4')
c.l([(0,zi+.12),(.9,zi+.1),(1.05,zi+.1),(1.05,zi-.35)],'#8a4f27',7).l([(2.35,zi-.35),(2.35,zi+.05),(2.5,zi+.05),(6.4,zi-.02)],'#8a4f27',7)
c.t(1.7,zi-.8,'Tanque séptico',15,a='middle').t(1.7,zi-1.05,'3.000 L',14,a='middle').t(7.15,1.6,'Sumidouro',15,a='middle').t(7.15,.42,'brita',13,a='middle').cx(.9,2.5,.55,'1,60').cx(6.5,7.8,2.05,'1,50 por fora').cx(2.5,6.4,zi-.6,V(Z.SU[0]-.75-Z.TQ[0]-.8)).cz(8.5,.6,zi-.02,'altura útil: tabela').t(1.7,G0+.25,'tampa da limpeza',13,a='middle').t(7.15,G0+.25,'tampa',13,a='middle')
tt=[(1,),(2,),(4,),(6,),(8,),(10,)]
def fu(t): return max(1.0,math.ceil(Z.fundura(t)*10-1e-6)/10)
pg('<h2>Tanque, sumidouro e poço</h2>'+cols('1.45fr 1fr',c.svg()+cols('1fr 1fr 1fr',pronto('Baldrame pronto, teste do chão feito e tanque comprado ou reservado.')+chk('Tanque cheio de água antes de aterrar em volta.','Tampa do tanque a menos de 30 cm da superfície.','Sumidouro com mais de 1,50 m acima da água do chão.'),fz('Furar o buraco de teste e medir.','Cavar o sumidouro até a altura da tabela, mais 80 cm da tampa.','Parede de tijolo com furos e fundo de brita de 35 cm.','Cavar o tanque, com base de concreto de 12 cm.','Ligar os canos e aterrar em camadas de 20 cm, com o tanque cheio.'),at('Buraco acima de 1,25 m: escorar a parede, terra a 1,00 m da beirada e nunca uma pessoa sozinha. Depois de usado, ninguém entra no tanque nem no sumidouro: o gás mata.','Segurança')),'<h3 style="margin-top:0">Teste do chão</h3>'+ol('Cavar um buraco de 30 × 30 × 30 cm no lugar e no fundo do sumidouro.','Encher de água e deixar descer. Encher de novo até 15 cm.','Medir quantos minutos a água leva para baixar 1 cm.')+tab(['Minutos para 1 cm','Altura útil do sumidouro'],[[t[0] if t[0]<10 else '10 ou mais',V(fu(t[0]),1)+' m' if t[0]<10 else 'pôr um segundo sumidouro'] for t in tt])+'<h3>Tamanho do tanque</h3>'+tab(None,[['Moradores','5, contando filhos'],['Esgoto','130 L por pessoa e por dia, 650 L no total'],['Conta','1.000 + 5 × (130 + 217) = 2.735 L'],['Limpeza','a cada 5 anos com a casa cheia']])+'<p>Com 1 ou 2 moradores no começo, o tanque enche mais devagar. O caminhão para na rua, e a mangueira entra pelo portão de pessoas: cerca de 4 m.</p><h3>Poço, no futuro</h3>'+ul(f'x = {V(Z.PO[0])} e y = {V(Z.PO[1])}, no alto do lote.',f'{V(math.hypot(Z.SU[0]-Z.PO[0],Z.SU[1]-Z.PO[1]))} m até o sumidouro e {V(math.hypot(Z.TQ[0]-Z.PO[0],Z.TQ[1]-Z.PO[1]))} m até o tanque.','Já ficam enterrados o cano de 32 até a caixa e o tubo vazio da bomba.','Perfurar pede autorização. Antes de beber, analisar a água.')+'<p class="s">Contas pela NBR 7229, segundo material da UFPR. A NBR 17076, de 2024, substituiu essa norma: o responsável confere os afastamentos nela.</p>'),FASE('4 e 16'))
# ================= 25 ELÉTRICA
p=Pl(0,3.6,20,20.4,.35,.88); p.r(0,3.4,20,20.7,'#fbfaf5','#aaa',1).par('#d3cec3',0)
canos(p,lambda r:r['m'][0]=='e' and r['g'] in('ele1','ele2','ele3','elef') and r['m']!='evaz',2)
p.r(3.9,14.1,4.05,14.6,'#111').t(3.35,14.65,'QUADRO',11.5,'#111',800,bg='#fff')
sy={'luz':('#d99a00','L'),'int':('#555','I'),'tom':('#e0651a','T'),'are':('#d99a00','A'),'chu':('#c4271b','C'),'ar':('#3f8a4a','AC')}
for k,v in Z.NO.items():
    if k=='Q': continue
    x,y,_=v['p']; cc,t=sy[v['t']]; n=min(v['c']) if v['t']!='luz' else {1:1,2:10,3:14}[v['et']]
    if v['t']=='luz': p.c(x,y,.17,'#ffe9a8',cc,2)
    elif v['t']=='int': p.r(x-.09,y-.09,x+.09,y+.09,'#fff',cc,1.8)
    else: p.c(x,y,.13,'#fff',cc,2.4)
    if v['t'] in('tom','ar','chu'): p.t(x+(.33 if x<18 else -.33),y+.02,n,13,cc,800)
hs=[[v['n'],V(v['p'][2]-F),v['t'] and str(min(v['c']))] for k,v in Z.NO.items() if k!='Q' and v['t'] in('tom','ar','chu')]
h2=-(-len(hs)//2)
pg(cols('1.3fr 1fr',p.svg('max-height:200mm')+leg(('#d99a00','luz'),('#e0651a','tomada'),('#c4271b','chuveiro'),('#3f8a4a','ar'),('#7a57a5','frente, depósito, garagem e varanda'),('#3a1f5b','entrada'))+'<p class="s">Quadrado: interruptor, a 1,10 m do piso. O número ao lado de cada tomada é o circuito. As linhas são os conduítes por cima do forro.</p>'+at('Conduíte de 25 mm. De 32 mm onde passam mais de 3 circuitos ou o fio do chuveiro. Onde cruza uma viga de madeira do telhado, passa por cima dela. Arame dentro de todo tubo vazio.'),'<h2>Luzes, tomadas e tubos</h2><div class="g" style="grid-template-columns:1fr 1fr;gap:4mm">'+tab(['Ponto','Altura','Circ.'],hs[:h2],'pq')+tab(['Ponto','Altura','Circ.'],hs[h2:],'pq')+'</div><h3>Tubos vazios, para depois</h3>'+tab(['Tubo','Metros'],[[r['n'],V(r['L'],0)] for r in Z.RUN if r['m']=='evaz'],'pq')+chk('Altura medida do piso pronto.','Caixinha fora de pilar e cinta.','Tomada da cozinha a mais de 30 cm da cuba e do fogo.','Banheiro: tomada fora do box.')),FASE('8 e 13'))
# ================= 26 QUADRO
CC={1:'#d99a00',2:'#e0651a',3:'#e0651a',4:'#e0651a',5:'#e0651a',6:'#c4271b',7:'#3f8a4a',8:'#7a57a5',9:'#7a57a5',10:'#d99a00',11:'#e0651a',12:'#3f8a4a',13:'#3f8a4a',14:'#7a57a5'}
def dj(t,a,cor,w=1,pt=''): return f'<div class="dj" style="flex:{w};border-top-color:{cor};{pt}"><b>{t}</b><span>{a}</span></div>'
qd='<div class="qd"><div>'+dj('Geral','50 A','#111')+dj('DPS','fase e neutro','#777',2)+dj('DR','63 A, 30 mA','#777',2)+dj(1,'10 A',CC[1])+dj(2,'16 A',CC[2])+'</div><div>'+''.join(dj(i,Z.CR[i][3]+' A',CC[i]) for i in range(3,10))+'</div><div>'+''.join(dj(i,Z.CR[i][3]+' A',CC[i],1,'opacity:.55' ) for i in range(10,15))+dj('reserva','poço','#ccc',1,'opacity:.55')+dj('reserva','piscina','#ccc',1,'opacity:.55')+'</div></div>'
cr_=[[f'<b>{i}</b>',v[0],v[2]+' mm²',v[3]+' A',V(CIRC[i],0),V(CIRC[i]*3*1.1,0)] for i,v in Z.CR.items()]
fi=defaultdict(float)
for i,v in Z.CR.items(): fi[(v[2],1 if i<10 else 2)]+=CIRC[i]*3*1.1
ar_=[[a,V(b/1000,2),V(d/1000,2)] for a,b,d in Z.CARGA]+[['<b>Soma, em kW</b>',f'<b>{V(Z.KW[0],1)}</b>',f'<b>{V(Z.KW[1],1)}</b>']]
pg(cols('1.2fr 1fr','<h2>Quadro de luz e circuitos</h2>'+qd+'<p class="s">Quadro de 24 lugares. Os mais claros entram na 2ª e na 3ª etapa. O DR geral protege todos: se um dia cair demais, separar em dois.</p>'+tab(['','Circuito','Fio','Disjuntor','Conduíte (m)','Fio total (m)'],cr_)+ul('Cada circuito leva 3 fios: fase, neutro e terra. Fase vermelha ou preta, neutro azul, terra verde.','Interruptor: contar mais um fio de 1,5 de volta até a lâmpada.','Haste de terra: 3 hastes de 2,40 m perto do medidor, ligadas ao quadro com fio de 16.'),'<h3 style="margin-top:0">Entrada de energia</h3>'+tab(None,[['Ligação','220 V, uma fase'],['Medidor','no muro da frente, a 8,30 m da divisa esquerda'],['Disjuntor','50 A'],['Fio até o quadro','3 de 16 mm², em tubo de 50 mm, '+V(LM(lambda r:r['k_']=='med'),0)+' m'],['Queda na linha','cerca de 2,2% com 50 A']])+'<h3>Quanto a casa puxa, com tudo somado</h3>'+tab(['Aparelho','1ª etapa','Completa'],ar_,'pq')+at(f'A ligação de uma fase vai até 15 kW de aparelhos somados. A 1ª etapa fecha em {V(Z.KW[0],1)} kW. A casa completa, com 3 ares e poço, chega a {V(Z.KW[1],1)} kW: fica no limite. Com o poço ou o terceiro ar, pedir três fases ou trocar o chuveiro por aquecimento solar.','Limite da entrada')+tab(['Fio para comprar','1ª etapa (m)','Depois (m)'],[[a+' mm²',V(fi[(a,1)],0),V(fi[(a,2)],0) if fi[(a,2)] else '-'] for a in('1,5','2,5','4','6')]+[['16 mm²',V(LM(lambda r:r['k_']=='med')*3*1.1,0),'-']])+'<h3>Testar antes de ligar</h3>'+ul('Apertar o botão do DR: tem que cair.','Medir terra e neutro em cada tomada.','Etiquetar cada disjuntor com o nome desta página.')+'<p class="s">Limite de 15 kW: norma DIS-NOR-030 da Neoenergia. Confirmar no pedido de ligação.</p>'),FASE('8 e 13'))
# ================= 27 COZINHA
c=Ct(5.3,3.05,190); o=.45; Y0=8.35; g_=lambda a,z0,b,z1,f,**k:c.r(a-Y0+o,z0+.15,b-Y0+o,z1+.15,f,**k)
c.r(0,0,5.3,.15,TE); g_(8.35,0,9.15,2.4,'#d8b98e'); g_(9.15,0,9.75,.95,'#d8b98e'); g_(9.15,.95,9.75,1.4,'#f5efe4'); g_(9.15,1.4,9.75,1.95,'#f5efe4'); g_(9.15,1.95,9.75,2.4,'#d8b98e'); g_(9.22,1.43,9.68,1.71,'#aab'); g_(9.25,.98,9.6,1.3,'#444')
g_(9.75,0,12.05,.86,'#d8b98e'); g_(9.75,.86,12.05,.9,'#f3f1ec'); g_(10,.1,10.6,.82,'#b8bcc0'); g_(10,1.55,10.6,1.67,'#b8bcc0'); g_(10.2,1.67,10.4,2.55,'#b8bcc0'); g_(10.75,.9,12.05,2.1,'#d9ecf3'); g_(11.15,.8,11.7,.9,'#9ab'); g_(12.1,0,12.8,1.8,'#c9ced2'); g_(12.07,1.9,12.83,2.4,'#d8b98e')
L_=lambda y,z,t,s=13,**k:c.t(y-Y0+o,z+.15,t,s,a='middle',**k)
L_(8.75,1.3,'despensa'); L_(9.45,1.8,'nicho',12); L_(9.45,1.57,'micro-ondas',11.5); L_(9.43,1.13,'air fryer',11.5,c='#fff'); L_(10.3,.45,'fogão e forno',12); L_(10.3,1.61,'coifa',11.5); L_(11.4,1.5,'janela'); L_(11.42,.35,'cuba'); L_(12.45,1.2,'geladeira'); L_(10.85,.3,'preparo',12)
for k in('k1','k2','g1','g2','g3','g4'): v=Z.NO[k]; c.c((v['p'][1]-Y0+o),v['p'][2]-F+.15,8,'#fff','#e0651a').t(v['p'][1]-Y0+o,v['p'][2]-F+.15,'T',11,'#e0651a','middle',800)
c.c(11.42-Y0+o,.75,8,'#fff','#1c63b0').t(11.42-Y0+o,.75,'A',11,'#1c63b0','middle',800).c(12.4-Y0+o,.75,8,'#fff','#1c63b0').t(12.4-Y0+o,.75,'A',11,'#1c63b0','middle',800).c(10.2-Y0+o,.9,8,'#fff','#c79a00').t(10.2-Y0+o,.9,'G',11,'#8a6a00','middle',800)
for a,b in((8.35,9.15),(9.15,9.75),(9.75,10),(10,10.6),(10.6,11.15),(11.15,11.7),(11.7,12.05),(12.1,12.8)): c.cx(a-Y0+o,b-Y0+o,2.8)
c.cz(.2,.15,1.05,'0,90').cz(5.1,.15,2.55,'2,40')
p=Pl(1.0,5,7,12.95,.3,.52); movel(p.r(1.65,5.15,6.85,12.85,'#fff')).par()
p.r(*Z.GAS['casa'],'#f7e3a1','#8a6a00',1.5).l([t[:2] for t in Z.GAS['tubo']],'#e0b000',4)
p.cx(4.8,6.85,9.1).cy(4.4,7.35,8.7,'1,35').cx(2.25,3.3,11.15).cy(3.62,9.55,10.35).cx(3.98,6.85,10.9).cx(2.05,3.95,6.2)
for x,y,t in((3.1,7.3,'sala'),(4.0,9.12,'mesa'),(3.64,11.6,'ilha')): p.t(x,y,t,14)
pg(cols('1.5fr 1fr','<h2>Cozinha e gás</h2><h3>Parede da esquerda, vista de dentro da cozinha</h3>'+c.svg()+leg(('#e0651a','T, tomada'),('#1c63b0','A, água'),('#c79a00','G, gás'))+cols('1fr 1fr','<h3>Como funciona</h3>'+ul('<b>Compras:</b> da porta da frente ou do serviço direto para a despensa e a geladeira.','<b>Cozinhar:</b> 55 cm de preparo entre o fogo e a cuba, e a ilha logo atrás.','<b>Micro-ondas e air fryer:</b> na torre, na altura da mão, com tomada própria.','<b>Escorredor e filtro:</b> entre a cuba e a geladeira.','<b>Janela:</b> começa 15 cm depois do fogão, para o vento não apagar a chama.'),foto('coz',(.36,.12,1,.92),800)),'<div class="g" style="grid-template-columns:1.15fr 1fr;gap:4mm"><div>'+p.svg('max-height:150mm')+'</div><div><h3 style="margin-top:0">Espaço livre</h3>'+tab(None,[['Sofá até a mesa','1,35 m. Sobram 0,94 m com a cadeira no lugar'],['Mesa até a ilha','0,80 m, para puxar a cadeira'],['Mesa até o vidro','2,05 m, a passagem principal'],['Bancada até a ilha','1,05 m'],['TV até o sofá','1,90 m']])+'</div></div><h3>Gás</h3>'+tab(None,[['Botijão','P13, em casinha com grade no corredor da esquerda, a 2,00 m da frente da casa'],['Tubo','cobre de 15 mm, por fora da parede, a 0,75 m do chão, '+V(3.1,1)+' m'],['Entrada na cozinha','atrás do fogão, y = 10,20, dentro de luva'],['Registro','um no botijão e um do lado do fogão, à vista']])+fz('Fazer a casinha com grade embaixo e em cima, para o gás sair.','Prender o tubo a cada 1,00 m e pintar de amarelo.','Mangueira de aço, com data de validade, só no último trecho.','Testar com espuma de sabão. Nunca com fogo.')+chk('Casinha a mais de 1,50 m de ralo, caixa de gordura, tomada e janela.','Tubo a mais de 30 cm de conduíte.','Coifa com saída para fora ou com filtro de carvão.')),FASE('8 e 9'))
# ================= 28 TESTES E ACABAMENTO
pg('<h2>Testes e acabamento</h2>'+cols('1fr 1fr 1fr','<h3>Antes do reboco</h3>'+tab(['Teste','Como fazer','Passou'],[['Água','Rede cheia por 24 horas, pontas tampadas',''],['Esgoto','Canos cheios por 1 hora. Descarga em cada vaso',''],['Ralo e box','Encher 5 cm de água por 72 horas',''],['Telhado','Mangueira por 15 minutos em cada emenda',''],['Luz','Todos os pontos acendem. DR cai no botão',''],['Tomadas','Fase, neutro e terra no lugar',''],['Gás','Espuma em todas as emendas',''],['Tubo vazio','Arame corre de ponta a ponta','']],'conf')+parada(4,'Tudo testado, antes de fechar a parede.'),'<h3>Reboco e azulejo</h3>'+ol('Esperar 28 dias da parede pronta.','Chapisco em tudo. Esperar 3 dias.','Tela em pilar, cinta, verga e corte de cano.','Reboco de 1,5 a 2 cm por dentro e até 2,5 cm por fora.','Fora: pingadeira embaixo de toda janela.','Azulejo: box até 2,10 m e parede da pia até 1,50 m. Cozinha, entre a bancada e a coifa.')+'<h3>Impermeabilizar</h3>'+tab(['Onde','Como'],[['Baldrame','2 demãos, topo e lados'],['Box e banheiros','piso inteiro e 30 cm na parede, no box até 2,00 m'],['Pé da parede de fora','60 cm de altura, por fora'],['Lajinha da caixa','manta ou membrana, com proteção'],['Serviço','piso e 30 cm na parede']]),'<h3>Pisos e forro</h3>'+tab(['Ambiente','Piso'],[['Sala, cozinha, corredor','porcelanato'],['Quartos e closet','porcelanato com cara de madeira'],['Banheiros e varanda','antiderrapante'],['Garagem e caminhos','bloco intertravado, que deixa a água passar']])+ul('Rejunte de 2 mm ou mais e 5 mm soltos na parede.','Box e varanda 1,5 cm mais baixos que o resto.','Forro de gesso ou PVC a 2,80 m, preso na madeira, com tabica de 1 cm.','Manta ou lã em cima do forro ajuda no calor. Não cobrir as luzes embutidas.','Uma abertura de 60 × 60 cm no forro da passagem, para chegar nos registros e fios.')+'<h3>Portas, janelas e tinta</h3>'+ul('Janela com vedação em volta e 1 cm de queda no peitoril.','Tela contra mosquito nas janelas dos quartos: a mata é perto.','Selador e 2 demãos. Fora, tinta acrílica clara.')+chk('Água corre para o ralo em todos os banheiros.','Portas abrem sem raspar.','Chaves, notas e manuais guardados junto deste caderno.')),FASE('8, 9 e 14'))
# ================= 29 FRENTE
c=Ct(21,3.6,46); o=.5; B0=.9; f_=lambda a,z0,b,z1,f,**k:c.r(a+o,z0+B0,b+o,z1+B0,f,**k)
c.r(0,0,21,B0,TE); f_(0,0,4.95,2.07,'#e9e5dc'); f_(6.75,0,16.15,2.07,'#e9e5dc'); [f_(x,0,x+.3,2.26,'#a49b8e') for x in(4.95,6.45,16.15,19.7)]; f_(5.25,.05,6.45,2.02,'#c89a62'); f_(16.45,.05,19.7,2.02,'#c89a62'); f_(7.1,1.2,7.32,1.42,'#222'); f_(7.55,1.12,7.89,1.38,'#222'); f_(8.06,1.12,8.54,1.7,'#8f969c'); f_(15.7,.35,16.0,.75,'#8f969c'); [f_(x-.06,1.5,x+.06,1.72,'#e3aa1b') for x in(1.4,3.5,8.6,11,13.4,15.4)]
for x,t,z in((5.85,'pessoas',1),(18.07,'carro',1),(7.2,'interfone',2.45),(8.3,'medidor',.9),(15.4,'água',.2)): c.t(x+o,z+B0,t,13,a='middle')
c.cx(o,4.95+o,.4,'4,95').cx(5.25+o,6.45+o,.4).cx(6.75+o,16.15+o,.4,'9,40').cx(16.45+o,19.7+o,.4).cz(.25,B0,2.07+B0)
p=Pl(0,0,20,5.2,.3,.95); p.r(0,0,20,5.2,'#fbfaf5','#aaa',1); [p.r(*t,'#8d857a') for t in((0,0,5.25,.15),(6.45,0,16.45,.15),(19.7,0,20,.15),(0,.15,.15,5.2),(19.85,.15,20,5.2))]; p.r(5.25,.15,6.45,5,'#e3ddd3').r(16.35,.15,19.85,5,'#e3ddd3').r(1.5,5,7,5.15,'#4a443c'); tanques(p); canos(p,lambda r:r['g'] in('elef',) or r['k_'] in('med','n0','rua'),2.6); p.t(12.5,4.2,'jardim',14,'#4f7a3f').t(8.5,.75,'M',12,'#3a1f5b',800).t(16.6,.75,'motor',12,'#7a57a5',800)
pg('<h2>Muro da frente, portões e jardim</h2><h3>Visto da rua</h3>'+c.svg()+'<h3>Tubos da frente, vistos de cima</h3>'+p.svg()+leg(('#7a57a5','motor, interfone e luzes do muro, circuito 8'),('#3a1f5b','entrada de energia'),('#d6418f','internet, tubo vazio'),('#4b97cf','água da rua'))+cols('1fr 1fr 1fr',fz('Passar os tubos antes da calçada e do jardim: energia a 50 cm e o resto a 35.','Fazer brocas, viga e pilaretes como na página 11. Nos pilares dos portões, 4 ferros de 12,5.','Chumbar os trilhos e as dobradiças no concreto, não no bloco.'),ul('<b>Portão do carro:</b> 3,25 m, de correr para a esquerda, por dentro. Deixar 3,40 m de muro livre de planta e luz baixa.','<b>Portão de pessoas:</b> 1,20 m, abre para dentro.','<b>Caminho e garagem:</b> bloco intertravado sobre areia, com 1% de queda para a rua.'),chk('Tampa do tanque à vista e livre.','Árvore de raiz forte a mais de 3,00 m de cano, tanque e muro.','Lâmpada do muro para dentro e para baixo.')),FASE(10))
# ================= 30 2a ETAPA
p=Pl(6.0,14.2,17.4,20.7,.5,.62); p.r(5.6,13.8,17.8,21.1,'#fbfaf5'); funda(p,(2,),0); p.par('#cbb9a4',1); p.r(5.6,14.9,6.65,19.85,'#d5d0c5').r(6.65,14.9,6.67,19.85,'#c4271b').r(7.0,14.9,7.02,15.05,'#c4271b'); p.t(6.1,17.6,'1ª etapa',14,'#555',700,-90)
for k,v in Z.SAP.items():
    if v['e']==2: r=v['r']; p.t((r[0]+r[2])/2,(r[1]+r[3])/2+(.0),k,12,'#fff',800,bg='#222')
for r in D['R']:
    if r[6]==2 and r[0]!='Circulação': p.t((r[1]+r[3])/2,(r[2]+r[4])/2,NM.get(r[0],r[0]).replace('Banheiro da suíte','Banho'),14)
canos(p,lambda r:r['g']=='inst2' and r['m']!='chuva',2.4)
c=Ct(60,34,8); c.r(0,4,26,19,BL).r(28,4,60,19,BL).r(26,4,28,19,'#fff').r(26,4,28,6,'#c4271b').r(26,17,28,19,'#c4271b').r(0,1.5,26,4,'#efe8da').r(28,1.5,60,4,'#efe8da').r(0,19,26,21.5,'#efe8da').r(28,19,60,21.5,'#efe8da').r(20,21.5,34,22.7,'#777'); c.n(27,8,31,8,'isopor de 2 cm').n(27,18,36,27.5,'mastique, só na face').n(22,22.4,8,26,'').t(2,27.5,'perfil preso de um lado só',13).t(13,13,'parede da 1ª etapa',13,a='middle').t(44,13,'parede da 2ª etapa',13,a='middle')
pg(cols('1.45fr 1fr','<h2>2ª etapa: quartos</h2>'+p.svg()+'<h3>A junta, vista de cima</h3>'+cols('1.3fr 1fr',c.svg('max-height:60mm'),ul('A junta corta tudo: baldrame, parede, cinta, forro e piso.','Só as sapatas S12, S15 e S18 são comuns às duas partes.','No telhado, o rufo cobre a junta sem prender nos dois lados.','No piso do corredor, usar um perfil de junta.')),pronto('1ª etapa morando. Dinheiro separado para chegar pelo menos até o telhado, porque parede sem telha estraga na chuva.')+'<h3 style="margin-top:3mm">Ordem</h3>'+ol('Abrir a frente das três sapatas da emenda e achar as esperas.','Escavar as 11 sapatas novas. Perto da casa, uma cava por vez.','Baldrame encostado no isopor.','Esgoto da suíte: ligar na curva do fundo (página 23).','Paredes, pilares e cinta, iguais aos da 1ª etapa (páginas 15 a 18).','Terças, telha e rufo (páginas 20 e 21).','Água, a partir do registro em cima do forro. Circuitos 10 a 13 no quadro.','Reboco, piso e forro.','Por último, tirar a parede provisória do corredor.')+tab(['A 2ª etapa tem',''],[['Área','51,0 m²'],['Sapatas novas','11'],['Pilares','14'],['Ambientes','quarto 2, suíte, closet, banheiro e corredor']])+parada(5,'Isopor em toda a altura e ferragem, antes do concreto.')+chk('A água da obra não entra na casa: lona na parede provisória.','Nenhum ferro atravessa a junta.','Calha do fundo ligada no cano de chuva.')),'Fase 11 a 14')
# ================= 31 VARANDA, GARAGEM E PISCINA
p=Pl(6.8,3.9,20,14.9,.35,.72); p.r(6.5,3.6,20,15.2,'#fbfaf5'); fora(p); p.r(6.85,5,7,14.9,'#4a443c').r(7,14.9,16.95,15.05,'#4a443c').r(16.35,10.5,20,12.65,'#d8d3c8','#444',1.5)
for x,y in((9.92,5.12),(9.92,8.07),(9.92,11.07),(9.92,13.87),(16.46,5.11),(16.46,10.36),(19.86,5.11),(19.86,10.36))+tuple((x+.06,y+.06) for x in(11.9,13.9,15.9) for y in(5.03,6.1)): p.r(max(x-.25,7),y-.25,min(x+.25,20),y+.25,'#ded8ca','#777',1).r(x-.07,y-.07,x+.07,y+.07,'#7a5227')
canos(p,lambda r:r['g'] in('ele3','inst3','instp') or r['k_'] in('d0','patio'),2.2)
p.cx(7,10,4.35).cx(10,16.35,4.35).cx(16.35,19.85,4.35).cy(10.75,5,14).cy(16.0,6.3,10.5).cx(11.6,14.6,6.65).cy(14.95,7,13).cx(10,11.6,10).t(8.4,9,'Varanda',16).t(18.1,8.6,'Garagem',16).t(13.1,10.5,'Piscina',16).t(13.1,5.65,'Passarela',15).t(18.2,11.5,'Depósito',14)
pg(cols('1.35fr 1fr','<h2>Varanda, garagem e piscina</h2>'+p.svg('max-height:215mm')+leg(('#7a57a5','energia'),('#1c63b0','água'),('#8f9a2e','pia da churrasqueira'),('#d6418f','tubo vazio da bomba')),tab(['Parte','Coluna','Cobertura','Altura'],[['Varanda','4 de madeira, 14 × 14 cm','caibros de 6 × 15 cm e telha sanduíche','2,40 a 2,70 m'],['Garagem','4 de aço, 12 × 12 cm','3 vigas de aço e telha sanduíche','2,60 a 2,90 m'],['Passarela','6 de madeira, 12 × 12 cm','2 vigas de madeira e telha','2,45 m'],['Cobogó','pilarete a cada 2,00 m','solto da cobertura','2,36 m']])+fz('Fazer um bloco de 50 × 50 × 55 cm embaixo de cada coluna.','Prender a coluna numa chapa ou sapata de metal, 5 cm acima do piso.','A varanda se apoia de um lado na parede da sala: viga de madeira parafusada na cinta, com rufo.','A garagem fica solta da casa e do depósito.','Contraventar a garagem: cantoneira em X num dos lados.')+at('Cobertura leve voa. Coluna, viga e telha ficam amarradas uma na outra e no bloco de concreto.','Vento')+'<h3>Piscina, sem data</h3>'+ul('Lugar de 3,00 × 6,00 m, livre de cano e fio.','Casa de máquinas ao lado do depósito, com tubo vazio já pronto.','Fibra ou vinil: escolher perto da compra. A máquina entra pelo portão do carro e pela faixa da garagem, então comprar antes de fechar a passarela, ou deixar um vão nela.','Cerca ou cobertura: há previsão de crianças na casa.')+chk('1,60 m livres entre a piscina e a varanda.','Água da piscina vai para o jardim, nunca para o tanque.')),'Fase 15 e 16')
# ================= 32 CONCRETO
pg('<h2>Concreto, traços e prazos</h2>'+cols('1fr 1fr 1fr','<h3>Traço, em latas de 18 litros</h3>'+tab(['Uso','Cimento','Areia','Brita','Água'],[['Sapata, baldrame, pilar, cinta, viga e lajinha','1 saco','4 latas','5 latas de brita 1','até 1,5 lata'],['Magro e contrapiso','1 saco','8 latas','9 latas','até 2 latas'],['Assentar bloco','1 saco','2 de cal e 14 de areia','-','até dar liga'],['Chapisco','1 saco','6 latas','-','até ficar mole'],['Reboco','1 saco','2 de cal e 16 de areia','-','até dar liga']])+ul('Areia molhada já traz água: pôr menos.','Água a mais deixa o concreto fraco. Se está duro, bater melhor.','Usar a betoneira por 3 minutos em cada traço e em até 1 hora e meia.')+'<h3>Pedido para usina</h3><p>fck 25 MPa, brita 1, abatimento de 10 ± 2 cm. Compensa acima de 4 m³ de uma vez: sapatas com baldrame.</p>','<h3>Volumes</h3>'+tab(['Peça','1ª etapa (m³)','2ª etapa (m³)'],[[a,V(Q[k][0],1),V(Q[k][1],1) if Q[k][1]>.04 else '-'] for a,k in(('Magro','magro'),('Sapatas','csap'),('Baldrames','cbal'),('Pilares','cpil'),('Cinta','ccin'),('Vergas e viga V1','cver'),('Lajinha','claj'),('Contrapiso','cpiso'))])+'<h3>Na hora de concretar</h3>'+ol('Molhar a forma e o fundo.','Lançar de no máximo 1,50 m de altura.','Vibrar ou bater em camadas de 40 cm.','Não parar no meio de uma viga. Se precisar, parar a um quarto do vão.','Guardar 2 corpos de prova por dia de concreto, se houver laboratório.'),'<h3>Prazos</h3>'+tab(['Depois do concreto','Dias'],[['Molhar, 3 vezes por dia','7'],['Tirar forma de pilar e lado de viga','3'],['Levantar parede em cima do baldrame','7'],['Tirar escora da V1','21'],['Tirar escora da lajinha','28'],['Encher a caixa-d\'água','28']])+'<h3>Emendas do ferro</h3>'+tab(['Ferro','Emenda','Dobra no fim'],[['5 mm','25 cm','5 cm'],['8 mm','40 cm','15 cm'],['10 mm','50 cm (60 no pilar)','20 cm'],['12,5 mm','65 cm','25 cm']])+at('Bota, luva, óculos e capacete. Cimento molhado queima a pele. Forma e escora são conferidas antes de subir alguém.','Segurança')))
# ================= 33 QUANTIDADES
sc=lambda e:Q['csap'][e]+Q['cbal'][e]+Q['cpil'][e]+Q['ccin'][e]+Q['cver'][e]+Q['claj'][e]
cim=lambda e:(sc(e)*7+(Q['magro'][e]+Q['cpiso'][e])*4.2+Q['par'][e]*.10*1+Q['reb'][e]*.11)
R_=lambda v,n=0:V(v,n) if v>0 else '-'
ma=lambda a,k,u,n=0,f=1:[a,u,R_(Q[k][0]*f,n),R_(Q[k][1]*f,n)]
cd=lambda e,d:sum(r['L'] for r in Z.RUN if r['m'][0]=='e' and r['dn']==d and (r['g'] in('ele1','elef') if e==0 else r['g'] in('ele2','ele3','instp')))*1.1
es=lambda e,d,m=('esg','pia'):sum(r['L'] for r in Z.RUN if r['m'] in m and r['dn']==d and (r['g'] in('inst1','calh1') if e==0 else r['g'] in('inst2','inst3','calh2')))*1.1
aw=lambda e,d:sum(r['L'] for r in Z.RUN if r['m'][:4]=='agua' and r['dn']==d and (r['g']=='inst1' if e==0 else r['g'] in('inst2','inst3','instp')))*1.1
tb=lambda t,f,ds:[[f'{t} de {d} mm','m',R_(f(0,d)),R_(f(1,d))] for d in ds]
H=['Material','','1ª etapa','2ª e depois']
nt=lambda t,e:sum(1 for k,v in Z.NO.items() if k!='Q' and v['t'] in t and (v['et']==1)==(e==1))
pg('<h2>Quantidades de material</h2>'+cols('1fr 1fr 1fr','<h3 style="margin-top:0">Estrutura e paredes</h3>'+tab(H,[ma('Escavação','esc','m³',1),['Concreto fck 25','m³',V(sc(0),1),V(sc(1),1)],['Cimento, sacos de 50 kg','un',V(cim(0),0),V(cim(1),0)],ma('Ferro de 5 mm','f5','kg',0,1.1),ma('Ferro de 8 mm','f8','kg',0,1.1),ma('Ferro de 10 mm','f10','kg',0,1.1),ma('Ferro de 12,5 mm','f12','kg',0,1.1),ma('Bloco de 14 × 19 × 39','par','un',0,12.5*1.08),ma('Parede, sem os vãos','par','m²'),ma('Reboco, dois lados','reb','m²'),ma('Contrapiso e piso','piso','m²',0,1.1),['Tela Q61','m²',V(piso[1]*1.15,0),V(piso[2]*1.15,0)],ma('Impermeabilizante do baldrame','impe','m²')])+'<p class="s">Só casa e depósito. O muro está na página 11. O concreto já conta a peça cheia, sem descontar perda: pedir 5% a mais.</p>','<h3 style="margin-top:0">Telhado</h3>'+tab(H,[['Telha sanduíche 30 mm','m²',V(6.5*10.6+6.15*5.25,0),V(5.95*10.78,0)],['Terça 6 × 12 cm','m',V((8.0*4)*1.1,0),'-'],['Terça 6 × 16 cm','m',V((4*7.3+5.3)*1.1,0),V(4*10.78*1.1,0)],['Viga 6 × 20 cm','m',V(6*5.6,0),'-'],['Calha','m','16','11'],['Descida de 100 mm','m','9','6'],['Rufo','m','-','6']])+'<h3>Água e esgoto</h3>'+tab(H,tb('Cano de água',aw,(50,40,32,25))+tb('Esgoto',es,(100,75,50))+[['Chuva, 150 mm','m',R_(es(0,150,('chuva',))),R_(es(1,150,('chuva',)))],['Caixa-d\'água 2.000 L','un','1','-'],['Tanque séptico 3.000 L','un','1','-'],['Caixas de inspeção e gordura','un','5','-'],['Caixa de areia','un','1','-'],['Registros de gaveta','un','5','1'],['Registros de chuveiro','un','2','1']]),'<h3 style="margin-top:0">Energia</h3>'+tab(H,tb('Conduíte',cd,(25,32,40,50))+[[f'Fio de {a} mm²','m',R_(fi[(a,1)]),R_(fi[(a,2)])] for a in('1,5','2,5','4','6')]+[['Fio de 16 mm²','m',V(LM(lambda r:r['k_']=='med')*3.3,0),'-'],['Tomadas','un',nt(('tom','ar'),1)+2,nt(('tom','ar'),2)],['Interruptores','un',nt(('int',),1)+1,nt(('int',),2)],['Pontos de luz','un',nt(('luz','are'),1)+1,nt(('luz','are'),2)+1],['Quadro de 24 lugares','un','1','-'],['Disjuntores','un','10','5'],['DR de 63 A, 30 mA','un','1','-'],['DPS','un','2','-'],['Haste de terra 2,40 m','un','3','-']])+'<h3>Louças</h3>'+tab(H,[['Vaso, pia e chuveiro','jogo','2','1'],['Tanque e máquina','jogo','1','-'],['Cuba da cozinha','un','1','1, na varanda']])+at('São quantidades de estudo, para comparar preços e planejar. Antes da compra grande, medir a obra e tirar a lista de novo.','Antes de comprar')))
# ================= 34 SOL
def az(dec,h,lat=-8.11):
    d,l,H_=map(math.radians,(dec,lat,15*(h-12))); s=math.sin(d)*math.sin(l)+math.cos(d)*math.cos(l)*math.cos(H_); e=math.asin(s); a=math.degrees(math.atan2(-math.cos(d)*math.sin(H_),math.sin(d)*math.cos(l)-math.cos(d)*math.sin(l)*math.cos(H_)))%360; return a,math.degrees(e)
c=Pl(-9,-3,29,30,.2,1.35); c.r(-9.2,-3.2,29.2,30.2,'#eef0e4').r(-9.2,-3.2,29.2,-.2,'#e0cfb4').r(0,0,20,24,'#f8f7f1','#777',2).r(1.5,5,7,19.85,'#cfc8ba').r(6.65,14.9,16.95,19.85,'#cfc8ba').r(16.35,10.5,20,12.65,'#cfc8ba').t(10,-1.7,'RUA',18,'#6b5a40')
R0=15; cxx,cyy=9.5,13
def pos(a,el): t=math.radians(a-(RUMO_FRENTE+180)); r=R0*(90-el)/90; return cxx+r*math.sin(t),cyy+r*math.cos(t)
for dec,n,co in((-23.4,'dezembro','#d2691e'),(0,'março e setembro','#d9a400'),(23.4,'junho','#3f7fae')):
    P=[pos(*az(dec,h/4)) for h in range(20,77) if az(dec,h/4)[1]>0]; c.l(P,co,3.5)
    for h in(7,9,12,15,17):
        a,e=az(dec,h)
        if e>2: x,y=pos(a,e); c.c(x,y,.42,co).t(x,y,h,12.5,'#fff',800)
for a,n in((90,'LESTE'),(270,'OESTE'),(0,'NORTE'),(180,'SUL')): t=math.radians(a-(RUMO_FRENTE+180)); x,y=cxx+16.6*math.sin(t),cyy+16.0*math.cos(t); c.t(max(-7.5,min(27.3,x)),max(-2.4,min(29.2,y)),n,17,'#a8431f',800)
c.t(26.2,20.5,'morro',17,'#4f7a3f',700).t(26.2,19.3,'com mata',15,'#4f7a3f')
pg(cols('1.25fr 1fr',c.svg()+leg(('#d2691e','dezembro'),('#d9a400','março e setembro'),('#3f7fae','junho'))+'<p class="s">Visto de cima, com a rua embaixo. Quanto mais perto do meio, mais alto o sol. Os números são as horas.</p>','<h2>Norte, sol e morro</h2>'+tab(['Ambiente','Sol','O que o projeto faz'],[['Sala e varanda','manhã pela esquerda e norte pela frente','varanda de 3,00 m protege o vidro da tarde'],['Cozinha','manhã','janela em cima da pia'],['Quarto 1','janela ao sul, sol só no verão, e alto','fresco, do lado calmo'],['Quarto 2','janela ao sul','fresco'],['Suíte','janela ao sul e faixa alta a oeste','a faixa tem só 0,50 m, para entrar pouco sol da tarde'],['Garagem e depósito','tarde','fazem sombra no pátio e seguram o calor']])+'<h3>O morro</h3>'+ul('Fica à direita e atrás do lote, a oeste. O sol some atrás dele antes da hora do pôr do sol. O 3D não desconta isso.','A mata refresca, mas traz umidade, folha na calha e mosquito: tela nas janelas e calha com grade.','A água da chuva desce para o lote. A valeta do fundo e da direita (página 23) cuida dela.')+'<h3>Vento e calor</h3>'+ul('Em Jaboatão o vento vem mais do leste e do sudeste. As janelas da esquerda e do fundo recebem, e o vidro do pátio deixa sair.','Telha com isopor, beiral de 0,50 m e forro seguram a maior parte do calor do telhado.')+'<h3>Medir no local</h3>'+tab(['O que','Anotar'],[['Norte, com a bússola do celular, de costas para o lote. Deve dar perto de 35°, contando 21° de diferença da bússola',''],['Distância do muro até o pé do morro',''],['Altura do morro, mesmo por comparação',''],['Hora em que o sol some, num dia limpo','']],'conf')+'<p class="s">O norte saiu do mapa, com erro de alguns graus. O caminho do sol é calculado para a latitude de Jaboatão.</p>'))
assert len(PG_)==len(PAG)==34,len(PG_)
CSS_='''@page{size:420mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font:10.6pt/1.32 Carlito,Calibri,Arial,sans-serif;color:#222}section{font-size:calc(10.6pt*var(--z,1));width:420mm;height:297mm;padding:11mm 13mm 0;position:relative;overflow:hidden;break-after:page}
h2{font-size:20pt;margin:0 0 3mm;color:#17405f;line-height:1.1}h3{font-size:1.19em;margin:3.6mm 0 1.3mm;color:#1f5d8c;line-height:1.15}p{margin:0 0 1.8mm}.g{display:grid;gap:8mm}.g .g{gap:5mm}ul,ol{margin:0 0 2mm;padding-left:5.2mm}li{margin:0 0 1.05mm}ol li::marker{color:#1f5d8c;font-weight:700}
table{border-collapse:collapse;width:100%;margin:0 0 2.4mm;font-size:.945em;line-height:1.24}th{background:#dce6ef;text-align:left;padding:1mm 1.6mm;border:.2mm solid #b8c4cf}td{padding:.95mm 1.6mm;border:.2mm solid #ccc;vertical-align:top}tr:nth-child(odd) td{background:#fafaf6}.pq{font-size:.86em}.pq td,.pq th{padding:.55mm 1.2mm}.conf td:last-child{width:26mm}.ass td:nth-child(3){width:90mm}.ass td:nth-child(4){width:40mm}.ass td{padding:1.4mm 1.6mm}
.s{font-size:.86em;color:#555}.bx{padding:2mm 3mm;margin:0 0 2.4mm;border-left:1.2mm solid}.ok{background:#e8f3e6;border-color:#4b8a42}.at{background:#fdf2dc;border-color:#c98a1b}.pa{background:#fbe6e2;border-color:#b3261e}.ck{list-style:none;padding:0}.ck li{padding-left:6mm;position:relative}.ck li::before{content:"";position:absolute;left:0;top:.5mm;width:3.2mm;height:3.2mm;border:.35mm solid #333}
footer{position:absolute;left:13mm;right:13mm;bottom:6mm;border-top:.5mm solid #222;padding-top:1.6mm;display:flex;gap:4mm;align-items:center;font-size:10pt}footer b{font-size:12pt}footer i{font-style:normal;background:#17405f;color:#fff;padding:.4mm 2.4mm;border-radius:1mm;font-weight:700}footer span{margin-left:auto;color:#666;font-size:8.6pt}footer em{font-style:normal;font-weight:700}
.lg{display:flex;flex-wrap:wrap;gap:1mm 5mm;margin:1.5mm 0;font-size:.945em}.lg i{display:inline-block;width:4mm;height:4mm;margin-right:1.4mm;vertical-align:-.6mm;border-radius:.6mm}
.capa{display:grid;grid-template-columns:1.55fr 1fr;height:297mm;margin:-11mm -13mm 0}.capa .cx{overflow:hidden}.capa .cx img{height:297mm;object-fit:cover;border-radius:0!important}.cl{padding:26mm 16mm;background:#f6f1e8}.cl h1{font-size:46pt;line-height:1;margin:0 0 8mm;color:#17405f}.k{font-size:15pt;color:#8a4f27;font-weight:700}.big{font-size:16pt;margin-bottom:9mm}.cl table{font-size:12.5pt}.cl td{padding:2mm}.qr{display:flex;gap:6mm;align-items:center;margin-top:10mm;font-size:12.5pt}.qr svg{width:42mm;height:42mm;flex:none}
.ix{list-style:none;padding:0;font-size:1.18em}.ix li{display:flex;justify-content:space-between;border-bottom:.2mm dotted #999;padding:.9mm 0}.mapa{display:grid;grid-template-columns:repeat(6,1fr);gap:3mm 4mm;margin-bottom:4mm}.mapa p{font-size:.92em;margin:1mm 0 0;line-height:1.2}.mapa span{color:#555;font-size:.92em}.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 9mm}.tri svg{max-height:46mm}.tri h3{margin-top:1.5mm}
.qd{border:.8mm solid #444;border-radius:2mm;padding:3mm;background:#f2f2f0;margin-bottom:2mm}.qd>div{display:flex;gap:1.5mm;margin-bottom:2mm}.dj{background:#fff;border:.3mm solid #999;border-top:2mm solid;padding:2mm 1mm;text-align:center;border-radius:1mm}.dj b{display:block;font-size:1.15em}.dj span{font-size:.86em}'''
h='<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Ronaldo Home: caderno do projeto, estudo preliminar 05</title><style>'+CSS_+'</style>'
for i,(b,f,c_) in enumerate(PG_): h+=f'<section>{b}'+('' if c_ else f'<footer>{"<i>"+f+"</i>" if f else ""}<b>{PAG[i]}</b><span>Ronaldo Home · Estudo preliminar 05 · 30/12/2026 · Cotas em metros. Vale a cota escrita.</span><em>Página {i+1} de 34</em></footer>')+'</section>'
assert '—' not in h
open('caderno.html','w').write(h); print('ok',len(h)//1024,'KB',{k:[round(x,1) for x in v] for k,v in Q.items()})
