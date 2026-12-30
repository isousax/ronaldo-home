"""Ordem das páginas do caderno. Os textos usam página @chave, e o número sai daqui."""
import re,json
P=[('capa','Capa',0),('indice','Índice e como usar',0),('mapa','Mapa da obra',0),('escolhas','Escolhas e medidas a conferir',0),('economia','Onde economizar',0),('lote','Medir o lote',0),('implanta','Implantação',0),('planta','Planta da casa',0),('medidas','Planta com medidas',0),('esq','Portas e janelas',0),('cortes','Cortes e alturas',0),('fachadas','Fachadas',0),
('gabarito','Gabarito e eixos',1),('muros','Muros',1),('solo','Solo e conta da estrutura',1),('sapatas','Sapatas e baldrames',1),('armacao','Armação da fundação',1),('chao','Canos no chão e contrapiso',1),('imper','Impermeabilização',1),
('paredes','Paredes e blocos',2),('trincas','Contra trincas',2),('pilares','Pilares',2),('cinta','Cinta, vergas e viga',2),('caixa',"Caixa-d'água no depósito",2),('madeira','Madeira do telhado',2),('telhas','Telhas, calhas e rufos',2),('encontros','Encontros do telhado',2),
('agua','Água',3),('esgoto','Esgoto e chuva',3),('tanque','Tanque, sumidouro e poço',3),
('luz1','Luzes e tomadas da 1ª etapa',4),('luz2','Luzes e tomadas da 2ª etapa e da varanda',4),('quadro','Quadro de luz',4),('circ','Circuitos, do medidor ao ponto',4),('fios','Materiais elétricos',4),('ar','Ar-condicionado',4),
('coz','Cozinha e gás',5),('testes','Testes antes do reboco',5),('reboco','Reboco, pisos e forro',5),('frente','Muro da frente e portões',5),('etapa2','2ª etapa',5),('varanda','Varanda, garagem e piscina',5),('parar','Como parar a obra',5),
('concreto','Concreto, traços e prazos',6),('quant','Quantidades de material',6),('custo','Custo de cada fase',6),('sol','Norte, sol e vento',6)]
SEC=['Antes de começar','Fundação e muros','Paredes, cinta e telhado','Água e esgoto','Energia e ar','Cozinha, acabamento e etapas','Materiais e sol']
N={k:i+1 for i,(k,_,_) in enumerate(P)}; TIT=[t for _,t,_ in P]
def ref(t): return re.sub(r'@([a-z]+[12]?)\b',lambda m:str(N[m.group(1)]),t)
S=[[n,min(i for i,p in enumerate(P) if p[2]==j),max(i for i,p in enumerate(P) if p[2]==j)+1] for j,n in enumerate(SEC)]
if __name__=='__main__': json.dump(dict(P=TIT,S=S),open('w/paginas.json','w'),ensure_ascii=False); print(len(P),S)
