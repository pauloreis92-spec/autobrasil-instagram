"""Reel "PÓDIO 2026" (guardião 02/01/2027, para 05/01): notícia conferida — Strada 1º e Polo 2º nos emplacamentos do
Brasil de jan a nov/2026 (Fenabrave, via CarroLens). Visual novo: foto real sobe como elevador, bloco de pódio branco
sobe de baixo com a posição em Playfair e placar que conta até o número; no fim os dois carros empilhados em faixas
horizontais com a pergunta. Tela final clara + vinheta A. Uso: python3 podio.py SAIDA.mp4 [stills]. Sem preço."""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/autobrasil-instagram/'; W, H, FPS = 1080, 1920, 30
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
def PF(s, wg=700):
    f = ImageFont.truetype(R + 'modelo/real/fontes/playfair-display-latin-wght-normal.ttf', s)
    try: f.set_variation_by_axes([wg])
    except Exception: pass
    return f
NV = (15, 23, 42); BL = (37, 99, 235); GD = (202, 158, 60); SV = (148, 163, 184)
def e(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def foto(p, blur=()):
    im = Image.open(R + p).convert('RGB')
    for b in blur: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(22)), b[:2])
    return im
POLO = foto('fotos/brutas/polo20/IMG_4054.jpg'); STRADA = foto('fotos/brutas/strada11/IMG_4004.jpg', [(1330, 1200, 1449, 1340)])
ABRE = foto('fotos/brutas/strada11/IMG_4003.jpg').resize((W, H)).filter(ImageFilter.GaussianBlur(14))
ABRE = Image.blend(ABRE, Image.new('RGB', (W, H), (6, 10, 20)), 0.55)
LOGO = Image.open(R + 'marca/logo.png').convert('RGBA'); LOGO.thumbnail((130, 130))
TR = R + 'trilhas/trilha3_premium_eletronica.mp3'; VI = R + 'trilhas/jingle/vinheta_A_voa_com_a_gente.mp3'
# cenas: (início, fim)
S1, S2, S3, S4 = (0, 4.2), (4.2, 10.2), (10.2, 16.2), (16.2, 21.2)
T_END = S4[1]; TOT = T_END + 5.3
FONTE = 'Fonte: Fenabrave, emplacamentos jan-nov/2026'

def cheia(im, z):
    r = W / im.width * z; a = im.resize((int(im.width * r), int(im.height * r)), Image.BILINEAR)
    x, y = (a.width - W) // 2, (a.height - H) // 2; return a.crop((x, y, x + W, y + H))
GT = Image.new('L', (W, H), 0); g = ImageDraw.Draw(GT)
for y in range(640): g.line((0, y, W, y), fill=int(200 * (1 - y / 640) ** 1.3))
ESC = Image.new('RGB', (W, H), (6, 10, 20))

def fade_text(d, xy, t, f, fill, v, anchor='la'):
    x, y = xy; d.text((x, y + int(18 * (1 - v))), t, font=f, fill=fill + (int(255 * v),), anchor=anchor)

def cena1(u):
    A = ABRE.copy(); d = ImageDraw.Draw(A, 'RGBA')
    v = e(u / 0.5); d.line((84, 560, 84 + int(60 * v), 560), fill=(147, 197, 253, 255), width=3)
    fade_text(d, (164, 546), 'R A N K I N G   2 0 2 6', F('Medium', 28), (226, 232, 240), v)
    for k, t in enumerate(['Os 2 modelos mais', 'vendidos do Brasil', 'em 2026...']):
        fade_text(d, (84, 620 + k * 100), t, F('Light', 86), (255, 255, 255), e((u - 0.3 - 0.25 * k) / 0.5))
    for k, t in enumerate(['Tem os dois', 'aqui na loja.']):
        fade_text(d, (84, 1040 + k * 104), t, F('SemiBold', 90), (191, 219, 254), e((u - 2.0 - 0.3 * k) / 0.5))
    A.paste(LOGO, (W - 190, 60), LOGO); return A

def cena_carro(u, dur, im, pos, cor, nome, num, sub):
    z = 1.07 - 0.07 * e(u / dur)
    fr = cheia(im, z); sub_y = int(H * (1 - e(u / 0.7)))        # foto sobe como elevador
    A = ESC.copy(); A.paste(fr.crop((0, 0, W, H - sub_y)), (0, sub_y)); A.paste(ESC, (0, 0), GT)
    d = ImageDraw.Draw(A, 'RGBA')
    vt = e((u - 0.5) / 0.5)
    fade_text(d, (84, 170), nome[0], F('Medium', 30), (226, 232, 240), vt)
    fade_text(d, (84, 215), nome[1], F('SemiBold', 78), (255, 255, 255), e((u - 0.65) / 0.5))
    # bloco do pódio sobe de baixo
    bh = 430; yb = H - int(bh * e((u - 0.8) / 0.6))
    if yb < H:
        d.rounded_rectangle((60, yb, W - 60, H + 40), 46, fill=(255, 255, 255, 245))
        d.rounded_rectangle((60, yb, W - 60, yb + 14), 7, fill=cor + (255,))
        d.text((110, yb + 40), pos, font=PF(190), fill=cor)
        k = e((u - 1.2) / 2.2); val = int(round(num * k))
        d.text((W - 110, yb + 70), f'{val:,}'.replace(',', '.'), font=F('SemiBold', 104), fill=NV, anchor='ra')
        d.text((W - 110, yb + 200), sub, font=F('Light', 36), fill=(71, 85, 105), anchor='ra')
        d.text((W // 2, yb + 330), FONTE, font=F('Light', 26), fill=(100, 116, 139), anchor='ma')
    A.paste(LOGO, (W - 190, 60), LOGO); return A

def faixa(im, y0f, y1f):
    c = im.crop((0, int(im.height * y0f), im.width, int(im.height * y1f))); return c.resize((W, int(W * c.height / c.width)), Image.LANCZOS)
FP = faixa(POLO, 0.41, 0.71); FS = faixa(STRADA, 0.40, 0.70)
def cena4(u):
    A = Image.new('RGB', (W, H), (241, 245, 249)); d = ImageDraw.Draw(A, 'RGBA')
    for k, t in enumerate(['Qual dos dois', 'você levava?']):
        fade_text(d, (84, 110 + k * 96), t, F('SemiBold' if k else 'Light', 84), NV if k == 0 else BL, e((u - 0.15 * k) / 0.45))
    for k, (fx, y, tag, cor) in enumerate([(FS, 340, '1º  Strada', GD), (FP, 340 + FS.height + 30, '2º  Polo', SV)]):
        v = e((u - 0.3 - 0.35 * k) / 0.6); x = int((1 - v) * (W if k == 0 else -W))
        A.paste(fx, (x, y)); d = ImageDraw.Draw(A, 'RGBA')
        tw = d.textlength(tag, font=F('SemiBold', 40))
        d.rounded_rectangle((x + 50, y + 30, x + 50 + tw + 60, y + 104), 37, fill=(255, 255, 255, 240))
        d.rounded_rectangle((x + 50, y + 30, x + 62, y + 104), 6, fill=cor + (255,))
        d.text((x + 86, y + 67), tag, font=F('SemiBold', 40), fill=NV, anchor='lm')
    v = e((u - 1.4) / 0.5); yy = 340 + FS.height * 2 + 100
    cta = 'Comenta aqui embaixo'; tw = d.textlength(cta, font=F('Medium', 38))
    if v > 0:
        d.rounded_rectangle(((W - tw) // 2 - 40, yy, (W + tw) // 2 + 40, yy + 86), 43, fill=BL + (int(255 * v),))
        d.text((W // 2, yy + 43), cta, font=F('Medium', 38), fill=(255, 255, 255, int(255 * v)), anchor='mm')
    d.text((W // 2, H - 90), FONTE, font=F('Light', 26), fill=(100, 116, 139), anchor='ma')
    return A

FIM = Image.new('RGB', (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(R + 'marca/logo_escuro.png').convert('RGBA'); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(['O pódio está aqui', 'Vem ver de perto', 'Av. Belizário Ramos, 1540 · Lages', 'WhatsApp (49) 3225-0065']):
    f = F('SemiBold', 62) if k == 0 else (F('SemiBold', 54) if k == 3 else F('Light', 44))
    d.text((W // 2, y), t, font=f, fill=NV if k == 0 else (BL if k == 3 else (51, 65, 85)), anchor='ma'); y += f.size + 46

def quadro(t):
    if t < S1[1]:
        A = cena1(t - S1[0])
        if t > S1[1] - 0.3: A = Image.blend(A, ESC, e((t - S1[1] + 0.3) / 0.3))
        return A
    if t < S2[1]: return cena_carro(t - S2[0], S2[1] - S2[0], POLO, '2º', SV, ('VW POLO · NA LOJA: POLO 2020', 'O vice do ano'), 104271, 'Polos emplacados')
    if t < S3[1]: return cena_carro(t - S3[0], S3[1] - S3[0], STRADA, '1º', GD, ('FIAT STRADA · NA LOJA: ADVENTURE 2011', 'A campeã do ano'), 155845, 'Stradas emplacadas')
    if t < T_END:
        A = cena4(t - S4[0])
        if t > T_END - 0.4: A = Image.blend(A, FIM, e((t - T_END + 0.4) / 0.4))
        return A
    return FIM

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        al = [1.2, 3.6, 5.2, 8.5, 11.0, 14.5, 17.0, 19.5, 23.0]
        sh = Image.new('RGB', (270 * len(al), 480))
        for k, t in enumerate(al): sh.paste(quadro(t).resize((270, 480)), (k * 270, 0))
        sh.save(out); sys.exit()
    tmp = out + '.v.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(int(TOT * FPS)): p.stdin.write(quadro(n / FPS).tobytes())
    p.stdin.close(); p.wait()
    fo = T_END + 0.2
    af = (f"[1:a]atrim=0:{fo + 1},afade=t=out:st={fo - 0.3}:d=1.3,volume=0.8[m];"
          f"[2:a]adelay={int(T_END * 1000)}|{int(T_END * 1000)},volume='if(lt(t,{T_END}),0.35,min(1,0.35+0.65*(t-{T_END})/2.5))':eval=frame[v];"
          f"[m][v]amix=inputs=2:normalize=0,atrim=0:{TOT}[a]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', TR, '-i', VI, '-filter_complex', af,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(tmp)
