import sys; sys.path.insert(0,'/home/claude/serie/ep01/build')
from motor import *
V='/home/claude/serie/ep01/v/'; K3='/home/claude/serie/ep03/k/'
N='/home/claude/serie/n4/'; NA=N+'a/'; NL=N+'ls/'; NK=N+'k/'; NV=N+'v/'
N1A='/home/claude/serie/n1/a/'
I=lambda f: Img(f); VD=lambda f,t0=0,sp=1.0: Vid(f,t0,sp)
segs=[
 seg(8.0,VD(NL+'b_voltei.mp4')),                                            #0 cold open: Bento volta na chuva
 seg(5.8,I(NK+'bento_chuva.png'),(0.5,0.45),0.95,(0.5,0.4),0.78),           #1 Tião (off): vem cá lobo velho
 seg(1.8,None,kind='vinheta'),                                              #2
 seg(3.6,I(K3+'foto_antiga.png'),(0.54,0.5),0.34,(0.54,0.5),0.30),          #3 Ari (off): reconhece?
 seg(5.3,I(NK+'bento_foto.png'),(0.45,0.69),0.5,(0.45,0.7),0.42),         #4 mãos do Bento + revelação
 seg(5.4,I(K3+'foto_antiga.png'),(0.5,0.5),0.6,(0.54,0.5),0.30),            #5 foto
 seg(2.8,I(NK+'ari_lagrima.png'),(0.5,0.45),0.9,(0.5,0.4),0.75),            #6 Ari emocionado
 seg(6.5,VD(NL+'a_nunca.mp4')),                                             #7
 seg(7.0,VD(NL+'d_licao.mp4')),                                             #8 Dom: lição
 seg(5.04,VD(NV+'corvo_chega.mp4')),                                        #9 Corvo chega disfarçado
 seg(6.33,VD(NL+'c_disfarce.mp4')),                                         #10
 seg(5.21,VD(NL+'f_bento.mp4')),                                            #11
 seg(3.2,I(NK+'macro_porta.png'),(0.45,0.5),0.95,(0.55,0.5),0.8),           #12 lanterna na porta
 seg(7.29,VD(NL+'b_poste.mp4')),                                            #13
 seg(3.6,I(NK+'fox_bigode.png'),(0.6,0.62),0.74,(0.62,0.62),0.66),          #14 bigode cai
 seg(6.33,VD(NL+'d_verdade.mp4')),                                          #15
 seg(5.21,VD(NL+'c_polo.mp4')),                                             #16
 seg(7.0,VD(NL+'c_juro.mp4')),                                              #17 telhado
 seg(5.46,VD(NL+'b_envelope.mp4')),                                         #18
 seg(5.6,VD(NL+'d_selo.mp4')),                                              #19 gancho
 seg(7.71,VD(NL+'b_dica.mp4'),(0.42,0.5),0.8,(0.42,0.5),0.8),               #20 dica
]
cues=[(NA+'t_bento.mp3',0,0.2,0.95),(NA+'b_voltei.mp3',0,2.9,1),(NA+'t_abraco.mp3',1,0.2,1),
(NA+'a_foto.mp3',3,0.3,1),(NA+'b_revela.mp3',4,0.3,1),(NA+'a_nunca.mp3',7,0.25,1),(NA+'d_licao.mp3',8,0.25,1),
(NA+'c_disfarce.mp3',10,0.25,1.05),(NA+'f_bento.mp3',11,0.25,1),(NA+'b_poste.mp3',13,0.25,1),(NA+'t_corvo.mp3',14,0.3,1),
(NA+'d_verdade.mp3',15,0.25,1),(NA+'c_polo.mp3',16,0.25,1.05),(NA+'c_juro.mp3',17,0.25,1.05),(NA+'b_envelope.mp3',18,0.25,1),
(NA+'d_selo.mp3',19,0.25,1),(NA+'b_dica.mp3',20,0.25,1)]
subs={'t_bento.mp3':'Bento?! Você voltou mesmo!','b_voltei.mp3':'Voltei, Tião. Pro lugar onde eu aprendi tudo.',
't_abraco.mp3':'Vem cá, lobo velho! Sem você, essa oficina nunca mais foi a mesma!',
'a_foto.mp3':'O senhor… reconhece esse carro?',
'b_revela.mp3':'Eu lavava esse carro toda semana. Eu era aprendiz aqui… Seu Ari, o seu pai não vendeu esse carro. Ele trocou… pra pagar a sua faculdade.',
'a_nunca.mp3':'Ele nunca me contou… Ele só dizia: carro a gente troca… filho, não.',
'd_licao.mp3':'Tem presente que não cabe numa caixa, Seu Ari… Cabe numa vida inteira. E a sua é a prova.',
'c_disfarce.mp3':'Bom dia, amigos! Carrinho de vó! Nunca bateu! Só ia pra missa de domingo!',
'f_bento.mp3':'Que lindo! Bento, dá uma olhadinha pra mim antes da avaliação?',
'b_poste.mp3':'Fresta da porta maior que a do para-lama… e a tinta com outro tom. Essa vovó aí já beijou um poste.',
't_corvo.mp3':'É o Corvo!',
'd_verdade.mp3':'Aqui a troca é avaliada com verdade. Dos dois lados. E quem esconde… se entrega.',
'c_polo.mp3':'Hmpf… Polo 2020. Esse aí é bom mesmo.',
'c_juro.mp3':'Hoje vocês ganharam, passarinhos… Mas eu ainda descubro o que tem naquela sala.',
'b_envelope.mp3':'Dom… o pai do Seu Ari deixou isso comigo. Pro dia que o filho voltasse.',
'd_selo.mp3':'Selo de águia… Igual ao da chave.',
'b_dica.mp3':'Dica do Bento: olha a pintura contra a luz e confere as frestas das portas. Carro honesto não tem medo de luz.'}
st=[0];[st.append(st[-1]+s['d']) for s in segs]
opening=[dict(lines=[('Episódio 4',500,40,-34),('O Que Brilha',700,62,30)],y=200,a=0.4,b=3.6),
         dict(lines=[('Domingo que vem, 18h.',700,52,0)],y=430,a=st[19]+2.6,b=st[20]-0.1)]
out=N+'build/n4_o_que_brilha'
tot,cues2=render(segs,cues,subs,out,opening=opening,fade_out_before=19)
mix(out,tot,cues2,N1A+'trilha_long.mp3',0.0,0.34)
print('ok',tot)
