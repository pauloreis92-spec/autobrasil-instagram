"""Reel "Chuta o preço" com vídeo real em tela cheia (25/12/2026).
Visual: vídeo bruto inteiro na tela, faixa de texto no ALTO (céu), pistas que se acumulam
como etiquetas, 3 palpites em cartões, contagem 3-2-1 e revelação do preço conferido no site.
Uso: python3 chuta_preco.py SAIDA.mp4 CAPA.jpg [stills]"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SAI, CAPA = sys.argv[1:3]; ST = 'stills' in sys.argv
R = '/home/claude/autobrasil-instagram/'; B = R + 'videos/brutos/strada11/'; W, H = 1080, 1920; FPS = 30
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
NV = (15, 23, 42); BL = (37, 99, 235); GR = (71, 85, 105); WH = (255, 255, 255); AM = (250, 204, 21)
def e(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
# (arquivo, início, duração, borrão (x0,y0,x1,y1) ou None)
PB = (920, 870, 1080, 1020)  # placa do carro vermelho ao fundo
CL = [('IMG_4029.mp4', 0.2, 2.6, PB),
      ('IMG_4014.mp4', 0.3, 3.0, None),
      ('IMG_4018.mp4', 2.0, 3.0, None),
      ('IMG_4020.mp4', 0.6, 4.0, None),
      ('IMG_4029.mp4', 0.2, 6.6, PB)]  # carro inteiro e parado para os palpites; congela no último quadro
PISTAS = [(2.6, 'Adventure 1.8 16V'), (5.6, 'Ar · direção hidráulica'), (8.6, '158 mil km · IPVA 2026 pago')]
OP = ['R$ 44.900', 'R$ 54.900', 'R$ 64.900']; CERTO = 1
T_OP, T_REV = 12.9, 17.0; TV = sum(c[2] for c in CL); T_FIM = TV; TOT = TV + 4.8
TR = R + 'trilhas/trilha4_rock_aventura.mp3'; VI = R + 'trilhas/jingle/vinheta_A_voa_com_a_gente.mp3'
LG = Image.open(R + 'marca/logo_escuro.png').convert('RGBA')
LB = Image.open(R + 'marca/logo_claro.png').convert('RGBA') if __import__('os').path.exists(R + 'marca/logo_claro.png') else None

def frames(f, ss, d):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', B + f, '-t', str(d), '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3); n = int(round(d * FPS))
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a[:n]
GRAD = Image.new('L', (W, H), 0); g = ImageDraw.Draw(GRAD)
for y in range(760): g.line((0, y, W, y), fill=int(200 * (1 - y / 760) ** 1.6))
TOPO = Image.new('RGB', (W, H), (8, 12, 24))

def texto(A, t):
    A.paste(TOPO, (0, 0), GRAD); d = ImageDraw.Draw(A)
    lg = LB or LG; l = lg.resize((130, lg.height * 130 // lg.width), Image.LANCZOS); A.paste(l, (W - 190, 120), l)
    q = e(t / .5)
    d.text((70, 150), 'CHUTA O PREÇO', font=F('Bold', 34), fill=(AM[0], AM[1], AM[2]))
    d.text((70, 200 + int((1 - q) * 30)), 'Quanto custa', font=F('Light', 86), fill=WH)
    d.text((70, 300 + int((1 - q) * 30)), 'essa Strada?', font=F('ExtraBold', 96), fill=WH)
    d.text((72, 420), 'Strada Adventure CE · 2011', font=F('Medium', 38), fill=(220, 226, 236))
    y = 500
    for k, (tp, s) in enumerate(PISTAS):
        if t < tp: break
        u = e((t - tp) / .35); f = F('SemiBold', 38); w = d.textlength(s, font=f) + 56
        x = 70 - int((1 - u) * 60)
        d.rounded_rectangle((x, y, x + w, y + 64), 32, fill=(255, 255, 255, 235)); d.text((x + 28, y + 32), s, font=f, fill=NV, anchor='lm')
        y += 80
    return d

def palpites(A, t):
    d = ImageDraw.Draw(A, 'RGBA'); d.rectangle((0, 1390, W, H), fill=(8, 12, 24, int(150 * e((t - T_OP) / .5))))
    d.text((W / 2, 1445), 'Qual é o seu palpite?', font=F('SemiBold', 50), fill=WH, anchor='mm')
    rev = t >= T_REV
    for i, o in enumerate(OP):
        u = e((t - T_OP - .25 * i) / .4); y = 1500 + i * 112 + int((1 - u) * 40)
        if u <= 0: continue
        ok = rev and i == CERTO; off = rev and i != CERTO
        fill = (BL[0], BL[1], BL[2], 255) if ok else (255, 255, 255, 110 if off else 235)
        d.rounded_rectangle((170, y, W - 170, y + 96), 28, fill=fill)
        d.text((225, y + 48), 'ABC'[i], font=F('Bold', 42), fill=WH if ok else BL, anchor='lm')
        d.text((W / 2 + 30, y + 48), o, font=F('ExtraBold', 56), fill=WH if ok else NV, anchor='mm')
    if T_OP + 1.2 <= t < T_REV:
        n = 3 - int((t - T_OP - 1.2) / ((T_REV - T_OP - 1.2) / 3)); n = max(1, n)
        d.ellipse((W - 230, 470, W - 90, 610), fill=(255, 255, 255, 235)); d.text((W - 160, 540), str(n), font=F('Black', 96), fill=BL, anchor='mm')
    if rev:
        d.text((W / 2, 1850), 'preço do site hoje · aceitamos troca', font=F('Medium', 36), fill=(226, 232, 240), anchor='mm')

def fim():
    A = Image.new('RGB', (W, H), (244, 246, 250)); d = ImageDraw.Draw(A); l = LG.resize((500, LG.height * 500 // LG.width), Image.LANCZOS); A.paste(l, ((W - 500) // 2, 470), l)
    for y, s, f, c in ((1010, 'Acertou? Comenta seu chute', F('SemiBold', 58), NV), (1090, 'Strada Adventure 2011 · R$ 54.900', F('Medium', 44), GR),
                       (1200, 'WhatsApp (49) 3225-0065', F('SemiBold', 50), BL), (1275, 'Av. Belizário Ramos, 1540 · Lages SC', F('Regular', 38), GR)):
        d.text((W / 2, y), s, font=f, fill=c, anchor='mm')
    return A
FM = fim()

def compor(fr, t, blur):
    A = Image.fromarray(fr).convert('RGB')
    if blur:
        x0, y0, x1, y1 = blur; A.paste(A.crop(blur).filter(ImageFilter.GaussianBlur(14)), (x0, y0))
    k = 1 + .035 * (t % 4) / 4; A = A.resize((int(W * k), int(H * k)), Image.LANCZOS).crop((int(W * (k - 1) / 2), int(H * (k - 1) / 2), int(W * (k - 1) / 2) + W, int(H * (k - 1) / 2) + H))
    texto(A, t)
    if t >= T_OP: palpites(A, t)
    return A

def gerar(cb, so=None):
    t0 = 0; last = None
    for f, ss, du, bl in CL:
        if so is not None and not any(t0 <= s < t0 + du for s in so): t0 += du; continue
        fr = frames(f, ss, du)
        for i, x in enumerate(fr):
            t = t0 + i / FPS
            if so is None or any(abs(t - s) < .5 / FPS for s in so): last = compor(x, t, bl); cb(t, last)
        t0 += du
    n = int(round((TOT - TV) * FPS))
    for i in range(n):
        t = TV + i / FPS
        if so is None or any(abs(t - s) < .5 / FPS for s in so):
            cb(t, Image.blend(last, FM, e(i / (.4 * FPS))) if last is not None and i < .4 * FPS else FM)

if ST:
    ts = [1.0, 4.0, 7.0, 10.5, 13.6, 15.5, 17.5, 19.0, TOT - 1]; out = {}
    gerar(lambda t, A: out.setdefault(round(t, 2), A), so=ts)
    ks = sorted(out); S = Image.new('RGB', (320 * len(ks), 569))
    for i, k in enumerate(ks): S.paste(out[k].resize((320, 569), Image.LANCZOS), (320 * i, 0))
    S.save('/tmp/claude-0/sheet/chuta.jpg', quality=88); sys.exit()
v = '/tmp/claude-0/mudo_chuta.mp4'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
CAP = {}
def cb(t, A):
    p.stdin.write(A.tobytes())
    if 'c' not in CAP and t >= 15.0: CAP['c'] = A.copy()
gerar(cb); p.stdin.close(); p.wait()
a = TV - 0.2  # vinheta entra na tela final
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', TR, '-i', VI, '-filter_complex',
    f"[1:a]loudnorm=I=-15:TP=-1.5,atrim=0:{a+.4},afade=t=in:d=0.2,afade=t=out:st={a-.3}:d=0.7[m];[2:a]loudnorm=I=-16:TP=-1.5,atrim=0:4.6,afade=t=in:d=0.5,afade=t=out:st=3.9:d=0.7,adelay={int(a*1000)}|{int(a*1000)}[j];[m][j]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-ar', '48000', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAI], check=True)
CAP['c'].save(CAPA, quality=94); print('ok', TOT)
