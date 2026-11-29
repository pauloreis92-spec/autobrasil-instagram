"""Motor de montagem da série A Águia (1080x1920, 24 fps).
Uso: from motor import *; render(segs, cues, subs, out, title=dict(...))
"""
import cv2, numpy as np, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 24
FI = '/home/claude/marca/inter_pkg/files/inter-latin-%d-normal.woff'
FC = '/tmp/fnt/fontsource-cinzel-5.3.0/files/cinzel-latin-%d-normal.woff'
LOGO = Image.open('/home/claude/autobrasil-instagram/marca/logo.png').convert('RGBA')

def font(p, w, s): return ImageFont.truetype(p % w, s)

class Vid:
    def __init__(s, f, t0=0.0, speed=1.0):
        s.f = f; s.fr = None; s.t0 = t0; s.speed = speed
    def load(s):
        cap = cv2.VideoCapture(s.f); s.fps = cap.get(cv2.CAP_PROP_FPS) or 24; s.fr = []
        while True:
            ok, x = cap.read()
            if not ok: break
            s.fr.append(x)
    def free(s): s.fr = None
    def get(s, t):
        if s.fr is None: s.load()
        i = min(int(round((s.t0 + t * s.speed) * s.fps)), len(s.fr) - 1); return s.fr[max(i, 0)]

class Img:
    def __init__(s, f): s.im = cv2.imread(f)
    def get(s, t): return s.im

def crop(img, c, w):
    h0, w0 = img.shape[:2]
    cw = w * w0; ch = cw * 16 / 9
    if ch > h0: ch = h0; cw = ch * 9 / 16
    x = c[0] * w0 - cw / 2; y = c[1] * h0 - ch / 2
    x = min(max(x, 0), w0 - cw); y = min(max(y, 0), h0 - ch)
    sx = W / cw
    M = np.float32([[sx, 0, -x * sx], [0, sx, -y * sx]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def ease(u): return u * u * (3 - 2 * u)
def seg(d, src, c0=(0.5, 0.5), w0=1.0, c1=None, w1=None, kind=None):
    return dict(d=d, src=src, c0=c0, w0=w0, c1=c1 or c0, w1=w1 or w0, kind=kind)

def rgba(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def wrap(d, txt, f, maxw):
    words = txt.split(); lines = []; cur = ''
    for w_ in words:
        tt = (cur + ' ' + w_).strip()
        if d.textlength(tt, font=f) <= maxw: cur = tt
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def speech_span(f):
    out = subprocess.run(['ffmpeg', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    D = dur(f); starts = []; ends = []
    for line in out.splitlines():
        if 'silence_start' in line: starts.append(float(line.split('silence_start:')[1].split()[0]))
        if 'silence_end' in line: ends.append(float(line.split('silence_end:')[1].split('|')[0]))
    a = 0.0; b = D
    if ends and starts and starts[0] < 0.05: a = ends[0]
    if starts and starts[-1] > D * 0.5 and (len(ends) < len(starts) or ends[-1] >= D - 0.05): b = starts[-1]
    return a, b

def voiced(f):
    out = subprocess.run(['ffmpeg', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.18', '-f', 'null', '-'], capture_output=True, text=True).stderr
    D = dur(f); sil = []; st = None
    for line in out.splitlines():
        if 'silence_start' in line: st = float(line.split('silence_start:')[1].split()[0])
        if 'silence_end' in line and st is not None: sil.append((st, float(line.split('silence_end:')[1].split('|')[0]))); st = None
    if st is not None: sil.append((st, D))
    segs = []; t = 0.0
    for a, b in sil:
        if a - t > 0.08: segs.append((t, a))
        t = b
    if D - t > 0.08: segs.append((t, D))
    return segs

def phrases(txt):
    out = []; cur = ''
    for w_ in txt.split():
        cur = (cur + ' ' + w_).strip()
        if w_[-1] in '.?!…': out.append(cur); cur = ''
    if cur: out.append(cur)
    return out

def chunks(txt, maxc=22):
    txt = txt.replace('Auto Brasil', 'Auto\u00a0Brasil')
    ws = txt.split(' '); out = []; cur = []
    for w_ in ws:
        if cur and (len(' '.join(cur + [w_])) > maxc or cur[-1][-1] in '.?!…'): out.append(' '.join(cur)); cur = []
        cur.append(w_)
    if cur: out.append(' '.join(cur))
    return [o.replace('\u00a0', ' ') for o in out]

def chunk_img(txt):
    im = rgba(); d = ImageDraw.Draw(im); f = font(FI, 700, 46)
    x = (W - d.textlength(txt, font=f)) / 2; y = 1430
    sh = rgba(); ds = ImageDraw.Draw(sh); ds.text((x, y + 3), txt, font=f, fill=(0, 0, 0, 200)); sh = sh.filter(ImageFilter.GaussianBlur(5))
    im = Image.alpha_composite(sh, im); d = ImageDraw.Draw(im)
    d.text((x, y), txt, font=f, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(10, 10, 10, 230))
    return np.array(im)

def _dist(a, b, txt):
    cs = chunks(txt); tot = sum(len(c) for c in cs); t = a; res = []
    for c in cs:
        dt = (b - a) * len(c) / tot; res.append((t, t + dt, chunk_img(c))); t += dt
    return res

def sub_track(f, txt):
    ph = phrases(txt); vs = voiced(f)
    if len(ph) > 1 and len(vs) == len(ph):
        res = []
        for p_, (a, b) in zip(ph, vs): res += _dist(a, b, p_)
        return res
    a, b = speech_span(f)
    return _dist(a, b, txt)

def sub_img(txt):
    im = rgba(); d = ImageDraw.Draw(im); f = font(FI, 600, 50)
    ls = wrap(d, txt, f, 860); lh = 64; y0 = 1470 - len(ls) * lh // 2
    sh = rgba(); ds = ImageDraw.Draw(sh)
    for k, l in enumerate(ls):
        x = (W - d.textlength(l, font=f)) / 2; ds.text((x, y0 + k * lh), l, font=f, fill=(0, 0, 0, 230))
    sh = sh.filter(ImageFilter.GaussianBlur(6)); im = Image.alpha_composite(sh, im); d = ImageDraw.Draw(im)
    for k, l in enumerate(ls):
        x = (W - d.textlength(l, font=f)) / 2
        d.text((x, y0 + k * lh), l, font=f, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    return np.array(im)

def center_text(lines, y, fill=(255, 255, 255, 255), glow=True):
    im = rgba(); d = ImageDraw.Draw(im)
    for l, ff, dy in lines:
        d.text(((W - d.textlength(l, font=ff)) / 2, y + dy), l, font=ff, fill=fill)
    if glow:
        g = im.filter(ImageFilter.GaussianBlur(10)); a = np.array(g); a[..., :3] = 0; a[..., 3] = (a[..., 3] * 0.8).astype(np.uint8)
        im = Image.alpha_composite(Image.fromarray(a), im)
    return np.array(im)

USE_LOGO = True

def wm():
    if not USE_LOGO: return np.array(rgba())
    im = rgba(); lw = 170; l = LOGO.resize((lw, int(lw * LOGO.height / LOGO.width)), Image.LANCZOS)
    a = np.array(l); a[..., 3] = (a[..., 3] * 0.72).astype(np.uint8); im.alpha_composite(Image.fromarray(a), (W - lw - 80, 230))
    return np.array(im)

def placa():
    im = rgba(); d = ImageDraw.Draw(im); x, y, w, h = 80, 1180, 600, 150
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(23, 62, 140, 235), outline=(255, 255, 255, 255), width=6)
    d.text((x + 34, y + 22), 'Av. Belizário Ramos', font=font(FI, 700, 46), fill='white')
    d.text((x + 34, y + 86), 'Lages · SC', font=font(FI, 500, 30), fill=(220, 230, 255))
    sh = im.filter(ImageFilter.GaussianBlur(12)); a = np.array(sh); a[..., :3] = 0; a[..., 3] = (a[..., 3] * 0.6).astype(np.uint8)
    return np.array(Image.alpha_composite(Image.fromarray(a), im))

def bg_title():
    g = np.zeros((H, W, 3), np.float32)
    yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
    base = np.clip(1 - np.sqrt(xx ** 2 + ((yy - 0.42) * 1.6) ** 2), 0, 1)
    g[..., 0] = 10 + 40 * base; g[..., 1] = 12 + 28 * base; g[..., 2] = 20 + 18 * base
    return g.astype(np.uint8)

def gold_text(t, y, size):
    fA = font(FC, 800, size); mask = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(mask)
    dm.text(((W - dm.textlength(t, font=fA)) / 2, y), t, font=fA, fill=255)
    ys = np.linspace(0, 1, H)[:, None]; c1 = np.array([255, 226, 140]); c2 = np.array([196, 138, 42])
    tt = np.clip((ys - y / H) / 0.08, 0, 1)
    grad = np.zeros((H, W, 4), np.uint8)
    grad[..., :3] = (c1 * (1 - tt)[..., None] + c2 * tt[..., None]).astype(np.uint8) * np.ones((1, W, 1), np.uint8)
    grad[..., 3] = np.array(mask)
    gl = Image.fromarray(grad).filter(ImageFilter.GaussianBlur(14)); ga = np.array(gl); ga[..., 3] = (ga[..., 3] * 0.55).astype(np.uint8)
    return np.array(Image.alpha_composite(Image.fromarray(ga), Image.fromarray(grad)))

def title_layers(line3, footer, logo_y=960):
    L = [gold_text('A ÁGUIA', 620, 150)]
    fB = font(FC, 600, 52); L.append(center_text([('ALÉM DO HORIZONTE', fB, 0)], 810, fill=(235, 225, 200, 255)))
    if USE_LOGO:
        lw = 330; l = LOGO.resize((lw, int(lw * LOGO.height / LOGO.width)), Image.LANCZOS); im = rgba(); im.alpha_composite(l, ((W - lw) // 2, logo_y)); L.append(np.array(im))
    fC = font(FI, 400, 40); L.append(center_text([(line3, fC, 0)], 1250, fill=(230, 230, 235, 255)))
    fD = font(FI, 500, 32); L.append(center_text([(footer, fD, 0)], 1620, fill=(190, 200, 215, 255), glow=False))
    return L

def vinheta_layers():
    L = [gold_text('A ÁGUIA', 760, 120)]
    fB = font(FC, 600, 44); L.append(center_text([('ALÉM DO HORIZONTE', fB, 0)], 920, fill=(235, 225, 200, 255)))
    fD = font(FI, 500, 34); L.append(center_text([('uma série Auto Brasil', fD, 0)], 1010, fill=(200, 210, 225, 255), glow=False))
    return L

def comp(fr, ov, a):
    if a <= 0: return fr
    al = ov[..., 3:4].astype(np.float32) / 255 * a
    return (fr.astype(np.float32) * (1 - al) + ov[..., 2::-1].astype(np.float32) * al).astype(np.uint8)
def fade(t, a, b, fi=0.3, fo=0.3):
    if t < a or t > b: return 0
    return min(1, (t - a) / fi if fi else 1, (b - t) / fo if fo else 1)

def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def render(segs, cues_spec, subs, out, title=None, opening=None, placa_seg=None, fade_out_before=None):
    st = []; t = 0
    for s in segs: st.append(t); t += s['d']
    TOT = t
    cues = []
    for f, si, off, vol in cues_spec:
        cues.append(dict(f=f, t=max(0, st[si] + off), vol=vol, d=dur(f)))
    SUB = {}
    for cu in cues:
        k = cu['f'].split('/')[-1]
        if k in subs and k not in SUB: SUB[k] = sub_track(cu['f'], subs[k])
    WM = wm(); PL = placa(); BG = bg_title()
    TL = title_layers(*title) if title else None
    VL = vinheta_layers()
    OPS = [(center_text([(l, font(FI, wt, sz), dy) for l, wt, sz, dy in o['lines']], o['y']), o['a'], o['b']) for o in (opening or [])]
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out + '_mudo.mp4'], stdin=subprocess.PIPE)
    N = int(round(TOT * FPS))
    for n in range(N):
        t = n / FPS
        si = max(k for k in range(len(segs)) if st[k] <= t + 1e-9); s = segs[si]; lt = t - st[si]; u = ease(min(1, lt / s['d']))
        if si > 0 and lt < 1.0 / FPS:
            pv = segs[si - 1]['src']
            if isinstance(pv, Vid) and not any(x['src'] is pv for x in segs[si:]): pv.free()
        if s['kind'] == 'title':
            fr = BG.copy()
            for L, a0 in zip(TL, [0.3, 0.9, 1.5, 2.3, 2.9]): fr = comp(fr, L, fade(lt, a0, s['d'] - 0.25, 0.6, 0.4))
        elif s['kind'] == 'vinheta':
            fr = BG.copy()
            for L, a0 in zip(VL, [0.1, 0.4, 0.7]): fr = comp(fr, L, fade(lt, a0, s['d'] - 0.15, 0.35, 0.3))
        else:
            c = (s['c0'][0] + (s['c1'][0] - s['c0'][0]) * u, s['c0'][1] + (s['c1'][1] - s['c0'][1]) * u); w_ = s['w0'] + (s['w1'] - s['w0']) * u
            fr = crop(s['src'].get(lt), c, w_)
            fr = comp(fr, WM, 1.0)
        if t < 0.25: fr = (fr * (0.4 + 0.6 * t / 0.25)).astype(np.uint8)  # primeiro quadro já visível
        if fade_out_before is not None and si == fade_out_before and lt > s['d'] - 0.35: fr = (fr * max(0, (s['d'] - lt) / 0.35)).astype(np.uint8)
        if si > 0 and segs[si - 1]['kind'] == 'title' and lt < 0.4: fr = (fr * (lt / 0.4)).astype(np.uint8)
        if t > TOT - 0.7: fr = (fr * max(0, (TOT - t) / 0.7)).astype(np.uint8)
        for O, a, b in OPS: fr = comp(fr, O, fade(t, a, b, 0.4, 0.3))
        if placa_seg is not None and si == placa_seg: fr = comp(fr, PL, fade(lt, 0.8, s['d'] - 0.4, 0.5, 0.5))
        for cu in cues:
            k = cu['f'].split('/')[-1]
            if k in SUB and cu['t'] <= t <= cu['t'] + cu['d'] + 0.2:
                for a0, b0, img in SUB[k]:
                    if cu['t'] + a0 - 0.04 <= t < cu['t'] + b0 + 0.04: fr = comp(fr, img, 1.0); break
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    json.dump(dict(cues=cues, tot=TOT), open(out + '_cues.json', 'w'))
    return TOT, cues

def mix(out, tot, cues, music, music_start=0.0, music_vol=0.40):
    ins = ['-ss', str(music_start), '-i', music]; fv = []; vo = []; sf = []
    for k, cu in enumerate(cues):
        ins += ['-i', cu['f']]; ms = int(cu['t'] * 1000); lab = f'c{k}'
        fv.append(f"[{k+1}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={cu['vol']},adelay={ms}|{ms},apad=whole_dur={tot}[{lab}]")
        (sf if 'sfx_' in cu['f'] else vo).append(f'[{lab}]')
    fv.append(''.join(vo) + f"amix=inputs={len(vo)}:normalize=0,asplit=2[vox][vkey]")
    if sf: fv.append(''.join(sf) + f"amix=inputs={len(sf)}:normalize=0[sfx]")
    fv.append(f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={music_vol},apad=whole_dur={tot},atrim=0:{tot},afade=t=in:d=0.6,afade=t=out:st={tot-2.0}:d=2.0[mus]")
    fv.append("[mus][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[musd]")
    fv.append(f"[vox]{'[sfx]' if sf else ''}[musd]amix=inputs={3 if sf else 2}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{tot}[out]")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fv), '-map', '[out]', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', out + '_audio.m4a'], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', out + '_mudo.mp4', '-i', out + '_audio.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out + '.mp4'], check=True)
