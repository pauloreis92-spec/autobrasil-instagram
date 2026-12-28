# Stories de 31/12/2026 (guardião 28/12). Base: modelo/real/story_foto_cheia.py, com opção de texto todo embaixo.
exec(open("/home/claude/autobrasil-instagram/artes/2026-12-31/sfc_base.py").read())
make("fotos/brutas/strada11/IMG_4006.jpg","artes/2026-12-31/s_3112_1000_rodovida.jpg","OPERAÇÃO RODOVIDA",
 [("Vai pegar a estrada",0),("na virada?",1)],
 ["A PRF reforça a fiscalização nas federais","até 14/02/2027. Dica dela: revisar o carro","e descansar antes. (Agência Brasil, 11/12)"],"Responde: pra onde você vai?")
make("fotos/brutas/polo20/IMG_4052.jpg","artes/2026-12-31/s_3112_1400_teaser.jpg","HOJE ÀS 18H45",
 [("Contagem regressiva",0),("pra 2027",1),("no feed.",0)],
 ["5, 4, 3, 2, 1... com carros de verdade","aqui da loja. Fica até o zero."],"Ativa as notificações do perfil",blur=[(820,960,1449,1230),(680,1010,840,1110)])
make("artes/serie/cena_dom_chave.jpg","artes/2026-12-31/s_3112_1630_serie.jpg","A ÁGUIA · TEORIAS",
 [("Hoje é dia 31.",0),("Galho velho.",1)],
 ["Lembra da mensagem do fim do Ep. 5?","O que você acha que acontece lá?"],"Responde a sua teoria",baixo=True,logo=False)
