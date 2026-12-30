from planta_b2 import *
import estudo as E
from estudo import N,CSS
B2['lab']=dict(E.B['lab']); B2['lab'].update({'Suíte':(15.15,16.75,0),'Closet':(12.2,18.3,1),'Hall':(12.45,15.6,0)})
B2['vn']='Varanda'; B2['vl']=(8.5,6.0); B2['txt']=[(10,22,'Jardim calmo dos quartos'),(13.1,2.4,'Frente e 2º carro')]
B2['cot']=[(1.5,7,4.45,'x'),(0,1.5,8.0,'x'),(1.5,16.95,20.4,'x'),(16.95,20,17.4,'x'),(5,14.9,11.0,'y'),(14.9,19.85,17.5,'y'),(19.85,24,18.2,'y'),(0,5,4.2,'y'),(10,16.35,13.9,'x'),(12.65,14.9,18.2,'y')]
def desenho():
    s=E.svg(B2);S=E.S;o=[]
    def r(q,f,st='none',e=''): o.append(f'<rect x="{q[0]*S:.1f}" y="{(24-q[3])*S:.1f}" width="{(q[2]-q[0])*S:.1f}" height="{(q[3]-q[1])*S:.1f}" fill="{f}" stroke="{st}" stroke-width="1.4" {e}/>')
    def t(x,y,s,z=12.5,w=700,c='#222'): o.append(f'<text x="{x*S}" y="{(24-y)*S+z*.35}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="middle">{s}</text>')
    r(DEP,'#3a3532');r(DEPI,'#e6e2f0');r((16.35,11.2,16.5,12.0),'#e08a4a')
    t(18.2,11.95,'Depósito');t(18.2,11.5,'3,35 × 1,85',11.5,400);t(18.2,11.07,'6,2 m²',11.5,400)
    r(PAS,'#efe0f0','#8d5b91','stroke-dasharray="3 3"');t(13.2,5.8,'Passarela coberta',12,700,'#6b3d70');t(13.2,5.38,'sugestão, 6,35 × 1,30',11,400,'#6b3d70')
    r((10,4.93,16.35,5.05),'#8d5b91')
    o.append(f'<text x="{1.95*S}" y="{(24-9)*S+3.5}" font-size="9" font-weight="700" fill="#222" text-anchor="middle" transform="rotate(-90 {1.95*S} {(24-9)*S})">Despensa</text>')
    return s.replace('</svg>',''.join(o)+'</svg>')
q=res(B2);q0=res(B);d=ra(DEP);p=ra(PAS);tot=q['cob']+d+p
P1=f'''<div class="g pl"><div>{desenho()}</div><div><h2>Planta B com closet e depósito</h2>
<h3>O que mudou</h3><ul>
<li><b>Closet, 1,70 × 3,40 m.</b> Fica entre o quarto e o banheiro da suíte, com 3,30 m de armário de um lado e 1,10 m para passar. A suíte continua com 15,3 m².</li>
<li><b>Depósito, 3,35 × 1,85 m.</b> Fica atrás da garagem, com porta ventilada para o pátio. Guarda ferramenta, bicicleta e material da piscina.</li>
<li><b>Despensa.</b> É um armário fechado até o teto, de 1,20 × 0,60 m, no fim da bancada. Não precisa de um cômodo.</li>
<li><b>Passarela coberta (sugestão).</b> Liga a garagem à varanda. Com uma parede vazada na frente, tapa a vista da rua para a piscina. Resolve os dois pontos fracos desta opção.</li></ul>
<h3>Áreas propostas</h3><table><tr><th></th><th class="n">Antes</th><th class="n">Agora</th></tr>
<tr><td>Casa fechada</td><td class="n">{N(q0['casa'])} m²</td><td class="n">{N(q['casa'])} m²</td></tr><tr><td>Depósito</td><td class="n">não tinha</td><td class="n">{N(d)} m²</td></tr>
<tr><td>Varanda gourmet</td><td class="n">{N(q0['var'])} m²</td><td class="n">{N(q['var'])} m²</td></tr><tr><td>Garagem coberta</td><td class="n">{N(q0['car'])} m²</td><td class="n">{N(q['car'])} m²</td></tr><tr><td>Passarela</td><td class="n">não tinha</td><td class="n">{N(p)} m²</td></tr>
<tr><td><b>Total coberto</b></td><td class="n">{N(q0['cob'])} m²</td><td class="n"><b>{N(tot)} m²</b></td></tr></table>
<p class="s" style="margin-top:2mm">Áreas por fora das paredes. O total cobre {N(tot/4.8,0)}% do lote. O recuo de 5,00 m na frente é hipótese.</p></div></div>'''
P2=f'''<h2>Por que assim, e o que mais daria para fazer</h2><table><tr><th style="width:30mm"></th><th>Escolhido na planta</th><th>Alternativa</th><th>Por que não</th></tr>
<tr><td><b>Closet</b></td><td>Entre o quarto e o banheiro. Aumenta a casa em {N(q['casa']-q0['casa'])} m² e o braço dos fundos em 1,85 m.</td><td>Armário grande dentro da suíte, sem aumentar a casa.</td><td>É o mais barato, mas tira cerca de 0,60 m do quarto. É a saída se o dinheiro apertar.</td></tr>
<tr><td><b>Depósito</b></td><td>Atrás da garagem, encostado nela. Quem usa o pátio não entra em casa.</td><td>Dentro da casa, ao lado do serviço.</td><td>Fica mais à mão para a limpeza, mas alonga a casa e o caminho da sala aos quartos.</td></tr>
<tr><td><b>Despensa</b></td><td>Armário de 1,20 × 0,60 m, do chão ao teto, junto da bancada.</td><td>Cômodo de 1,50 × 1,90 m entre a cozinha e o serviço.</td><td>Só compensa para quem faz compra grande do mês. Tomaria espaço da sala ou aumentaria a casa.</td></tr>
<tr><td><b>Garagem na chuva</b></td><td>Passarela coberta, com parede vazada na frente.</td><td>Muro alto, sem passarela.</td><td>Esconde a piscina, mas quem chega de carro continua se molhando.</td></tr></table>
<h3>Fases, com a planta nova</h3><table><tr><th style="width:14mm">Fase</th><th>O que fica pronto</th><th class="n">Área</th></tr>
<tr><td><b>1</b></td><td>Depósito primeiro, para guardar cimento e ferramenta na obra. Depois sala, cozinha, serviço, banheiro do lazer, quarto 1 e banheiro social.</td><td class="n">{N(d)} + {N(q['f1'])} m²</td></tr>
<tr><td><b>2</b></td><td>Quarto 2 e suíte com closet.</td><td class="n">{N(q['f2'])} m²</td></tr><tr><td><b>3</b></td><td>Varanda, garagem coberta e passarela.</td><td class="n">{N(q['var']+q['car']+p)} m²</td></tr><tr><td><b>4</b></td><td>Piscina e jardim.</td><td class="n"></td></tr></table>
<h3>O que ainda depende do endereço</h3><ul><li><b>Sol:</b> esta planta é ideal com a rua a oeste, porque os quartos ficam a leste. Com a rua a leste, os quartos pegam o sol da tarde e pedem beiral largo ou proteção nas janelas.</li><li><b>Prefeitura:</b> o recuo da frente, e se a garagem e o depósito podem encostar na divisa da direita.</li></ul>'''
pg=[P1,P2]
h='<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Ronaldo Home: estudo 02</title><style>'+CSS+'</style>'+''.join(f'<section>{b}<footer><span>Ronaldo Home · Estudo preliminar 02 · 30/12/2026</span><span>Página {i+1} de {len(pg)}</span></footer></section>' for i,b in enumerate(pg))
open('estudo02.html','w').write(h)
