#!/usr/bin/env python3
# Ep5 Natal - montagem. python3 build.py [--stills]
import cv2, numpy as np, json, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont

WK = '/home/claude/ep5work'
W, H, FPS = 1080, 1920, 24
OFF = json.load(open(f'{WK}/offsets.json'))
FONT = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 52)
FT = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 58)
FBIG = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 112)

TXT = {
 '01c': 'Se eu desse tchau, tu ia comigo.', '01d': 'Ia.',
 '02c': 'Eu arrumei serviço longe. Tu ia largar a loja.', '02d': 'Tu decidiu por mim.',
 '03t1': 'Eu cuidei de tudo aqui!', '03d': 'Tu cuidou do meu bolo de aniversário.', '03t2': 'E ele sumiu muito bem cuidado!',
 '04d1': 'Sabe quanto tempo eu fiquei naquela cadeira?', '04c': 'Até que horas?', '04d2': 'Até clarear.',
 '05c': 'Desculpa, irmão. Eu devia ter voltado.', '05d': 'Ainda dá. Vem pra ceia.',
 '06t1': 'Fox, eu escondi o presente do amigo secreto.', '06f': 'Onde?', '06t2': 'Se eu soubesse…',
 '07l1': 'Vô, quero uma foto igual à do teu pai.', '07a': 'Mas dessa vez… comigo?', '07l2': 'Quem mais, né, vô?',
 '08f': 'Capricha no sorriso, Seu Ari!', '08a': 'Se eu sorrir mais, vou chorar!',
 '09a': 'Prometi pro meu pai…', '09l': 'Vô, pera. Tá faltando um.', '09c': 'Quem?',
 '10d': 'Tu. De novo atrás da câmera?', '10c': 'E quem bate a foto?', '10l': 'O timer!',
 '11b1': 'Dom, a chave da águia!', '11d': 'O que tu guardou lá?', '11b2': 'Teu Natal.',
 '12d1': 'Guardei teu lugar.', '12c': 'Toma. A metade maior é tua.', '12d2': 'Tu lembra…',
 '13c': 'Eu nem tô com fome.', '13d': 'Continua mentindo mal.',
 '16d1': 'Dia trinta e um? Tu vai embora de novo?', '16c': 'Vou.', '16d2': 'Então eu vou junto.',
}

# camera (cx, cy, z0, z1) por clipe de boca: rosto no terço superior
CAM = {'CF': (0.46, 0.36, 1.45, 1.55), 'DF': (0.5, 0.38, 1.35, 1.45), 'TF': (0.5, 0.40, 1.3, 1.38),
       'TS': (0.5, 0.44, 1.25, 1.33), 'FS': (0.5, 0.40, 1.15, 1.22), 'LS': (0.42, 0.36, 1.4, 1.5),
       'AS': (0.38, 0.30, 1.55, 1.65), 'CS': (0.5, 0.38, 1.6, 1.7), 'DS1': (0.5, 0.40, 1.35, 1.45),
       'DS2': (0.5, 0.40, 1.4, 1.52), 'BS': (0.5, 0.40, 1.3, 1.38)}

SHOTS, CUES = [], []   # CUES: (arquivo, t, vol, extra)


def L(line, pre=0.22, post=0.38, cam=None, **kw):
    g, st, du = OFF[line]
    t0 = max(0.0, st - pre)
    return dict(kind='clip', src=f'{WK}/cl/{g}.mp4', t0=t0, t1=st + du + post, cam=cam or CAM[g],
                subs=[(TXT[line], st - t0, st - t0 + du + 0.15)], voice=[(f'{WK}/t/{line}.wav', st - t0)], **kw)


def V(src, t0, t1, cam=(0.5, 0.5, 1.0, 1.06), speed=1.0, **kw):
    return dict(kind='clip', src=f'{WK}/cl/{src}.mp4', t0=t0, t1=t1, cam=cam, speed=speed, subs=[], voice=[], **kw)


def S(img, dur, cam=(0.5, 0.5, 1.0, 1.08), **kw):
    return dict(kind='still', src=img, dur=dur, cam=cam, subs=[], voice=[], **kw)


def OFFV(shot, line, at):  # fala em off (personagem fora de quadro)
    shot['voice'].append((f'{WK}/t/{line}.wav', at))
    shot['subs'].append((TXT[line], at, at + OFF[line][2] + 0.15))
    return shot


# ---------------- roteiro ----------------
# Bloco 1 - fachada, chuva
s = L('01c', pre=0.05); s['sfx'] = [('chuva', 0)]; SHOTS.append(s)
SHOTS.append(L('01d', pre=0.3, post=0.9))
SHOTS.append(L('02c'))
SHOTS.append(L('02d', post=0.7, sfx_at=[('chaves', 1.9)]))
SHOTS.append(L('03t1'))
SHOTS.append(L('03d'))
SHOTS.append(L('03t2', post=0.6))
SHOTS.append(L('04d1'))
SHOTS.append(S(f'{WK}/../ep4work/foto_limpa.png', 1.8, cam=(0.36, 0.68, 3.2, 3.4), old=True, muffle=True))
SHOTS.append(L('04c'))
SHOTS.append(L('04d2', post=1.4, sfx_at=[('piano2', 1.1)]))
SHOTS.append(L('05c', pre=0.4))
SHOTS.append(L('05d', post=0.3))
SHOTS.append(V('k_porta', 0.0, 3.6, cam=(0.5, 0.45, 1.05, 1.12), fade_out=0.5, sfx_at=[('sino', 3.0)]))
# Bloco 2 - showroom 24/12
s = L('06t1', pre=0.6); s['title'] = '24 DE DEZEMBRO • LAGES'; s['fade_in'] = 0.4; SHOTS.append(s)
SHOTS.append(L('06f', post=0.12))
SHOTS.append(L('06t2', post=0.6))
SHOTS.append(L('07l1'))
SHOTS.append(L('07a'))
SHOTS.append(L('07l2', post=0.3))
SHOTS.append(L('08f'))
SHOTS.append(L('08a', post=0.2))
SHOTS.append(V('k_foto', 0.0, 5.0, cam=(0.5, 0.48, 1.05, 1.15), sfx_at=[('click', 4.4)]))
SHOTS.append(L('09a', post=0.5))
SHOTS.append(L('09l'))
SHOTS.append(L('09c', post=0.15))
SHOTS.append(L('10d'))
SHOTS.append(L('10c'))
SHOTS.append(L('10l', post=1.1, sfx_at=[('bipes', 1.15)]))
# Bloco 3
SHOTS.append(L('11b1', post=0.2))
SHOTS.append(OFFV(V('k_cadeira', 0.0, 2.3, cam=(0.5, 0.5, 1.0, 1.05)), '11d', 0.25))
s = L('11b2', pre=0.25, post=0.4)
SHOTS.append(s)
SHOTS.append(V('k_cadeira', 2.3, 5.0, cam=(0.5, 0.5, 1.05, 1.12), sfx_at=[('porta', 0.1)]))
SHOTS.append(L('12d1'))
SHOTS.append(L('12c'))
SHOTS.append(V('k_pao', 0.5, 4.5, cam=(0.5, 0.42, 1.15, 1.22), sfx_at=[('papel', 0.2)]))
SHOTS.append(L('12d2', post=0.8))
SHOTS.append(L('13c', post=0.9, sfx_at=[('ronco', 2.05)]))
SHOTS.append(L('13d', post=0.3))
SHOTS.append(dict(kind='senha'))   # insert das maos (preenchido em main se existir)
# Bloco 4 - jingle de Natal da Auto Brasil (15 s, natal2)
s = V('k_trio', 0.0, 5.0, cam=(0.5, 0.45, 1.0, 1.06), song=0.0)
s['subs'] = [('Auto Brasil, ê-ê! Feliz Natal pra gente!', 0.2, 4.2)]; SHOTS.append(s)
s = V('k_familia', 0.2, 4.7, cam=(0.5, 0.48, 1.25, 1.35))
s['subs'] = [('Auto Brasil, ê-ê! Lages vai pra frente!', 0.0, 3.3), ('Feliz Natal a todos, de coração!', 3.4, 4.5)]; SHOTS.append(s)
s = V('k_trio', 2.2, 5.0, cam=(0.5, 0.42, 1.12, 1.2))
s['subs'] = [('Feliz Natal a todos, de coração!', 0.0, 2.8)]; SHOTS.append(s)
s = V('k_bilhete', 0.0, 3.2, cam=(0.45, 0.55, 1.1, 1.3), sfx_at=[('papel', 1.0)]); SHOTS.append(s)
s = V('k_bilhete', 4.95, 4.95, cam=(0.42, 0.58, 1.6, 1.7)); s.update(kind='freeze', dur=1.8, big='31 DEZ • SÓ IDA'); SHOTS.append(s)
SHOTS.append(L('16d1', post=0.3))
SHOTS.append(L('16c', post=0.15))
s = L('16d2', post=0.25); s['flash'] = True; SHOTS.append(s)

# ---------------- render ----------------
CAPS = {}


def clip_frame(src, t):
    if src not in CAPS:
        CAPS.clear()
        cap = cv2.VideoCapture(src); n = int(cap.get(7)); fps = cap.get(5) or 24
        fr = []
        while True:
            ok, f = cap.read()
            if not ok: break
            fr.append(f)
        CAPS[src] = (fr, fps)
    fr, fps = CAPS[src]
    return fr[min(len(fr) - 1, max(0, int(round(t * fps))))]


def view(img, cx, cy, z):
    h, w = img.shape[:2]
    bw = min(w, h * 9 / 16); bh = bw * 16 / 9
    vw, vh = bw / z, bh / z
    x0 = min(max(cx * w - vw / 2, 0), w - vw); y0 = min(max(cy * h - vh / 2, 0), h - vh)
    M = np.float32([[W / vw, 0, -x0 * W / vw], [0, H / vh, -y0 * H / vh]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * 0.78)) ** 2 + ((yy - H / 2) / (H * 0.70)) ** 2)
VIG = cv2.merge([(np.clip(1.0 - 0.36 * np.clip(r - 0.45, 0, 1) ** 1.6, 0, 1) * 255).astype(np.uint8)] * 3)

SUBC = {}


def text_layer(text, font, y, maxw=900):
    key = (text, id(font), y)
    if key in SUBC: return SUBC[key]
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if d.textlength(t, font=font) > maxw and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    lh = int(font.size * 1.25)
    sh = Image.new('L', (W, H), 0); fg = Image.new('L', (W, H), 0)
    ds, df = ImageDraw.Draw(sh), ImageDraw.Draw(fg)
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=font); x = (W - w) / 2; yy_ = y + i * lh
        ds.text((x, yy_ + 3), ln, font=font, fill=255, stroke_width=7, stroke_fill=255)
        df.text((x, yy_), ln, font=font, fill=255)
    sh = cv2.GaussianBlur(np.array(sh), (0, 0), 7).astype(np.float32) / 255 * 0.75
    fg = np.array(fg).astype(np.float32) / 255
    SUBC[key] = (sh[..., None], fg[..., None])
    return SUBC[key]


def apply_text(f, layer, alpha=1.0):
    sh, fg = layer
    f = f.astype(np.float32)
    f = f * (1 - sh * alpha)
    f = f * (1 - fg * alpha) + 255 * fg * alpha
    return f.clip(0, 255).astype(np.uint8)


def sdur(s):
    if s['kind'] in ('still', 'freeze'): return s['dur']
    if s['kind'] in ('senha', 'seq'): return s['dur']
    return (s['t1'] - s['t0']) / s.get('speed', 1.0)


def render(s, u):
    d = sdur(s); p = u / d if d else 0
    if s['kind'] == 'clip':
        f = clip_frame(s['src'], s['t0'] + u * s.get('speed', 1.0))
    elif s['kind'] == 'seq':
        f = clip_frame(s['src'], s['seq'][min(len(s['seq']) - 1, int(round(u * 24)))] / 24)
    elif s['kind'] in ('freeze',):
        f = clip_frame(s['src'], s['t0'])
    elif s['kind'] == 'still':
        f = cv2.imread(s['src'])
    cx, cy, z0, z1 = s['cam']
    f = view(f, cx, cy, z0 + (z1 - z0) * ease(p))
    if s.get('old'):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        f = cv2.addWeighted(f, 0.45, cv2.merge([(g * 0.82).astype(np.uint8), (g * 0.93).astype(np.uint8), g]), 0.55, 0)
    f = cv2.multiply(f, VIG, scale=1 / 255)
    for txt, a, b in s['subs']:
        if a - 0.05 <= u <= b:
            f = apply_text(f, text_layer(txt, FONT, 1530))
    if s.get('title') and u < 2.6:
        al = min(1, u / 0.3, (2.6 - u) / 0.4)
        f = apply_text(f, text_layer(s['title'], FT, 230), al)
    if s.get('big'):
        f = apply_text(f, text_layer(s['big'], FBIG, 860, 1000), min(1, u / 0.25))
    fi, fo = s.get('fade_in', 0), s.get('fade_out', 0)
    k = 1.0
    if fi and u < fi: k = u / fi
    if fo and u > d - fo: k = min(k, (d - u) / fo)
    if k < 1: f = (f.astype(np.float32) * k).astype(np.uint8)
    if s.get('flash') and u > d - 0.12:
        f = np.full_like(f, 255)
    return f


def main():
    stills = '--stills' in sys.argv
    # insert da senha
    for i, s in enumerate(SHOTS):
        if s['kind'] == 'senha':
            info = json.load(open(f'{WK}/senha.json')) if os.path.exists(f'{WK}/senha.json') else None
            if info:
                n = dict(kind='seq', src=f'{WK}/cl/k_maos.mp4', seq=info['seq'], dur=len(info['seq']) / 24, cam=(0.5, 0.5, 1.0, 1.04), subs=[], voice=[])
                n['sfx_at'] = [('toc', t) for t in info['toc']] + [('toc2', t) for t in info['xic']]
                SHOTS[i] = n
            else:
                SHOTS[i] = S(f'{WK}/img/i_pao.png', 1.0)
    t = 0.0; tl = {'shots': [], 'voice': [], 'sfx': [], 'subs': []}
    for s in SHOTS:
        d = sdur(s)
        for f_, a in s['voice']: tl['voice'].append((f_, round(t + a, 3)))
        for nm, a in s.get('sfx_at', []): tl['sfx'].append((nm, round(t + a, 3)))
        for nm, a in s.get('sfx', []): tl['sfx'].append((nm, round(t + a, 3)))
        if 'song' in s: tl['song'] = round(t + s['song'], 3)
        for txt, a, b in s['subs']: tl['subs'].append((txt, round(t + a, 2)))
        tl['shots'].append((s.get('src', '').split('/')[-1], round(t, 2), round(d, 2), s.get('muffle', False)))
        t += d
    tl['total'] = round(t, 3)
    json.dump(tl, open(f'{WK}/timeline.json', 'w'), ensure_ascii=False, indent=0)
    print('total', round(t, 1), 'planos', len(SHOTS))
    if stills:
        os.makedirs(f'{WK}/st', exist_ok=True)
        for i, s in enumerate(SHOTS):
            d = sdur(s)
            for j, u in enumerate((min(0.5, d / 2), d * 0.75)):
                cv2.imwrite(f'{WK}/st/{i:02d}_{j}.jpg', cv2.resize(render(s, u), (270, 480)))
        return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', f'{WK}/video.mp4'],
                         stdin=subprocess.PIPE)
    for s in SHOTS:
        d = sdur(s); n = int(round(d * FPS))
        for k in range(n):
            p.stdin.write(render(s, k / FPS).tobytes())
        CAPS.clear() if len(CAPS) > 6 else None
    p.stdin.close(); p.wait(); print('video ok')


if __name__ == '__main__':
    main()
