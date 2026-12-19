#!/usr/bin/env python3
# Entrega Pamela e Cidão (pai) (19/12/2026) - estilo "presentao": zoom-soco, congelada com confete, etiquetas com seta.
# uso: gera.py saida.mp4            -> video inteiro (sem som)
#      gera.py --quadros 1.0 5.4 .. -> salva q_<t>.jpg para conferir
import sys, math, random, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 17.4
F = "/usr/share/fonts/opentype/inter/"
NAVY, AZUL, CLARO, VERM, OURO = (15, 23, 42), (37, 99, 235), (241, 245, 249), (214, 31, 38), (233, 180, 76)
MARCA = "/home/claude/autobrasil-instagram/marca/"

def fonte(n, s): return ImageFont.truetype(F + n + ".otf", s)

# ---------- material ----------
_x = np.arange(256, dtype=np.float32) / 255
_curva = np.clip((_x + 0.065 * np.sin(2 * np.pi * (_x - 0.5)) / (2 * np.pi) * 2.2) , 0, 1)   # contraste em S suave
LUT = (np.clip((_curva - 0.5) * 1.06 + 0.5, 0, 1) * 255).astype(np.uint8)
def viva(im, sat=1.16):
    im = cv2.LUT(im, LUT)
    cinza = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(im, sat, cinza, 1 - sat, 0)
def foto(n):
    im = cv2.imread(n + ".jpg")
    if n == "B":  # placa do carro vizinho
        x0, y0, x1, y1 = 1370, 1375, 1449, 1450
        im[y0:y1, x0:x1] = cv2.GaussianBlur(im[y0:y1, x0:x1], (0, 0), 14)
    return viva(im)
A, B, C = foto("A"), foto("B"), foto("C")
def peq(im): return cv2.resize(im, (1188, 2112), interpolation=cv2.INTER_AREA)   # perto do tamanho final: o zoom lento nao cintila no calcamento
Ap, Bp, Cp = peq(A), peq(B), peq(C)
_cp = {}
def video_peq(i):
    i = int(i)
    if i not in _cp:
        if len(_cp) > 4: _cp.clear()
        _cp[i] = peq(quadro_video(i))
    return _cp[i]
_cache = {}
def quadro_video(i):
    i = max(1, min(196, int(i) + 1))
    if i not in _cache:
        if len(_cache) > 6: _cache.clear()
        _cache[i] = viva(cv2.imread("fr/%03d.jpg" % i))
    return _cache[i]
def quadro_lento(f):   # posicao fracionaria: mistura dois quadros vizinhos (camera lenta sem tranco)
    a = int(math.floor(f)); k = f - a
    return quadro_video(a) if k < 0.02 else cv2.addWeighted(quadro_video(a), 1 - k, quadro_video(a + 1), k, 0)

def janela(src, x0, y0, larg):   # recorte 9:16 em fracoes da imagem: canto (x0,y0) e largura
    sh, sw = src.shape[:2]; cw = larg * sw; ch = cw * H / W
    px = min(max(x0 * sw, 0), sw - cw); py = min(max(y0 * sh, 0), sh - ch)
    M = np.float32([[W / cw, 0, -px * W / cw], [0, H / ch, -py * H / ch]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def vista(src, cx, cy, z):       # zoom z em volta do ponto (cx,cy), em fracoes
    return janela(src, cx - 0.5 / z, cy - 0.5 / z, 1 / z)

# ---------- curvas ----------
def cl(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def suave(x): x = cl(x); return x * x * (3 - 2 * x)
def pulo(x):  # entra passando um pouco do tamanho e volta
    x = cl(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

# ---------- adesivos (desenhados uma vez) ----------
def sombra_texto(txt, fnt, cor=(255, 255, 255), esp=0, sombra=10):
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=fnt, stroke_width=esp)
    m = sombra * 3
    im = Image.new("RGBA", (x1 - x0 + 2 * m, y1 - y0 + 2 * m), (0, 0, 0, 0))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).text((m - x0, m - y0 + 4), txt, font=fnt, fill=(8, 14, 30, 235), stroke_width=esp + 2)
    sb = s.filter(ImageFilter.GaussianBlur(sombra)); im = Image.alpha_composite(Image.alpha_composite(im, sb), sb)
    ImageDraw.Draw(im).text((m - x0, m - y0), txt, font=fnt, fill=cor + (255,), stroke_width=esp)
    return im

def pilula(txt, fnt, fundo=(255, 255, 255), cor=NAVY, px=34, py=18, borda=None):
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=fnt)
    w, h = x1 - x0 + 2 * px, y1 - y0 + 2 * py; m = 26
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((m, m + 6, m + w, m + h + 6), h // 2, fill=(8, 14, 30, 120))
    im = Image.alpha_composite(im, s.filter(ImageFilter.GaussianBlur(10)))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((m, m, m + w, m + h), h // 2, fill=fundo + (255,), outline=(borda + (255,)) if borda else None, width=4)
    dd.text((m + px - x0, m + py - y0), txt, font=fnt, fill=cor + (255,))
    return im

def empilha(*ims, gap=-34, alinh="c"):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); y = 0
    for i in ims:
        x = (w - i.width) // 2 if alinh == "c" else 0
        out.alpha_composite(i, (x, y)); y += i.height + gap
    return out

def seta(pts, larg=9):  # seta curva branca com sombra; pts em coordenadas de tela
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; m = 40
    ox, oy = min(xs) - m, min(ys) - m
    im = Image.new("RGBA", (max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m), (0, 0, 0, 0))
    (x0, y0), (x1, y1), (x2, y2) = [(p[0] - ox, p[1] - oy) for p in pts]
    curva = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * x1 + t * t * x2, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * y1 + t * t * y2) for t in [i / 40 for i in range(41)]]
    ang = math.atan2(curva[-1][1] - curva[-4][1], curva[-1][0] - curva[-4][0])
    cab = [(x2, y2), (x2 - 34 * math.cos(ang - 0.5), y2 - 34 * math.sin(ang - 0.5)), (x2 - 34 * math.cos(ang + 0.5), y2 - 34 * math.sin(ang + 0.5))]
    def risca(img, cor, dy=0):
        d = ImageDraw.Draw(img)
        d.line([(x, y + dy) for x, y in curva[:-2]], fill=cor, width=larg, joint="curve")
        d.polygon([(x, y + dy) for x, y in cab], fill=cor)
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); risca(s, (8, 14, 30, 170), 4)
    im = Image.alpha_composite(im, s.filter(ImageFilter.GaussianBlur(6))); risca(im, (255, 255, 255, 255))
    return im, (ox, oy)

def pm(im):  # RGBA PIL -> (bgr premultiplicado float nao; guardo bgr uint8 e alfa uint8)
    a = np.array(im); return a[:, :, 2::-1].copy(), a[:, :, 3].copy()

def cola(fr, st, cx, cy, esc=1.0, alfa=1.0, rot=0.0):
    bgr, al = st
    if esc <= 0.02 or alfa <= 0.01: return
    if abs(esc - 1) > 0.004 or abs(rot) > 0.05:
        h, w = al.shape; kk = 1.25 if abs(rot) > 0.05 else 1.0; nw, nh = max(2, int(w * esc * kk)), max(2, int(h * esc * kk))
        if abs(rot) > 0.05:
            M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, esc); M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
            bgr = cv2.warpAffine(bgr, M, (nw, nh), flags=cv2.INTER_LINEAR); al = cv2.warpAffine(al, M, (nw, nh), flags=cv2.INTER_LINEAR)
        else:
            bgr = cv2.resize(bgr, (nw, nh), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR); al = cv2.resize(al, (nw, nh), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR)
    h, w = al.shape; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0); x1, y1 = min(W, x0 + w), min(H, y0 + h); x0, y0 = max(0, x0), max(0, y0)
    if x1 <= x0 or y1 <= y0: return
    a = al[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0].astype(np.uint16)
    if alfa < 0.995: a = (a * int(alfa * 256)) >> 8
    a = a[:, :, None]; reg = fr[y0:y1, x0:x1].astype(np.uint16); src = bgr[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0].astype(np.uint16)
    fr[y0:y1, x0:x1] = ((src * a + reg * (255 - a)) // 255).astype(np.uint8)

def entra(fr, st, cx, cy, t, t0, t1=None, d=0.38, rot=0.0):
    if t < t0: return
    e = pulo((t - t0) / d); al = cl((t - t0) / 0.12)
    if t1 is not None and t > t1 - 0.18: al *= cl((t1 - t) / 0.18)
    cola(fr, st, cx, cy, esc=max(e, 0.02), alfa=al, rot=rot)

# textos (letras finas e pequenas; destaque so nas pilulas)
S = {}
def linha(txt, tam=56, peso="Inter-Light"): return pm(sombra_texto(txt, fonte(peso, tam), sombra=9))
S["laco"] = pm(pilula("olha o tamanho desse laço", fonte("Inter-Medium", 44), px=30, py=16))
S["presentao"] = pm(pilula("é presentão...", fonte("Inter-Medium", 44), px=30, py=16))
S["dapamela"] = pm(pilula("e é todinho da Pamela", fonte("Inter-SemiBold", 46), fundo=AZUL, cor=(255, 255, 255), px=32, py=17))
S["chave"] = pm(pilula("chave na mão, sorriso no rosto", fonte("Inter-Medium", 44), px=30, py=16))
S["beto"] = pm(pilula("com o paizão Cidão, só no orgulho", fonte("Inter-Medium", 44), px=30, py=16))
S["parabens"] = pm(empilha(sombra_texto("Parabéns", fonte("Inter-Light", 96), sombra=10), sombra_texto("Pamela e Cidão", fonte("Inter-Regular", 50), sombra=9), gap=-40))
_lg = Image.open(MARCA + "logo.png").convert("RGBA"); _lg = _lg.resize((190, int(190 * _lg.height / _lg.width)), Image.LANCZOS)
S["marca"] = pm(_lg)

# ---------- confete ----------
class Confete:
    def __init__(s, n, t0, origem=None, seed=7, cores=(AZUL, VERM, (255, 255, 255), OURO, (96, 165, 250))):
        r = random.Random(seed); s.t0 = t0; s.p = []
        for _ in range(n):
            if origem:  # estouro a partir de um ponto
                ang = r.uniform(-2.6, -0.55); v = r.uniform(900, 2300)
                x, y, vx, vy = origem[0] + r.uniform(-60, 60), origem[1] + r.uniform(-40, 40), math.cos(ang) * v * 0.75, math.sin(ang) * v
            else:       # chuva vinda de cima
                x, y, vx, vy = r.uniform(-40, W + 40), r.uniform(-900, -20), r.uniform(-60, 60), r.uniform(260, 520)
            s.p.append((x, y, vx, vy, r.uniform(12, 26), r.uniform(0.35, 0.7), r.uniform(0, 6.28), r.uniform(-9, 9), r.uniform(2, 7), r.choice(cores)))
        s.estouro = bool(origem)
    def desenha(s, fr, t, fim=None, livre=None):
        dt = t - s.t0
        if dt < 0: return
        some = 1.0 if fim is None else cl((fim - t) / 0.5)
        if some <= 0: return
        for (x, y, vx, vy, tam, prop, a0, va, bal, cor) in s.p:
            if s.estouro:
                k = 1.6; px = x + vx * (1 - math.exp(-k * dt)) / k; py = y + vy * (1 - math.exp(-k * dt)) / k + 330 * dt * dt
            else:
                px = x + vx * dt + 26 * math.sin(dt * bal + a0); py = y + vy * dt
            if py < -40 or py > H + 40 or px < -40 or px > W + 40: continue
            if livre and ((px - livre[0]) / livre[2]) ** 2 + ((py - livre[1]) / livre[3]) ** 2 < 1: continue
            ang = a0 + va * dt; lw = tam * some; lh = tam * prop * abs(math.cos(dt * bal + a0)) * some + 2
            c, sn = math.cos(ang), math.sin(ang)
            pts = np.array([[px + (dx * c - dy * sn), py + (dx * sn + dy * c)] for dx, dy in ((-lw / 2, -lh / 2), (lw / 2, -lh / 2), (lw / 2, lh / 2), (-lw / 2, lh / 2))], np.int32)
            cv2.fillConvexPoly(fr, pts, (cor[2], cor[1], cor[0]), lineType=cv2.LINE_AA)

CORTES = [0.0, 2.09, 4.49, 6.89, 8.81, 10.73, 13.13]      # na batida do jingle (125 bpm)
BAT0, BATP = 0.17, 0.48
CONF_A = Confete(110, 4.55, seed=11); CONF_B = Confete(120, 10.8, seed=21); CONF_C = Confete(60, 13.2, seed=5)
for cf in (CONF_A, CONF_B, CONF_C): cf.p = [(x, y, vx, vy, tam * 0.72, prop, a0, va, bal, cor) for (x, y, vx, vy, tam, prop, a0, va, bal, cor) in cf.p]

def batida(t):          # pulsinho de zoom em cada batida
    f = ((t - BAT0) / BATP) % 1.0
    return 1.0   # sem pulso: o Paulo achou que a imagem ficou tremendo (19/12)
def nitidez(fr): return cv2.addWeighted(fr, 1.18, cv2.GaussianBlur(fr, (0, 0), 2.0), -0.18, 0)

def cena1(t):           # foto de frente, carro inteiro, chave para cima
    k = t / CORTES[1]; fr = vista(Ap, 0.5, 0.52, 1.0 + 0.05 * k)
    entra(fr, S["laco"], 560, 230, t, 0.3, d=0.45, rot=-2)
    return fr
def cena2(t):           # video: os dois chegando ao lado do carro
    k = (t - CORTES[1]) / (CORTES[2] - CORTES[1]); fr = vista(video_peq(6 + (t - CORTES[1]) * FPS), 0.46, 0.5, 1.03 + 0.04 * k)
    entra(fr, S["presentao"], 660, 250, t, CORTES[1] + 0.25, rot=-2)
    return fr
def perto(f, t, z0=2.15, dz=0.0):   # close dos dois comemorando, centralizado neles
    fr = nitidez(janela(quadro_lento(f), -0.01, 0.292, 1 / (z0 * batida(t))))
    return fr
def cena3(t):           # video: bracos para cima, de perto
    fr = perto(round(74 + (t - CORTES[2]) * FPS), t)
    entra(fr, S["dapamela"], 540, 250, t, CORTES[2] + 0.2, rot=-2)
    CONF_A.desenha(fr, t, fim=CORTES[3] + 0.3, livre=(470, 760, 330, 210))
    return fr
def cena4(t):           # foto de lado, carro inteiro
    k = (t - CORTES[3]) / (CORTES[4] - CORTES[3]); fr = vista(Bp, 0.5, 0.5, 1.0 + 0.05 * k)
    entra(fr, S["chave"], 600, 250, t, CORTES[3] + 0.2, rot=2)
    return fr
def cena5(t):           # foto dos dois com o joinha
    k = (t - CORTES[4]) / (CORTES[5] - CORTES[4]); fr = vista(Cp, 0.5, 0.5, 1.05 - 0.05 * k)
    entra(fr, S["beto"], 590, 300, t, CORTES[4] + 0.2, rot=-2)
    return fr
def cena6(t):           # replay em camera lenta da comemoracao
    fr = perto(78 + (t - CORTES[5]) * FPS * 0.5, t, z0=2.05)
    entra(fr, S["parabens"], 540, 250, t, CORTES[5] + 0.2, d=0.5)
    CONF_B.desenha(fr, t, livre=(480, 780, 330, 210))
    return fr

def cartao_final():
    im = Image.new("RGB", (W, H), CLARO)
    f = Image.fromarray(cv2.cvtColor(A, cv2.COLOR_BGR2RGB)).crop((0, 560, 1449, 2110)).resize((940, 1006), Image.LANCZOS)   # foto inteira: os dois e o carro todo
    mask = Image.new("L", f.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, f.width, f.height), 52, fill=255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((70, 200, 1010, 1206), 52, fill=(15, 23, 42, 80))
    im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(26))); im.paste(f, (70, 180), mask)
    d = ImageDraw.Draw(im)
    def centro(txt, fnt, y, cor): w = d.textlength(txt, font=fnt); d.text(((W - w) / 2, y), txt, font=fnt, fill=cor)
    centro("Parabéns, Pamela!", fonte("InterDisplay-SemiBold", 78), 1262, NAVY)
    d.rounded_rectangle((W / 2 - 40, 1372, W / 2 + 40, 1377), 3, fill=AZUL)
    centro("Muitos quilômetros de alegria", fonte("Inter-Light", 46), 1404, (51, 65, 85))
    centro("pra você e pro paizão Cidão", fonte("Inter-Light", 46), 1464, (51, 65, 85))
    lg = Image.open(MARCA + "logo_escuro.png").convert("RGBA"); lg = lg.resize((300, int(300 * lg.height / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, ((W - lg.width) // 2, 1548))
    return cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2BGR)
FINAL = cartao_final()
def cena7(t):
    k = suave((t - CORTES[6]) / 0.7); fr = FINAL
    if k < 1: fr = vista(FINAL, 0.5, 0.5, 1.06 - 0.06 * k)
    else: fr = FINAL.copy()
    CONF_C.desenha(fr, t)
    return fr

FNS = [cena1, cena2, cena3, cena4, cena5, cena6, cena7]
TR = 0.27
def quadro(t):
    idx = max(i for i, t0 in enumerate(CORTES) if t >= t0 - 1e-6); t0 = CORTES[idx]
    fr = FNS[idx](t)
    if idx > 0 and t < t0 + TR:                     # troca de cena: fusao curta e suave, sem tranco
        k = suave((t - t0) / TR); ant = FNS[idx - 1](t)
        fr = cv2.addWeighted(ant, 1 - k, fr, k, 0)
    if idx < 6: cola(fr, S["marca"], 905, 1795, alfa=0.92)
    return fr

if __name__ == "__main__":
    if sys.argv[1] == "--quadros":
        for a in sys.argv[2:]: cv2.imwrite("q_%s.jpg" % a, quadro(float(a)), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)): p.stdin.write(quadro(i / FPS).tobytes())
        p.stdin.close(); p.wait()
