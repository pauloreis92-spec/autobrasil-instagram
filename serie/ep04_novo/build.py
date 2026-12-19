#!/usr/bin/env python3
"""Monta o Ep. 4 novo (A Aguia - O Que Brilha) a partir dos clipes de boca, fotos e falas.
Uso: python3 build.py [--stills]   (--stills grava so quadros de conferencia)
"""
import cv2, json, subprocess, sys, os, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP = '/home/claude/autobrasil-instagram/serie/ep04_novo'
WK = '/home/claude/ep4work'
W, H, FPS = 1080, 1920, 24
FALAS = json.load(open(f'{EP}/falas.json'))
GR = json.load(open(f'{EP}/grupos.json'))
LS = {k: {n: (s, d) for n, s, d in v} for k, v in GR.items()}
FONT = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 52)


def adur(k):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 f'{EP}/a/{k}.mp3'], capture_output=True, text=True).stdout)


# ---------- lista de planos ----------
# clip: (tipo, fonte, t0, t1, (cx, cy, z0, z1), [falas])
def C(src, t0, t1, cam=(0.5, 0.42, 1.0, 1.04), lines=()):
    return dict(kind='clip', src=src, t0=t0, t1=t1, cam=cam, lines=[(k, LS[src][k][0] - t0) for k in lines])


SHOTS = [
    # Cena 1
    dict(kind='clip', src='b1', t0=0.25, t1=2.55, cam=(0.5, 0.42, 1.0, 1.05), lines=[('b1', 0.15)]),
    dict(kind='d1', dur=2.55, cam=(0.5, 0.40, 1.0, 1.06), lines=[('d1', 0.16)]),
    # Cena 2
    C('tiao_of', 0.15, 6.85, (0.5, 0.38, 1.0, 1.06), ['t1', 't2']),
    # Cena 3 - a senha
    dict(kind='still', img=f'{EP}/k/corvo_chapeu.png', dur=3.0, cam=(0.42, 0.44, 1.05, 1.24), lines=[], sfx=[('senha', 0.75)]),
    dict(kind='clip', src='dom_close', t0=4.38, t1=5.30, hold=1.0, cam=(0.5, 0.40, 1.0, 1.07), lines=[], sfx=[('resposta', 0.45)]),
    # Cena 4
    C('dom_show', 0.20, 2.50, (0.45, 0.36, 1.05, 1.10), ['d2']),
    C('corvo_show', 0.15, 3.65, (0.70, 0.42, 1.25, 1.31), ['c1']),
    # Cena 5
    C('lucas_carro', 0.15, 2.55, (0.68, 0.42, 1.32, 1.40), ['l1']),
    C('corvo_show', 3.85, 6.38, (0.70, 0.42, 1.38, 1.43), ['c2']),
    C('fox_carro', 0.15, 2.62, (0.62, 0.44, 1.28, 1.34), ['f1']),
    # Cena 6
    C('fox_carro', 2.80, 4.78, (0.64, 0.38, 1.60, 1.65), ['f2']),
    C('lucas_banco', 0.15, 2.12, (0.60, 0.44, 1.0, 1.05), ['l2']),
    C('fox_carro', 5.00, 9.28, (0.62, 0.44, 1.30, 1.38), ['f3']),
    # Cena 7
    C('ari_janela', 0.15, 3.22, (0.52, 0.38, 1.42, 1.50), ['a1']),
    C('lucas_banco', 2.35, 6.02, (0.68, 0.42, 1.15, 1.21), ['l3']),
    C('fox_carro', 9.50, 12.18, (0.64, 0.38, 1.62, 1.68), ['f4']),
    # Cena 8
    C('tiao_show', 0.15, 3.32, (0.5, 0.40, 1.0, 1.05), ['t3']),
    C('dom_show', 2.65, 6.48, (0.45, 0.34, 1.12, 1.18), ['d3']),
    C('corvo_show', 6.60, 8.98, (0.70, 0.42, 1.40, 1.45), ['c3']),
    # Cena 9
    C('corvo_mesa', 0.15, 2.38, (0.42, 0.44, 1.12, 1.18), ['c4']),
    C('dom_mesa', 0.15, 4.48, (0.56, 0.38, 1.22, 1.30), ['d4']),
    # Cena 10
    C('bento_show', 0.15, 3.82, (0.60, 0.46, 1.0, 1.05), ['b2']),
    C('ari_mesa', 0.15, 2.72, (0.5, 0.40, 1.0, 1.05), ['a2']),
    # Cena 11
    C('dom_envelope', 0.15, 3.82, (0.5, 0.45, 1.0, 1.06), ['d5']),
    C('corvo_mesa', 2.55, 4.68, (0.52, 0.52, 1.0, 1.05), ['c5']),
    # Cena 12 - a foto
    dict(kind='still', img=f'{WK}/foto_limpa.png', dur=8.2, cam=(0.36, 0.36, 1.32, 1.46),
         lines=[('a3', 0.7), ('d6', 0.7 + 3.79 + 0.5)]),
    # Cena 13
    C('dom_mesa', 4.65, 10.92, (0.41, 0.47, 1.62, 1.78), ['d7', 'd8']),
    # Cena 14
    C('lucas_mesa', 0.15, 2.92, (0.5, 0.42, 1.0, 1.05), ['l4']),
    C('dom_mesa', 11.05, 13.30, (0.41, 0.47, 1.70, 1.76), ['d9']),
    C('tiao_show', 3.55, 5.22, (0.5, 0.36, 1.18, 1.24), ['t4']),
    # Cena 15 - o reflexo
    dict(kind='reflexo', dur=5.3, lines=[('l5', 0.3), ('d10', 3.5)]),
    # Cena 16
    C('dom_close', 0.15, 1.82, (0.5, 0.40, 1.0, 1.04), ['d11']),
    C('corvo_close', 0.15, 2.88, (0.5, 0.42, 1.0, 1.05), ['c6']),
    C('dom_close', 2.05, 4.42, (0.5, 0.40, 1.06, 1.12), ['d12']),
    dict(kind='black', dur=0.9, lines=[]),
]


def sdur(s):
    if s['kind'] == 'clip':
        return round((s['t1'] - s['t0'] + s.get('hold', 0)) * FPS) / FPS
    return round(s['dur'] * FPS) / FPS


# ---------- legendas ----------
def sub_img(text):
    lines = textwrap.wrap(text, 27)[:2]
    im = Image.new('RGBA', (W, 190), (0, 0, 0, 0))
    sh = Image.new('L', (W, 190), 0)
    d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh)
    y = 95 - len(lines) * 33
    for ln in lines:
        w = d.textlength(ln, font=FONT)
        ds.text(((W - w) / 2, y + 2), ln, font=FONT, fill=255, stroke_width=6, stroke_fill=255)
        y += 66
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    shadow = Image.new('RGBA', (W, 190), (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: min(255, int(v * 1.25))))
    im = Image.alpha_composite(im, shadow); d = ImageDraw.Draw(im)
    y = 95 - len(lines) * 33
    for ln in lines:
        w = d.textlength(ln, font=FONT)
        d.text(((W - w) / 2, y), ln, font=FONT, fill=(255, 255, 255, 255))
        y += 66
    a = np.array(im)
    return a[:, :, :3][:, :, ::-1].copy(), a[:, :, 3:4].astype(np.float32) / 255.0


SUBY = 1410
SUBS = {}


def draw_sub(frame, key):
    if key not in SUBS:
        SUBS[key] = sub_img(FALAS[key])
    rgb, al = SUBS[key]
    roi = frame[SUBY:SUBY + 190].astype(np.float32)
    frame[SUBY:SUBY + 190] = (roi * (1 - al) + rgb.astype(np.float32) * al).astype(np.uint8)


# ---------- quadro ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * 0.78)) ** 2 + ((yy - H / 2) / (H * 0.70)) ** 2)
VIG = np.clip(1.0 - 0.38 * np.clip(r - 0.45, 0, 1) ** 1.6, 0, 1)
VIG3 = cv2.merge([(VIG * 255).astype(np.uint8)] * 3)


def view(img, cx, cy, z, interp=cv2.INTER_CUBIC):
    h, w = img.shape[:2]
    bw = min(w, h * 9 / 16); bh = bw * 16 / 9
    vw, vh = bw / z, bh / z
    x0 = min(max(cx * w - vw / 2, 0), w - vw); y0 = min(max(cy * h - vh / 2, 0), h - vh)
    M = np.float32([[W / vw, 0, -x0 * W / vw], [0, H / vh, -y0 * H / vh]])
    return cv2.warpAffine(img, M, (W, H), flags=interp, borderMode=cv2.BORDER_REPLICATE)


def ease(u):
    u = min(max(u, 0), 1)
    return u * u * (3 - 2 * u)


CAPS = {}


def clip_frame(src, t):
    if src not in CAPS:
        CAPS[src] = [cv2.VideoCapture(f'{EP}/ls/{src}.mp4'), -2, None]
    cap, last, fr = CAPS[src]
    n = int(round(t * 24))
    n = min(n, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1)
    if n != last:
        if n != last + 1:
            cap.set(cv2.CAP_PROP_POS_FRAMES, n)
        ok, f = cap.read()
        if ok:
            fr = f
        CAPS[src][1], CAPS[src][2] = n, fr
    return fr


IMGS = {}


def img(p):
    if p not in IMGS:
        IMGS[p] = cv2.imread(p)
    return IMGS[p]


def grade(f, warm=False):
    return cv2.multiply(f, VIG3, scale=1 / 255.0)


def render(s, u):
    """quadro do plano s no tempo u (s)"""
    d = sdur(s); p = u / max(d, 1e-6)
    k = s['kind']
    if k == 'black':
        return np.zeros((H, W, 3), np.uint8)
    if k == 'clip':
        cx, cy, z0, z1 = s['cam']
        t = min(s['t0'] + u, s['t1'])
        return grade(view(clip_frame(s['src'], t), cx, cy, z0 + (z1 - z0) * p))
    if k == 'd1':
        cx, cy, z0, z1 = s['cam']
        if u < 1.1:
            f = clip_frame('d1', 0.35 + u)
        else:
            f2 = clip_frame('d1b', 3.85 + (u - 1.1))
            if u < 1.3:
                f1 = clip_frame('d1', 0.35 + u); a = (u - 1.1) / 0.2
                f = cv2.addWeighted(f1, 1 - a, f2, a, 0)
            else:
                f = f2
        return grade(view(f, cx, cy, z0 + (z1 - z0) * p))
    if k == 'still':
        cx, cy, z0, z1 = s['cam']
        return grade(view(img(s['img']), cx, cy, z0 + (z1 - z0) * p, cv2.INTER_LANCZOS4))
    if k == 'reflexo':
        full = img(f'{WK}/foto_limpa.png'); zoomed = img('/home/claude/saida/Reflexo ampliado.jpg')
        e = ease((u - 0.25) / 1.9)
        z = 1.0 * (3.3 / 1.0) ** e
        cx = 0.5 + (0.86 - 0.5) * e; cy = 0.5 + (0.475 - 0.5) * e
        f = view(full, cx, cy, z, cv2.INTER_LANCZOS4)
        a = min(max((u - 2.0) / 0.28, 0), 1)
        if a > 0:
            g = view(zoomed, 0.70, 0.50, 1.0 + 0.10 * (u - 1.95) / (d - 1.95), cv2.INTER_LANCZOS4)
            f = cv2.addWeighted(f, 1 - a, g, a, 0)
        return grade(f)


def main():
    stills = '--stills' in sys.argv
    T = 0; tl = []
    for s in SHOTS:
        s['T'] = T; T += sdur(s); tl.append(s)
    total = T
    # falas em tempo absoluto
    cues = []
    for s in tl:
        for k, off in s['lines']:
            cues.append((k, round(s['T'] + off, 3), adur(k)))
    sfx = [(n, round(s['T'] + off, 3)) for s in tl for n, off in s.get('sfx', [])]
    json.dump(dict(total=total, cues=cues, sfx=sfx, shots=[(s['kind'], s.get('src', ''), s['T'], sdur(s)) for s in tl]),
              open(f'{WK}/timeline.json', 'w'), indent=0)
    print('total', round(total, 2), 'planos', len(tl))
    if stills:
        os.makedirs(f'{WK}/st', exist_ok=True)
        for i, s in enumerate(tl):
            u = sdur(s) * 0.55
            if s['lines']:
                u = min(s['lines'][0][1] + 0.6, sdur(s) - 0.05)
            f = render(s, u)
            for k, off in s['lines']:
                if off <= u <= off + adur(k) + 0.15:
                    draw_sub(f, k)
            cv2.imwrite(f'{WK}/st/{i:02d}.jpg', cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA))
        return
    tmp = f'{WK}/video_tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp],
                          stdin=subprocess.PIPE)
    durs = {k: d for k, _, d in cues}
    for s in tl:
        n = int(round(sdur(s) * FPS))
        for i in range(n):
            u = i / FPS
            f = render(s, u)
            for k, off in s['lines']:
                if off - 0.05 <= u <= off + durs[k] + 0.18:
                    draw_sub(f, k)
            ff.stdin.write(f.tobytes())
    ff.stdin.close(); ff.wait()
    os.replace(tmp, f'{WK}/video.mp4')
    print('video ok')


if __name__ == '__main__':
    main()
