"""Reel CONTAGEM REGRESSIVA 2027 (guardião 28/12/2026, para 31/12): numeral gigante e fino (Inter Thin) que
encolhe de 125% a 100% sobre cada foto real do estoque, flash branco curto na troca, zoom lento centrado no carro,
legenda de uma linha embaixo; no zero, faíscas desenhadas (partículas) e "2027" grande; tela final clara + vinheta.
Uso: python3 contagem.py SAIDA.mp4 [stills]. Sem preço."""
import subprocess, os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

# (foto, numeral, título, frase, caixas de placa a borrar em coordenadas da foto original)
SEQ = [("fotos/brutas/strada11/IMG_4005.jpg", "5", "Fiat Strada Adventure 2011", "Caçamba pronta pros planos de 2027", []),
       ("fotos/brutas/polo20/IMG_4054.jpg", "4", "VW Polo 2020", "Espaço pra família toda no ano novo", []),
       ("fotos/brutas/strada11/IMG_4004.jpg", "3", "Cabine estendida", "A Serra inteira pra rodar em 2027", [(1330, 1200, 1449, 1340)]),
       ("fotos/brutas/strada11/IMG_4011.jpg", "2", "Por dentro da Strada", "Chave na mão, estrada pela frente", []),
       ("fotos/brutas/polo20/IMG_4055.jpg", "1", "Auto Brasil · Lages", "15 anos de história, 3 na Belizário Ramos", [(1040, 1440, 1240, 1570)])]
TRILHA = REPO + "trilhas/trilha5_familia_alegre.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_D_meninas_refrao.mp3"
FIM_LINHAS = ["Feliz 2027!", "Obrigado por estar com a gente", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]
T0, SEG = 1.8, 2.4
T_ZERO = T0 + SEG * len(SEQ)          # 13.8
T_END = T_ZERO + 1.9                  # 15.7
T_TOT = T_END + 5.3

def prep(f, boxes):
    im = Image.open(REPO + f).convert("RGB")
    for b in boxes:
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(16)), b[:2])
    r = max(W / im.width, H / im.height)
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
IMS = [prep(s[0], s[4]) for s in SEQ]
FUNDO = IMS[4].filter(ImageFilter.GaussianBlur(26))
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((140, 140))

def quadro(im, z):
    k = 1 / (1 + 0.05 * z)
    cw, ch = int(im.width * k), int(im.height * k)
    x, y = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

def sombra(fr, topo=620, base=1560):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(0, topo): d.line([0, y, W, y], fill=(5, 8, 16, int(170 * (1 - y / topo) ** 1.4)))
    for y in range(base, H): d.line([0, y, W, y], fill=(5, 8, 16, int(225 * ((y - base) / (H - base)) ** 1.2)))
    fr.paste(o, (0, 0), o)

def eyebrow(d, txt, a, y=150):
    d.line([84, y, 132, y], fill=(147, 197, 253, int(255 * a)), width=2)
    d.text((150, y), "  ".join(txt), font=font("Regular", 25), fill=(226, 232, 240, int(255 * a)), anchor="lm")

def numeral(fr, n, u):
    a = ease(u / 0.35) * (1 - ease((u - SEG + 0.3) / 0.3))
    s = 1.25 - 0.25 * ease(u / 0.6)
    f = font("Thin", int(460 * s))
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    eyebrow(d, "CONTAGEM 2027", a)
    d.text((70, 170), n, font=f, fill=(255, 255, 255, int(235 * a)), anchor="la")
    fr.paste(o, (0, 0), o)

def legenda(fr, t1, t2, u):
    a = ease((u - 0.35) / 0.4) * (1 - ease((u - SEG + 0.25) / 0.25))
    if a <= 0: return
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    dy = int(20 * (1 - a))
    d.text((84, 1712 + dy), t1, font=font("Medium", 30), fill=(191, 219, 254, int(255 * a)))
    d.text((84, 1756 + dy), t2, font=font("Light", 46), fill=(255, 255, 255, int(255 * a)))
    fr.paste(o, (0, 0), o)

def flash(fr, u):
    a = 1 - ease(u / 0.22)
    if a > 0: return Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 0.8 * a)
    return fr

random.seed(2027)
PART = [(random.uniform(0, 2 * math.pi), random.uniform(260, 900), random.uniform(3, 8),
         random.choice([(255, 255, 255), (191, 219, 254), (253, 224, 140), (147, 197, 253)]), random.uniform(0, 0.5)) for _ in range(170)]
def faiscas(fr, u, c=(540, 760)):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for ang, dist, r, col, dl in PART:
        v = (u - dl) / 1.4
        if v <= 0 or v > 1.2: continue
        p = 1 - (1 - min(v, 1)) ** 3
        x = c[0] + math.cos(ang) * dist * p; y = c[1] + math.sin(ang) * dist * p + 120 * v * v
        a = int(255 * max(0, 1 - v / 1.2))
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    o = o.filter(ImageFilter.GaussianBlur(1.2))
    fr.paste(o, (0, 0), o)

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = font("SemiBold", 62) if k == 0 else (font("SemiBold", 54) if k == 3 else font("Light", 44))
    c = (15, 23, 42) if k == 0 else ((37, 99, 235) if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def frame(t):
    if t < T0:   # gancho
        fr = Image.blend(FUNDO, Image.new("RGB", (W, H), (5, 8, 16)), 0.35)
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(o); a = ease((t - 0.1) / 0.5)
        eyebrow(dd, "31 DE DEZEMBRO", a, 700)
        dd.text((84, 750 + int(30 * (1 - a))), "Contagem regressiva", font=font("Light", 80), fill=(255, 255, 255, int(255 * a)))
        dd.text((84, 845 + int(30 * (1 - a))), "pra 2027.", font=font("SemiBold", 80), fill=(191, 219, 254, int(255 * a)))
        b = ease((t - 0.7) / 0.4)
        dd.text((84, 975), "Fica até o zero.", font=font("Light", 42), fill=(226, 232, 240, int(255 * b)))
        fr.paste(o, (0, 0), o)
    elif t < T_ZERO:
        k = int((t - T0) // SEG); u = t - T0 - k * SEG
        s = SEQ[k]
        fr = quadro(IMS[k], u / SEG); sombra(fr)
        numeral(fr, s[1], u); legenda(fr, s[2], s[3], u)
        fr = flash(fr, u)
    else:
        u = t - T_ZERO
        fr = Image.blend(FUNDO, Image.new("RGB", (W, H), (5, 8, 16)), 0.45)
        faiscas(fr, u)
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(o)
        a = ease(u / 0.4); s = 1.15 - 0.15 * ease(u / 0.7)
        dd.text((W // 2, 700), "0", font=font("Thin", int(200 * s)), fill=(191, 219, 254, int(200 * a)), anchor="mm")
        b = ease((u - 0.3) / 0.5)
        dd.text((W // 2, 930), "2027", font=font("SemiBold", int(230 * (1.1 - 0.1 * b))), fill=(255, 255, 255, int(255 * b)), anchor="mm")
        dd.text((W // 2, 1100), "Que venha com estrada boa.", font=font("Light", 50), fill=(226, 232, 240, int(255 * ease((u - 0.7) / 0.5))), anchor="mm")
        fr.paste(o, (0, 0), o)
        fr = flash(fr, u)
        if t >= T_END - 0.2: fr = Image.blend(fr, FIM, ease((t - T_END + 0.2) / 0.5))
    if t < T_END - 0.2: fr.paste(LOGO, (W - 200, 120), LOGO)
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [1.4, 2.5, 4.9, 7.3, 9.7, 12.1, 14.6, 17.0]; sh = Image.new("RGB", (270 * len(ts), 480))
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
