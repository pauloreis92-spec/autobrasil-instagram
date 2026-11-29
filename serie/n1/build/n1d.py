from motor import *
E='/home/claude/serie/ep01/'; V=E+'v/'; V2=E+'v2/'; L=E+'ls/'
N='/home/claude/serie/n1/'; NA=N+'a/'; NL=N+'ls/'; NK=N+'k/'; NV=N+'v/'
I=lambda f: Img(f); VD=lambda f,t0=0,sp=1.0: Vid(f,t0,sp)
import os
casal_v = VD(NV+'casal.mp4') if os.path.exists(NV+'casal.mp4') else I(NK+'casal_loja.png')
janela_v = VD(NV+'janela.mp4',0,0.82) if os.path.exists(NV+'janela.mp4') else I(NK+'dom_janela_loja.png')
segs=[
 seg(6.0,I(E+'t01_porta_noite.png'),(0.5,0.45),1.0,(0.5,0.40),0.84),          #0 cold open
 seg(2.6,None,kind='vinheta'),                                                  #1
 seg(5.0,VD(V2+'v02b_voo.mp4')),                                                #2 voo + placa
 seg(5.0,VD(NV+'totem.mp4'),(0.49,0.5),0.31,(0.49,0.48),0.27),                  #3 totem real
 seg(4.9,VD(L+'a01.mp4')),                                                      #4 Finalmente
 seg(1.6,VD(V+'v05_humor.mp4')),                                                #5
 seg(3.1,VD(NL+'b01e.mp4')),                                                      #6
 seg(3.3,VD(L+'b02.mp4')),                                                      #7
 seg(3.4,VD(L+'b03.mp4')),                                                      #8
 seg(2.9,VD(L+'b04.mp4')),                                                      #9
 seg(6.0,casal_v,(0.5,0.5),1.0,(0.5,0.5),0.92),                                 #11 casal chega
 seg(5.7,VD(NL+'r1.mp4')),                                                      #11 Rafael
 seg(5.0,VD(NL+'c1.mp4')),                                                      #12 Camila
 seg(5.7,VD(NL+'corvo2.mp4')),                                                  #14 Corvo pessimista (LS)
 seg(7.25,VD(L.replace('ep01/ls/','n1/ls/')+'d1.mp4')),                         #14 Dom: ninguém é número
 seg(6.4,VD(NL+'t1.mp4')),                                                      #15 Tião caderninho
 seg(3.0,VD(NL+'d23b.mp4')),                                                    #17 Dom tenta (LS)
 seg(7.0,VD(NV+'sonho_balao.mp4')),                                              #18 espera + balão T-Cross
 seg(3.0,VD(NL+'d23b.mp4',4.1)),                                                #19 Aprovado (LS)
 seg(4.0,VD(NL+'c2b.mp4')),                                                     #19 lugar certo
 seg(3.9,VD(NL+'r2b.mp4')),                                                     #20 Rafael agradece (LS)
 seg(6.7,VD(NL+'d4b.mp4')),                                                     #21 Dom responde (LS)
 seg(6.0,janela_v,(0.5,0.5),1.0,(0.5,0.5),0.92),                                #22 saem de SUV
 seg(7.0,VD(NL+'d5s.mp4')),                                                     #22 coração/método (LS)
 seg(4.6,I(NK+'portaluvas.png'),(0.5,0.55),1.0,(0.5,0.5),0.82),                  #23 porta-luvas (Tião chama)
 seg(3.4,I(E+'k3_chave.png'),(0.5,0.5),1.0,(0.46,0.44),0.82),                   #24 Dom com a chave
 seg(3.4,VD(L+'a05.mp4')),                                                      #24
 seg(7.0,I(E+'t09_asa.png'),(0.5,0.62),0.9,(0.55,0.47),0.66),                   #25
 seg(5.0,VD(V+'v11_porta.mp4')),                                                #26
 seg(2.0,VD(L+'a08.mp4')),                                                      #27
 seg(1.8,VD(V+'v11_porta.mp4',3.0)),                                            #28 Ouvi (porta)
 seg(4.8,VD(L+'a10.mp4')),                                                      #29
 seg(3.8,VD(V+'v12_finalmente.mp4')),                                           #30
 seg(2.6,VD(L+'a12.mp4')),                                                      #31
 seg(3.0,VD(NL+'corvo2.mp4',6.2)),                                              #32 Corvo (LS)
 seg(6.0,None,kind='title'),                                                    #33
 seg(7.4,VD('/home/claude/serie/ep03/ls/t2.mp4')),                              #34 Dica do Tião
]
A=E
cues=[(V+'sfx_porta.mp3',0,1.5,0.35),
(V+'sfx_asas.mp3',2,0.3,0.55),(V+'sfx_asas.mp3',3,0.0,0.4),
(A+'a01_aguia_finalmente.mp3',4,0.25,1),(V+'sfx_carrinho.mp3',5,0.0,0.5),
(NA+'b01_enciclopedia.mp3',6,0.25,1),(A+'b02_aguia_talento.mp3',7,0.25,1),(A+'b03_mec_ironia.mp3',8,0.25,1),(A+'b04_aguia_ignorar.mp3',9,0.25,1),
(NA+'r1.mp3',11,0.25,1),(NA+'c1.mp3',12,0.25,1),(NA+'k1_corvo.mp3',13,0.25,1.1),(NA+'d1.mp3',14,0.25,1),(NA+'t1.mp3',15,0.25,1),
(NA+'d2.mp3',16,0.25,1),(NA+'sfx_ding.mp3',18,0.0,0.8),(NA+'d3b.mp3',18,0.26,1),(NA+'c2b.mp3',19,0.25,1),
(NA+'r2b.mp3',20,0.25,1),(NA+'d4b.mp3',21,0.25,1),(NA+'t3_enciclopedia.mp3',23,0.05,1),(NA+'d5_metodo.mp3',23,4.45,1),
(NA+'t2.mp3',24,0.5,1),(V+'sfx_chave.mp3',25,0.0,0.9),(A+'a05_mec_chave.mp3',26,0.25,1),
(A+'b05_mec_marca.mp3',27,0.3,1),(A+'b06_aguia_coincidencia.mp3',27,4.5,1),(A+'a07_mec_porta.mp3',28,0.7,1),
(A+'a08_aguia_ouviu.mp3',29,0.25,1),(A+'a09_mec_ouvi.mp3',30,0.2,1),(A+'a10_aguia_maluco.mp3',31,0.25,1),
(V+'sfx_porta.mp3',32,-0.2,0.9),(A+'a11_voz_misteriosa.mp3',32,1.0,1.1),(A+'a12_aguia_voltei.mp3',33,0.25,1),(A+'b07_corvo.mp3',34,0.4,1.1),
('/home/claude/serie/ep03/a/t2_dica.mp3',36,0.25,1)]
subs={'a01_aguia_finalmente.mp3':'Finalmente… um ambiente à altura da minha inteligência.',
'b01_enciclopedia.mp3':'Bom dia, Enciclopédia de Penas.','b02_aguia_talento.mp3':'Pelo menos alguém aqui reconhece talento.',
'b03_mec_ironia.mp3':'Era ironia.','b04_aguia_ignorar.mp3':'Eu sei. Escolhi ignorar.',
'r1.mp3':'Boa tarde… O carro morreu de novo. E a nossa filha nasce mês que vem.',
'c1.mp3':'A gente já tentou financiar em dois lugares… Disseram não.',
'k1_corvo.mp3':'Dois "não"… O terceiro vem fácil. Gente assim sempre desiste.',
'd1.mp3':'Aqui ninguém é um número. O carro de vocês entra na troca… e a gente tenta pelos bancos parceiros. Com calma.',
't1.mp3':'Óleo em dia, revisão anotada no caderninho… Quem cuida assim, merece uma boa avaliação.',
'd2.mp3':'Vamos lá… mais uma tentativa.','d3b.mp3':'Aprovado. Pode avisar eles.',
'c2b.mp3':'Viu, amor? A gente veio no lugar certo.','r2b.mp3':'Valeu mesmo, pessoal! Vocês resolveram.',
'd4b.mp3':'Não precisa agradecer. Aqui, fazer o certo é obrigação… e eu sou ótimo em obrigações.',
't3_enciclopedia.mp3':'Olha só… a Enciclopédia de Penas tem coração.','d5_metodo.mp3':'Coração não. Método.',
't2.mp3':'Ô Dom! Vem ver o que tava no porta-luvas do carro velho deles.',
'a05_mec_chave.mp3':'Essa chave não é de nenhum carro daqui.','b05_mec_marca.mp3':'Ei… esse desenho é igual àquela marca na tua asa.',
'b06_aguia_coincidencia.mp3':'Coincidência. …Acho.','a07_mec_porta.mp3':'Peraí… aquela porta tá trancada desde que a loja abriu.',
'a08_aguia_ouviu.mp3':'Você ouviu isso?','a09_mec_ouvi.mp3':'Ouvi.','a10_aguia_maluco.mp3':'Ótimo. Então não tô ficando maluco sozinho.',
'a11_voz_misteriosa.mp3':'Finalmente… você voltou.','a12_aguia_voltei.mp3':'…Voltei?','b07_corvo.mp3':'Ele achou a chave.',
't2_dica.mp3':'Dica do Tião: comprando usado, pede o histórico de revisões. Carro bem cuidado sempre tem história pra contar.'}
opening=[dict(lines=[('Na Auto Brasil existe uma porta',600,58,0),('que nunca se abriu.',600,58,76)],y=1300,a=0.4,b=3.6),
         dict(lines=[('Até hoje.',700,72,0)],y=1340,a=3.9,b=5.9)]
out=E+'build/n1d_a_chave'
tot,cues2=render(segs,cues,subs,out,title=('Domingo que vem, 18h. A porta vai abrir.','Auto Brasil  ·  Av. Belizário Ramos, 1540  ·  Lages SC'),opening=opening,placa_seg=2,fade_out_before=34)
mix(out,tot,cues2,N+'a/trilha_long.mp3',0.0,0.34)
print('ok',tot)
