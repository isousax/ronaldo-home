"""Caderno da Ronaldo Home: 4 paginas (planta, telhado, medidas, etapas). Sai em PDF e nas folhas do site."""
import json,subprocess,base64,io
from PIL import Image
import estudo02 as E2, estudo as E
from planta_b3 import *
from estudo import N,CSS
R3=B3; R3['lab']=E2.B2['lab'] if 'lab' in E2.B2 else {}; R3['vn']='Varanda';R3['vl']=(8.5,6.0);R3['txt']=E2.B2['txt'];R3['cot']=E2.B2['cot'][:]
D=dados(); mv=R3['mov'];R3['mov']=[m if m[4] in('m','t','b','a','carro') else (*m[:4],'t' if m[4]=='gel' else 'a') for m in mv]
E2.B2=R3; sv=E2.desenho();S=E.S
X=lambda x:f'{x*S:.1f}'; Y=lambda y:f'{(24-y)*S:.1f}'
def ret(x0,y0,x1,y1,f,e=''): return f'<rect x="{X(x0)}" y="{Y(y1)}" width="{X(x1-x0)}" height="{(y1-y0)*S:.1f}" fill="{f}" {e}/>'
rosa=lambda x,y:f'<g transform="translate({X(x)} {Y(y)})"><circle r="27" fill="#fff" stroke="#777"/><g transform="rotate({(-(RUMO_FRENTE+180))%360})"><path d="M0-9L7 18 0 13-7 18Z" fill="#a8431f"/><text transform="translate(0 -17) rotate({RUMO_FRENTE+180})" y="4.5" text-anchor="middle" font-size="13" font-weight="800">N</text></g></g>'
tx=lambda x,y,s,z=12.5,rot=0,c='#a8431f',w=700:f'<text x="{X(x)}" y="{Y(y)}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="middle" transform="rotate({rot} {X(x)} {Y(y)})">{s}</text>'
mu=''.join(ret(*q,'#6b645b') for q in((0,.15,.15,24),(19.85,.15,20,10.5),(19.85,12.65,20,24),(0,23.85,20,24),(0,0,5.25,.15),(6.45,0,16.45,.15),(19.7,0,20,.15)))
mu+=ret(5.25,0,6.45,.15,'#e08a4a')+ret(16.45,0,19.7,.15,'#e08a4a')+tx(5.85,.45,'Portão 1,20',11,c='#8a4f27')+tx(18.07,.45,'Portão do carro 3,25',11,c='#8a4f27')
sv=sv.replace('>externo<','>do lazer<').replace('>Hall<','>Entrada<').replace('>Circ.<','>Passagem<')
sv=sv.replace('</svg>',mu+rosa(1.5,1.7)+tx(9.5,1.0,'NORTE')+tx(10,23.3,'SUL')+tx(.65,11,'LESTE, sol da manhã',rot=-90)+tx(19.6,21.6,'OESTE',rot=-90)+'</svg>')
q=res(B2)
P1=f'''<div class="g pl"><div>{sv}</div><div><h2>1. Planta com medidas</h2><p>Lote de 20,00 × 24,00 m, plano. A frente dá para a rua de terra, ao norte.</p>
<h3>Como ler</h3><ul><li>As medidas dentro de cada ambiente são livres, de parede a parede, sem contar o revestimento.</li><li>As linhas de medida em volta da casa vão de face de fora a face de fora.</li><li>Porta de fora em laranja, porta de dentro em branco, janela e vidro em azul. As paredes têm 15 cm.</li></ul>
<h3>O que mudou desde o estudo 03</h3><ul><li><b>Muro da frente:</b> 2,07 m de altura, com portão de pessoas na linha da porta e portão do carro na linha da garagem. É proposta.</li>
<li><b>Muros dos lados e do fundo:</b> 2,20 m, por dentro da divisa. É proposta.</li><li><b>Sala:</b> a TV foi para a parede sem janela. O sofá fica de frente para ela, e a mesa, entre a cozinha e a varanda.</li></ul>
<h3>A conferir</h3><ul><li><b>Recuo de 5,00 m na frente:</b> é hipótese até sair a certidão da prefeitura.</li><li><b>Norte:</b> saiu do mapa, com erro de alguns graus.</li><li><b>Morro a oeste:</b> falta medir a distância do pé até o lote. A água que desce dele entra no projeto de drenagem.</li></ul></div></div>'''
# ---- telhado
C=2.95; za=lambda x:C+.16+(x-1)*.1; zq=lambda y:C+.06+(20.35-y)*.1; V=lambda v:f'{v:.2f}'.replace('.',',')
def seta(x0,y0,x1,y1): return f'<path d="M{X(x0)} {Y(y0)}L{X(x1)} {Y(y1)}" stroke="#1d5f8a" stroke-width="3" marker-end="url(#s)"/>'
tl='<svg viewBox="-20 -5 640 735"><defs><marker id="s" markerWidth="5" markerHeight="5" refX="3" refY="2.5" orient="auto"><path d="M0 0L5 2.5 0 5Z" fill="#1d5f8a"/></marker></defs>'+ret(0,0,20,24,'#eef1e3','stroke="#777" stroke-width="2"')
tl+=ret(7.02,14.4,17.45,20.35,'#c3ccd3','stroke="#444" stroke-width="2"')+ret(16.05,4.7,20,10.3,'#dfe3e6','stroke="#777" stroke-width="1.5"')+ret(16,10.35,20,12.95,'#c3ccd3','stroke="#444" stroke-width="2"')+ret(7.5,4.8,10.2,14.2,'#dfe3e6','stroke="#777" stroke-width="1.5"')+ret(10.2,4.85,16.05,6.45,'#dfe3e6','stroke="#777" stroke-width="1.5"')+ret(1,4.5,7.5,20.35,'#d3dade','stroke="#444" stroke-width="2.5"')
for a in((1.5,5,7,19.85),(7,14.9,16.95,19.85)): tl+=ret(*a,'none','stroke="#555" stroke-width="1.2" stroke-dasharray="5 4"')
tl+=seta(6.6,12.4,2.0,12.4)+seta(12.2,15.2,12.2,19.3)+tx(4.2,13.0,'cai 10 cm por metro',12.5,c='#1d5f8a')+tx(14.6,17.2,'cai 10 cm por metro',12.5,c='#1d5f8a')+tx(4.2,9.6,'Telhado da 1ª etapa',14,c='#222')+tx(4.2,9.0,'6,50 × 15,85 m',13,c='#222',w=400)+tx(14.6,18.3,'Telhado da 2ª etapa',14,c='#222')+tx(8.85,9.6,'Varanda',12.5,c='#444')+tx(13.1,5.5,'Passarela',12.5,c='#444')+tx(18,7.4,'Garagem',12.5,c='#444')+tx(18,11.5,'Depósito',12.5,c='#444')+tx(10,1,'RUA',13,c='#444')
tl+=f'<path d="M{X(7.5)} {Y(14.4)}V{Y(20.35)}" stroke="#a8431f" stroke-width="5"/>'+tx(9.0,20.75,'Encontro: rufo na parede',12)+'</svg>'
k=62; ox=30; oz=290
px=lambda x:f'{ox+(x-.3)*k:.1f}'; pz=lambda z:f'{oz-z*k:.1f}'
def pol(P,f,e=''): return f'<polygon points="{" ".join(px(a)+","+pz(b) for a,b in P)}" fill="{f}" {e}/>'
def bl(a,b,c,d,f,e=''): return pol([(a,b),(c,b),(c,d),(a,d)],f,e)
def t2(x,z,s,sz=15,c='#222',w=600,a='middle'): return f'<text x="{px(x)}" y="{pz(z)}" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s}</text>'
def cv(x,z0,z1,s,lado=1): return f'<path d="M{px(x)} {pz(z0)}V{pz(z1)}M{px(x-.09)} {pz(z0)}h11M{px(x-.09)} {pz(z1)}h11" stroke="#a8431f" stroke-width="1.6" fill="none"/>'+t2(x+.12*lado,(z0+z1)/2,s,15,'#a8431f',700,'start' if lado>0 else 'end')
ct=f'<svg viewBox="0 0 600 325">'+bl(.3,-.35,9.6,0,'#cdb99b')+bl(1.5,-.02,7,.15,'#b9b3a8')+bl(1.5,.15,1.65,za(1.5)-.07,'#c98d62','stroke="#6d4a32"')+bl(6.85,.15,7,za(6.85)-.07,'#c98d62','stroke="#6d4a32"')+bl(1.65,2.95,6.85,3.0,'#efece4','stroke="#8a8375"')
ct+=pol([(1,za(1)-.07),(1,za(1)),(7.5,za(7.5)),(7.5,za(7.5)-.07)],'#5c6b76')+cv(4.25,.15,2.95,'2,80 até o forro')+cv(.95,0,za(1)-.07,V(za(1)-.07),-1)+cv(7.75,0,za(7.5),V(za(7.5)))+t2(1.2,3.52,'beiral 0,50',14,'#a8431f',700)+t2(4.6,za(4.6)+.2,'telha sanduíche, 6,50 m',14)+t2(2.8,.45,'Sala',15)+t2(8.55,.35,'Varanda',15)+t2(1.0,-.27,'divisa esquerda',12,'#555',500)+'</svg>'
P2=f'''<h2>2. Telhado: telha sanduíche com beiral</h2><div class="g" style="grid-template-columns:118mm 1fr;gap:8mm"><div style="width:118mm">{tl}</div><div>
<h3 style="margin-top:0">Corte pela sala, olhando da rua</h3>{ct}
<table><tr><td><b>Telha</b></td><td>Chapa, isopor de 30 mm e chapa. Uma peça inteira de 6,50 m na 1ª etapa.</td></tr><tr><td><b>Queda</b></td><td>10 cm por metro, para fora do L. A chuva do telhado da casa não cai no pátio.</td></tr><tr><td><b>Beiral</b></td><td>0,50 m em toda a volta, o máximo do catálogo consultado (Isoeste).</td></tr><tr><td><b>Quartos</b></td><td>Altura de {V(zq(14.4))} m no lado do pátio e {V(zq(20.35))} m no fundo, no topo da telha.</td></tr><tr><td><b>2ª etapa</b></td><td>O telhado novo entra por baixo da ponta do primeiro. Nada é desmontado.</td></tr></table>
<p class="s" style="margin-top:3mm">Alturas contadas da calçada. A distância entre as terças, a bitola da madeira e os parafusos entram depois do cálculo da estrutura. A queda final segue o manual da telha comprada.</p></div></div>'''
# ---- medidas
U={'s':'Sala','v':'','c':''}; NM={'Circ.':'Passagem','Banho externo':'Banheiro do lazer','Banho social':'Banheiro social','Banho suíte':'Banheiro da suíte','Hall':'Entrada da suíte'}
op=[*D['O']]
def abre(r):
    P=[];J=[]
    for o in op:
        a,b,c,d=o[:4]; toca=(abs(a-r[3])<.02 or abs(c-r[1])<.02) and b>=r[2]-.02 and d<=r[4]+.02 or (abs(b-r[4])<.02 or abs(d-r[2])<.02) and a>=r[1]-.02 and c<=r[3]+.02
        if not toca: continue
        w=max(c-a,d-b); s=f'{V(w)} × {V(o[6]-o[5])}'
        if o[4]=='j': J.append(s+f' (peitoril {V(o[5])})')
        else: P.append(s+(' vidro' if o[4]=='c' else ' vão' if o[4]=='o' else ''))
    return P,J
circ=[r for r in D['R'] if r[0]=='Circulação']; RR=[r for r in D['R'] if r[0]!='Circulação']; RR.insert(4,['Circulação',1.65,15.05,11.5,16.15,'c','1 e 2'])
lin='';tot=0
for r in sorted(RR,key=lambda r:(str(r[6]),)):
    a=(r[3]-r[1])*(r[4]-r[2]); tot+=a; P,J=abre(r)
    lin+=f'<tr><td><b>{NM.get(r[0],r[0])}</b></td><td class="n">{V(r[3]-r[1])} × {V(r[4]-r[2])}</td><td class="n">{N(a)}</td><td>{"; ".join(P) or "-"}</td><td>{"; ".join(J) or "-"}</td><td class="n">{r[6]}</td></tr>'
P3=f'''<h2>3. Medidas dos ambientes</h2><table class="md"><tr><th>Ambiente</th><th class="n">Largura × fundo (m)</th><th class="n">Área (m²)</th><th>Portas: vão da obra (m)</th><th>Janelas: vão da obra (m)</th><th class="n">Etapa</th></tr>{lin}</table>
<div class="g c3" style="margin-top:4mm"><div><h3 style="margin-top:0">Por fora das paredes</h3><p>Casa: {N(q['casa'])} m². Depósito: {N(ra(DEP))} m².<br>1ª etapa: {N(q['f1'])} m². 2ª etapa: {N(q['f2'])} m².</p></div><div><h3 style="margin-top:0">Áreas de fora</h3><p>Varanda: 3,00 × 9,00 m. Garagem: 3,50 × 5,50 m.<br>Passarela: 6,35 × 1,30 m. Piscina futura: 3,00 × 6,00 m.</p></div><div><h3 style="margin-top:0">Atenção</h3><p>A largura é medida na direção da rua. O vão é o buraco na parede: a folha da porta é menor que ele. Todas as medidas são propostas.</p></div></div>'''
# ---- etapas
def foto(i):
    im=Image.open(f'w/d-s{i}.png').convert('RGB').crop((350,60,1300,680)); b=io.BytesIO(); im.save(b,'JPEG',quality=90); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
ET=[('1ª etapa: já dá para morar',f"{N(q['f1'])} m² de casa e {N(ra(DEP))} m² de depósito",'Sala, cozinha, serviço, quarto 1 e dois banheiros. O depósito vem primeiro, para guardar o cimento.'),('2ª etapa: os outros quartos',f"mais {N(q['f2'])} m²",'Quarto 2 e suíte com closet. A obra é por fora, e o corredor só abre no fim.'),('3ª etapa: varanda e garagem',f"mais {N(q['var']+q['car']+ra(PAS))} m² cobertos",'Varanda, garagem e passarela. Pode ser feita em partes.'),('4ª etapa: piscina','3,00 × 6,00 m, sem data','O lugar fica livre de cano e fio desde o começo.')]
P4='<h2>4. Etapas da construção</h2><div class="g c2" style="gap:5mm 8mm">'+''.join(f'<div><img src="{foto(i+1)}" style="width:100%;height:58mm;object-fit:cover;border-radius:1.5mm;display:block"><p style="margin:1.6mm 0 0"><b>{a}</b> ({b}). {c}</p></div>' for i,(a,b,c) in enumerate(ET))+'</div><p class="s" style="margin-top:3mm">O morro e as árvores de fora são só ilustração. As fases da obra, uma a uma, estão na aba Obra do 3D.</p>'
pg=[P1,P2,P3,P4]
h='<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Ronaldo Home: caderno, estudo preliminar 04</title><style>'+CSS+'.md{font-size:9.6pt}.md td,.md th{padding:1.15mm 2mm}</style>'+''.join(f'<section>{b}<footer><span>Ronaldo Home · Estudo preliminar 04 · 30/12/2026</span><span>Página {i+1} de {len(pg)}</span></footer></section>' for i,b in enumerate(pg))
open('caderno.html','w').write(h)
