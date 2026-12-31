# narracao do video da Ronaldo Home. chave da cena: frases. "legenda|falado" quando a fala precisa de outra grafia
N_={
'casa':["Boas-vindas à Ronaldo Home.|Boas-vindas à Ronaldo Rôumi.","É uma casa térrea, em forma de L, pensada para um lote de 20 por 24 metros.|É uma casa térrea, em forma de éli, pensada para um lote de vinte por vinte e quatro metros."],
'chegada':["O portão menor abre para o jardim da frente.","O carro entra pelo outro portão, direto na garagem coberta."],
'sala':["A porta de madeira dá na sala de estar.","A TV fica na parede sem janela, longe do reflexo.|A tevê fica na parede sem janela, longe do reflexo."],
'jantar':["A mesa de jantar fica no meio, com passagem livre até a porta de vidro da varanda."],
'cozinha':["A cozinha é aberta para a sala, com uma ilha para três pessoas.","A pia fica na janela. Logo atrás está a despensa."],
'quarto':["Um corredor leva aos quartos, que ficam no fundo do lote, longe da rua.","Este é o primeiro, com guarda-roupa e janela para o jardim."],
'social':["Ao lado dele, o banheiro social."],
'q2':["O segundo quarto tem o mesmo tamanho, do outro lado do banheiro."],
'suite':["No fim do corredor fica a suíte, com janela para o pátio e para o jardim."],
'closet':["O closet e o banheiro têm portas separadas, as duas direto para o quarto."],
'varanda':["A varanda é a sala do lado de fora, com mesa, bancada e churrasqueira.","O banheiro do lazer abre direto para ela, e ninguém entra molhado em casa."],
'patio':["A casa abraça o pátio, e no meio dele fica o lugar da piscina.","O cobogó protege o pátio da vista de quem passa na rua."],
'servico':["Do outro lado do pátio fica a área de serviço, junto do depósito.","Assim, a roupa suja não passa pela cozinha."],
'obra1':["E como essa casa nasce? Aos poucos, em quatro etapas.","Primeiro vêm os muros. Depois, o que fica embaixo da terra: as sapatas e as vigas que seguram tudo.","Antes do piso, entram os canos."],
'obra2':["Aí sobem os pilares e as paredes.","Por cima, uma cinta de concreto amarra a casa inteira, porque aqui não tem laje.","A caixa-d'água fica em cima do depósito, e o telhado fecha."],
'etapa1':["Pronto: esta é a primeira etapa, e já dá para morar.","São sala, cozinha, despensa, um quarto, dois banheiros, serviço e depósito."],
'etapa2':["Na segunda etapa, a casa cresce para o lado, enquanto a primeira continua em uso.","Chegam o segundo quarto e a suíte, com closet e banheiro."],
'etapa3':["Na terceira, entram a varanda, a passarela e a garagem coberta."],
'etapa4':["Por último, a piscina, sem data marcada. O lugar dela já fica livre de canos e fios."],
'pronta':["Esta é a casa completa: três quartos, três banheiros e cerca de 130 metros quadrados.|Esta é a casa completa: três quartos, três banheiros e cerca de cento e trinta metros quadrados."],
'noite':["À noite, a casa muda de clima.","As luzes principais ficam nos pontos do projeto elétrico."],
'nsala':["Na sala, a luz quente destaca o painel de madeira."],
'ncoz':["Na cozinha, três luminárias iluminam a ilha."],
'nvar':["Do lado de fora, a varanda acende, e a piscina ilumina o pátio."],
'fim':["Este é um estudo preliminar, e as medidas ainda vão ser conferidas no terreno.","Esta é a Ronaldo Home. Agora, é só andar por ela.|Esta é a Ronaldo Rôumi. Agora, é só andar por ela."]}
N={k:[tuple((f+'|'+f).split('|')[:2]) if '|' not in f else tuple(f.split('|')) for f in v] for k,v in N_.items()}
if __name__=='__main__':
    t='\n\n'.join(' '.join(f for _,f in v) for v in N.values()); open('sofia.txt','w').write(t+'\n'); print(len(t),len(N))
