import sys; sys.path.insert(0,'/home/claude/serie/ep01/build')
from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'
E2='/home/claude/serie/ep02/'; E3='/home/claude/serie/ep03/'; A3=E3+'a/'; L3=E3+'ls/'; K3=E3+'k/'
N='/home/claude/serie/n3/'; NA=N+'a/'; NL=N+'ls/'; NK=N+'k/'; NV=N+'v/'
N1A='/home/claude/serie/n1/a/'
I=lambda f: Img(f); VD=lambda f,t0=0,sp=1.0: Vid(f,t0,sp)
segs=[
 seg(3.8,I(E2+'k/cliente.png'),(0.51,0.52),0.24,(0.51,0.5),0.30),              #0 recap silhueta
 seg(2.6,None,kind='vinheta'),                                                  #1
 seg(6.0,VD(NL+'f_oi.mp4')),                                                    #2 Fox recebe
 seg(4.9,VD(L3+'c12.mp4')),                                                     #3 Ari: boa tarde
 seg(4.0,I(K3+'foto_antiga.png'),(0.54,0.5),0.31,(0.55,0.5),0.28),              #4 foto
 seg(7.0,VD(L3+'c12.mp4',5.7)),                                                 #5 Ari: era do meu pai
 seg(4.8,VD(L3+'d1.mp4')),                                                      #6 Dom: promessa
 seg(9.3,VD(NL+'a_neto.mp4')),                                                  #7 Ari: neto
 seg(6.0,VD(NL+'corvo_combo.mp4')),                                             #8 Corvo: papel não anda
 seg(10.3,VD(NL+'f_tablet_dom.mp4')),                                           #9 Fox: tablet travou, chama o Dom
 seg(6.8,VD(NL+'d_reinicia.mp4'),(0.5,0.5),1.0,(0.46,0.42),0.88),           #10 Dom no laptop: reinicia
 seg(7.6,VD(NL+'t_strada2.mp4',2.6)),                                           #11 Tião: Strada
 seg(7.5,VD(NV+'sonho_strada.mp4')),                                            #11 sonho Strada
 seg(5.4,VD(NL+'a_geracoes.mp4')),                                              #12 gerações
 seg(5.3,VD(NL+'l_vo.mp4')),                                                    #13 Lucas
 seg(9.4,VD(NL+'d_po.mp4')),                                                    #14 Tião (off) / Dom pó
 seg(8.0,I(K3+'foto_antiga.png'),(0.5,0.5),0.31,(0.185,0.34),0.15),             #15 fundo da foto
 seg(4.6,I(NK+'chave_asa.png'),(0.5,0.5),1.0,(0.5,0.52),0.85),                   #16 chave
 seg(5.5,VD(NL+'a_chave.mp4')),                                                 #17 Ari: era do meu pai
 seg(4.0,VD(NL+'corvo_combo.mp4',6.5)),                                         #18 Corvo: promessas
 seg(4.4,I(NK+'lobo_costas.png'),(0.5,0.6),0.9,(0.5,0.55),0.75),                #19 lobo chega
 seg(6.0,None,kind='title'),                                                    #20
 seg(9.1,VD(NL+'t_dica.mp4')),                                                  #21 Dica
]
cues=[(E2+'a/d4_naoveio.mp3',0,0.3,1),(NA+'f_oi.mp3',2,0.25,1),(A3+'c1_boatarde.mp3',3,0.25,1),(A3+'c2_pai.mp3',5,0.3,1),
(A3+'d1_promessa.mp3',6,0.25,1),(NA+'a_neto.mp3',7,0.25,1),(NA+'c_papel.mp3',8,0.25,1.1),(NA+'f_tablet_dom.mp3',9,0.25,1),(NA+'d_reinicia.mp3',10,0.25,1),
(NA+'t_strada3.mp3',11,0.1,1),(NA+'a_geracoes.mp3',13,0.25,1),(NA+'l_vo.mp3',14,0.25,1),
(NA+'t_chorando.mp3',15,0.3,0.95),(NA+'d_po.mp3',15,3.7,1),
(A3+'t1_fundo.mp3',16,0.4,1),(V+'sfx_chave.mp3',16,3.0,0.6),(A3+'d2_eaqui.mp3',16,3.3,1),
(NA+'d_chave.mp3',17,0.4,1),(V+'sfx_chave.mp3',17,0.1,0.5),(NA+'a_chave.mp3',18,0.25,1),(NA+'c_promessas.mp3',19,0.15,1.1),
(V+'sfx_porta.mp3',20,0.0,0.5),(NA+'t_voltou.mp3',20,1.4,0.95),(NA+'t_dica.mp3',22,0.25,1)]
subs={'d4_naoveio.mp3':'E ele… não veio só comprar um carro.',
'f_oi.mp3':'Boa tarde! Seja bem-vindo à Auto Brasil. Eu sou a Fox. Como posso ajudar o senhor?',
'c1_boatarde.mp3':'Boa tarde. Eu procuro um carro… igual a esse aqui.',
'c2_pai.mp3':'Era do meu pai. Ele vendeu quando eu era guri… e eu prometi que um dia trazia ele de volta.',
'd1_promessa.mp3':'Promessa de filho é coisa séria. A gente vai achar esse carro.',
'a_neto.mp3':'E enquanto isso… meu neto tirou a carteira. Quero dar pra ele um carro que dure. Igual o do meu pai durou.',
'c_papel.mp3':'Histórico de revisão? Bobagem. Papel não anda… Leva o que brilha mais.',
'f_tablet_dom.mp3':'Bobagem nada. Comigo o senhor vê tudo… deixa eu abrir aqui no sistema… ué. Travou. Dom! Esse tablet me odeia!',
'd_reinicia.mp3':'Desliga e liga de novo… Pronto. Além de enciclopédia, eu sou técnico de informática.',
't_strada3.mp3':'Brilho qualquer um dá; o que vale é o cuidado. Olha essa Strada 2012: só 84 mil quilômetros.',
'a_geracoes.mp3':'Carro bem cuidado atravessa gerações. Vou levar… pro meu neto.',
'l_vo.mp3':'Vô… sério? A Strada é minha? Valeu, vô!',
't_chorando.mp3':'Ô Enciclopédia… tá chorando?','d_po.mp3':'Pó. Caiu pó no olho… Essa loja precisa de uma faxina.',
't1_fundo.mp3':'Dom… olha o fundo da foto.','d2_eaqui.mp3':'…É aqui. Essa foto foi tirada aqui na loja.',
'd_chave.mp3':'Seu Ari… o senhor já viu essa chave antes?',
'a_chave.mp3':'Essa chave… era do meu pai. Onde… onde vocês acharam isso?',
'c_promessas.mp3':'Algumas promessas… sempre voltam pra casa.','t_voltou.mp3':'Olha quem voltou!',
't_dica.mp3':'Dica do Tião: abre o capô com o motor frio. Olha o nível e a cor do óleo, e procura vazamento. Motor bem cuidado não esconde nada.'}
opening=[dict(lines=[('No episódio anterior…',600,54,0)],y=430,a=0.3,b=3.5)]
out=N+'build/n3_a_promessa'
tot,cues2=render(segs,cues,subs,out,title=('Domingo que vem, 18h. O segredo da chave.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,fade_out_before=20)
mix(out,tot,cues2,N1A+'trilha_long.mp3',0.0,0.34)
print('ok',tot)
