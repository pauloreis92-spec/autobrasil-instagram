"""Reel LINHA DO TEMPO com HODÔMETRO (guardião 01/01/2027, para 03/01): o ano gira como os números de um hodômetro
(dígitos rolando na vertical) no ALTO da tela, trilho com marcos embaixo que desliza até o ano atual, fotos reais
do carro ao fundo com zoom-out lento (as épocas antigas em fundo desfocado, o carro do estoque nítido no fim).
Tela final clara + vinheta. Uso: python3 linha_tempo.py SAIDA.mp4 [stills]. Sem preço."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
NV = (15, 23, 42); BL = (37, 99, 235); WH = (255, 255, 255); AZ = (191, 219, 254)
# (ano, linha 1, linha 2, foto, desfocar?, placas)
SEQ = [(1975, "Nasce o Polo,", "na Alemanha.", "fotos/brutas/polo20/IMG_4056.jpg", True, []),
       (2002, "O Polo passa a ser", "fabricado no Brasil.", "fotos/brutas/polo20/IMG_4053.jpg", True, []),
       (2017, "Chega a geração atual,", "mais espaço e tecnologia.", "fotos/brutas/polo20/IMG_4057.jpg", False, []),
       (2020, "E este aqui: Polo 1.0 2020,", "esperando você na loja.", "fotos/brutas/polo20/IMG_4054.jpg", False, [])]
TITULO = ("Da Alemanha", "até Lages.")
TRILHA = REPO + "trilhas/trilha2_brasil_leve.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_A_voa_com_a_gente.mp3"
FIM_LINHAS = ["Polo 1.0 2020", "Vem conhecer de perto", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]
T0, SEG, ROLL = 2.0, 4.2, 1.1
T_END = T0 + SEG * len(SEQ) + 0.6
T_TOT = T_END + 5.3

def prep(f, desf, boxes):
    im = Image.open(REPO + f).convert("RGB")
    r = max(W / im.width, H / im.height) * 1.12
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    if desf: im = Image.blend(im.filter(ImageFilter.GaussianBlur(22)), Image.new("RGB", im.size, (5, 8, 16)), 0.35)
    return im
IMS = [prep(s[3], s[4], s[5]) for s in SEQ]
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((130, 130))

def quadro(im, u):
    z = 1.12 - 0.12 * ease(u)
    cw, ch = int(W * z / 1.12 * 1.12), int(H * z / 1.12 * 1.12)
    cw, ch = int(im.width / 1.12 * z), int(im.height / 1.12 * z)
    cw, ch = min(cw, im.width), min(ch, im.height)
    x, y = (im.width - cw) // 2, (im.height - ch) // 2
    return im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

def sombra(fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(0, 760): d.line([0, y, W, y], fill=(5, 8, 16, int(200 * (1 - y / 760) ** 1.2)))
    for y in range(1520, H): d.line([0, y, W, y], fill=(5, 8, 16, int(230 * ((y - 1520) / (H - 1520)) ** 1.1)))
    fr.paste(o, (0, 0), o)

FD = font("Thin", 230); DW, DH = 140, 250
def hodometro(o, ano_de, ano_para, p, y0=150):
    """4 janelas de dígitos; cada dígito rola do valor antigo ao novo (dígitos da direita giram mais)."""
    d = ImageDraw.Draw(o); x0 = (W - 4 * DW - 3 * 14) // 2
    a, b = f"{ano_de:04d}", f"{ano_para:04d}"
    for i in range(4):
        x = x0 + i * (DW + 14)
        d.rounded_rectangle([x, y0, x + DW, y0 + DH], 18, fill=(8, 12, 24, 170), outline=(255, 255, 255, 60), width=2)
        da, db = int(a[i]), int(b[i])
        passos = (db - da) % 10 + (10 if i == 3 and a != b else 0) * (1 if i == 3 else 0)
        pos = da + passos * ease(min(1, max(0, p * (1 + 0.15 * (3 - i)) - 0.15 * (3 - i))))
        cel = Image.new("RGBA", (DW, DH), (0, 0, 0, 0)); cd = ImageDraw.Draw(cel)
        base = int(pos); fr_ = pos - base
        for k in (0, 1):
            dig = (base + k) % 10; yy = DH // 2 - int((fr_ - k) * DH * -1) if False else DH // 2 + int((k - fr_) * DH)
            cd.text((DW // 2, yy), str(dig), font=FD, fill=(255, 255, 255, 245), anchor="mm")
        o.paste(cel, (x, y0), cel)
    d.line([x0 - 10, y0 + DH // 2, x0 + 4 * DW + 52, y0 + DH // 2], fill=(255, 255, 255, 25), width=2)

def trilho(o, pos, a):
    """pos = índice fracionário do marco atual; o trilho desliza para o marco ficar no centro."""
    d = ImageDraw.Draw(o); esp = 380; y = 1700
    d.line([0, y, W, y], fill=(255, 255, 255, int(120 * a)), width=3)
    for i, s in enumerate(SEQ):
        x = W // 2 + int((i - pos) * esp)
        if -100 < x < W + 100:
            at = max(0, 1 - abs(i - pos))
            r = 10 + int(8 * at)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(AZ if at > 0.5 else WH) + (int(255 * a),))
            d.text((x, y + 38), str(s[0]), font=font("SemiBold" if at > 0.5 else "Light", 40), fill=(255, 255, 255, int(255 * a * (0.5 + 0.5 * at))), anchor="ma")

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = font("SemiBold", 62) if k == 0 else (font("SemiBold", 54) if k == 3 else font("Light", 44))
    c = NV if k == 0 else (BL if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def frame(t):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(o)
    if t < T0:
        fr = quadro(IMS[0], 0); sombra(fr)
        a = ease((t - 0.05) / 0.45)
        hodometro(o, 0, 0, 0)
        dd.text((84, 760 + int(30 * (1 - a))), TITULO[0], font=font("Light", 96), fill=(255, 255, 255, int(255 * a)))
        dd.text((84, 870 + int(30 * (1 - a))), TITULO[1], font=font("ExtraBold", 96), fill=AZ + (int(255 * a),))
        b = ease((t - 0.6) / 0.4)
        dd.text((84, 1010), "A história do Polo em 15 segundos.", font=font("Light", 44), fill=(226, 232, 240, int(255 * b)))
        trilho(o, -0.6, b)
    elif t < T_END:
        tt = min(t - T0, SEG * len(SEQ) - 0.01); k = int(tt // SEG); u = tt - k * SEG
        fr = quadro(IMS[k], u / SEG)
        if u < 0.5 and k > 0:
            prev = quadro(IMS[k - 1], 1); fr = Image.blend(prev, fr, ease(u / 0.5))
        sombra(fr)
        de = SEQ[k - 1][0] if k > 0 else 0
        hodometro(o, de, SEQ[k][0], u / ROLL)
        a = ease((u - ROLL + 0.1) / 0.4) * (1 - ease((u - SEG + 0.3) / 0.3) if k < len(SEQ) - 1 else 1)
        dd.rounded_rectangle([110, 450 + int(20 * (1 - a)), W - 110, 620 + int(20 * (1 - a))], 30, fill=(8, 12, 24, int(150 * a)))
        dd.text((W // 2, 470 + int(20 * (1 - a))), SEQ[k][1], font=font("Light", 52), fill=(255, 255, 255, int(255 * a)), anchor="ma")
        dd.text((W // 2, 540 + int(20 * (1 - a))), SEQ[k][2], font=font("SemiBold", 52), fill=AZ + (int(255 * a),), anchor="ma")
        pos = (k - 1) + ease(min(1, u / ROLL)) if k > 0 else -0.6 + 0.6 * ease(min(1, u / ROLL))
        trilho(o, pos, 1)
        if k == len(SEQ) - 1:
            c = ease((u - 2.0) / 0.5)
            dd.text((W // 2, 1590), "Fonte: Volkswagen", font=font("Light", 28), fill=(226, 232, 240, int(200 * c)), anchor="ma")
    else:
        fr = FIM.copy()
    fr.paste(o, (0, 0), o)
    if T_END - 0.5 <= t < T_END: fr = Image.blend(fr, FIM, ease((t - T_END + 0.5) / 0.5))
    if t < T_END - 0.5: fr.paste(LOGO, (W - 190, 30), LOGO)
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [1.5, 2.6, 4.5, 6.9, 8.8, 11.2, 13.5, 16.5, 19.0]; sh = Image.new("RGB", (270 * len(ts), 480))
        for k, t in enumerate(ts): sh.paste(frame(t).resize((270, 480)), (k * 270, 0))
        sh.save(out); sys.exit()
    tmp = out + ".v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(T_TOT * FPS)): p.stdin.write(frame(n / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    fo = T_END + 0.2
    af = (f"[1:a]atrim=0:{fo + 1},afade=t=out:st={fo - 0.3}:d=1.3,volume=0.8[m];"
          f"[2:a]adelay={int(T_END * 1000)}|{int(T_END * 1000)},volume='if(lt(t,{T_END}),0.35,min(1,0.35+0.65*(t-{T_END})/2.5))':eval=frame[v];"
          f"[m][v]amix=inputs=2:normalize=0,atrim=0:{T_TOT}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", TRILHA, "-i", VINHETA, "-filter_complex", af,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    os.remove(tmp)
