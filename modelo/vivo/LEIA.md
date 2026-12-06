# VISUAL VIVO (05/12/2026, pedido do Paulo: artes estavam frias, sem graça, robóticas)
Mantém a identidade leve (fundo claro, azul nos detalhes, Inter, logo escuro discreto), mas com vida:
- Fundo com luz suave (radial bege/azul claro), nunca chapado.
- Sempre uma imagem protagonista: foto real do estoque, foto da loja/entrega ou imagem da biblioteca imagens/ia (ElevenLabs). Story só com texto, evitar.
- Cartões brancos com sombra, chips de resposta, barras/percentuais em enquete, títulos Inter 700 grandes.
- Modelos: serra.html (pergunta com imagem + chips) e resultado.html (resultado de enquete em percentual). Renderizar 1080x1920 com Playwright.
- Respeitar áreas seguras: nada nos 250px de cima e 300px de baixo. Conferir sobreposição antes de enfileirar.
ElevenLabs (liberado pelo Paulo em 05/12/2026): gerar de vez em quando, por conta própria, imagens bonitas (e às vezes vídeos cinematográficos) para os temas sem foto; salvar em imagens/ia e reutilizar de formas diferentes; pedir crédito ao Paulo quando precisar. Objetivo: uma página que a galera curta ver, bonita, não só pergunta de texto.
Gerador (05/12/2026): specs.py tem o conteúdo de cada arte (tipos q, dica, carro, feed, duelo, serie, entrega) e gerar.py renderiza com Playwright, reduzindo o título até caber nas áreas seguras (avisa ESTOURO). Copiar para o scratchpad, editar specs e rodar `python3 gerar.py [chaves]`. Fila de 06 a 14/12 inteira refeita assim. O story de 14/12 14h (era o Fiesta 1.6, vendido) virou T-Cross.

REGRA NOVA (Paulo, 06/12/2026) — substitui o layout de foto em cartão no meio: a imagem ocupa o story INTEIRO (tela cheia), com escurecimento suave em cima e embaixo; textos por cima, finos e elegantes (Inter Light, destaque em SemiBold azul-claro #BFDBFE), tipo marca d'água bem visível; opções em pílulas de vidro; logo branco discreto no alto à direita. Carro com foto horizontal: fundo com a mesma foto desfocada e o carro inteiro por cima (nunca cortar o carro); se houver foto vertical real (ou quadro do vídeo bruto), usar em tela cheia. Gerador: gerar2.py.
Vídeos (06/12/2026): modelo/vivo/build.py + plano.py geram stories em vídeo (Ken Burns em imagem vertical ou cortes dos brutos com xfade) com trilha de trilhas/ e vinheta do jingle no fim (regra em fila/LEIA.md). Uso das vinhetas em 15-27/12: A = T-Cross 16/12 e Férias 23/12; D = Natal 19/12, Ka 21/12 e Serra 26/12.
