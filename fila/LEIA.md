ANTES DE CRIAR QUALQUER PEÇA, LEIA E SIGA ../ESTRATEGIA.md (séries fixas e venda invisível).

Formato de cada arquivo fila/AAAA-MM-DD.json (lista):
[{"quando":"2026-12-01T10:00:00-03:00","tipo":"story","imagem":"artes/2026-12-01/s1.jpg"},
 {"quando":"2026-12-01T18:45:00-03:00","tipo":"feed","imagem":"artes/2026-12-01/p1.jpg","legenda":"texto..."}]
JPG apenas. status vira "publicado" (com media_id) ou "perdido" (com erro/obs).

REELS (vídeo): {"quando":"...","tipo":"reel","video":"videos/AAAA-MM-DD/carro.mp4","capa":"artes/.../capa.jpg (opcional)","legenda":"..."}
MP4 H.264 + AAC, 9:16 (1080x1920), 3 a 90 s, até ~90 MB. Vai para Reels e também para o feed.
Vídeos e fotos novas que o Paulo manda em outras conversas podem ser salvos por aquelas conversas em videos/ e fotos/estoque/ deste repositório.

## Enquete e caixinha de comentário NATIVAS (feed e reel, desde 29/11/2026)
O publicador aceita, só em itens "feed" ou "reel":
- "enquete": {"option_a": "...", "option_b": "...", "option_c": "...", "option_d": "..."} (2 a 4 opções, até 25 letras cada). A LEGENDA vira a pergunta da enquete: comece a legenda com a pergunta. Dura 3 dias; "enquete_aberta": true deixa sem prazo.
- "chamada_comentario": true → caixinha nativa "responda nos comentários" (a legenda vira o convite). Não usar junto com enquete.
Se a Meta recusar, o post sai sem o recurso e o item ganha "aviso". Stories continuam sem figurinhas (limite da Meta): neles, use "Responde aqui" e reações rápidas (toque no 🔥 / 😍).
Frequência: pelo menos 3 feeds por semana com enquete (duelo de quarta = enquete A/B com os nomes dos carros; "Acerta o preço" = 3-4 faixas de preço; estilos, cores, viagens) e os demais feeds com chamada_comentario.

## Itens EXTRA (desde 30/11/2026)
Itens com "extra": true são peças especiais (ex.: reels com personagens da série feitos com ElevenLabs) colocadas na fila por outra conversa.
Um arquivo de dia que só tem itens "extra" NÃO conta como dia produzido: a rotina deve produzir as peças normais desse dia e ACRESCENTÁ-LAS no mesmo arquivo, mantendo os extras como estão (e evitando outro reel/feed no mesmo horário do extra).
