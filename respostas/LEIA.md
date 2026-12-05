# Respostas para a Íris mandar no direct
Cada story/post de jogo ou curiosidade pode terminar com "Responde EU QUERO que a gente te manda a resposta no direct".
A rotina grava aqui, em respostas/hoje.json (sempre sobrescrito com os jogos ativos dos últimos 2 dias), o gabarito de cada peça.
A Íris lê https://raw.githubusercontent.com/pauloreis92-spec/autobrasil-instagram/main/respostas/hoje.json quando alguém responde um story e manda a resposta certa, em tom de papo, sem forçar venda.
Formato: lista de {"data","hora","peca","gatilho" (palavras que a pessoa pode mandar),"pergunta","resposta","gancho_venda" (opcional, leve)}.

## Resultado de enquete / pergunta (Paulo, 05/12/2026)
- Mostrar o resultado SEMPRE em percentual (ex.: Branco 50%, Preto 33%, Prata 17%), nunca o número de votos, porque às vezes poucos votam.
- Se ninguém votar (0 respostas), não publicar story de resultado: no lugar, um story leve sobre o tema (sem citar a votação).
- Com 1 ou 2 votos, mostrar só o vencedor ("Deu branco!"), sem percentual nem números.
