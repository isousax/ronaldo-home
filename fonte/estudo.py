import html,os
from plantas import *
COR=dict(s='#f7ead7',q='#e3ecf5',b='#d6ebe9',v='#e6e2f0',c='#f3f1ec')
N=lambda v,d=1:f'{v:.{d}f}'.replace('.',',')
S=30
def svg(p,cot=True,mini=0,fases=False,k=S):
    """vista de cima; rua embaixo. y do desenho = 24-y"""
    X=lambda x:x*S;Y=lambda y:(D-y)*S;o=[]
    def r(a,b,c,d,f,st='none',w=0,e=''): o.append(f'<rect x="{X(a):.1f}" y="{Y(d):.1f}" width="{(c-a)*S:.1f}" height="{(d-b)*S:.1f}" fill="{f}" stroke="{st}" stroke-width="{w}" {e}/>')
    def t(x,y,s,z=13,w=400,c='#222',a='middle',rot=0): o.append(f'<text x="{X(x):.1f}" y="{Y(y)+z*.35:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"'+(f' transform="rotate(-90 {X(x):.1f} {Y(y):.1f})"' if rot else '')+f'>{s}</text>')
    def cota(a,b,at,ax,s=None,z=12):
        L=[(a,at),(b,at)] if ax=='x' else [(at,a),(at,b)]
        o.append(f'<path d="M{X(L[0][0]):.1f} {Y(L[0][1]):.1f}L{X(L[1][0]):.1f} {Y(L[1][1]):.1f}" stroke="#777" stroke-width=".9"/>')
        for x,y in L: o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.2" fill="#444"/>')
        m=((L[0][0]+L[1][0])/2,(L[0][1]+L[1][1])/2); s=s or N(b-a,2)
        if ax=='x': t(m[0],m[1]+.27,s,z)
        else: t(m[0]-.27,m[1],s,z,rot=1)
    r(0,0,W,D,'#e9f0df','#55684a',2.5)
    r(0,0,W,5,'#dfe8d2','none',0)
    r(-.0,-1.1,W,-.15,'#d9d6d0'); t(10,-.62,'RUA',26 if mini else 14,700,'#555')
    q=p['pool'];r(*q,'#cfe6f2','#5b93b0',1.4,'stroke-dasharray="6 4"')
    q=p['var'];r(*q,'#f4e3c5','#b48a4c',1.4,'stroke-dasharray="3 3"')
    q=p['car'];r(*q,'#e4e0d8','#8a8375',1.4,'stroke-dasharray="3 3"')
    if fases:
        for fs,f in((p['f1'],'#c96f3b'),(p['f2'],'#3f7ba3')):
            for q in fs: r(*q,f)
        for q,n in((p['var'],'3'),(p['car'],'3'),(p['pool'],'4')): t((q[0]+q[2])/2,(q[1]+q[3])/2,n,40,700,'#555')
        for fs,n in((p['f1'],'1'),(p['f2'],'2')):
            q=max(fs,key=ra); t((q[0]+q[2])/2,(q[1]+q[3])/2,n,54,700,'#fff')
        o.append('<path d="M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in p['poly'])+'Z" fill="none" stroke="#2b2826" stroke-width="3"/>')
    else:
        o.append('<path d="M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a,b in p['poly'])+'Z" fill="#3a3532"/>')
        for n,a,b,c,d,k_ in p['rooms']: r(a,b,c,d,COR[k_])
        for a,b,c,d,k_ in p['ops']:
            if k_=='j': r(a,b,c,d,'#fff','#2f7fb0',1.6)
            elif k_=='c': r(a,b,c,d,'#bfe0f0','#2f7fb0',1.6)
            else: r(a,b,c,d,'#fff' if k_!='e' else '#e08a4a')
        if not mini:
            for a,b,c,d,k_ in p['mov']:
                if c-a<.01 or d-b<.01: continue
                if k_=='carro': r(a,b,c,d,'#c9c4ba','#8a8375',1,'rx="14"'); continue
                r(a,b,c,d,dict(m='#e2cba9',t='#c7c0b4',b='#fff',a='#fff')[k_],'#c4bbad',.7,'rx="3"')
        for n,a,b,c,d,k_ in p['rooms']:
            m=((a+c)/2,(b+d)/2); w_=c-a;h=d-b
            if mini:
                if k_=='s': t(*m,'Sala',30,700)
                if k_=='q': t(*m,n.replace('Quarto ','Q'),30,700)
                continue
            if n in p['lab']: lx,ly,rt=p['lab'][n]
            else: lx,ly,rt=*m,0
            at=f'{N(ra((a,b,c,d)))} m²'; dm=f'{N(w_,2)} × {N(h,2)}'; z=12.5 if k_ in'sq' else 10
            if rt: t(lx-.2,ly,n,z,700,rot=1); t(lx+.25,ly,at,z-.5,rot=1); continue
            liv=2*min(lx-a,c-lx)*S-3; nl=[n]
            if len(n)*z*.58>liv and ' ' in n: k0=n.rfind(' ') if k_!='s' else n.index(' e '); nl=[n[:k0],n[k0+1:]]
            z=min(z,liv/max(max(len(q)*.58 for q in nl),len(dm)*.53))
            L=[(q,700) for q in nl]+([(dm,400)] if k_ in'bv' else [(dm,400),(at,400)])
            for i_,(q,f_) in enumerate(L): t(lx,ly+((len(L)-1)/2-i_)*z*1.2/S,q,z if f_==700 else z*.93,f_)
        q=p['var']; vl=p['vl']; t(*vl,('Var.' if mini else p.get('vn','Varanda gourmet')),28 if mini else 12.5,700,'#7a5520')
        if not mini: t(vl[0],vl[1]-.42,f'{N(q[2]-q[0],2)} × {N(q[3]-q[1],2)}',11.5,400,'#7a5520')
        q=p['car']; t((q[0]+q[2])/2,(q[1]+q[3])/2,'Carro' if mini else 'Garagem',26 if mini else 12.5,700,'#4b463d')
        if not mini: t((q[0]+q[2])/2,(q[1]+q[3])/2-.42,'3,50 × 5,50',11.5,400,'#4b463d')
        q=p['pool']; t((q[0]+q[2])/2,(q[1]+q[3])/2,'Piscina' if mini else 'Piscina futura',28 if mini else 12.5,700,'#2b6482')
        if not mini: t((q[0]+q[2])/2,(q[1]+q[3])/2-.42,'3 × 6',11.5,400,'#2b6482')
        for x,y,s in p['txt']: t(x,y,s,28 if mini else 13,700,'#4f6a3d')
    if cot and not mini:
        cota(0,W,D+.55,'x'); cota(0,D,-.55,'y')
        for a in p['cot']: cota(*a)
    vb=(-1.4,-1.2,W+1.5+(1.0 if not mini else 0),D+2.6) if not mini else (-.2,-1.2,W+.4,D+1.4)
    x0,y0,w,h=vb
    return f'<svg viewBox="{x0*S} {(D-(y0+h))*S} {w*S} {h*S}" xmlns="http://www.w3.org/2000/svg">'+''.join(o)+'</svg>'
A['lab']={'Sala, jantar e cozinha':(12.1,8.9,0),'Circ.':(14.25,9.9,1),'Banho social':(16.1,8.95,0),'Banho suíte':(16.75,13.95,0),'Serviço':(4.85,7.05,0),'Quarto 1':(14.95,6.6,0),'Suíte':(15.1,16.4,0),'Banho externo':(4.95,9.1,0)}
B['lab']={'Sala, jantar e cozinha':(5.5,6.7,0),'Circ.':(4.45,13.95,1),'Circulação':(9.3,15.6,0),'Banho social':(5.75,17.3,0),'Banho suíte':(10.75,17.3,0),'Suíte':(13.3,16.7,0),'Quarto 1':(3.0,17.95,0),'Quarto 2':(8.5,17.95,0),'Serviço':(2.8,13.7,0),'Banho externo':(6.0,14.0,0)}
C['lab']={'Sala, jantar e cozinha':(7.95,18.9,0),'Circ.':(5.75,16.4,1),'Suíte':(4.6,10.4,0),'Banho social':(3.4,18.3,0),'Banho suíte':(3.4,13.3,0),'Serviço':(15.3,21.4,0),'Banho externo':(15.4,18.2,0)}
A['vl']=(6.2,11.9);B['vl']=(8.5,6.6);C['vl']=(12.2,15.8)
A['txt']=[(6.6,22,'Pátio protegido da rua'),(10,2.5,'Jardim e 2º carro')];B['txt']=[(13.1,4.0,'Pátio visto da rua'),(10,22,'Jardim calmo dos quartos')];C['txt']=[(12.0,6.5,'Pátio visto da rua'),(6,4.5,'Jardim da frente')]
A['cot']=[(3.65,18.5,4.45,'x'),(18.5,20,16.9,'x'),(5,18.3,19.3,'y'),(18.3,24,16,'y'),(10.5,24,2.3,'y'),(0,5,14.6,'y'),(0,13.55,15.6,'x')]
B['cot']=[(1.5,7,4.45,'x'),(0,1.5,8.5,'x'),(1.5,15.1,20.4,'x'),(5,14.9,15.6,'y'),(14.9,19.85,15.8,'y'),(19.85,24,17,'y'),(0,5,4.2,'y'),(7,20,13.9,'x')]
C['cot']=[(1.5,16.5,23.1,'x'),(0,1.5,19.3,'x'),(8.9,22.5,1.0,'y'),(17,22.5,17.1,'y'),(5,17,15.6,'y'),(0,8.9,2.6,'y'),(6.45,20,12.6,'x'),(16.5,20,19.3,'x')]
CSS='''@page{size:297mm 210mm;margin:0}*{box-sizing:border-box}body{margin:0;font:11.5pt/1.42 Inter,sans-serif;color:#231f1c}
section{width:297mm;height:210mm;padding:12mm 14mm 13mm;position:relative;page-break-after:always;overflow:hidden}section:last-child{page-break-after:auto}
h1{font-size:23pt;line-height:1.15;margin:0 0 4mm}h2{font-size:17pt;line-height:1.2;margin:0 0 3.5mm}h3{font-size:12.5pt;margin:4mm 0 1.5mm}p{margin:0 0 2.6mm}ul{margin:0;padding-left:5mm}li{margin:0 0 1.5mm}
footer{position:absolute;left:14mm;right:14mm;bottom:6mm;border-top:.3mm solid #b9afa2;padding-top:1.3mm;font-size:8.5pt;color:#5f574d;display:flex;justify-content:space-between}
table{border-collapse:collapse;width:100%;font-size:10.3pt;line-height:1.33}th,td{text-align:left;padding:1.5mm 2.2mm;border-bottom:.25mm solid #d5c9b8;vertical-align:top}th{background:#efe7db}td.n,th.n{text-align:right;white-space:nowrap}
.g{display:grid;gap:9mm}.c2{grid-template-columns:1fr 1fr}.c3{grid-template-columns:repeat(3,1fr);gap:6mm}svg{display:block;width:100%;height:auto;font-family:Inter,sans-serif}
.pl{grid-template-columns:152mm 1fr;gap:7mm}.pl svg{height:182mm;width:152mm}.pl{font-size:10.2pt}.pl table{font-size:9.8pt}.pl td{padding:1mm 2mm}.pl h2{font-size:15pt}.pl h3{margin:3mm 0 1mm}.pl li{margin-bottom:1mm}.best{outline:.7mm solid #c96f3b;outline-offset:2mm}.cap{font-weight:700;margin:2mm 0 0;font-size:11pt}.s{font-size:9.6pt;color:#5f574d}'''
pg=[]
def page(b): pg.append(b)
ra_,rb,rc=map(res,PL)
page(f'''<h1>Ronaldo Home: estudo 01, a casa em L no terreno de 20 × 24 m</h1>
<div class="g" style="grid-template-columns:72mm 1fr"><div>
<p><b>Recomendação: opção A.</b> A sala fica de frente para a rua e os quartos seguem por um lado. O L abraça um pátio nos fundos, que a rua não vê.</p>
<p>As três opções têm o mesmo programa e quase o mesmo tamanho: 3 quartos, sendo 1 suíte, sala com cozinha, serviço, garagem e varanda gourmet, em cerca de 120 m² fechados. Assim a comparação é só da posição no lote.</p>
<p>A planta de inspiração não cabe no lote: ela mede 26,20 m e o terreno tem 24. As ideias boas dela foram mantidas: a varanda no canto do L e a sala aberta para o lazer.</p>
<h3>O que pode mudar a escolha</h3><ul><li>O lado em que o sol nasce no terreno.</li><li>O recuo que a prefeitura exige na frente. Aqui usei 5,00 m como hipótese.</li></ul></div>
<div class="g c3" style="align-items:start">{''.join(f'<div class="{"best" if p is A else ""}">{svg(p,mini=1)}<p class="cap">{p["id"]}. {p["nome"]}</p></div>' for p in PL)}</div></div>''')
# referência sobre o lote
k=S;Yr=lambda y:(27.6-y)*k
ref=f'<svg viewBox="{-1.3*k} 0 {22.6*k} {28.9*k}"><rect x="0" y="{Yr(24)}" width="{20*k}" height="{24*k}" fill="#e9f0df" stroke="#55684a" stroke-width="3"/>'
pts=[(1.5,0),(6,0),(6,17.7),(13.5,17.7),(13.5,26.2),(1.5,26.2)]
ref+=f'<path d="M'+'L'.join(f'{a*k} {Yr(b)}' for a,b in pts)+'Z" fill="#c96f3b" fill-opacity=".35" stroke="#8c3f12" stroke-width="3"/>'
ref+=f'<rect x="{6*k}" y="{Yr(17.7)}" width="{2.4*k}" height="{17.7*k}" fill="#f4e3c5" stroke="#b48a4c" stroke-width="2"/>'
tx=lambda x,y,s,z=22,c='#222',w=700:f'<text x="{x*k}" y="{Yr(y)}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="middle">{s}</text>'
ref+=tx(3.75,12,'26,20 m')+tx(14.6,8,'Lote 20 × 24 m',22,'#4f6a3d')+tx(7.5,26.55,'passa 2,20 m do fundo',21,'#8c3f12')+tx(7.5,21.6,'12,00 m')+f'<rect x="0" y="{Yr(-.15)}" width="{20*k}" height="{.95*k}" fill="#d9d6d0"/>'+tx(10,-.85,'RUA',20,'#555')+'</svg>'
page(f'''<h2>A planta de inspiração: o que funciona e o que muda</h2><div class="g" style="grid-template-columns:78mm 1fr"><div>{ref}<p class="s" style="margin-top:2mm">Contorno da referência sobre o lote, na mesma escala, encostado na rua.</p></div><div>
<table><tr><th>Na referência</th><th>Medida</th><th>Na Ronaldo Home</th></tr>
<tr><td>Tamanho da casa em L</td><td>12,00 × 26,20 m (escrito na planta)</td><td>Precisa encurtar. Girar também não resolve, porque a frente tem 20 m.</td></tr>
<tr><td>Quartos e banheiros</td><td>4 quartos, 3 deles suítes, e 5 banheiros</td><td>3 quartos, como você pediu. Estudei com 1 suíte e 2 banheiros a mais, um deles do lazer.</td></tr>
<tr><td>Área fechada</td><td>perto de 150 m² (estimada)</td><td>perto de 120 m²</td></tr>
<tr><td>Corredor</td><td>perto de 18 m de comprimento, com 1 m de largura (estimado)</td><td>6,50 m na opção A. Corredor custa como cômodo e ninguém mora nele.</td></tr>
<tr><td>Varanda no canto do L</td><td>perto de 2,40 m ao longo da sala, e 4 m na churrasqueira (estimada)</td><td>Mantida, com 3,00 m, larga o bastante para mesa e passagem.</td></tr>
<tr><td>Sala, jantar e cozinha</td><td>juntas, em fila, abertas para a varanda</td><td>Mantidas juntas, com janela dos dois lados para o vento atravessar.</td></tr>
<tr><td>Banheiro da piscina</td><td>nos fundos, ao lado do serviço</td><td>Mantido: quem usa o lazer não entra molhado em casa.</td></tr>
<tr><td>Quartos</td><td>separados: um na frente, um no meio e dois no fundo</td><td>Juntos em uma ala só. Menos barulho da sala.</td></tr>
<tr><td>Carro</td><td>descoberto, ao lado da piscina</td><td>Coberto e perto da cozinha na opção A.</td></tr></table>
<p class="s" style="margin-top:3mm">Medidas estimadas foram tiradas da imagem, pela escala das duas cotas escritas nela. O erro esperado é de uns 20 cm.</p></div></div>''')
page(f'''<h2>De onde sai cada medida</h2><div class="g c2"><div><table><tr><th>Dado</th><th>Valor</th><th>Situação</th></tr>
<tr><td>Terreno</td><td>20 × 24 m, plano, 480 m²</td><td><b>Informado</b> por você. Falta conferir com trena os 4 lados e as diagonais.</td></tr>
<tr><td>Casa</td><td>térrea, em L, com telhado e forro</td><td><b>Informado</b></td></tr>
<tr><td>Janela até a divisa</td><td>1,50 m</td><td><b>Lei</b>: Código Civil, art. 1.301</td></tr>
<tr><td>Recuo da frente</td><td>5,00 m</td><td><b>Hipótese</b>. Depende da cidade e do bairro.</td></tr>
<tr><td>Garagem encostada na divisa</td><td>coberta e aberta dos lados</td><td><b>Hipótese</b>. Nem toda prefeitura aceita. A água do telhado cai para dentro do lote.</td></tr>
<tr><td>Garagem</td><td>1 carro coberto, 2º no jardim da frente</td><td><b>Hipótese</b></td></tr>
<tr><td>Banheiros</td><td>1 da suíte, 1 social, 1 do lazer</td><td><b>Hipótese</b></td></tr>
<tr><td>Quartos</td><td>de 10,9 a 15,3 m²</td><td><b>Proposta</b></td></tr>
<tr><td>Piscina</td><td>3 × 6 m, no futuro</td><td><b>Proposta</b>, só para guardar o lugar</td></tr>
<tr><td>Paredes</td><td>15 cm prontas</td><td><b>Proposta</b>. Muda com o bloco escolhido.</td></tr></table></div><div>
<h3 style="margin-top:0">Como o sol muda a escolha</h3><table><tr><th>A rua fica para</th><th>Melhor caminho</th></tr>
<tr><td><b>Norte ou sul</b></td><td>Opção A, com os quartos no lado leste. Eles pegam o sol da manhã. A planta pode ser espelhada sem mudar nada dentro.</td></tr>
<tr><td><b>Leste</b></td><td>Opção A. A sala pega o sol da manhã. O pátio pega o da tarde, e a varanda de 3,00 m protege a sala.</td></tr>
<tr><td><b>Oeste</b></td><td>A opção B ganha força, porque os quartos dos fundos ficam a leste. Na A, a sala pega o sol da tarde pela frente e pede beiral ou brise.</td></tr></table>
<h3>O que “sem laje” muda</h3><ul><li><b>Caixa-d’água:</b> precisa de base própria, sobre os banheiros ou em torre. Não pode apoiar no forro.</li><li><b>Paredes:</b> uma cinta de concreto em cima de todas elas amarra a casa e segura o telhado contra o vento.</li><li><b>Canto do L:</b> as duas águas do telhado se encontram em uma calha inclinada (rincão). É o ponto que mais vaza, e o desenho dele precisa ser feito com cuidado.</li><li><b>Calor:</b> forro com manta e saída de ar no telhado, em vez da laje.</li></ul></div></div>''')
TX={'A':('A. Pátio nos fundos (recomendada)','A frente é sala, cozinha e garagem. Os quartos seguem pela direita até perto do fundo.',
 ['A própria casa esconde o lazer da rua. Só a passagem da garagem pede portão fechado.','A sala tem janela na rua e porta grande na varanda: o vento atravessa.','Do carro à cozinha, pelo serviço, são poucos passos e quase tudo coberto.','O corredor é o menor das três: 7,2 m².','A 2ª fase é nos fundos e só encosta na casa pronta no fim do corredor.'],
 ['O quarto 1 dá para a frente e ouve mais a rua. Pode ser escritório ou quarto de visita.','As janelas dos quartos olham para um corredor lateral de 1,50 m.','A varanda tira parte da luz da sala. Por isso há janela também na frente.','Material da 2ª fase e terra da piscina passam pela garagem.']),
 'B':('B. Pátio na frente, quartos nos fundos','É a mais próxima da referência: sala ao longo da varanda e quartos no braço dos fundos.',
 ['Os quartos ficam longe da rua, com janela para um jardim de 4,15 m.','A sala e a varanda correm lado a lado, como na referência.','Máquina e caminhão chegam ao lugar da piscina pela frente.'],
 ['A piscina e a varanda ficam à vista da rua. Privacidade pede muro alto e portão fechado.','O terreno livre se divide em dois: o pátio e o jardim dos fundos.','A circulação ocupa 12,9 m², quase o dobro da A.','A garagem fica do outro lado do pátio, a 6,35 m da varanda, na chuva.']),
 'C':('C. Pátio na frente, sala nos fundos','Os quartos vêm primeiro e a sala fecha o fundo do lote, olhando para o pátio inteiro.',
 ['A sala tem a vista mais bonita: varanda, piscina e jardim de frente.','A frente da casa fica 8,90 m para dentro, com um jardim grande.','A sala fica longe do barulho da rua.'],
 ['A suíte fica virada para a rua.','Visita e compras atravessam o lote: são 17 m da rua até a sala.','Os quartos também olham para um corredor lateral de 1,50 m.','O pátio também fica à vista da rua.','A 1ª fase fica no fundo, e a 2ª é erguida na frente de quem já mora.'])}
for p in PL:
    t,i,pro,con=TX[p['id']];q=res(p)
    page(f'''<div class="g pl"><div>{svg(p)}</div><div><h2>{t}</h2><p>{i}</p><h3>A favor</h3><ul>{''.join(f'<li>{x}</li>' for x in pro)}</ul><h3>Contra</h3><ul>{''.join(f'<li>{x}</li>' for x in con)}</ul>
<h3>Áreas propostas</h3><table><tr><td>Casa fechada</td><td class="n">{N(q['casa'])} m²</td></tr><tr><td>Varanda gourmet</td><td class="n">{N(q['var'])} m²</td></tr><tr><td>Garagem coberta</td><td class="n">{N(q['car'])} m²</td></tr><tr><td><b>Total coberto</b></td><td class="n"><b>{N(q['cob'])} m²</b>, {N(q['tx'],0)}% do lote</td></tr></table>
<p class="s" style="margin-top:2.5mm">Laranja: porta de fora. Azul: janela e porta de correr. Tracejado: aberto ou futuro.</p></div></div>''')
row=lambda n,*v:'<tr><td>'+n+'</td>'+''.join(f'<td>{x}</td>' for x in v)+'</tr>'
page(f'''<h2>Lado a lado, e a ordem da obra</h2><div class="g" style="grid-template-columns:1fr 138mm;gap:8mm"><div><table><tr><th></th><th>A</th><th>B</th><th>C</th></tr>
{row('Lazer escondido da rua','<b>sim</b>','não','não')}{row('Quartos longe da rua','2 de 3','<b>3 de 3</b>','2 de 3')}{row('Carro perto da cozinha','<b>sim</b>','não','não')}{row('Terreno livre junto','<b>sim</b>','dividido','sim')}
{row('Circulação',*[N(res(p)['circ'])+' m²' for p in PL])}{row('Paredes de fora',*[N(res(p)['per'])+' m' for p in PL])}{row('Casa fechada',*[N(res(p)['casa'])+' m²' for p in PL])}{row('1ª fase',*[N(res(p)['f1'])+' m²' for p in PL])}{row('2ª fase',*[N(res(p)['f2'])+' m²' for p in PL])}</table>
<p style="margin-top:4mm"><b>O custo não decide.</b> As três têm quase a mesma área e o mesmo tanto de parede, então devem custar parecido.</p>
<p><b>A privacidade decide.</b> Só a A esconde o lazer, e ela também perde menos espaço em corredor.</p></div>
<div><div class="g c3" style="gap:4mm">{''.join(f'<div>{svg(p,mini=1,fases=True)}<p class="cap">{p["id"]}</p></div>' for p in PL)}</div>
<table style="margin-top:3mm"><tr><th>Fase</th><th>O que fica pronto</th></tr><tr><td><b>1</b></td><td>Sala, cozinha, serviço, banheiro do lazer, 1 quarto e banheiro social. Já dá para morar.</td></tr><tr><td><b>2</b></td><td>Quarto 2 e suíte. A cinta e o telhado da fase 1 já ficam com a espera dessa emenda.</td></tr><tr><td><b>3</b></td><td>Varanda gourmet e garagem coberta.</td></tr><tr><td><b>4</b></td><td>Piscina e jardim.</td></tr></table>
<p class="s" style="margin-top:2.5mm">Fundação, esgoto e entrada de água e luz são dimensionados na fase 1 para a casa inteira.</p></div></div>''')
page('''<h2>O que aproveitar da Casa V25</h2><p>A V25 funciona assim: um arquivo descreve a casa em peças com medida, e dele saem o 3D, o caderno em PDF, o DXF e as quantidades. Esse caminho é o que vale repetir. Os arquivos dela têm as medidas daquela casa escritas no meio do código, em milhares de lugares.</p>
<table><tr><th style="width:52mm">Parte</th><th style="width:34mm">Destino</th><th>Por quê</th></tr>
<tr><td>Motor do 3D: luz, materiais, corte, toque, passeio</td><td><b>Aproveitar</b></td><td>Lê uma lista de peças e serve a qualquer casa. As câmeras, os cortes e os cômodos estão fixos na V25 e passam a vir dos dados.</td></tr>
<tr><td>Página de custos</td><td><b>Aproveitar</b></td><td>Os lançamentos já ficam em arquivo separado. Só a lista de 16 fases está fixa no código.</td></tr>
<tr><td>Base das páginas do caderno e do DXF</td><td><b>Aproveitar</b></td><td>Cotas, tabelas, rodapé e ajuste de letra são gerais. O conteúdo das 51 páginas é da V25.</td></tr>
<tr><td>Caminho de cada cano e fio</td><td><b>Aproveitar em parte</b></td><td>O cálculo que segue o cano da origem ao destino serve. Os traçados são novos.</td></tr>
<tr><td>Cálculo prévio da estrutura</td><td><b>Refazer</b></td><td>Foi feito para dois andares, laje e escada. Aqui o que manda é telhado leve, cinta e vento.</td></tr>
<tr><td>Modelo da casa, fases e instalações</td><td><b>Fazer do zero</b></td><td>Terreno, planta, cobertura e ordem da obra são outros.</td></tr>
<tr><td>Montagem do site</td><td><b>Fazer do zero</b></td><td>Na V25, cada revisão é um remendo de texto sobre a anterior, e qualquer mudança pode quebrar o próximo passo.</td></tr></table>
<h3>Como o repositório novo vai funcionar</h3><ul><li>Medidas, ambientes, fases e textos em arquivos de dados, separados do programa. Mudou uma parede, mudam o 3D, o caderno, o DXF e as quantidades.</li><li>Um comando só gera tudo e confere antes de publicar: ambientes sobrepostos, porta que não abre, janela perto demais da divisa, cano que termina no nada.</li><li>As três plantas deste estudo já foram feitas e conferidas assim.</li></ul>''')
page('''<h2>O que preciso saber para seguir</h2><table><tr><th style="width:8mm"></th><th style="width:88mm">Pergunta</th><th>O que ela muda</th></tr>
<tr><td><b>1</b></td><td><b>Onde fica o terreno?</b> Vale o ponto no Google Maps, ou a rua e o número.</td><td>Dá o lado do sol e do vento, os recuos da prefeitura, a chuva e os preços da região. É a que mais pesa.</td></tr>
<tr><td><b>2</b></td><td><b>Quem vai morar, e quantos banheiros?</b> Estudei com 1 suíte, 1 banheiro social e 1 do lazer.</td><td>Muda o tamanho da ala dos quartos. Se alguém tem dificuldade para andar, muda portas e banheiro.</td></tr>
<tr><td><b>3</b></td><td><b>Quantos carros cobertos?</b> Estudei com 1.</td><td>O segundo carro coberto toma uns 2,50 m da frente e aperta a sala na opção A.</td></tr>
<tr><td><b>4</b></td><td><b>A piscina é certa, talvez, ou não?</b> Estudei como futura.</td><td>Muda o pátio, a posição da fossa, se houver, e a entrada de energia.</td></tr></table>
<h3>Depois da escolha</h3><ul><li>Planta da opção escolhida com as medidas ajustadas, e o tipo de telhado apresentado em alternativas.</li><li>Primeiro 3D simples, para andar pela casa antes de detalhar.</li><li>Estrutura, água, esgoto, elétrica, fases, materiais e custos, e então o caderno e o site.</li></ul>
<p style="margin-top:4mm">Este é um estudo preliminar. As medidas de obra só valem depois de conferidas e assinadas pelo profissional responsável.</p>
<p class="s">Fonte da regra de janelas e divisas: Código Civil, arts. 1.300 a 1.302, consultado em sindiconet.com.br.</p>''')
h='<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Ronaldo Home: estudo 01</title><style>'+CSS+'</style>'+''.join(f'<section>{b}<footer><span>Ronaldo Home · Estudo preliminar 01 · 30/12/2026</span><span>Página {i+1} de {len(pg)}</span></footer></section>' for i,b in enumerate(pg))
open('estudo.html','w').write(h)
