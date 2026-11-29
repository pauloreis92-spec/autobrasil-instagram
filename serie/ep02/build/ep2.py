from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'; E2='/home/claude/serie/ep02/'; A=E2+'a/'; L=E2+'ls/'; K=E2+'k/'
I=lambda f: Img(f); VD=lambda f,t0=0: Vid(f,t0)
segs=[
 seg(3.4,VD(V+'v12_finalmente.mp4')),                                           #0 recap porta
 seg(2.6,None,kind='vinheta'),                                                  #1
 seg(2.9,VD(L+'t1.mp4')),                                                       #2 Tião: depois de você
 seg(5.5,VD(L+'d1.mp4')),                                                       #3 Dom: corajosos
 seg(4.2,I(K+'sala.png'),(0.5,0.55),0.31,(0.5,0.62),0.24),                      #4 sala vazia
 seg(5.9,VD(L+'t2.mp4')),                                                       #5 Tião: vazia
 seg(3.2,VD(L+'d23.mp4')),                                                      #6 Dom: bilhete
 seg(6.3,I(E2+'build/bilhete.png'),(0.5,0.47),1.0,(0.5,0.45),0.9),              #7 bilhete
 seg(4.5,VD(L+'d23.mp4',4.0)),                                                  #8 Dom: não explica nada
 seg(6.6,I(K+'cliente.png'),(0.5,0.5),0.31,(0.51,0.52),0.22),                   #9 cliente
 seg(3.6,I(E+'t14_corvo.png'),(0.5,0.55),1.0,(0.62,0.5),0.82),                  #10 corvo
 seg(5.6,None,kind='title'),                                                    #11
 seg(7.6,VD(L+'t4.mp4')),                                                       #12 dica do Tião
]
cues=[(V+'sfx_porta.mp3',0,-0.2,0.8),(E+'a11_voz_misteriosa.mp3',0,0.6,1.1),(A+'t1_majestade.mp3',2,0.25,1),(A+'d1_corajosos.mp3',3,0.25,1),
(V+'sfx_porta.mp3',4,0.0,0.5),(A+'t2_vazia.mp3',5,0.25,1),(A+'d2_bilhete.mp3',6,0.25,1),(A+'v_bilhete.mp3',7,0.5,1.05),
(A+'d3_explica.mp3',8,0.25,1),(A+'t3_cliente.mp3',9,0.4,1),(A+'d4_naoveio.mp3',9,2.8,1),(A+'c1_corvo.mp3',10,1.0,1.1),
(A+'t4_dica.mp3',12,0.25,1)]
subs={'a11_voz_misteriosa.mp3':'Finalmente… você voltou.','t1_majestade.mp3':'Depois de você, Vossa Majestade.','d1_corajosos.mp3':'Claro. Os corajosos vão na frente… e os inteligentes, logo atrás.',
't2_vazia.mp3':'Vazia. Nem um parafuso. Então… quem falou com a gente?','d2_bilhete.mp3':'Tem um bilhete. E tá com o meu nome.',
'd3_explica.mp3':'Isso não explica nada. …Ou explica tudo.','t3_cliente.mp3':'Opa! Cliente chegando!',
'd4_naoveio.mp3':'E ele… não veio só comprar um carro.','c1_corvo.mp3':'O bilhete foi entregue.',
't4_dica.mp3':'Dica do Tião: calibra os pneus a cada quinze dias. Pneu murcho gasta mais combustível… e dura bem menos.'}
opening=[dict(lines=[('Episódio 2',700,64,0),('A sala vazia',500,52,80)],y=420,a=0.2,b=3.2)]
out=E+'build/ep02_sala'
tot,cues2=render(segs,cues,subs,out,title=('Episódio 3 chega na quinta.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,fade_out_before=10)
mix(out,tot,cues2,V+'trilha.mp3',20.0,0.38)
print('ok',tot)
