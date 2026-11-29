# Reel "história em 6 telas" (modelo aprovado 29/11/2026)
6 telas 1080x1920 na linha leve (s1..s6.html): 1) gancho com foto real + frase que gera curiosidade; 2-5) a história em frases curtas, uma ideia por tela, palavra-chave em azul; 6) desfecho + foto real + "Segue a gente pra mais histórias assim" + fonte.
Cada tela 4 s com zoom lento (scale 1188x2112 + crop), fade de 0,5 s entre telas, ~21 s no total. Música: musica.wav (gerada, livre de direitos) ou outra gerada no mesmo estilo; volume baixo.
Comandos: ver o histórico do commit "Reel historia Gol x Ford". Sempre conferir a história em fonte confiável e citar a fonte na última tela e na legenda.

## CORREÇÕES OBRIGATÓRIAS (feedback do Paulo, 29/11/2026, Reel do Gol)
Problemas vistos no Reel publicado: a tela "ficava caindo" (zoom tremendo/deslizando), os textos passavam rápido demais para ler e o conteúdo aparecia cortado na borda (logo "AUTO BRASI" e foto cortados à direita).
Regras daqui em diante:
1. SEM zoom/Ken Burns nas telas de texto. Se usar movimento, só na foto, máximo 3% e centralizado, com interpolação subpixel (nunca zoompan com arredondamento, nunca scale+crop inteiro que desliza).
2. Tempo de leitura: cada tela fica no mínimo 5 s, e 1 s a mais para cada 6 palavras acima de 10. Abertura (gancho) no mínimo 3 s parada antes da primeira troca. Transição de 0,4 s, nunca mais rápida.
3. Nada encostando na borda: margem mínima de 80 px nas laterais; logo inteiro e visível (nunca cortado); fotos com o carro inteiro dentro da tela.
4. Primeiro quadro já com a tela completa (sem fade de preto, sem elemento entrando) — o Instagram corta o início.
5. Áreas livres do Instagram: 220 px no topo e 420 px embaixo sem texto importante.
6. Antes de enfileirar: renderizar, extrair quadros em 0 s, no meio e no fim de cada tela e conferir bordas, leitura e tremor.
