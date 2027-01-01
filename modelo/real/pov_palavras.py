"""Reel POV com LEGENDA PALAVRA A PALAVRA (guardião 01/01/2027, para 04/01): vídeos brutos reais da Strada em tela
cheia, cortes secos no ritmo com "soco" de zoom a cada corte, legenda que entra uma palavra por vez no terço de
cima (palavra atual em destaque azul, as anteriores em branco), contador de cenas fino. Tela final clara + vinheta.
Uso: python3 pov_palavras.py SAIDA.mp4 [stills]. Sem preço."""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/autobrasil-instagram/'; B = R + 'videos/brutos/strada11/'; W, H, FPS = 1080, 1920, 30
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
NV = (15, 23, 42); BL = (37, 99, 235); WH = (255, 255, 255)
def e(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
PB = (920, 870, 1080, 1020)   # placa do carro vermelho ao fundo em 4029
# (arquivo, início, duração, borrão, frase)
CL = [('IMG_4029.mp4', 0.2, 2.8, PB, 'POV: você veio ver a Strada de perto'),
      ('IMG_4014.mp4', 0.3, 3.0, None, 'Adventure 1.8 16V, cabine estendida'),
      ('IMG_4018.mp4', 2.0, 3.6, None, 'Ar, direção hidráulica e vidros elétricos'),
      ('IMG_4019.mp4', 1.0, 3.0, None, 'Abre o capô: motor 1.8 flex'),
      ('IMG_4020.mp4', 0.6, 4.0, None, 'Dá aquela volta com calma'),
      ('IMG_4029.mp4', 0.2, 3.6, PB, 'Agora falta só você aqui na loja')]
TR = R + 'trilhas/trilha1_pop_animado.mp3'; VI = R + 'trilhas/jingle/vinheta_D_meninas_refrao.mp3'
FIM_LINHAS = ['Strada Adventure 2011', 'Vem ver de perto', 'Av. Belizário Ramos, 1540 · Lages', 'WhatsApp (49) 3225-0065']
TV = sum(c[2] for c in CL); T_END = TV; TOT = TV + 5.3
LOGO = Image.open(R + 'marca/logo.png').convert('RGBA'); LOGO.thumbnail((130, 130))

def frames(f, ss, d):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', B + f, '-t', str(d), '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3); n = int(round(d * FPS))
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a[:n]
GRAD = Image.new('L', (W, H), 0); g = ImageDraw.Draw(GRAD)
for y in range(820): g.line((0, y, W, y), fill=int(190 * (1 - y / 820) ** 1.4))
for y in range(1650, H): g.line((0, y, W, y), fill=int(160 * ((y - 1650) / (H - 1650))))
ESC = Image.new('RGB', (W, H), (6, 10, 20))
FW = F('Bold', 74)

def legenda(A, frase, u, dur):
    d = ImageDraw.Draw(A, 'RGBA'); pal = frase.split(); n = len(pal)
    tpal = (dur - 0.6) / n
    k = min(n - 1, int(u / tpal)) if u >= 0 else -1
    # quebra de linhas até 860 px
    linhas, cur = [], []
    for i, p in enumerate(pal):
        if cur and d.textlength(' '.join(pal[j] for j in cur + [i]), font=FW) > 900: linhas.append(cur); cur = []
        cur.append(i)
    linhas.append(cur); y = 250
    for ln in linhas:
        x = 70
        for i in ln:
            if i > k: break
            w = d.textlength(pal[i], font=FW); v = e((u - i * tpal) / 0.12)
            if i == k:
                d.rounded_rectangle((x - 12, y - 6, x + w + 12, y + 92), 18, fill=(BL[0], BL[1], BL[2], int(235 * v)))
            d.text((x, y + 4 + int(10 * (1 - v))), pal[i], font=FW, fill=(255, 255, 255, int(255 * v)))
            x += w + d.textlength(' ', font=FW)
        y += 104

def compor(fr, t, ci, u):
    A = Image.fromarray(fr)
    c = CL[ci]
    if c[3]:
        x0, y0, x1, y1 = c[3]; A.paste(A.crop(c[3]).filter(ImageFilter.GaussianBlur(18)), (x0, y0))
    z = 1.06 - 0.06 * e(u / 0.35)    # soco de zoom no corte
    if z > 1.001:
        cw, ch = int(W / z), int(H / z); A = A.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
    A.paste(ESC, (0, 0), GRAD)
    d = ImageDraw.Draw(A)
    for i in range(len(CL)):
        d.rounded_rectangle((70 + i * 46, 180, 70 + i * 46 + 36, 186), 3, fill=(255, 255, 255) if i <= ci else (110, 116, 130))
    legenda(A, c[4], u, c[2]); A.paste(LOGO, (W - 190, 60), LOGO)
    return A

FIM = Image.new('RGB', (W, H), (241, 245, 249)); d = ImageDraw.Draw(FIM)
l = Image.open(R + 'marca/logo_escuro.png').convert('RGBA'); l.thumbnail((470, 470)); FIM.paste(l, ((W - l.width) // 2, 430), l)
y = 1010
for k, t in enumerate(FIM_LINHAS):
    f = F('SemiBold', 62) if k == 0 else (F('SemiBold', 54) if k == 3 else F('Light', 44))
    c = NV if k == 0 else (BL if k == 3 else (51, 65, 85))
    d.text((W // 2, y), t, font=f, fill=c, anchor='ma'); y += f.size + 46

def gerar():
    t = 0
    for ci, c in enumerate(CL):
        fs = frames(c[0], c[1], c[2])
        for n, fr in enumerate(fs):
            u = n / FPS; A = compor(fr, t + u, ci, u)
            if t + u >= T_END - 0.4: A = Image.blend(A, FIM, e((t + u - T_END + 0.4) / 0.4))
            yield t + u, A
        t += c[2]
    for n in range(int((TOT - TV) * FPS)): yield TV + n / FPS, FIM

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        al = [2.0, 4.5, 7.5, 10.5, 13.5, 17.0, 20.5]; sh = Image.new('RGB', (270 * len(al), 480)); k = 0
        for t, A in gerar():
            if k < len(al) and t >= al[k]: sh.paste(A.resize((270, 480)), (k * 270, 0)); k += 1
            if k == len(al): break
        sh.save(out); sys.exit()
    tmp = out + '.v.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for t, A in gerar(): p.stdin.write(A.tobytes())
    p.stdin.close(); p.wait()
    fo = T_END + 0.2
    af = (f"[1:a]atrim=0:{fo + 1},afade=t=out:st={fo - 0.3}:d=1.3,volume=0.8[m];"
          f"[2:a]adelay={int(T_END * 1000)}|{int(T_END * 1000)},volume='if(lt(t,{T_END}),0.35,min(1,0.35+0.65*(t-{T_END})/2.5))':eval=frame[v];"
          f"[m][v]amix=inputs=2:normalize=0,atrim=0:{TOT}[a]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', TR, '-i', VI, '-filter_complex', af,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(tmp)
