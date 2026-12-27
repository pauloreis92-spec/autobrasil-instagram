"""Reel DUELO "cortina" (27/12/2026): duas fotos verticais reais tiradas no MESMO ponto da loja;
uma linha branca desliza pela tela e troca um carro pelo outro (parece transformação),
cada carro ganha seu momento com etiquetas, depois a linha para no meio (metade de cada) com selo VS
e a pergunta. Tela final clara com logo_escuro + vinheta do jingle.
Uso: python3 cortina.py SAIDA.mp4 [stills]. Preço só conferido no site no dia (aqui: sem preço)."""
import subprocess, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

# (foto vertical, letra, nome, etiquetas)
A = ("fotos/estoque/strada11.jpg", "A", "Fiat Strada Adventure 2011", ["1.8 16V", "cabine estendida", "caçamba pra tudo"])
B = ("fotos/brutas/polo20/IMG_4054.jpg", "B", "VW Polo 2020", ["1.0 econômico", "5 portas", "78 mil km"])
EYE = "DUELO DE QUARTA"
GANCHO = ("Pra 2027, qual", "combina com você?")
PERGUNTA = ("Picape ou hatch?", "Vota na enquete")
TRILHA = REPO + "trilhas/trilha1_pop_animado.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_A_voa_com_a_gente.mp3"
FIM_LINHAS = ["Os dois estão aqui na loja", "Aceitamos troca e financiamos", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]
T_TOT, T_END = 21.0, 15.4

def base(f):
    im = Image.open(REPO + f).convert("RGB")
    r = max(W / im.width, H / im.height)
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
IA, IB = base(A[0]), base(B[0])
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((140, 140))

def quadro(im, z):
    """zoom lento: z de 0 a 1 -> recorte de 108% a 100% da tela."""
    k = 1.0  # carro da Strada quase encosta na borda: sem zoom para não cortar
    cw, ch = min(int(W * k), im.width), min(int(H * k), im.height)
    x, y = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

def sombra(fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(0, 560):
        d.line([0, y, W, y], fill=(5, 8, 16, int(175 * (1 - y / 560) ** 1.3)))
    for y in range(1380, H):
        d.line([0, y, W, y], fill=(5, 8, 16, int(215 * ((y - 1380) / (H - 1380)) ** 1.2)))
    fr.paste(o, (0, 0), o)

def topo(fr, linhas, a):
    if a <= 0: return
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.line([84, 250, 132, 250], fill=(147, 197, 253, int(255 * a)), width=2)
    d.text((150, 250), "  ".join(EYE), font=font("Regular", 25), fill=(226, 232, 240, int(255 * a)), anchor="lm")
    dy = int(30 * (1 - a))
    d.text((84, 290 + dy), linhas[0], font=font("Light", 70), fill=(255, 255, 255, int(255 * a)))
    d.text((84, 372 + dy), linhas[1], font=font("SemiBold", 70), fill=(191, 219, 254, int(255 * a)))
    fr.paste(o, (0, 0), o)

def etiquetas(fr, car, u):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    a = ease(u / 0.5)
    d.rounded_rectangle([84, 1440, 84 + 88, 1528], 22, fill=(37, 99, 235, int(235 * a)))
    d.text((128, 1484), car[1], font=font("SemiBold", 52), fill=(255, 255, 255, int(255 * a)), anchor="mm")
    d.text((196, 1484), car[2], font=font("Medium", 44), fill=(255, 255, 255, int(255 * a)), anchor="lm")
    x = 84
    for k, t in enumerate(car[3]):
        b = ease((u - 0.5 - 0.45 * k) / 0.4)
        if b <= 0: break
        f = font("Regular", 34); tw = d.textlength(t, font=f)
        y = 1570 + int(24 * (1 - b))
        d.rounded_rectangle([x, y, x + tw + 56, y + 70], 35, fill=(255, 255, 255, int(40 * b)), outline=(255, 255, 255, int(150 * b)), width=2)
        d.text((x + 28, y + 35), t, font=f, fill=(255, 255, 255, int(255 * b)), anchor="lm")
        x += tw + 56 + 14
    fr.paste(o, (0, 0), o)

def cortina(fa, fb, xl):
    """à esquerda da linha xl: fa; à direita: fb; linha branca com brilho."""
    xl = int(max(0, min(W, xl)))
    fr = fb.copy()
    if xl > 0: fr.paste(fa.crop((0, 0, xl, H)), (0, 0))
    if 0 < xl < W:
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for k in range(18, 0, -3): d.rectangle([xl - k, 0, xl + k, H], fill=(255, 255, 255, 10))
        d.rectangle([xl - 3, 0, xl + 3, H], fill=(255, 255, 255, 255))
        fr.paste(o, (0, 0), o)
    return fr

def vs(fr, xl, a):
    if a <= 0: return
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    s = int(140 * (0.6 + 0.4 * ease(a))); c = (int(xl), 680)
    d.ellipse([c[0] - s // 2, c[1] - s // 2, c[0] + s // 2, c[1] + s // 2], fill=(255, 255, 255, int(250 * a)))
    d.text(c, "VS", font=font("SemiBold", int(s * 0.36)), fill=(15, 23, 42, int(255 * a)), anchor="mm")
    for car, cx in ((A, 230), (B, W - 230)):
        d.rounded_rectangle([cx - 46, 1440, cx + 46, 1532], 22, fill=(37, 99, 235, int(235 * a)))
        d.text((cx, 1486), car[1], font=font("SemiBold", 54), fill=(255, 255, 255, int(255 * a)), anchor="mm")
        nm = car[2].replace("Fiat ", "").replace(" Adventure", "").replace("VW ", "")
        d.text((cx, 1570), nm, font=font("Medium", 40), fill=(255, 255, 255, int(255 * a)), anchor="ma")
    fr.paste(o, (0, 0), o)

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = font("SemiBold", 58) if k == 0 else (font("SemiBold", 54) if k == 3 else font("Light", 46))
    c = (15, 23, 42) if k == 0 else ((37, 99, 235) if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def frame(t):
    z = t / T_END
    fa, fb = quadro(IA, z), quadro(IB, z)
    if t < 2.2:            # Polo cheio + gancho
        fr = fb.copy(); sombra(fr); topo(fr, GANCHO, ease((t - 0.3) / 0.6))
    elif t < 3.3:          # cortina revela a Strada (esq -> dir)
        fr = cortina(fa, fb, W * ease((t - 2.2) / 1.1)); sombra(fr); topo(fr, GANCHO, 1 - ease((t - 2.2) / 0.5))
    elif t < 7.2:          # momento Strada
        fr = fa.copy(); sombra(fr); etiquetas(fr, A, t - 3.3)
    elif t < 8.3:          # cortina volta (dir -> esq) revela o Polo
        fr = cortina(fa, fb, W * (1 - ease((t - 7.2) / 1.1))); sombra(fr)
    elif t < 12.2:         # momento Polo
        fr = fb.copy(); sombra(fr); etiquetas(fr, B, t - 8.3)
    else:                  # pergunta: a linha atravessa a tela e volta (cada carro aparece inteiro)
        u = t - 12.2
        xl = W * (1 - math.cos(math.pi * min(u, 3.2) / 1.6)) / 2
        fa2 = quadro(IA, 1); fb2 = quadro(IB, 1)
        fr = cortina(fa2, fb2, xl); sombra(fr)
        vs(fr, min(max(xl, 80), W - 80), ease((u - 0.3) / 0.4)); topo(fr, PERGUNTA, ease((u - 0.2) / 0.5))
        if t >= T_END: fr = Image.blend(fr, FIM, ease((t - T_END) / 0.5))
    if t < T_END: fr.paste(LOGO, (W - 200, 1730), LOGO)
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [1.5, 2.8, 5.5, 7.8, 11.0, 13.0, 13.8, 14.6, 17.0]; sh = Image.new("RGB", (270 * len(ts), 480))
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
