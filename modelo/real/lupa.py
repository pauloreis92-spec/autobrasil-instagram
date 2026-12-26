"""Reel "Pela lupa" (26/12/2026, guardião): detalhe real dentro de uma lupa circular com
anel de contagem; a lupa se abre (íris + zoom-out contínuo) até mostrar o carro inteiro.
Visual novo: fundo desfocado da própria foto, círculo nítido no meio, anel azul que se fecha.
Uso: python3 lupa.py SAIDA.mp4 CAPA.jpg [stills]"""
import sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SAI, CAPA = sys.argv[1:3]; ST = 'stills' in sys.argv
R = '/home/claude/autobrasil-instagram/'; W, H = 1080, 1920; FPS = 30
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
NV = (15, 23, 42); BL = (37, 99, 235); GR = (71, 85, 105); WH = (255, 255, 255); AZ = (147, 197, 253)
def e(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
TR = R + 'trilhas/trilha2_brasil_leve.mp3'; VI = R + 'trilhas/jingle/vinheta_D_meninas_refrao.mp3'
LG = Image.open(R + 'marca/logo_escuro.png').convert('RGBA'); LW = Image.open(R + 'marca/logo.png').convert('RGBA')
CX, CY, RAD = 540, 1010, 360
# rodadas: foto do detalhe, centro do detalhe, lado do quadrado (px originais), foto revelada, borrões, nome, linha 2
RD = [dict(det='fotos/estoque/ka12.jpg', c=(880, 1550), lado=440, rev='fotos/estoque/ka12.jpg',
           bl=[(940, 1160, 1160, 1300), (1170, 1130, 1449, 1420)], nome='Ford Ka', l2='2012 · está aqui na loja'),
      dict(det='fotos/brutas/strada11/IMG_4007.jpg', c=(790, 1530), lado=900, rev='fotos/estoque/strada11.jpg',
           bl=[], nome='Fiat Strada Adventure', l2='2011 · cabine estendida · aqui na loja'),
      dict(det='fotos/brutas/polo20/IMG_4054.jpg', c=(690, 1405), lado=400, rev='fotos/brutas/polo20/IMG_4054.jpg',
           bl=[(0, 820, 500, 1140)], nome='Volkswagen Polo', l2='2020 · está aqui na loja')]
T_DET, T_IRIS, T_HOLD = 3.6, 0.9, 2.2
DUR = [T_DET + 1.2 + T_IRIS + T_HOLD] + [T_DET + T_IRIS + T_HOLD] * 2
T_FIM = sum(DUR); TOT = T_FIM + 4.6

def carregar(p, bl):
    im = Image.open(R + p).convert('RGB')
    for b in bl: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(22)), b[:2])
    return im
for r in RD:
    r['D'] = carregar(r['det'], r['bl'] if r['det'] == r['rev'] else [])
    r['V'] = carregar(r['rev'], r['bl'])
    r['S'] = r['V'].resize((W, H), Image.LANCZOS)  # 1449x2576 -> 1080x1920 (mesma proporção)
    r['B'] = r['D'].resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * .5))
GRAD = Image.new('L', (W, H), 0); g = ImageDraw.Draw(GRAD)
for y in range(700): g.line((0, y, W, y), fill=int(210 * (1 - y / 700) ** 1.5))
for y in range(1450, H): g.line((0, y, W, y), fill=int(200 * ((y - 1450) / 470) ** 1.3))
ESC = Image.new('RGB', (W, H), (6, 10, 20))

def vista(src, cx, cy, s):
    """imagem 1080x1920 onde o ponto (cx,cy) da foto original cai em (CX,CY) com escala s (px tela / px foto)."""
    x0 = cx - CX / s; y0 = cy - CY / s
    return src.transform((W, H), Image.AFFINE, (1 / s, 0, x0, 0, 1 / s, y0), Image.BICUBIC)

def rodada(i, t):
    r = RD[i]; extra = 1.2 if i == 0 else 0; td = T_DET + extra
    s0 = 2 * RAD / r['lado']
    if t < td:  # lupa com o detalhe
        A = r['B'].copy(); A.paste(ESC, (0, 0), GRAD)
        k = 1 + .06 * t / td
        V = vista(r['D'], *r['c'], s0 * k)
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((CX - RAD, CY - RAD, CX + RAD, CY + RAD), fill=255)
        q = e(t / .35); A.paste(V, (0, 0), m.point(lambda v: int(v * q)))
        d = ImageDraw.Draw(A, 'RGBA')
        d.ellipse((CX - RAD - 6, CY - RAD - 6, CX + RAD + 6, CY + RAD + 6), outline=(255, 255, 255, 230), width=6)
        tc = t - extra
        if tc > 0:
            ang = 360 * min(1, tc / T_DET)
            d.arc((CX - RAD - 26, CY - RAD - 26, CX + RAD + 26, CY + RAD + 26), -90, -90 + ang, fill=AZ + (255,), width=10)
            n = 3 - int(tc / (T_DET / 3)); n = max(1, n)
            d.text((CX, CY + RAD + 110), str(n), font=F('ExtraLight', 120), fill=WH, anchor='mm')
        cab(A, i, t)
        d.text((W / 2, 1640), 'Pausa e comenta seu palpite', font=F('Light', 40), fill=(226, 232, 240), anchor='mm')
        return A
    u = t - td
    if u < T_IRIS:  # íris abre e o zoom sai do detalhe para o carro inteiro
        p = e(u / T_IRIS)
        if r['det'] == r['rev']:
            src, c, s_ini = r['V'], r['c'], s0 * 1.06
        else:  # detalhe vem de outra foto: troca no início da abertura
            src, c, s_ini = r['V'], (725, 1500), 2 * RAD / 900
        s1 = W / r['V'].width; cx1, cy1 = r['V'].width / 2 + (CX - W / 2) / s1, r['V'].height / 2 + (CY - H / 2) / s1
        s = s_ini * (s1 / s_ini) ** p; cx = c[0] + (cx1 - c[0]) * p; cy = c[1] + (cy1 - c[1]) * p
        A = r['B'].copy(); A.paste(ESC, (0, 0), GRAD)
        if r['det'] != r['rev'] and u < .25:
            V0 = vista(r['D'], *r['c'], s0 * 1.06); V1 = vista(src, cx, cy, s); V = Image.blend(V0, V1, u / .25)
        else: V = vista(src, cx, cy, s)
        rr = RAD + (1250 - RAD) * p
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((CX - rr, CY - rr, CX + rr, CY + rr), fill=255)
        A.paste(V, (0, 0), m)
        d = ImageDraw.Draw(A, 'RGBA'); d.ellipse((CX - rr - 6, CY - rr - 6, CX + rr + 6, CY + rr + 6), outline=(255, 255, 255, int(230 * (1 - p))), width=6)
        return A
    h = u - T_IRIS  # carro inteiro, zoom lento, nome
    k = 1 + .035 * h / T_HOLD
    A = r['S'].resize((int(W * k), int(H * k)), Image.LANCZOS).crop((int(W * (k - 1) / 2), int(H * (k - 1) / 2), int(W * (k - 1) / 2) + W, int(H * (k - 1) / 2) + H))
    G2 = Image.new('L', (W, H), 0); g2 = ImageDraw.Draw(G2)
    for y in range(1380, H): g2.line((0, y, W, y), fill=int(215 * ((y - 1380) / 540) ** 1.2))
    for y in range(520): g2.line((0, y, W, y), fill=int(150 * (1 - y / 520) ** 1.5))
    A.paste(ESC, (0, 0), G2)
    l = LW.resize((132, LW.height * 132 // LW.width), Image.LANCZOS); A.paste(l, (W - 208, 236), l)
    d = ImageDraw.Draw(A, 'RGBA'); q = e(h / .4); y = 1500 + int((1 - q) * 40)
    d.text((84, y), 'RESPOSTA', font=F('Medium', 26), fill=AZ + (int(255 * q),))
    d.text((84, y + 40), r['nome'], font=F('SemiBold', 70), fill=(255, 255, 255, int(255 * q)))
    d.text((86, y + 130), r['l2'], font=F('Light', 38), fill=(226, 232, 240, int(255 * q)))
    return A

def cab(A, i, t):
    d = ImageDraw.Draw(A, 'RGBA')
    l = LW.resize((132, LW.height * 132 // LW.width), Image.LANCZOS); A.paste(l, (W - 208, 236), l)
    d.line((84, 290, 132, 290), fill=AZ, width=2)
    d.text((150, 290), f'PELA LUPA · {i + 1} DE 3', font=F('Medium', 26), fill=(255, 255, 255, 215), anchor='lm')
    if i == 0 and t < 1.6:
        d.text((84, 330), '3 detalhes, 3 carros.', font=F('Light', 72), fill=WH)
        d.text((84, 415), 'Quantos você acerta?', font=F('SemiBold', 72), fill=(191, 219, 254))
    else:
        d.text((84, 330), 'De que carro é', font=F('Light', 72), fill=WH)
        d.text((84, 415), 'esse detalhe?', font=F('SemiBold', 72), fill=(191, 219, 254))

def fim():
    A = Image.new('RGB', (W, H), (244, 246, 250)); d = ImageDraw.Draw(A); l = LG.resize((500, LG.height * 500 // LG.width), Image.LANCZOS); A.paste(l, ((W - 500) // 2, 470), l)
    for y, s, f, c in ((1010, 'Quantos você acertou?', F('SemiBold', 60), NV), (1090, 'Ka 2012 · Strada 2011 · Polo 2020', F('Medium', 42), GR),
                       (1145, 'os três estão aqui na loja', F('Regular', 38), GR),
                       (1250, 'WhatsApp (49) 3225-0065', F('SemiBold', 50), BL), (1325, 'Av. Belizário Ramos, 1540 · Lages SC', F('Regular', 38), GR)):
        d.text((W / 2, y), s, font=f, fill=c, anchor='mm')
    return A
FM = fim()

def quadro(t):
    t0 = 0
    for i, du in enumerate(DUR):
        if t < t0 + du: return rodada(i, t - t0)
        t0 += du
    return None

def gerar(cb, so=None):
    n = int(round(TOT * FPS)); last = None
    for f in range(n):
        t = f / FPS
        if so is not None and not any(abs(t - s) < .5 / FPS for s in so): continue
        if t < T_FIM: last = quadro(t); cb(t, last)
        else:
            if last is None: last = quadro(T_FIM - .01)
            i = (t - T_FIM) * FPS; cb(t, Image.blend(last, FM, e(i / (.4 * FPS))) if i < .4 * FPS else FM)

if ST:
    ts = [0.3, 1.0, 3.5, 5.2, 5.5, 7.0, 9.0, 10.0, 11.2, 13.5, 16.0, 16.3, 18.5, TOT - 1]; out = {}
    gerar(lambda t, A: out.setdefault(round(t, 2), A), so=ts)
    ks = sorted(out); S = Image.new('RGB', (300 * 7, 533 * 2))
    for i, k in enumerate(ks): S.paste(out[k].resize((300, 533), Image.LANCZOS), (300 * (i % 7), 533 * (i // 7)))
    S.save(SAI, quality=88); sys.exit()
v = SAI + '.mudo.mp4'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
CAP = {}
def cb(t, A):
    p.stdin.write(A.tobytes())
    if 'c' not in CAP and t >= 3.0: CAP['c'] = A.copy()
gerar(cb); p.stdin.close(); p.wait()
a = T_FIM - 0.2
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', TR, '-i', VI, '-filter_complex',
    f"[1:a]loudnorm=I=-15:TP=-1.5,atrim=0:{a+.4},afade=t=in:d=0.2,afade=t=out:st={a-.3}:d=0.7[m];[2:a]loudnorm=I=-16:TP=-1.5,atrim=0:4.6,afade=t=in:d=0.5,afade=t=out:st=3.9:d=0.7,adelay={int(a*1000)}|{int(a*1000)}[j];[m][j]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAI], check=True)
subprocess.run(['rm', '-f', v]); CAP['c'].save(CAPA, quality=94); print('ok', TOT)
