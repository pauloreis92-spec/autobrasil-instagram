from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'; V2=E+'v2/'; L=E+'ls/'
I=lambda f: Img(E+f); VD=lambda f,t0=0: Vid(f,t0)
segs=[
 seg(5.04,VD(V2+'ls_minimax_dom.mp4')),                                        #0
 seg(4.3,VD(V2+'v03b_totem.mp4'),(0.5,0.37),0.74,(0.5,0.36),0.70),             #1
 seg(4.3,I('k1_reflexo.png'),(0.55,0.45),0.95,(0.5,0.42),0.82),                #2
 seg(2.4,VD(V+'v05_humor.mp4',1.0)),                                           #3
 seg(2.3,I('t09_asa.png'),(0.5,0.6),0.9,(0.55,0.5),0.75),                      #4
 seg(2.4,VD(V+'v11_porta.mp4',1.5)),                                           #5
 seg(4.9,Img(V2+'ep0_tiao.png'),(0.5,0.45),0.95,(0.5,0.4),0.8),               #6
 seg(2.6,VD(L+'e0t1.mp4')),                                                    #7
 seg(3.2,I('t01_porta_noite.png'),(0.5,0.45),1.0,(0.5,0.4),0.86),              #8
 seg(3.3,VD(V+'v12_finalmente.mp4')),                                          #9
 seg(6.0,None,kind='title'),                                                   #10
]
cues=[(V2+'e0_d1.mp3',0,0.0,1),(V2+'e0_d2.mp3',1,0.2,1),(V2+'e0_d3.mp3',3,0.15,1),(V2+'e0_d4.mp3',6,0.2,1),(V2+'e0_t1.mp3',7,0.25,1),
(V2+'e0_d5.mp3',8,0.2,1),(V2+'e0_d6b.mp3',10,0.5,1),(V+'sfx_porta.mp3',9,-0.1,0.7)]
subs={'e0_d1.mp3':'Oi. Eu sou o Dom. Sim… a águia mais bonita de Lages.',
'e0_d2.mp3':'Essa é a Auto Brasil. A minha casa. Aqui todo carro tem uma história… e toda semana eu vou te contar uma.',
'e0_d3.mp3':'Tem aventura. Tem risada. Tem aprendizado que vale pra vida… e umas dicas que valem pro teu bolso também.',
'e0_d4.mp3':'Esse é o Tião. Meu melhor amigo. Ele acha que é engraçado.','e0_t1.mp3':'Eu SOU engraçado.',
'e0_d5.mp3':'E tem uma porta nessa loja… que nunca foi aberta. Até agora.','e0_d6b.mp3':'Todo domingo, às seis da tarde, tem episódio novo aqui. Te espero.'}
out=E+'build/ep00_domingo'
tot,cues2=render(segs,cues,subs,out,title=('Todo domingo, às 18h.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'))
mix(out,tot,cues2,V+'trilha.mp3',5.0,0.36)
print('ok',tot)
