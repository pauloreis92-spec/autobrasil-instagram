#!/usr/bin/env python3
"""Ep. 4 novo, VERSAO 2: flashback animado (Dom e Corvo filhotes) + foto explicada.
Usa as funcoes do build.py. Uso: python3 build2.py [--stills]
"""
import sys, os, json, subprocess
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

EP, WK, W, H, FPS = B.EP, B.WK, B.W, B.H, B.FPS
V2 = f'{WK}/v2'
C = B.C

# audio de cada fala nova
AUD = {}
for k in ['bc1', 'bd1', 'bd2', 'bc3', 'bd4']:
    AUD[k] = f'{V2}/n_{k}.wav'
AUD['a3c'] = f'{V2}/a3c.wav'; AUD['d6c'] = f'{V2}/d6c.wav'
if not os.path.exists(AUD['a3c']):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V2}/a3n.mp3', '-af', 'atrim=0:1.72,afade=t=out:st=1.62:d=0.1', AUD['a3c']], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V2}/d6n.mp3', '-af', 'atrim=0:3.55,afade=t=out:st=3.42:d=0.12', AUD['d6c']], check=True)

B.FALAS.update({
    'bc1': 'Tu também tá sozinho?', 'bd1': 'Agora não tô mais.', 'bd2': 'Toma. A metade maior é tua. Eu nem tô com fome.',
    'bc3': 'Dom… tu tá aí?', 'bd4': 'Tô aqui, irmão.', 'a3c': 'Esse é o meu pai, Dom.'})
SPLIT = {
    'bd2': [('Toma. A metade maior é tua.', 0, 'A'), ('Eu nem tô com fome.', 'A', 'END')],
    'd6c': [('E essa cadeira vazia…', 0, 1.9), ('eu guardei pro meu irmão.', 2.15, 3.7)],
}


def adur(k):
    p = AUD.get(k, f'{EP}/a/{k}.mp3')
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def V(name, t0, t1, cam=(0.5, 0.45, 1.0, 1.05), lines=(), speed=1.0, fb=True, **kw):
    return dict(kind='vclip', path=f'{V2}/{name}.mp4', t0=t0, t1=t1, cam=cam, lines=list(lines), speed=speed, fb=fb, **kw)


FLASH = [
    V('f1', 0.0, 4.6, (0.5, 0.50, 1.0, 1.12), fade_in=True),
    V('f2', 0.4, 4.4, (0.5, 0.42, 1.0, 1.06), sfx=[('vento', 0.0)]),
    # encontro no galho: boca sincronizada no close do Corvo; resposta do Dom em off
    V('f3', 0.0, 1.3, (0.5, 0.48, 1.05, 1.10)),
    V('cu_bc1', 0.15, 4.75, (0.5, 0.42, 1.0, 1.08), [('bc1', 0.25), ('bd1', 2.75)]),
    V('f3', 3.0, 5.0, (0.5, 0.48, 1.12, 1.20)),
    # o pao
    V('f4', 0.0, 1.4, (0.5, 0.78, 1.10, 1.15)),
    V('cu_bd2', 0.15, 4.5, (0.5, 0.45, 1.0, 1.08), [('bd2', 0.25)]),
    V('f4', 3.2, 5.04, (0.5, 0.78, 1.18, 1.26)),
    # a noite: Corvo dorme de barriga cheia, a barriga do Dom ronca
    V('f9', 0.0, 1.5, (0.5, 0.60, 1.10, 1.18), dark_in=True),
    V('fb', 0.0, 5.04, (0.45, 0.55, 1.0, 1.12), sfx=[('ronco', 0.45), ('ronco', 2.6)]),
    V('f9', 2.3, 5.04, (0.5, 0.60, 1.30, 1.50), speed=0.72, dark_out=True),
    # o velhinho
    V('f7', 0.5, 4.6, (0.5, 0.52, 1.10, 1.18), dark_in=True),
    dict(kind='still', img=f'{V2}/f8.png', dur=2.8, cam=(0.5, 0.50, 1.12, 1.26), lines=[], fb=True),
    dict(kind='still', img=f'{V2}/f5.png', dur=3.0, cam=(0.52, 0.52, 1.05, 1.22), lines=[], fb=True),
    # a senha: Corvo bate na parede, Dom responde
    V('fk', 0.0, 3.3, (0.42, 0.42, 1.0, 1.10), [('bc3', 2.0)], speed=0.85, sfx=[('senha', 0.35)]),
    V('f6', 2.6, 4.0, (0.30, 0.50, 1.35, 1.45), sfx=[('resposta', 0.35)]),
    V('fk', 3.3, 5.04, (0.42, 0.50, 1.08, 1.16), [('bd4', 0.3)], speed=0.8),
    # corte seco: o mesmo toque, hoje, no balcao da loja
    V('kb', 0.25, 1.95, (0.5, 0.58, 1.25, 1.40), fb=False, sfx=[('senha', 0.30)]),
]

SHOTS = list(B.SHOTS)
# foto explicada (duas cameras, falas curtas)
i = next(i for i, x in enumerate(SHOTS) if x['kind'] == 'still' and 'foto_limpa' in x.get('img', ''))
SHOTS[i] = dict(kind='still2', img=f'{WK}/foto_limpa.png', dur=9.2, camA=(0.36, 0.35, 1.32, 1.45), camB=(0.36, 0.60, 1.95, 2.05),
                tswitch=3.9, lines=[('a3c', 0.6), ('d6c', 4.6)])
# abertura da senha: Corvo BATENDO no balcao (animado), no lugar da imagem parada
assert SHOTS[3]['kind'] == 'still' and 'corvo_chapeu' in SHOTS[3]['img']
SHOTS[3] = V('kb', 0.0, 2.7, (0.5, 0.58, 1.0, 1.30), fb=False, sfx=[('senha', 0.55)])
# corta a troca "Quer ver por dentro? / Travou? / A foto..." (Paulo achou sem nexo)
SHOTS = [x for x in SHOTS if not (x.get('lines') and x['lines'][0][0] in ('f2', 'l2', 'f3'))]
# flashback entra depois de "Eu e o ego dele."
i = next(i for i, x in enumerate(SHOTS) if x.get('lines') and x['lines'][0][0] == 'c3')
SHOTS = SHOTS[:i + 1] + FLASH + SHOTS[i + 1:]


def sdur(s):
    if s['kind'] == 'vclip':
        return round(((s['t1'] - s['t0']) / s['speed']) * FPS) / FPS
    if s['kind'] == 'still2':
        return round(s['dur'] * FPS) / FPS
    return B.sdur(s)


TINT = np.zeros((H, W, 3), np.uint8); TINT[:] = (236, 248, 255)  # leve tom quente (BGR)


def render(s, u):
    d = sdur(s); p = u / max(d, 1e-6); k = s['kind']
    if k == 'vclip':
        cx, cy, z0, z1 = s['cam']
        f = B.grade(B.view(B.clip_frame(s['path'], s['t0'] + u * s['speed']), cx, cy, z0 + (z1 - z0) * p))
    elif k == 'still2':
        a = B.ease((u - s['tswitch']) / 1.6)
        ca, cb = s['camA'], s['camB']
        za = ca[2] + (ca[3] - ca[2]) * min(u / s['tswitch'], 1); zb = cb[2] + (cb[3] - cb[2]) * max(0, (u - s['tswitch']) / (d - s['tswitch']))
        cx = ca[0] + (cb[0] - ca[0]) * a; cy = ca[1] + (cb[1] - ca[1]) * a; z = za * (zb / za) ** a
        f = B.grade(B.view(B.img(s['img']), cx, cy, z, cv2.INTER_LANCZOS4))
    else:
        f = B.render(s, u)
    if s.get('fb'):
        f = cv2.multiply(f, TINT, scale=1 / 255.0)
        if s.get('fade_in') and u < 0.5:
            a = u / 0.5; f = cv2.addWeighted(f, a, np.full_like(f, 255), 1 - a, 0)
        if s.get('dark_out') and u > d - 1.6:
            a = max(0.0, (d - u) / 1.6); f = cv2.convertScaleAbs(f, alpha=a)
        if s.get('dark_in') and u < 0.6:
            f = cv2.convertScaleAbs(f, alpha=u / 0.6)
        if s.get('fade_out') and u > d - 0.5:
            a = (d - u) / 0.5; f = cv2.addWeighted(f, a, np.full_like(f, 255), 1 - a, 0)
    return f


# clip_frame do build le EP/ls/<src>.mp4; aqui aceita caminho inteiro
_orig_cf = B.clip_frame


def clip_frame(src, t):
    if src.startswith('/'):
        if src not in B.CAPS:
            B.CAPS[src] = [cv2.VideoCapture(src), -2, None]
        cap, last, fr = B.CAPS[src]
        n = min(int(round(t * 24)), int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1)
        if n != last:
            if n != last + 1:
                cap.set(cv2.CAP_PROP_POS_FRAMES, n)
            ok, f = cap.read()
            if ok:
                fr = f
            B.CAPS[src][1], B.CAPS[src][2] = n, fr
        return fr
    return _orig_cf(src, t)


B.clip_frame = clip_frame


def main():
    stills = '--stills' in sys.argv
    T = 0
    for s in SHOTS:
        s['T'] = T; T += sdur(s)
    total = T
    cues = [(k, round(s['T'] + off, 3), adur(k)) for s in SHOTS for k, off in s['lines']]
    sfx = [(n, round(s['T'] + off, 3)) for s in SHOTS for n, off in s.get('sfx', [])]
    subs = []
    for k, t, d in cues:
        if k in SPLIT:
            mk = lambda v: d * 0.58 if v == 'A' else (d + 0.15 if v == 'END' else v)
            subs += [(f'{k}#{i}', tx, t + mk(a), t + mk(b)) for i, (tx, a, b) in enumerate(SPLIT[k])]
        else:
            subs.append((k, B.FALAS[k], t - 0.05, t + d + 0.18))
    for key, tx, a, b in subs:
        B.FALAS[key] = tx
    fb0 = next(s['T'] for s in SHOTS if s.get('fb')); fb1 = max(s['T'] + sdur(s) for s in SHOTS if s.get('fb'))
    json.dump(dict(total=total, cues=cues, sfx=sfx, fb=[fb0, fb1], aud={k: AUD.get(k, f'{EP}/a/{k}.mp3') for k, _, _ in cues},
                   subs=[(tx, a, b) for _, tx, a, b in subs]), open(f'{WK}/timeline2.json', 'w'), indent=0, ensure_ascii=False)
    print('total', round(total, 2), 'planos', len(SHOTS), 'flashback', round(fb0, 2), round(fb1, 2))

    def frame(s, u):
        f = render(s, u); g = s['T'] + u
        for key, tx, a, b in subs:
            if a <= g <= b:
                B.draw_sub(f, key)
        return f
    if stills:
        os.makedirs(f'{WK}/st2', exist_ok=True)
        for i, s in enumerate(SHOTS):
            if not (s.get('fb') or s['kind'] in ('still2', 'vclip')):
                continue
            for j, fr in enumerate([0.3, 0.8] if s['kind'] != 'still2' else [0.2, 0.85]):
                cv2.imwrite(f'{WK}/st2/{i:02d}_{j}.jpg', cv2.resize(frame(s, sdur(s) * fr), (270, 480), interpolation=cv2.INTER_AREA))
        return
    tmp = f'{WK}/video2_tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for s in SHOTS:
        for i in range(int(round(sdur(s) * FPS))):
            ff.stdin.write(frame(s, i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    os.replace(tmp, f'{WK}/video2.mp4'); print('video ok')


if __name__ == '__main__':
    main()
