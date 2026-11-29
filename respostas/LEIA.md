# Respostas para a Íris mandar no direct
Cada story/post de jogo ou curiosidade pode terminar com "Responde EU QUERO que a gente te manda a resposta no direct".
A rotina grava aqui, em respostas/hoje.json (sempre sobrescrito com os jogos ativos dos últimos 2 dias), o gabarito de cada peça.
A Íris lê https://raw.githubusercontent.com/pauloreis92-spec/autobrasil-instagram/main/respostas/hoje.json quando alguém responde um story e manda a resposta certa, em tom de papo, sem forçar venda.
Formato: lista de {"data","hora","peca","gatilho" (palavras que a pessoa pode mandar),"pergunta","resposta","gancho_venda" (opcional, leve)}.
