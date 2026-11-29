from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'; E2='/home/claude/serie/ep02/'; E3='/home/claude/serie/ep03/'; A=E3+'a/'; L=E3+'ls/'; K=E3+'k/'
I=lambda f: Img(f); VD=lambda f,t0=0: Vid(f,t0)
segs=[
 seg(3.8,I(E2+'k/cliente.png'),(0.51,0.52),0.24,(0.51,0.5),0.30),              #0 recap silhueta
 seg(2.6,None,kind='vinheta'),                                                  #1
 seg(4.9,VD(L+'c12.mp4')),                                                      #2 cliente: boa tarde
 seg(3.4,I(K+'foto_antiga.png'),(0.54,0.5),0.31,(0.55,0.5),0.28),               #3 foto (pai e filho)
 seg(7.1,VD(L+'c12.mp4',5.7)),                                                  #4 cliente: era do meu pai
 seg(4.6,VD(L+'d1.mp4')),                                                       #5 Dom: promessa
 seg(7.8,I(K+'foto_antiga.png'),(0.5,0.5),0.31,(0.185,0.34),0.15),                #6 zoom na porta da foto
 seg(3.9,I(E+'t14_corvo.png'),(0.5,0.55),1.0,(0.62,0.5),0.82),                  #7 corvo
 seg(5.6,None,kind='title'),                                                    #8
 seg(7.4,VD(L+'t2.mp4')),                                                       #9 dica do Tião
 seg(8.8,I(E3+'real/strada_vert.png'),(0.5,0.5),1.0,(0.5,0.48),0.94),          #10 Strada real da loja
]
cues=[(E2+'a/d4_naoveio.mp3',0,0.3,1),(A+'c1_boatarde.mp3',2,0.25,1),(A+'c2_pai.mp3',4,0.23,1),(A+'d1_promessa.mp3',5,0.25,1),
(A+'t1_fundo.mp3',6,0.4,1),(V+'sfx_chave.mp3',6,3.0,0.6),(A+'d2_eaqui.mp3',6,3.3,1),(A+'k1_corvo.mp3',7,0.5,1.1),(A+'t2_dica.mp3',9,0.25,1),(A+'t3_strada.mp3',10,0.3,1)]
subs={'d4_naoveio.mp3':'E ele… não veio só comprar um carro.','c1_boatarde.mp3':'Boa tarde. Eu procuro um carro… igual a esse aqui.',
'c2_pai.mp3':'Era do meu pai. Ele vendeu quando eu era guri… e eu prometi que um dia trazia ele de volta.',
'd1_promessa.mp3':'Promessa de filho é coisa séria. A gente vai achar esse carro.','t1_fundo.mp3':'Dom… olha o fundo da foto.',
'd2_eaqui.mp3':'…É aqui. Essa foto foi tirada aqui na loja.','k1_corvo.mp3':'Algumas promessas… sempre voltam pra casa.',
't3_strada.mp3':'Tipo essa Strada Adventure aqui da loja: só 84 mil quilômetros. Os anos passaram… e ela continua inteirona.','t2_dica.mp3':'Dica do Tião: comprando usado, pede o histórico de revisões. Carro bem cuidado sempre tem história pra contar.'}
opening=[dict(lines=[('Episódio 3',700,64,0),('O cliente',500,52,80)],y=420,a=0.2,b=3.5)]
out=E+'build/ep03_cliente'
tot,cues2=render(segs,cues,subs,out,title=('Episódio 4 chega na quinta.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,fade_out_before=7)
mix(out,tot,cues2,V+'trilha.mp3',28.0,0.36)
print('ok',tot)
