# Fila 15 a 27/12/2026 — visual tela cheia (gerar2) + stories em vídeo com trilha e vinheta no fim
E = 'fotos/estoque/'
V = 'imagens/ia/v_'
IA = 'imagens/ia/'
N4 = 'serie/n4/p/'
N3 = 'serie/n3/p/'
AT = 'aceitamos troca · financiamos'
TAGS = '#lages #lagessc #serracatarinense #seminovoslages #autobrasil'
RODAPE = 'Aceitamos seu carro na troca e financiamos. WhatsApp (49) 3225-0065 · Av. Belizário Ramos, 1540 · Lages SC'

def st(d, h, **s): return dict(d=d, h=h, tipo='story', s=s)
def fd(d, h, leg, enq=None, **s):
    s['t'] = 'feed'
    return dict(d=d, h=h, tipo='feed', s=s, legenda=leg, enquete=enq)
def vd(d, h, **v): return dict(d=d, h=h, tipo='video', v=v)

ITENS = [
 # ---- TER 15 — sem filtro
 st('15', '10:00', t='q', eye='AUTO BRASIL SEM FILTRO', h1='Lages em dezembro: <b>casaco</b> às 8h, <b>ar ligado</b> às 14h.', img=V+'temporal_verao.jpg', sub='E às 18h começa a chuva. Quem mais vive isso?', lbl='Responde:', chips=['Todo dia', 'Só às vezes']),
 st('15', '14:00', t='carro', eye='CARRO CERTO PRA...', h1='Um verão de <b>rolês</b> pela cidade.', img=E+'polo.jpg', modelo='Volkswagen Polo 1.0', ano='2019/2020', extra=AT),
 st('15', '16:30', t='serie', eye='A ÁGUIA · TEORIAS', h1='Alguém chegou na <b>oficina</b>. Quem será?', cena=N3+'c_tiao_strada.png', sub2='O Tião já tá de olho. Conta a sua teoria.', lbl='Responde com o seu palpite'),
 fd('15', '18:45', 'Qual é o seu jeito de dirigir?\n\nCada um tem o seu ritual no carro. Conta o seu.\n\n' + TAGS, enq={'option_a': 'Playlist no talo', 'option_b': 'Silêncio total', 'option_c': 'Podcast', 'option_d': 'Conversando'},
    eye='ENQUETE', h1='Qual é o seu <b>jeito</b> de dirigir?', img=IA+'janela_cidade_noite.jpg', sub='Vota aqui embaixo.'),
 # 15 20:30 = "viagem mais longa" (remanejado)
 # ---- QUA 16 — duelo
 st('16', '10:00', t='duelo', eye='DUELO DE QUARTA', h1='Fim de semana com <b>caçamba</b> ou com <b>câmbio automático</b>?', a=(E+'strada12.jpg', 'Fiat Strada Adventure 2012'), b=(E+'tcrossb.jpg', 'VW T-Cross 200 TSI 2022'), lbl='Responde A ou B'),
 vd('16', '14:00', kind='carro', clips=[('videos/brutos/tcross22/IMG_1929.mp4', 0.0, 2.7), ('videos/brutos/tcross22/IMG_1930.mp4', 0.5, 3.0), ('videos/brutos/tcross22/IMG_1938.mp4', 0.5, 3.0), ('videos/brutos/tcross22/IMG_1937.mp4', 0.5, 2.8)],
    musica='trilhas/trilha3_premium_eletronica.mp3', vinheta='A', eye='EM MOVIMENTO', h1='T-Cross <b>200 TSI</b>.', sub2='Automático, painel digital e CarPlay. Responde EU QUERO que mandamos mais.'),
 # 16 16:30 = "couro ou tecido" (remanejado)
 fd('16', '18:45', 'Hatch ou sedã? Vota na enquete!\n\nA: Chevrolet Celta 1.0 LT 2015 · B: Chevrolet Prisma 1.0 LT 2014. Os dois estão aqui na loja.\n\n' + RODAPE + '\n\n' + TAGS + ' #celta #prisma', enq={'option_a': 'A: Celta (hatch)', 'option_b': 'B: Prisma (sedã)'},
    eye='DUELO DE QUARTA', h1='Hatch ou <b>sedã</b>?', a=(E+'celta.jpg', 'Celta 1.0 LT 2015'), b=(E+'prisma.jpg', 'Prisma 1.0 LT 2014')),
 st('16', '20:30', t='q', eye='BOA NOITE, LAGES', h1='Qual <b>música</b> não pode faltar numa viagem de carro?', img=V+'familia_viagem.jpg', sub='A gente monta a playlist com as respostas.', lbl='Responde com a música'),
 # ---- QUI 17 — você sabia
 st('17', '10:00', t='dica', eye='VOCÊ SABIA?', h1='Pneu se calibra <b>frio</b>.', img=V+'pneu_calibragem.jpg', sub='Depois de rodar, o ar esquenta e a pressão sobe. O certo é calibrar antes de sair ou com pouco tempo rodado.', lbl='Salva essa dica'),
 st('17', '14:00', t='carro', eye='CARRO CERTO PRA...', h1='Rodar a semana toda <b>sem complicação</b>.', img=E+'gol20.jpg', modelo='Volkswagen Gol 1.0', ano='2019/2020', extra=AT),
 st('17', '16:30', t='serie', eye='A ÁGUIA · BASTIDORES', h1='A Fox jura que agora o <b>tablet</b> vai funcionar.', cena=N4+'c_fox_chama.png', sub2='Você confia?', lbl='Responde:', chips=['Vai sim!', 'Torço por ela', 'Kkkk']),
 fd('17', '18:45', 'Vai pegar a estrada nas férias? Antes de sair, confere:\n\n1. Calibragem dos pneus, com eles frios (e o estepe também)\n2. Nível do óleo e da água do radiador\n3. Palhetas do limpador\n4. Luzes e setas funcionando\n5. Documento do carro em dia\n\nSalva pra lembrar e manda pra quem vai viajar.\n\n' + TAGS + ' #ferias #viagem', chamada=True,
    eye='ANTES DE VIAJAR', h1='5 conferências que salvam suas <b>férias</b>.', img=V+'familia_viagem.jpg', sub='Pneus, óleo, palhetas, luzes e documento.'),
 # 17 20:30 = "acessório" (remanejado)
 # ---- SEX 18 — sextou
 st('18', '10:00', t='carro', eye='SEXTOU DE FÉRIAS', h1='Pé na estrada pras <b>férias</b> com conforto.', img=E+'polo.jpg', modelo='Volkswagen Polo 1.0', ano='2019/2020', extra=AT),  # Prisma saiu do site em 17/12: trocado
 st('18', '14:00', t='q', eye='PERGUNTA DE SEXTA', h1='Férias: <b>praia</b> ou <b>serra</b>?', img=V+'ferias_litoral.jpg', sub='Lageano tem as duas a poucas horas. Qual é a sua?', lbl='Responde:', chips=['Praia', 'Serra', 'As duas']),
 st('18', '16:30', t='carro', eye='CARRO CERTO PRA...', h1='Quem quer um sedã <b>econômico</b> pro dia a dia.', img=E+'classic.jpg', modelo='Chevrolet Classic LS', ano='2013/2014', extra=AT),
 fd('18', '18:45', 'SUV turbo com câmbio automático pra pegar a estrada nas férias: Volkswagen T-Cross 200 TSI 2022.\n\nPainel digital, multimídia com CarPlay e ar digital.\n\n' + RODAPE + '\n\nPra onde você levaria ele primeiro?\n\n' + TAGS + ' #tcross', chamada=True,
    eye='SEXTOU', h1='Férias de <b>SUV automático</b>.', img=E+'tcross22_v.jpg', modelo='Volkswagen T-Cross 200 TSI 2022', extra='automático · ' + AT),
 # ---- SÁB 19 — por dentro
 vd('19', '10:00', kind='kb', img=V+'natal_casa_luzes.jpg', musica='trilhas/trilha5_familia_alegre.mp3', vinheta='D', eye='FALTAM 6 DIAS', h1='Natal na serra tem outro <b>brilho</b>.', sub2='Qual é a tradição de Natal da sua família?'),
 st('19', '14:00', t='entrega', eye='QUEM JÁ LEVOU O SEU', h1='O Matheus, a Juliani e o Leonardo saíram daqui de <b>Cruze</b>.', img='fotos/entregas/cruze_matheus.jpg', sub='Obrigado pela confiança! Bons quilômetros pra vocês.', lbl='Responde: qual carro você levou daqui?'),
 st('19', '16:30', t='serie', eye='AMANHÃ ÀS 18H', h1='Uma noite de <b>chuva</b> na oficina.', cena=N4+'c_bento_chuva.png', sub2='Episódio 4 de A Águia: O Que Brilha.', lbl='Vai assistir?', chips=['EU VOU VER']),
 fd('19', '18:45', 'Tem presente que não cabe embaixo da árvore. Cabe na garagem.\n\nQuem você conhece que merece começar 2027 de carro novo? Marca aqui.\n\n' + RODAPE + '\n\n' + TAGS + ' #natal', chamada=True,
    eye='NATAL', h1='Tem presente que só cabe na <b>garagem</b>.', img=V+'chave_laco.jpg', sub='Marca quem merece começar 2027 de carro novo.'),
 # ---- DOM 20 — episódio 4 (reel 18h e teaser 19h45 já na fila)
 st('20', '10:00', t='q', eye='PAIXÃO POR ESTRADA', h1='Qual <b>serra</b> você sobe nas férias?', img=V+'canion_verao.jpg', sub='Domingo é dia de pensar na próxima viagem.', lbl='Responde:', chips=['Rio do Rastro', 'Corvo Branco', 'Urubici']),
 st('20', '14:00', t='carro', eye='CARRO CERTO PRA...', h1='O primeiro carro de quem está <b>começando</b>.', img=E+'celta.jpg', modelo='Chevrolet Celta 1.0 LT', ano='2014/2015', extra=AT),
 st('20', '16:30', t='serie', eye='HOJE ÀS 18H', h1='Episódio novo de <b>A Águia</b>.', cena=N4+'c_dom_manha.png', sub2='O Dom já chegou. E você?', lbl='Vai assistir?', chips=['EU VOU VER']),
 # ---- SEG 21 — torque
 st('21', '10:00', t='dica', eye='SEGUNDA DE TORQUE', h1='Chuva de verão: <b>farol baixo</b> e mais distância.', img=V+'temporal_verao.jpg', sub='Pista molhada pede bem mais distância do carro da frente. Devagar e com o farol ligado, todo mundo chega.', lbl='Salva essa dica'),
 vd('21', '14:00', kind='carro', clips=[('videos/brutos/ka12/IMG_3371.mp4', 0.0, 2.2), ('videos/brutos/ka12/IMG_3372.mp4', 0.5, 3.2), ('videos/brutos/ka12/IMG_3375.mp4', 0.3, 2.9)],
    musica='trilhas/trilha2_brasil_leve.mp3', vinheta='D', eye='PRIMEIRO CARRO', h1='Ford <b>Ka</b> 2012.', sub2='Pra começar sem complicação. Responde EU QUERO que mandamos mais.'),
 st('21', '16:30', t='q', eye='SEMANA DE NATAL', h1='Na ceia, quem é o <b>motorista</b> da família?', img=V+'natal_casa_luzes.jpg', sub='Combina antes: quem bebe não dirige.', lbl='Responde:', chips=['Eu', 'Meu pai', 'Minha mãe', 'Aplicativo']),
 fd('21', '18:45', 'Caçamba pra árvore de Natal, cabine dupla pra família toda: Fiat Strada Adventure 1.8 2012.\n\n' + RODAPE + '\n\nO que você levaria na caçamba?\n\n' + TAGS + ' #strada', chamada=True,
    eye='CARRO CERTO PRA...', h1='Levar a <b>árvore</b> e a família toda.', img=E+'strada12.jpg', modelo='Fiat Strada Adventure 1.8 2012', extra='cabine dupla · ' + AT),
 # ---- TER 22 — sem filtro
 st('22', '10:00', t='q', eye='AUTO BRASIL SEM FILTRO', h1='Todo mundo tem um tio que olha o pneu e diz: "<b>tá baixo</b>".', img=V+'pneu_calibragem.jpg', sub='E quase sempre ele tem razão. Marca o seu.', lbl='Marca o tio que entende de carro'),
 st('22', '14:00', t='carro', eye='CARRO CERTO PRA...', h1='Um hatch <b>moderno</b> pra começar o ano.', img=E+'polo.jpg', modelo='Volkswagen Polo 1.0', ano='2019/2020', extra=AT),
 st('22', '16:30', t='serie', eye='A ÁGUIA · MISTÉRIO', h1='Um envelope com o <b>selo da águia</b>.', cena=N4+'c_dom_envelope.png', sub2='Igual ao da chave. O que tem dentro?', lbl='Responde com a sua teoria'),
 fd('22', '18:45', 'Qual presente você daria pro seu carro neste Natal?\n\nVota e conta nos comentários.\n\n' + TAGS + ' #natal', enq={'option_a': 'Som novo', 'option_b': 'Câmera de ré', 'option_c': 'Lavagem completa', 'option_d': 'Pneus novos'},
    eye='ENQUETE DE NATAL', h1='Qual presente seu <b>carro</b> merece?', img=V+'portamalas_presentes.jpg', sub='Vota aqui embaixo.'),
 # ---- QUA 23 — duelo
 vd('23', '10:00', kind='kb', img=V+'ferias_litoral.jpg', musica='trilhas/trilha1_pop_animado.mp3', vinheta='A', eye='PARTIU FÉRIAS', h1='A estrada já está <b>chamando</b>.', sub2='Pra onde você vai neste verão? Responde aqui.'),
 st('23', '14:00', t='duelo', eye='DUELO DE QUARTA', h1='Pra começar 2027: <b>hatch</b> ou <b>SUV</b>?', a=(E+'polo.jpg', 'VW Polo 1.0 2020'), b=(E+'tcrossb.jpg', 'VW T-Cross 200 TSI 2022'), lbl='Responde A ou B'),
 st('23', '16:30', t='q', eye='SEMANA DE NATAL', h1='Natal na <b>praia</b>, na <b>serra</b> ou em casa?', img=V+'familia_viagem.jpg', sub='Conta pra gente onde vai ser a festa.', lbl='Responde:', chips=['Praia', 'Serra', 'Em casa']),
 fd('23', '18:45', 'Duelo de quarta: qual seria o seu primeiro carro?\n\nA: Volkswagen Gol 1.0 2020 · B: Ford Ka 1.0 2012. Os dois estão aqui na loja.\n\n' + RODAPE + '\n\n' + TAGS + ' #gol #fordka', enq={'option_a': 'A: Gol 2020', 'option_b': 'B: Ka 2012'},
    eye='DUELO DE QUARTA', h1='Qual seria o seu <b>primeiro carro</b>?', a=(E+'gol20.jpg', 'Gol 1.0 2020'), b=(E+'ka12_h.jpg', 'Ka 1.0 2012')),
 # ---- QUI 24 — véspera de Natal
 st('24', '10:00', t='dica', eye='VIAGEM DE NATAL', h1='Vai pegar estrada hoje? <b>Pare a cada 2 horas</b>.', img=V+'canion_verao.jpg', sub='Um café, uma esticada nas pernas e a viagem rende muito mais. Chegar bem é o melhor presente.', lbl='Manda pra quem vai viajar'),
 st('24', '14:00', t='q', eye='VÉSPERA DE NATAL', h1='Já tá tudo <b>no porta-malas</b>?', img=V+'portamalas_presentes.jpg', sub='Ou ainda falta aquele presente de última hora?', lbl='Responde:', chips=['Tudo pronto', 'Falta um', 'Nem comecei']),
 fd('24', '18:45', 'Feliz Natal, Lages!\n\nObrigado a cada família que confiou na Auto Brasil neste ano. São 15 anos de história e cada chave entregue faz parte dela.\n\nQue o Natal de vocês seja cheio de gente querida em volta da mesa.\n\n' + TAGS + ' #natal #feliznatal', chamada=True,
    eye='FELIZ NATAL', h1='Feliz Natal, <b>Lages</b>.', img=V+'natal_casa_luzes.jpg', sub='Obrigado por cada chave entregue neste ano.'),
 # ---- SEX 25 — Natal
 st('25', '10:00', t='serie', eye='FELIZ NATAL', h1='Feliz Natal da turma da <b>Auto Brasil</b>.', cena=N4+'c_dom_verdade2.png', sub2='O Dom, a Fox, o Tião e o Bento desejam um dia cheio de gente querida.', lbl='Responde com o seu desejo de Natal'),
 st('25', '14:00', t='q', eye='NATAL', h1='Qual foi a melhor <b>viagem de carro</b> da sua vida?', img=V+'familia_viagem.jpg', sub='Hoje é dia de lembrar das boas histórias.', lbl='Responde com a sua história'),
 fd('25', '18:45', 'Porta-malas grande pra levar a família, as malas e as sobras da ceia: Chevrolet Prisma 1.0 LT 2014.\n\n' + RODAPE + '\n\nPra onde você levaria esse porta-malas cheio?\n\n' + TAGS + ' #prisma', chamada=True,
    eye='DEPOIS DA CEIA', h1='Cabe a família, as malas e as <b>sobras da ceia</b>.', img=E+'prisma.jpg', modelo='Chevrolet Prisma 1.0 LT 2014', extra=AT),
 # ---- SÁB 26 — por dentro
 st('26', '10:00', t='entrega', eye='QUEM JÁ LEVOU O SEU', h1='O Allyson, a Jaine e a Laura saíram daqui de <b>Fiesta</b>.', img='fotos/entregas/fiesta13_allyson_jaine_1.jpg', sub='Uma das entregas mais bonitas de dezembro. Obrigado, família!', lbl='Responde: qual carro você levou daqui?'),
 vd('26', '14:00', kind='kb', img=V+'canion_verao.jpg', musica='trilhas/trilha4_rock_aventura.mp3', vinheta='D', eye='FÉRIAS NA SERRA', h1='Tem estrada que a gente <b>nunca esquece</b>.', sub2='Qual foi a sua? Responde aqui.'),
 st('26', '16:30', t='serie', eye='A ÁGUIA', h1='Quem é o seu <b>personagem favorito</b>?', cena=N3+'c_fox_recebe.png', sub2='Vota respondendo aqui.', lbl='Responde:', chips=['Dom', 'Fox', 'Tião', 'Bento', 'Corvo']),
 fd('26', '18:45', 'O primeiro carro de quem quer começar 2027 rodando: Chevrolet Celta 1.0 LT 2015.\n\n' + RODAPE + '\n\nQual foi o seu primeiro carro? Conta aqui.\n\n' + TAGS + ' #celta', chamada=True,
    eye='CARRO CERTO PRA...', h1='Começar 2027 <b>rodando</b>.', img=E+'celta.jpg', modelo='Chevrolet Celta 1.0 LT 2015', extra=AT),
 # ---- DOM 27 — estrada
 st('27', '10:00', t='q', eye='PAIXÃO POR ESTRADA', h1='Qual carro marcou o seu <b>2026</b>?', img=IA+'serra_curvas_entardecer.jpg', sub='O seu, o de alguém da família ou o dos sonhos.', lbl='Responde com o carro'),
 st('27', '14:00', t='carro', eye='CARRO CERTO PRA...', h1='Quem quer um Gol pra <b>rodar todo dia</b>.', img=E+'gol20.jpg', modelo='Volkswagen Gol 1.0', ano='2019/2020', extra=AT),
 st('27', '16:30', t='q', eye='DOMINGO', h1='Pra 2027: qual <b>viagem</b> de carro você quer fazer?', img=V+'ferias_litoral.jpg', sub='Escreve aqui. Quem sabe a gente ajuda a realizar.', lbl='Responde com o destino'),
 fd('27', '18:45', 'Qual estrada você quer fazer em 2027?\n\nVota e marca quem vai junto.\n\n' + TAGS + ' #riodorastro #serracatarinense', enq={'option_a': 'Rio do Rastro', 'option_b': 'Corvo Branco', 'option_c': 'Litoral de SC', 'option_d': 'Outro estado'},
    eye='ENQUETE', h1='Qual <b>estrada</b> você quer fazer em 2027?', img=V+'canion_verao.jpg', sub='Vota aqui embaixo.'),
 # ---- SEG 28 (guardião 25/12) — reel "Chuta o preço" da Strada às 18h45 (modelo/real/chuta_preco.py)
 st('28', '10:00', t='q', eye='NOVIDADE DA SEMANA', h1='2027 deve ter mais de <b>100 lançamentos</b> no Brasil.', img=IA+'painel_noite_luzes.jpg', sub='São 112 prováveis novidades de 31 marcas (Vrum, 14/12). Qual tipo você quer ver de perto?', lbl='Responde:', chips=['SUV híbrido', 'Picape', 'Elétrico']),
 vd('28', '14:00', kind='carro', clips=[('videos/brutos/polo20/IMG_4060.mov', 0.0, 3.9), ('videos/brutos/polo20/IMG_4060.mov', 3.9, 3.9)],
    musica='trilhas/trilha2_brasil_leve.mp3', vinheta='D', eye='VOLTA COMPLETA', h1='Polo <b>2020</b>.', sub2='IPVA 2026 pago. Responde EU QUERO que mandamos mais.'),
 st('28', '16:30', t='carro', eye='HOJE ÀS 18H45', h1='Chuta o <b>preço</b> dessa aqui.', img=E+'strada11.jpg', modelo='Fiat Strada Adventure CE 1.8', ano='2010/2011', extra='cabine estendida · IPVA 2026 pago'),
]
