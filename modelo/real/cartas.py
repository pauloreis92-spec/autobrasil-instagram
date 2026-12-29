"""Reel ESCOLHE UMA CARTA (guardião 29/12/2026, para 01/01/2027): 3 cartas viradas com o verso azul e número;
a pessoa guarda um número; cada carta gira no eixo vertical (flip) e revela a foto REAL do carro do estoque,
depois a carta cresce até a tela cheia (a foto é 9:16, carro inteiro, sem corte) com a "previsão" para 2027.
Fim: as 3 cartas lado a lado e a pergunta; tela final clara + vinheta. Sem preço.
Uso: python3 cartas.py SAIDA.mp4 [stills.jpg]"""
import subprocess, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u

# (foto 9:16, caixas de placa/carro do fundo a borrar, título, previsão linha 1, linha 2)
CARTAS = [("fotos/brutas/strada11/IMG_4004.jpg", [(1330, 1200, 1449, 1340)], "Fiat Strada Adventure 2011", "2027 de aventura.", "Estrada de chão e caçamba cheia."),
          ("fotos/brutas/polo20/IMG_4053.jpg", [(800, 1020, 1040, 1140), (1230, 1120, 1380, 1215)], "VW Polo 2020", "2027 de família.", "Lugar pra todo mundo no passeio."),
          ("fotos/estoque/ka12.jpg", [(1000, 1100, 1449, 1330)], "Ford Ka 2012", "2027 de estreia.", "O primeiro carro a gente nunca esquece.")]
TRILHA = REPO + "trilhas/trilha3_premium_eletronica.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_A_voa_com_a_gente.mp3"

def prep(f, boxes):
    im = Image.open(REPO + f).convert("RGB")
    if boxes:
        bl = im.filter(ImageFilter.GaussianBlur(14)); m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
        for b in boxes: dm.rounded_rectangle(b, 30, fill=255)
        im = Image.composite(bl, im, m.filter(ImageFilter.GaussianBlur(20)))
    return im.resize((W, H), Image.LANCZOS)
FOTOS = [prep(c[0], c[1]) for c in CARTAS]
FUNDO = Image.blend(FOTOS[0].filter(ImageFilter.GaussianBlur(34)), Image.new("RGB", (W, H), (6, 12, 30)), 0.62)
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((130, 130))

CW, CH = 300, 533
def verso(n):
    c = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, CW - 1, CH - 1], 26, fill=(23, 46, 110), outline=(191, 219, 254), width=3)
    d.rounded_rectangle([16, 16, CW - 17, CH - 17], 18, outline=(96, 140, 230), width=1)
    for k in range(-CH, CW, 34): d.line([k, 0, k + CH, CH], fill=(30, 58, 135), width=2)
    d.rounded_rectangle([16, 16, CW - 17, CH - 17], 18, outline=(96, 140, 230), width=1)
    d.ellipse([CW // 2 - 82, CH // 2 - 82, CW // 2 + 82, CH // 2 + 82], fill=(15, 30, 75), outline=(191, 219, 254), width=2)
    d.text((CW // 2, CH // 2), str(n), font=font("Thin", 120), fill=(255, 255, 255), anchor="mm")
    d.text((CW // 2, CH - 60), "2  0  2  7", font=font("Light", 24), fill=(191, 219, 254), anchor="mm")
    return c
def frente(k, w=CW, h=CH):
    c = FOTOS[k].resize((w, h), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], max(4, int(26 * w / CW)), fill=255)
    c.putalpha(m); return c
VERSOS = [verso(n + 1) for n in range(3)]
FRENTES = [frente(k) for k in range(3)]
POS = [(60, 780), (390, 780), (720, 780)]

def cola(fr, card, cx, cy, sx=1.0, s=1.0, rot=0):
    w = max(2, int(CW * s * abs(sx))); h = int(CH * s)
    c = card.resize((w, h), Image.BILINEAR)
    if rot: c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", (c.width + 60, c.height + 60), (0, 0, 0, 0))
    a = c.split()[3].point(lambda v: int(v * 0.45)); blk = Image.new("RGBA", c.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh.paste(blk, (30, 42), blk); sh = sh.filter(ImageFilter.GaussianBlur(14))
    fr.paste(sh, (int(cx - c.width / 2 - 30), int(cy - c.height / 2 - 30)), sh)
    fr.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)

def textos(fr, linhas, a, y0):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    y = y0 + int(26 * (1 - a))
    for t, f, col in linhas:
        d.text((W // 2, y), t, font=f, fill=col + (int(255 * a),), anchor="ma"); y += f.size + 22
    fr.paste(o, (0, 0), o)

T_HOOK, T_PICK = 2.6, 2.4            # gancho, "guardou?"
SEG = 4.4                            # por carta: flip 0.7, cresce 0.7, tela cheia 2.4, volta 0.6
T_C0 = T_HOOK + T_PICK               # 5.0
T_FIM = T_C0 + 3 * SEG               # 18.2
T_END = T_FIM + 2.6                  # 20.8
T_TOT = T_END + 5.2

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(["Que 2027 seja de estrada boa!", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]):
    f = font("SemiBold", 58) if k == 0 else (font("SemiBold", 54) if k == 2 else font("Light", 44))
    c = (15, 23, 42) if k == 0 else ((37, 99, 235) if k == 2 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def centro(i): return POS[i][0] + CW / 2, POS[i][1] + CH / 2

def frame(t):
    fr = FUNDO.copy()
    if t < T_C0:
        for i in range(3):
            a = ease((t - 0.15 * i) / 0.6)
            cx, cy = centro(i)
            bob = 10 * math.sin(2 * math.pi * (t * 0.7 + i * 0.33)) if t > 0.8 else 0
            cola(fr, VERSOS[i], cx, cy + 300 * (1 - a) + bob, s=0.9 + 0.1 * a, rot=(i - 1) * -4 * (1 - a))
        if t < T_HOOK:
            a = ease((t - 0.2) / 0.5)
            textos(fr, [("PRIMEIRO DIA DO ANO", font("Medium", 28), (147, 197, 253)),
                        ("Escolhe uma carta.", font("SemiBold", 78), (255, 255, 255)),
                        ("Ela diz como vai ser o seu 2027.", font("Light", 44), (226, 232, 240))], a, 360)
        else:
            u = t - T_HOOK; a = ease(u / 0.4)
            textos(fr, [("Guardou o número?", font("SemiBold", 78), (255, 255, 255)),
                        ("Agora a gente vira.", font("Light", 44), (226, 232, 240))], a, 420)
            n = 3 - int(u / 0.8)
            if n > 0: textos(fr, [(str(n), font("Thin", 150), (191, 219, 254))], 1 - (u % 0.8) / 0.8 * 0.6, 1440)
    elif t < T_FIM:
        k = int((t - T_C0) // SEG); u = t - T_C0 - k * SEG
        for i in range(3):     # cartas de fundo
            if i == k: continue
            cx, cy = centro(i)
            card = FRENTES[i] if i < k else VERSOS[i]
            cola(fr, card, cx, cy, s=0.92)
        cx, cy = centro(k)
        if u < 0.7:            # flip
            p = ease(u / 0.7); sx = math.cos(math.pi * p)
            cola(fr, VERSOS[k] if sx > 0 else FRENTES[k], cx, cy - 40 * math.sin(math.pi * p), sx=sx, s=1 + 0.08 * math.sin(math.pi * p))
        elif u < SEG - 0.6:
            g = ease((u - 0.7) / 0.7)
            s = lerp(1, H / CH, g); x = lerp(cx, W / 2, g); yy = lerp(cy, H / 2, g)
            z = 1 + 0.04 * max(0, u - 1.4) / 2.4
            if g >= 1:
                im = FOTOS[k]; cw, ch = int(W / z), int(H / z)
                fr = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
            else:
                w, h = int(CW * s), int(CH * s)
                c = frente(k, w, h); fr.paste(c, (int(x - w / 2), int(yy - h / 2)), c)
            a = ease((u - 1.5) / 0.4) * (1 - ease((u - SEG + 0.85) / 0.25))
            if a > 0:
                o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(o)
                for yy2 in range(1480, H): dd.line([0, yy2, W, yy2], fill=(5, 8, 16, int(225 * a * ((yy2 - 1480) / (H - 1480)) ** 1.1)))
                for yy2 in range(0, 420): dd.line([0, yy2, W, yy2], fill=(5, 8, 16, int(170 * a * (1 - yy2 / 420) ** 1.3)))
                dd.text((84, 150), f"CARTA {k + 1}", font=font("Medium", 28), fill=(147, 197, 253, int(255 * a)), anchor="lm")
                dy = int(18 * (1 - a))
                dd.text((84, 1640 + dy), CARTAS[k][3], font=font("SemiBold", 66), fill=(255, 255, 255, int(255 * a)))
                dd.text((84, 1728 + dy), CARTAS[k][4], font=font("Light", 40), fill=(226, 232, 240, int(255 * a)))
                dd.text((84, 1790 + dy), CARTAS[k][2] + " · aqui na loja", font=font("Medium", 28), fill=(191, 219, 254, int(255 * a)))
                fr.paste(o, (0, 0), o)
        else:                  # volta para a mesa
            g = 1 - ease((u - SEG + 0.6) / 0.6)
            s = lerp(1, H / CH, g); x = lerp(cx, W / 2, g); yy = lerp(cy, H / 2, g)
            w, h = int(CW * s), int(CH * s); c = frente(k, w, h); fr.paste(c, (int(x - w / 2), int(yy - h / 2)), c)
    else:
        u = t - T_FIM
        for i in range(3):
            cx, cy = centro(i); cola(fr, FRENTES[i], cx, cy, s=0.92 + 0.05 * ease(u / 0.5))
        a = ease(u / 0.5)
        textos(fr, [("Qual número saiu", font("Light", 70), (255, 255, 255)),
                    ("pra você?", font("SemiBold", 78), (191, 219, 254)),
                    ("Vota na enquete e comenta.", font("Light", 42), (226, 232, 240))], a, 360)
        if t >= T_END - 0.3: fr = Image.blend(fr, FIM, ease((t - T_END + 0.3) / 0.5))
    if t < T_END - 0.3: fr.paste(LOGO, (W - 200, 110), LOGO)
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [1.5, 4.0, 5.35, 7.5, 11.9, 16.3, 17.8, 19.5, 23.0]; sh = Image.new("RGB", (270 * len(ts), 480))
        for k, t in enumerate(ts): sh.paste(frame(t).resize((270, 480)), (k * 270, 0))
        sh.save(sys.argv[2]); sys.exit()
    tmp = out + ".v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(T_TOT * FPS)): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait()
    fo = T_END + 0.2
    af = (f"[1:a]atrim=0:{fo + 1},afade=t=out:st={fo - 0.3}:d=1.3,volume=0.8[m];"
          f"[2:a]adelay={int(T_END * 1000)}|{int(T_END * 1000)},volume='if(lt(t,{T_END}),0.35,min(1,0.35+0.65*(t-{T_END})/2.5))':eval=frame[v];"
          f"[m][v]amix=inputs=2:normalize=0,atrim=0:{T_TOT}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", TRILHA, "-i", VINHETA, "-filter_complex", af,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    os.remove(tmp)
