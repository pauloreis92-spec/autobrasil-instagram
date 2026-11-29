import sys; sys.path.insert(0,'/home/claude/serie/ep01/build')
from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'
E2='/home/claude/serie/ep02/'; A2=E2+'a/'; L2=E2+'ls/'; K2=E2+'k/'
N='/home/claude/serie/n2/'; NA=N+'a/'; NL=N+'ls/'; NK=N+'k/'; NV=N+'v/'
N1A='/home/claude/serie/n1/a/'
I=lambda f: Img(f); VD=lambda f,t0=0,sp=1.0: Vid(f,t0,sp)
segs=[
 seg(3.6,I(E+'k3_chave.png'),(0.5,0.5),1.0,(0.47,0.45),0.84),                   #0 recap chave
 seg(3.0,VD(V+'v11_porta.mp4')),                                                #1 porta
 seg(3.6,VD(V+'v12_finalmente.mp4')),                                           #2 Finalmente... voltou
 seg(2.6,None,kind='vinheta'),                                                  #3
 seg(3.5,VD(NL+'t_depois.mp4'),(0.46,0.52),0.74,(0.47,0.5),0.66),               #4 Tião: depois de você
 seg(5.5,VD(L2+'d1.mp4')),                                                      #5 Dom: corajosos
 seg(4.4,I(K2+'sala.png'),(0.5,0.55),0.31,(0.5,0.62),0.24),                     #6 sala vazia
 seg(5.9,VD(L2+'t2.mp4')),                                                      #7 Tião: vazia
 seg(3.2,VD(L2+'d23.mp4')),                                                     #8 Dom: bilhete
 seg(6.6,I(E2+'build/bilhete.png'),(0.5,0.47),1.0,(0.5,0.45),0.9),              #9 bilhete
 seg(4.5,VD(L2+'d23.mp4',4.0)),                                                 #10 explica tudo
 seg(5.0,VD(NV+'julia_chega.mp4')),                                             #11 Júlia chega
 seg(6.5,VD(NL+'j_oi.mp4')),                                                    #12 Júlia: primeiro carro
 seg(6.7,VD(NL+'c_compra.mp4')),                                                #13 Corvo: compra o primeiro
 seg(9.5,VD(NL+'t_check.mp4')),                                                 #14 Tião: checklist
 seg(5.4,VD(NL+'d_cilada.mp4')),                                                #15 Dom: cilada não entra
 seg(7.0,VD(NV+'sonho_celta.mp4')),                                             #16 sonho Celta
 seg(5.2,VD(NL+'j_dirige.mp4')),                                                #17 test drive
 seg(5.6,VD(NL+'j_fechado.mp4')),                                               #18 fechado, lugar certo
 seg(5.2,VD(NL+'c_odeio.mp4')),                                                 #19 Corvo: odeio
 seg(5.0,VD(NV+'julia_sai.mp4')),                                               #20 sai dirigindo
 seg(6.3,VD(NL+'d_noite.mp4')),                                                 #21 Dom à noite
 seg(4.6,I(NK+'dom_noite.png'),(0.5,0.4),0.8,(0.5,0.38),0.7),                    #22 Tião (off) vai dormir
 seg(7.0,I(K2+'cliente.png'),(0.5,0.5),0.31,(0.51,0.52),0.22),                  #23 gancho cliente
 seg(6.0,None,kind='title'),                                                    #24
 seg(9.5,VD(NL+'t_dica.mp4')),                                                  #25 Dica do Tião
]
cues=[(V+'sfx_chave.mp3',0,0.3,0.7),(V+'sfx_porta.mp3',1,0.0,0.8),(E+'a11_voz_misteriosa.mp3',2,0.5,1.1),
(NA+'t_depois.mp3',4,0.25,1),(A2+'d1_corajosos.mp3',5,0.25,1),(V+'sfx_porta.mp3',6,0.0,0.5),(A2+'t2_vazia.mp3',7,0.25,1),
(A2+'d2_bilhete.mp3',8,0.25,1),(A2+'v_bilhete.mp3',9,0.6,1.05),(A2+'d3_explica.mp3',10,0.25,1),
(NA+'j_oi.mp3',12,0.25,1),(NA+'c_compra.mp3',13,0.25,1.1),(NA+'t_check.mp3',14,0.25,1),(NA+'d_cilada.mp3',15,0.25,1),
(NA+'j_dirige.mp3',17,0.25,1),(NA+'j_fechado.mp3',18,0.25,1),(NA+'c_odeio.mp3',19,0.25,1.1),
(NA+'d_noite.mp3',21,0.25,1),(NA+'t_dormir.mp3',22,0.4,0.95),
(A2+'t3_cliente.mp3',23,0.6,1),(A2+'d4_naoveio.mp3',23,3.0,1),(NA+'t_dica.mp3',25,0.25,1)]
subs={'a11_voz_misteriosa.mp3':'Finalmente… você voltou.','t_depois.mp3':'Depois de você, Enciclopédia de Penas.',
'd1_corajosos.mp3':'Claro. Os corajosos vão na frente… e os inteligentes, logo atrás.',
't2_vazia.mp3':'Vazia. Nem um parafuso. Então… quem falou com a gente?','d2_bilhete.mp3':'Tem um bilhete. E tá com o meu nome.',
'v_bilhete.mp3':'Nem todo carro leva alguém a um destino. Alguns mudam o destino de alguém.',
'd3_explica.mp3':'Isso não explica nada. …Ou explica tudo.',
'j_oi.mp3':'Oi… É o meu primeiro carro. Minha mãe falou pra eu tomar cuidado pra não cair em cilada.',
'c_compra.mp3':'Compra o primeiro que aparecer. Não olha nada. Não pergunta nada… Perguntar dá vergonha.',
't_check.mp3':'Nada disso! Primeiro: documento em dia. Segundo: test drive. Terceiro: pergunta tudo. Aqui, pergunta não paga nada.',
'd_cilada.mp3':'E cilada aqui não entra. A gente mostra tudo… até o que ninguém pergunta.',
'j_dirige.mp3':'Gente… eu tô dirigindo o MEU carro!',
'j_fechado.mp3':'Fechado! Minha mãe vai perguntar se eu olhei tudo… e eu olhei. Vim no lugar certo.',
'c_odeio.mp3':'Hmpf… Perguntou tudo. Eu odeio quando eles perguntam tudo.',
'd_noite.mp3':'"Alguns carros mudam o destino de alguém"… Quem escreveu isso… me conhece.',
't_dormir.mp3':'Vai dormir aqui de novo, Enciclopédia? Amanhã tem cliente cedo!',
't3_cliente.mp3':'Opa! Cliente chegando!','d4_naoveio.mp3':'E ele… não veio só comprar um carro.',
't_dica.mp3':'Dica do Tião: no test drive, desliga o rádio. Escuta o motor, sente o freio e olha o painel. Carro fala com quem presta atenção.'}
opening=[dict(lines=[('No episódio anterior…',600,54,0)],y=1340,a=0.3,b=3.4)]
out=N+'build/n2_a_sala'
tot,cues2=render(segs,cues,subs,out,title=('Domingo que vem, 18h. Uma promessa antiga.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,fade_out_before=23)
mix(out,tot,cues2,N1A+'trilha_long.mp3',0.0,0.34)
print('ok',tot)
