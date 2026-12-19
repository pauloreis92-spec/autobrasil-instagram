#!/usr/bin/env python3
# Entrega Pamela e Beto (19/12/2026) - estilo "presentao": zoom-soco, congelada com confete, etiquetas com seta.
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
def foto(n):
    im = cv2.imread(n + ".jpg")
    if n == "B":  # placa do carro vizinho
        x0, y0, x1, y1 = 1370, 1375, 1449, 1450
        im[y0:y1, x0:x1] = cv2.GaussianBlur(im[y0:y1, x0:x1], (0, 0), 14)
    return cv2.convertScaleAbs(im, alpha=1.03, beta=5)
A, B, C = foto("A"), foto("B"), foto("C")
def quadro_video(i): return cv2.imread("fr/%03d.jpg" % max(1, min(196, i + 1)))

def vista(src, cx, cy, z):
    sh, sw = src.shape[:2]
    cw, ch = sw / z, sh / z
    x0 = min(max(cx * sw - cw / 2, 0), sw - cw); y0 = min(max(cy * sh - ch / 2, 0), sh - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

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

# textos
S = {}
S["olha"] = pm(empilha(sombra_texto("olha o tamanho", fonte("Inter-Medium", 62)), sombra_texto("DESSE LAÇO", fonte("InterDisplay-ExtraBold", 132)), gap=-22))
S["presentao"] = pm(pilula("é presentão...", fonte("Inter-Medium", 54)))
S["edapamela"] = pm(empilha(sombra_texto("e é todinho da", fonte("Inter-Medium", 60)), sombra_texto("PAMELA!", fonte("InterDisplay-Black", 164)), gap=-14))
S["chave"] = pm(pilula("chave na mão", fonte("Inter-SemiBold", 52), fundo=AZUL, cor=(255, 255, 255)))
S["sorriso"] = pm(pilula("sorriso no rosto", fonte("Inter-SemiBold", 52)))
S["pamela"] = pm(empilha(pilula("Pamela", fonte("InterDisplay-Bold", 66), fundo=AZUL, cor=(255, 255, 255)), sombra_texto("a dona da chave", fonte("Inter-Medium", 42)), gap=-46))
S["beto"] = pm(empilha(pilula("Beto", fonte("InterDisplay-Bold", 66)), sombra_texto("o paizão, só no orgulho", fonte("Inter-Medium", 40)), gap=-46))
S["parabens"] = pm(empilha(sombra_texto("PARABÉNS!", fonte("InterDisplay-Black", 150)), sombra_texto("Pamela e Beto", fonte("Inter-Medium", 70)), gap=-8))
_lg = Image.open(MARCA + "logo.png").convert("RGBA"); _lg = _lg.resize((250, int(250 * _lg.height / _lg.width)), Image.LANCZOS)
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

CONF1 = Confete(150, 4.9, origem=(420, 1480), seed=3)
CONF2 = Confete(90, 5.0, seed=11)
CONF3 = Confete(120, 11.0, seed=21)
CONF4 = Confete(70, 13.3, seed=5)

# ---------- cenas ----------
T1, T2, T3, T4, T5 = 0.0, 2.5, 8.3, 11.0, 13.3     # inicio de cada cena
CONG_I, CONG_F, QC = 4.9, 6.15, 80                  # congelada no quadro 80 (bracos para cima)
SETA_P, SETA_B = seta([(470, 640), (330, 700), (300, 800)]), seta([(590, 850), (510, 925), (425, 905)])
SP, SB = pm(SETA_P[0]), pm(SETA_B[0])

def cena1(t):
    z = 1.0 + 0.30 * suave((t - 1.05) / 1.3)
    fr = vista(A, 0.36 + 0.02 * suave((t - 1.05) / 1.3), 0.50, z)
    entra(fr, S["olha"], 560, 250, t, 0.25, d=0.42)
    return fr

def cena2(t):
    if t < CONG_I:                                  # chegando: 2.5 -> 4.9 = quadros 8 -> 80
        i = int(8 + (t - T2) * FPS); z = 1.0 + 0.06 * (t - T2) / 2.4; fr = vista(quadro_video(i), 0.30, 0.50, z)
        entra(fr, S["presentao"], 640, 330, t, 2.75, t1=CONG_I, rot=-3)
    elif t < CONG_F:                                # congelada com soco de zoom
        k = (t - CONG_I); z = 1.06 + 0.52 * pulo(k / 0.30) + 0.03 * k
        fr = vista(quadro_video(QC), 0.19, 0.505, z)
        if k < 0.10: fr = cv2.addWeighted(fr, 1 - 0.55 * (1 - k / 0.10), np.full_like(fr, 255), 0.55 * (1 - k / 0.10), 0)
        entra(fr, S["edapamela"], 540, 300, t, CONG_I + 0.05, d=0.40, rot=-2)
    else:                                           # segue a comemoracao: quadros 80 -> 144
        i = int(QC + (t - CONG_F) * FPS); k = suave((t - CONG_F) / 0.55); z = 1.61 - 0.49 * k
        fr = vista(quadro_video(i), 0.19 + 0.10 * k, 0.505, z)
        if t < CONG_F + 0.25: cola(fr, S["edapamela"], 540, 300, alfa=cl((CONG_F + 0.25 - t) / 0.25), rot=-2)
        entra(fr, S["chave"], 690, 300, t, 6.45, rot=-4)
        entra(fr, S["sorriso"], 720, 410, t, 7.15, rot=3)
    lv = (385, 740, 270, 170) if t < CONG_F + 0.3 else None
    CONF1.desenha(fr, t, fim=8.4, livre=lv); CONF2.desenha(fr, t, fim=8.4, livre=lv)
    return fr

def cena3(t):
    k = (t - T3) / (T4 - T3); fr = vista(C, 0.34, 0.50 + 0.01 * k, 1.10 + 0.07 * k)
    # setas e etiquetas acompanham de leve o zoom
    for st, sp, (ox, oy), t0 in ((S["beto"], SB, SETA_B[1], 8.75), (S["pamela"], SP, SETA_P[1], 9.75)):
        pass
    entra(fr, S["beto"], 780, 760, t, 8.75, rot=2)
    if t >= 8.95: cola(fr, SB, SETA_B[1][0] + SB[1].shape[1] / 2, SETA_B[1][1] + SB[1].shape[0] / 2, alfa=cl((t - 8.95) / 0.15))
    entra(fr, S["pamela"], 590, 540, t, 9.75, rot=-3)
    if t >= 9.95: cola(fr, SP, SETA_P[1][0] + SP[1].shape[1] / 2, SETA_P[1][1] + SP[1].shape[0] / 2, alfa=cl((t - 9.95) / 0.15))
    return fr

def cena4(t):
    k = (t - T4) / (T5 - T4); fr = vista(B, 0.40, 0.50, 1.0 + 0.10 * suave(k))
    entra(fr, S["parabens"], 540, 290, t, T4 + 0.15, d=0.45)
    CONF3.desenha(fr, t)
    return fr

def cartao_final():
    im = Image.new("RGB", (W, H), CLARO)
    # foto em cartao arredondado (pai e filha com o carro)
    f = Image.fromarray(cv2.cvtColor(vista(C, 0.40, 0.50, 1.32), cv2.COLOR_BGR2RGB)).crop((60, 300, 1020, 1320))
    mask = Image.new("L", f.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, f.width, f.height), 56, fill=255)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 170, 1020, 1190), 56, fill=(15, 23, 42, 70))
    im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(26))); im.paste(f, (60, 150), mask)
    d = ImageDraw.Draw(im)
    def centro(txt, fnt, y, cor): w = d.textlength(txt, font=fnt); d.text(((W - w) / 2, y), txt, font=fnt, fill=cor)
    centro("Parabéns, Pamela!", fonte("InterDisplay-Bold", 92), 1238, NAVY)
    d.rounded_rectangle((W / 2 - 46, 1362, W / 2 + 46, 1368), 3, fill=AZUL)
    centro("Muitos quilômetros de alegria", fonte("Inter-Light", 52), 1392, (51, 65, 85))
    centro("pra você e pro paizão Beto", fonte("Inter-Light", 52), 1458, (51, 65, 85))
    lg = Image.open(MARCA + "logo_escuro.png").convert("RGBA"); lg = lg.resize((330, int(330 * lg.height / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, ((W - lg.width) // 2, 1540))
    return cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2BGR)
FINAL = cartao_final()

def cena5(t):
    fr = FINAL.copy(); CONF4.desenha(fr, t, fim=DUR + 2)
    return fr

CENAS = [(T1, cena1), (T2, cena2), (T3, cena3), (T4, cena4), (T5, cena5)]
TR = 0.30

def quadro(t):
    idx = max(i for i, (t0, _) in enumerate(CENAS) if t >= t0); t0, fn = CENAS[idx]
    fr = fn(t)
    if idx > 0 and t < t0 + TR:                     # empurrao lateral rapido vindo da direita
        k = suave((t - t0) / TR); ant = CENAS[idx - 1][1](t0 - 1 / FPS); dx = int(W * k)
        out = np.empty_like(fr);
        if dx < W: out[:, :W - dx] = ant[:, dx:]
        if dx > 0: out[:, W - dx:] = fr[:, :dx]
        b = int(1 + 60 * math.sin(math.pi * k)); fr = cv2.blur(out, (b, 1)) if b > 2 else out
    if t < T5 - 0.02: cola(fr, S["marca"], 540, 1700, alfa=0.9)
    return fr

if __name__ == "__main__":
    if sys.argv[1] == "--quadros":
        for a in sys.argv[2:]: cv2.imwrite("q_%s.jpg" % a, quadro(float(a)), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)): p.stdin.write(quadro(i / FPS).tobytes())
        p.stdin.close(); p.wait()
