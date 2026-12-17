> NOVA LINHA (Paulo, 17/12/2026) — LEIA LINHA_CONTEUDO.md PRIMEIRO: ela vale mais que este arquivo onde conflitar. Reel ou carrossel com foto/vídeo REAL todo dia no lugar do feed de arte; arte tipográfica parada não é mais peça principal. Geradores prontos em modelo/real/.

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

## LIMITES DE POSTAGEM (desde 01/12/2026, depois de uma verificação "prove que não é robô" do Instagram)
Em 30/11 a conta postou ~17 vezes num dia, com 11 stories em 50 minutos (vitrine), e no dia seguinte o Instagram suspendeu o perfil até o Paulo fazer reconhecimento facial. Para não repetir:
- No máximo 5 publicações por dia CONTANDO OS EXTRAS (ex.: 3-4 stories + 1 feed ou reel). Nunca 2 reels/feeds no mesmo dia, exceto domingo de episódio (reel do episódio + stories).
- Intervalo mínimo de 1h30 entre dois itens do mesmo dia. NUNCA sequência/vitrine de vários stories seguidos — vitrine de estoque vira UM carrossel no feed ou um único story.
- Horários base: 10:00, 14:00, 16:30, 18:45 (feed), 20:30. Domingo de episódio: reel 18:00 e story 19:45.
- Nada entre 22:00 e 08:00.
- Se a conta voltar a pedir verificação, parar a fila (desligar o workflow só com ordem do Paulo) e avisar.

## Entregas de cliente (Paulo, 03/12/2026; PRIORIDADE MÁXIMA reforçada em 08/12)
REGRA FIXA: entrega de cliente tem prioridade sobre qualquer outro post. Postar sempre reel + story no mesmo dia, o mais cedo possível. Se o dia estiver cheio, a entrega entra e o post menos importante sai (nunca o contrário). Sem áudio original do cliente; fundo com o jingle da loja; narração só celebrando o cliente pelo nome.
Vídeo de entrega de cliente é postado NA HORA (quando = agora + disparar o workflow publicar), mesmo que tire outro item do dia para respeitar o limite de 5. Conteúdo só celebra a família pelo nome, sem propaganda da loja.

## Resultado de enquete / pergunta (Paulo, 05/12/2026)
- Mostrar o resultado SEMPRE em percentual (ex.: Branco 50%, Preto 33%, Prata 17%), nunca o número de votos, porque às vezes poucos votam.
- Se ninguém votar (0 respostas), não publicar story de resultado: no lugar, um story leve sobre o tema (sem citar a votação).
- Com 1 ou 2 votos, mostrar só o vencedor ("Deu branco!"), sem percentual nem números.

## Visual vivo (05/12/2026)
Ver modelo/vivo/LEIA.md: artes com imagem protagonista e luz suave; ElevenLabs liberado de vez em quando (imagens e vídeos cinematográficos), biblioteca em imagens/ia.

AQUECIMENTO DA SÉRIE A ÁGUIA (Paulo, 06/12/2026): durante a semana, sem exagero, 3 stories de curiosidade para gerar engajamento no domingo do episódio — terça, quinta e sábado às 16h30 (enquete/teoria sobre os mistérios e personagens, e no sábado "amanhã às 18h" com quem aparece no próximo episódio). Imagens: quadros limpos dos próprios episódios/teasers (artes/serie/cena_*.jpg; legenda queimada desfocada), tela cheia com texto fino (modelo/vivo/gerar2.py). Nunca dar spoiler do episódio que ainda não saiu.

## Stories em vídeo e JINGLE NO FIM (Paulo, 06/12/2026)
- 2 a 3 stories em vídeo por semana: {"tipo":"story","video":"videos/AAAA-MM-DD/vs_*.mp4"}. Tipos: carro do estoque em movimento (trechos dos brutos em videos/brutos/, texto fino no ALTO para não tapar o carro, placa borrada quando aparecer a traseira) e foto com movimento lento (imagens/ia/v_*.jpg) com frase curta.
- REGRA: TODO vídeo de carro (story, reel ou anúncio) termina com o refrão do jingle — trilhas/jingle/vinheta_A_voa_com_a_gente.mp3 ou vinheta_D_meninas_refrao.mp3, ALTERNANDO, entrando a ~35% e subindo em 2,5 s, sobre a tela final com o logo (e WhatsApp nos de carro). Os vídeos de clima também usam. Em 30/11-02/12 três vídeos de venda saíram sem a vinheta (Ka, Fiesta, Dom responde troca): não repetir.
- Gerador pronto: modelo/vivo/build.py (lê plano.py; usa gerar2.py para artes e ffmpeg para os vídeos).

## Tom sempre positivo (Paulo, 06/12/2026)
Toda mensagem em teor POSITIVO. Nada que soe como ameaça, desconfiança ou coisa ruim ligada à loja, aos clientes ou aos carros (ex.: vetado "O Corvo anda rondando a loja"). Personagens da série entram com humor leve e curiosidade, nunca como perigo.
Fotos de entrega (900x1200): mostrar a foto INTEIRA (largura total sobre o fundo desfocado da própria foto), nunca recortar para tela cheia — família e carro alinhados e inteiros.
