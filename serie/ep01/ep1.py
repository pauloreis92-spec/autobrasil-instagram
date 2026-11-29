from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'; V2=E+'v2/'; L=E+'ls/'
I=lambda f: Img(E+f); VD=lambda f,t0=0: Vid(f,t0)
k6=I('k6b.png')
segs=[
 seg(5.0,I('t01_porta_noite.png'),(0.5,0.45),1.0,(0.5,0.40),0.86),            #0
 seg(2.6,None,kind='vinheta'),                                                  #1
 seg(5.0,VD(V2+'v02b_voo.mp4')),                                                #2
 seg(5.0,VD(V2+'v03b_totem.mp4'),(0.5,0.37),0.74,(0.5,0.36),0.70),              #3
 seg(4.9,VD(L+'a01.mp4')),                                                      #4
 seg(1.6,VD(V+'v05_humor.mp4')),                                                #5
 seg(3.1,VD(L+'b01.mp4')),                                                      #6
 seg(3.3,VD(L+'b02.mp4')),                                                      #7
 seg(3.4,VD(L+'b03.mp4')),                                                      #8
 seg(2.9,VD(L+'b04.mp4')),                                                      #9
 seg(3.4,VD(V+'v06_susto.mp4')),                                                #10
 seg(3.2,I('k3_chave.png'),(0.5,0.5),1.0,(0.46,0.44),0.84),                     #11
 seg(2.7,VD(L+'a03.mp4')),                                                      #12
 seg(5.0,VD(L+'a04.mp4')),                                                      #13
 seg(3.4,VD(L+'a05.mp4')),                                                      #14
 seg(7.0,I('t09_asa.png'),(0.5,0.62),0.9,(0.55,0.47),0.66),                     #15
 seg(4.2,VD(L+'a06.mp4')),                                                      #16
 seg(5.0,VD(V+'v11_porta.mp4')),                                                #17
 seg(2.0,VD(L+'a08.mp4')),                                                      #18
 seg(1.8,k6,(0.25,0.5),0.52,(0.25,0.5),0.48),                                   #19
 seg(4.8,VD(L+'a10.mp4')),                                                      #20
 seg(3.6,VD(V+'v12_finalmente.mp4')),                                           #21
 seg(2.6,VD(L+'a12.mp4')),                                                      #22
 seg(5.6,None,kind='title'),                                                    #23
 seg(4.6,I('t14_corvo.png'),(0.5,0.55),1.0,(0.62,0.5),0.82),                    #24
]
A=E
cues=[(A+'a01_aguia_finalmente.mp3',4,0.25,1),(A+'b01_mec_majestade.mp3',6,0.25,1),(A+'b02_aguia_talento.mp3',7,0.25,1),
(A+'b03_mec_ironia.mp3',8,0.25,1),(A+'b04_aguia_ignorar.mp3',9,0.25,1),(A+'a02_aguia_ue.mp3',10,0.5,1),
(A+'a03_mec_quefoi.mp3',12,0.25,1),(A+'a04_aguia_encontrei.mp3',13,0.25,1),(A+'a05_mec_chave.mp3',14,0.25,1),
(A+'b05_mec_marca.mp3',15,0.3,1),(A+'b06_aguia_coincidencia.mp3',15,4.5,1),(A+'a06_aguia_devolve.mp3',16,0.25,1),
(A+'a07_mec_porta.mp3',17,0.7,1),(A+'a08_aguia_ouviu.mp3',18,0.25,1),(A+'a09_mec_ouvi.mp3',19,0.2,1),(A+'a10_aguia_maluco.mp3',20,0.25,1),
(A+'a11_voz_misteriosa.mp3',21,1.0,1.1),(A+'a12_aguia_voltei.mp3',22,0.25,1),(A+'b07_corvo.mp3',24,1.4,1.1),
(V+'sfx_asas.mp3',2,0.3,0.55),(V+'sfx_asas.mp3',3,0.0,0.4),(V+'sfx_carrinho.mp3',5,0.0,0.5),(V+'sfx_chave.mp3',10,0.0,0.9),(V+'sfx_porta.mp3',21,-0.2,0.9)]
subs={'a01_aguia_finalmente.mp3':'Finalmente… um ambiente à altura da minha inteligência.',
'b01_mec_majestade.mp3':'Bom dia, Vossa Majestade.','b02_aguia_talento.mp3':'Pelo menos alguém aqui reconhece talento.',
'b03_mec_ironia.mp3':'Era ironia.','b04_aguia_ignorar.mp3':'Eu sei. Escolhi ignorar.','a02_aguia_ue.mp3':'Opa! Ué… quem perdeu isso aqui?',
'a03_mec_quefoi.mp3':'Que foi? Perdeu alguma coisa?','a04_aguia_encontrei.mp3':'Não. Encontrei. É diferente. Tente acompanhar.',
'a05_mec_chave.mp3':'Essa chave não é de nenhum carro daqui.','b05_mec_marca.mp3':'Ei… esse desenho é igual àquela marca na tua asa.',
'b06_aguia_coincidencia.mp3':'Coincidência. …Acho.','a06_aguia_devolve.mp3':'Então tem alguém procurando por ela. A gente devolve.',
'a07_mec_porta.mp3':'Peraí… aquela porta tá trancada desde que a loja abriu.','a08_aguia_ouviu.mp3':'Você ouviu isso?','a09_mec_ouvi.mp3':'Ouvi.',
'a10_aguia_maluco.mp3':'Ótimo. Então não tô ficando maluco sozinho.','a11_voz_misteriosa.mp3':'Finalmente… você voltou.',
'a12_aguia_voltei.mp3':'…Voltei?','b07_corvo.mp3':'Ele achou a chave.'}
opening=[dict(lines=[('Na Auto Brasil existe uma porta',600,58,0),('que nunca se abriu.',600,58,76)],y=1300,a=0.3,b=3.1),
         dict(lines=[('Até hoje.',700,72,0)],y=1340,a=3.4,b=5.0)]
out=E+'build/ep01_v2'
tot,cues2=render(segs,cues,subs,out,title=('A história está apenas começando…','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,placa_seg=2,fade_out_before=22)
mix(out,tot,cues2,V+'trilha.mp3',0.0,0.40)
print('ok',tot)
