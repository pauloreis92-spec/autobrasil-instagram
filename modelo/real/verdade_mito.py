"""Reel VERDADE OU MITO do trânsito (guardião 01/01/2027, para 02/01): foto real do estoque em tela cheia com
travelling lento, afirmação num cartão branco no ALTO (sem tapar o carro), duas pílulas VERDADE / MITO, barra de tempo
que enche, revelação com carimbo inclinado e a base legal embaixo. Tela final clara + vinheta.
Uso: python3 verdade_mito.py SAIDA.mp4 [stills]. Sem preço."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
REPO = "/home/claude/autobrasil-instagram/"
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + f"Inter-{n}.otf", s)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
NV = (15, 23, 42); BL = (37, 99, 235); WH = (255, 255, 255); OK = (22, 163, 74); NO = (225, 29, 72)
# (foto, afirmação em linhas, verdade?, explicação, placas a borrar)
SEQ = [("fotos/brutas/strada11/IMG_4011.jpg", ["Dirigir de chinelo", "dá multa."], True,
        ["CTB, art. 252: calçado que não se firme", "nos pés é infração média."], []),
       ("fotos/brutas/polo20/IMG_4054.jpg", ["Farol aceso de dia é", "obrigatório em qualquer rua."], False,
        ["Só em rodovia de pista simples, para carro", "sem luz diurna (Lei 14.071/2020)."], []),
       ("fotos/brutas/strada11/IMG_4009.jpg", ["Buzinar depois das 22h", "pode dar multa."], True,
        ["CTB, art. 227: buzina entre 22h e 6h", "é infração leve."], [(480, 1560, 980, 1820)]),
       ("fotos/brutas/polo20/IMG_4055.jpg", ["Placa suja ou apagada", "não dá multa."], False,
        ["Dá sim: placa sem legibilidade é infração", "(CTB, art. 230, VI)."], [(1020, 1420, 1270, 1590)])]
TRILHA = REPO + "trilhas/trilha4_rock_aventura.mp3"
VINHETA = REPO + "trilhas/jingle/vinheta_D_meninas_refrao.mp3"
FIM_LINHAS = ["Quantas você acertou?", "Conta aqui nos comentários", "Av. Belizário Ramos, 1540 · Lages", "WhatsApp (49) 3225-0065"]
T0, SEG, T_REV = 2.2, 5.0, 2.8
T_END = T0 + SEG * len(SEQ)
T_TOT = T_END + 5.3

def prep(f, boxes):
    im = Image.open(REPO + f).convert("RGB")
    if boxes:
        bl = im.filter(ImageFilter.GaussianBlur(30)); m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
        for b in boxes: dm.rounded_rectangle(b, 40, fill=255)
        im = Image.composite(bl, im, m.filter(ImageFilter.GaussianBlur(20)))
    r = max(W / im.width, H / im.height) * 1.04
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
IMS = [prep(s[0], s[4]) for s in SEQ]
FUNDO = IMS[0].filter(ImageFilter.GaussianBlur(24)).crop((0, 0, W, H))
LOGO = Image.open(REPO + "marca/logo.png").convert("RGBA"); LOGO.thumbnail((130, 130))

def quadro(im, u, k):
    dx = im.width - W; dy = (im.height - H) // 2
    x = int(dx * (u if k % 2 == 0 else 1 - u))
    return im.crop((x, dy, x + W, dy + H))

def sombra(fr):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    for y in range(0, 900): d.line([0, y, W, y], fill=(5, 8, 16, int(185 * (1 - y / 900) ** 1.3)))
    for y in range(1500, H): d.line([0, y, W, y], fill=(5, 8, 16, int(230 * ((y - 1500) / (H - 1500)) ** 1.1)))
    fr.paste(o, (0, 0), o)

def rodada(fr, k, u):
    s = SEQ[k]; o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    a = ease(u / 0.35) * (1 - ease((u - SEG + 0.25) / 0.25))
    # progresso 1/4
    for i in range(len(SEQ)):
        c = (255, 255, 255, int(255 * a)) if i <= k else (255, 255, 255, int(90 * a))
        d.rounded_rectangle([84 + i * 70, 150, 84 + i * 70 + 56, 158], 4, fill=c)
    d.text((84 + len(SEQ) * 70 + 10, 154), f"{k + 1}/{len(SEQ)}", font=font("Medium", 26), fill=(226, 232, 240, int(255 * a)), anchor="lm")
    # cartão
    dy = int(40 * (1 - ease(u / 0.4)))
    d.rounded_rectangle([60, 210 + dy, W - 60, 470 + dy], 36, fill=(255, 255, 255, int(240 * a)))
    d.text((100, 245 + dy), "VERDADE OU MITO?", font=font("SemiBold", 26), fill=BL + (int(255 * a),))
    yy = 290 + dy
    for t in s[1]:
        d.text((100, yy), t, font=font("SemiBold", 54), fill=NV + (int(255 * a),)); yy += 66
    # pílulas
    rev = ease((u - T_REV) / 0.3)
    for i, (lab, val) in enumerate([("VERDADE", True), ("MITO", False)]):
        x0 = 60 + i * 490; x1 = x0 + 470; y0 = 500 + dy
        certo = (val == s[2])
        if rev > 0 and certo: cor = (OK if val else NO) + (int(255 * a),); tc = WH + (int(255 * a),)
        elif rev > 0: cor = (255, 255, 255, int(70 * a)); tc = (255, 255, 255, int(150 * a))
        else: cor = (15, 23, 42, int(170 * a)); tc = WH + (int(255 * a),)
        d.rounded_rectangle([x0, y0, x1, y0 + 92], 46, fill=cor, outline=(255, 255, 255, int(200 * a)), width=2)
        d.text(((x0 + x1) // 2, y0 + 46), lab, font=font("Bold", 38), fill=tc, anchor="mm")
    # barra de tempo
    p = min(1, u / T_REV)
    d.rounded_rectangle([60, 612 + dy, W - 60, 620 + dy], 4, fill=(255, 255, 255, int(60 * a)))
    if rev <= 0: d.rounded_rectangle([60, 612 + dy, 60 + int((W - 120) * p), 620 + dy], 4, fill=(191, 219, 254, int(255 * a)))
    else:
        d.text((W // 2, 665 + dy), "3... 2... 1... resposta!" if False else "", font=font("Light", 30), fill=WH)
    # explicação embaixo
    if rev > 0:
        yy = 1725 + int(20 * (1 - rev))
        for t in s[3]:
            d.text((84, yy), t, font=font("Light", 40), fill=(255, 255, 255, int(255 * rev * a))); yy += 54
    else:
        n = 3 - int(u / (T_REV / 3)); d.text((84, 1720), f"Responde antes: {max(1, n)}", font=font("Light", 44), fill=(226, 232, 240, int(255 * a)))
    fr.paste(o, (0, 0), o)
    # carimbo inclinado
    if rev > 0:
        lab = "VERDADE" if s[2] else "MITO"; col = OK if s[2] else NO
        st = Image.new("RGBA", (760, 240), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([10, 10, 750, 230], 30, outline=col + (255,), width=12)
        sd.text((380, 122), lab, font=font("ExtraBold", 130), fill=col + (255,), anchor="mm")
        sc = 1.5 - 0.5 * ease((u - T_REV) / 0.25)
        st = st.resize((int(760 * sc * 0.62), int(240 * sc * 0.62)), Image.LANCZOS).rotate(-10, expand=True, resample=Image.BICUBIC)
        al = st.split()[3].point(lambda v: int(v * min(1, rev * 1.5) * a)); st.putalpha(al)
        fr.paste(st, (W // 2 - st.width // 2, 1585 - st.height // 2), st)

FIM = Image.new("RGB", (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(REPO + "marca/logo_escuro.png").convert("RGBA"); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = font("SemiBold", 62) if k == 0 else (font("SemiBold", 54) if k == 3 else font("Light", 44))
    c = NV if k == 0 else (BL if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor="ma"); y += f.size + 46

def frame(t):
    if t < T0:
        fr = Image.blend(FUNDO, Image.new("RGB", (W, H), (5, 8, 16)), 0.4)
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(o); a = ease((t - 0.05) / 0.45)
        dd.text((84, 700 + int(30 * (1 - a))), "Verdade", font=font("Light", 110), fill=(255, 255, 255, int(255 * a)))
        dd.text((84, 830 + int(30 * (1 - a))), "ou mito?", font=font("ExtraBold", 110), fill=(191, 219, 254, int(255 * a)))
        b = ease((t - 0.6) / 0.4)
        dd.text((84, 1000), "4 regras de trânsito que muita", font=font("Light", 46), fill=(226, 232, 240, int(255 * b)))
        dd.text((84, 1060), "gente erra. Quantas você acerta?", font=font("Light", 46), fill=(226, 232, 240, int(255 * b)))
        fr.paste(o, (0, 0), o)
    elif t < T_END:
        k = int((t - T0) // SEG); u = t - T0 - k * SEG
        fr = quadro(IMS[k], u / SEG, k); sombra(fr); rodada(fr, k, u)
        if u < 0.15: fr = Image.blend(fr, Image.new("RGB", (W, H), WH), 0.6 * (1 - u / 0.15))
        if t >= T_END - 0.3: fr = Image.blend(fr, FIM, ease((t - T_END + 0.3) / 0.5))
    else:
        fr = FIM.copy()
    if t < T_END - 0.3: fr.paste(LOGO, (W - 200, 60), LOGO)
    return fr

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        ts = [1.5, 3.5, 6.0, 8.5, 11.0, 13.0, 16.5, 21.5, 24.0]; sh = Image.new("RGB", (270 * len(ts), 480))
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
