"""Reel DUELO em tela dividida (20/12/2026): duas fotos reais entram por lados opostos,
selo VS, cada carro ganha seu momento (pan lento + ficha), volta a tela dividida com a pergunta,
tela final clara com logo_escuro + vinheta do jingle.
Uso: python3 duelo_split.py SAIDA.mp4 [stills]
Edite CARROS/TEXTOS abaixo (preço só conferido no site no dia)."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

# (foto, placas a borrar [(x0,y0,x1,y1)], letra, nome, ano, ficha, preço)
CARROS = [
    ("fotos/estoque/ka12_h.jpg", [(1088, 148, 1126, 177)], "A", "Ford Ka", "2012", "1.0 · 2 portas", "R$ 21.900"),
    ("fotos/estoque/celta.jpg", [(706, 117, 741, 139)], "B", "Chevrolet Celta LT", "2015", "1.0 · 4 portas", "R$ 34.900"),
]
EYE = "DUELO DE QUARTA"
GANCHO = ("Seu primeiro carro:", "qual dos dois?")
PERGUNTA = ("A ou B?", "Vota na enquete")
TRILHA = REPO + "trilhas/trilha2_brasil_leve.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_A_voa_com_a_gente.mp3"
FIM_LINHAS = ["Os dois estão aqui na loja", "Aceitamos troca e financiamos", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]
# linha do tempo (s)
T_SPLIT, T_A, T_B, T_Q, T_END, T_TOT = 0, 2.6, 7.0, 11.4, 14.6, 21.0

def carregar(f, placas):
    im = Image.open(REPO + f).convert("RGB")
    for b in placas:
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(8)), b)
    return im
fotos = [carregar(c[0], c[1]) for c in CARROS]
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((150, 150))

def cobrir(im, w, h, s=1.0, dx=0.5):
    r = max(w / im.width, h / im.height) * s
    iw, ih = int(im.width * r), int(im.height * r)
    x = int((iw - w) * dx); y = (ih - h) // 2
    return im.resize((iw, ih), Image.BILINEAR).crop((x, y, x + w, y + h))

def fundo(i):
    b = cobrir(fotos[i], W, H).filter(ImageFilter.GaussianBlur(45))
    return Image.blend(b, Image.new("RGB", (W, H), (10, 15, 28)), 0.5)
BGS = [fundo(0), fundo(1)]
HALF = [cobrir(f, W, H // 2) for f in fotos]

def txt(d, xy, t, f, fill=(255, 255, 255), anchor="la"):
    x, y = xy
    d.text((x + 2, y + 3), t, font=f, fill=(0, 0, 0, 140), anchor=anchor)
    d.text((x, y), t, font=f, fill=fill, anchor=anchor)

def selo(fr, a):
    if a <= 0: return
    s = int(150 * (0.6 + 0.4 * ease(a)))
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    c = (W - 150, 975)
    d.ellipse([c[0] - s // 2, c[1] - s // 2, c[0] + s // 2, c[1] + s // 2], fill=(255, 255, 255, int(245 * ease(a))))
    d.text(c, "VS", font=font("SemiBold", int(s * 0.38)), fill=(15, 23, 42, int(255 * ease(a))), anchor="mm")
    fr.paste(o, (0, 0), o)

def faixa(fr, linhas, a):
    if a <= 0: return
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.rectangle([0, 0, W, 330], fill=(8, 12, 24, int(170 * a)))
    d.line([90, 120, 138, 120], fill=(147, 197, 253, int(255 * a)), width=2)
    d.text((156, 120), "  ".join(EYE), font=font("Regular", 26), fill=(226, 232, 240, int(255 * a)), anchor="lm")
    d.text((90, 160), linhas[0], font=font("Light", 64), fill=(255, 255, 255, int(255 * a)))
    d.text((90, 236), linhas[1], font=font("SemiBold", 64), fill=(191, 219, 254, int(255 * a)))
    fr.paste(o, (0, 0), o)
    fr.paste(LOGO, (W - 200, 60), LOGO)

def letra(fr, i, y, a):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    l, n, ano = CARROS[i][2], CARROS[i][3], CARROS[i][4]
    d.rounded_rectangle([60, y, 60 + 90, y + 90], 22, fill=(37, 99, 235, int(235 * a)))
    d.text((105, y + 45), l, font=font("SemiBold", 54), fill=(255, 255, 255, int(255 * a)), anchor="mm")
    d.text((172, y + 45), f"{n} {ano}", font=font("Medium", 46), fill=(255, 255, 255, int(255 * a)), anchor="lm")
    fr.paste(o, (0, 0), o)

CW, CH = 1000, 592  # carro inteiro (foto 1.69:1 sem corte)
CARDS = []
for f in fotos:
    c = f.resize((CW, int(f.height * CW / f.width)), Image.LANCZOS)
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 34, fill=255)
    CARDS.append((c, m))
YC = [300, 1010]  # topo de cada cartão
SPLITBG = Image.blend(cobrir(fotos[0], W, H).filter(ImageFilter.GaussianBlur(50)), Image.new("RGB", (W, H), (10, 15, 28)), 0.62)

def split(t, intro):
    fr = SPLITBG.copy()
    for i in (0, 1):
        p = ease((t - 0.15 * i) / 0.8) if intro else 1
        x = 40 + int((-1 if i == 0 else 1) * W * (1 - p))
        fr.paste(CARDS[i][0], (x, YC[i]), CARDS[i][1])
    a = ease((t - 0.9) / 0.4) if intro else 1
    letra(fr, 0, YC[0] + CARDS[0][0].height + 14, a); letra(fr, 1, YC[1] + CARDS[1][0].height + 14, a)
    selo(fr, ease((t - 0.7) / 0.35) if intro else 1)
    return fr

def solo(i, u, dur):
    fr = BGS[i].copy()
    s = 0.93 + 0.06 * (u / dur)
    w = int(1080 * s); f = fotos[i].resize((w, int(fotos[i].height * w / fotos[i].width)), Image.BILINEAR)
    m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, f.width - 1, f.height - 1], 36, fill=255)
    yin = int(80 * (1 - ease(u / 0.5)))
    fr.paste(f, ((W - w) // 2, 1040 - f.height // 2 + yin), m)
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    a = ease((u - 0.3) / 0.5)
    c = CARROS[i]
    d.rounded_rectangle([90, 300, 90 + 96, 396], 24, fill=(37, 99, 235, int(235 * a)))
    d.text((138, 348), c[2], font=font("SemiBold", 58), fill=(255, 255, 255, int(255 * a)), anchor="mm")
    d.text((90, 1400), c[3], font=font("SemiBold", 84), fill=(255, 255, 255, int(255 * a)))
    d.text((90, 1505), f"{c[4]} · {c[5]}", font=font("Light", 52), fill=(226, 232, 240, int(255 * a)))
    b = ease((u - 0.9) / 0.5)
    d.text((90 + int(40 * (1 - b)), 1600), c[6], font=font("SemiBold", 96), fill=(191, 219, 254, int(255 * b)))
    fr.paste(o, (0, 0), o)
    fr.paste(LOGO, (W - 200, 280), LOGO)
    return fr

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = font("SemiBold", 58) if k == 0 else (font("SemiBold", 54) if k == 3 else font("Light", 46))
    c = (15, 23, 42) if k == 0 else ((37, 99, 235) if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def frame(t):
    if t < T_A:
        fr = split(t, True); faixa(fr, GANCHO, ease((t - 1.1) / 0.5)); return fr
    if t < T_B:
        fr = solo(0, t - T_A, T_B - T_A)
        if T_B - t < 0.3: fr = Image.blend(fr, solo(1, 0, 1), ease(1 - (T_B - t) / 0.3))
        return fr
    if t < T_Q:
        fr = solo(1, t - T_B, T_Q - T_B)
        if T_Q - t < 0.3: fr = Image.blend(fr, split(9, False), ease(1 - (T_Q - t) / 0.3))
        return fr
    fr = split(9, False); faixa(fr, PERGUNTA, 1)
    if t >= T_END: fr = Image.blend(fr, FIM, ease((t - T_END) / 0.5))
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [0.5, 2.0, 4.5, 9.0, 12.5, 17.0]; sh = Image.new("RGB", (270 * 6, 480))
        for k, t in enumerate(ts): sh.paste(frame(t).resize((270, 480)), (k * 270, 0))
        sh.save(out); sys.exit()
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
