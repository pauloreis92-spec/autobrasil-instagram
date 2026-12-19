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
AUD = {k: f'{V2}/{k}.mp3' for k in ['v1', 'v4', 'a3n', 'd6n']}
AUD['v3a'] = f'{V2}/v3a.wav'
for k in ['bc1', 'bd1', 'bd2', 'bc2', 'bd3', 'bc3', 'bd4']:
    AUD[k] = f'{V2}/b_{k}.wav'
if not os.path.exists(AUD['v3a']):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{V2}/v3.mp3', '-af', 'atrim=0:5.68,afade=t=out:st=5.6:d=0.08', AUD['v3a']], check=True)

B.FALAS.update({
    'bc1': 'Tu também tá sozinho?', 'bd1': 'Agora não tô mais.', 'bd2': 'Toma. A metade maior é tua.',
    'bc2': 'Por que tu tá me dando?', 'bd3': 'Porque irmão divide.', 'bc3': 'Dom… tu tá aí?', 'bd4': 'Tô aqui, irmão.'})
# falas longas: legenda em partes (texto, inicio, fim) dentro do audio
SPLIT = {
    'v1': [('Eu era filhote quando fiquei sozinho no ninho.', 0, 2.75), ('O Corvo perdeu os pais num vendaval.', 2.95, 5.4)],
    'v3a': [('Crescemos num quartinho, nos fundos de uma oficina.', 0, 3.1), ('A batida na parede era a nossa senha.', 3.25, 5.75)],
    'v4': [('Quem abriu a porta pra nós foi o pai do Seu Ari.', 0, 2.95), ('Ele me deu o primeiro emprego.', 3.2, 4.75),
           ('E, anos depois, foi o meu primeiro cliente.', 5.0, 7.95)],
    'a3n': [('Esse é o meu pai, Dom.', 0, 1.8), ('No dia em que tu entregou o teu primeiro carro.', 2.05, 4.95)],
    'd6n': [('E essa cadeira vazia…', 0, 1.9), ('eu guardei pro meu irmão.', 2.15, 3.6), ('Ele nunca sentou nela.', 3.85, 5.45)],
}


def adur(k):
    p = AUD.get(k, f'{EP}/a/{k}.mp3')
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)


def V(name, t0, t1, cam=(0.5, 0.45, 1.0, 1.05), lines=(), speed=1.0, **kw):
    return dict(kind='vclip', path=f'{V2}/{name}.mp4', t0=t0, t1=t1, cam=cam, lines=list(lines), speed=speed, fb=True, **kw)


FLASH = [
    V('f1', 0.0, 3.4, (0.5, 0.50, 1.0, 1.10), [('v1', 0.4)], fade_in=True),
    V('f2', 0.6, 4.1, (0.5, 0.42, 1.0, 1.06), sfx=[('vento', 0.0)]),
    V('f3', 0.0, 5.0, (0.5, 0.48, 1.05, 1.18), [('bc1', 0.5), ('bd1', 2.4)]),
    V('f4', 0.0, 5.04, (0.5, 0.78, 1.10, 1.25), [('bd2', 0.3), ('bc2', 2.75), ('bd3', 4.3)], speed=0.78),
    dict(kind='still', img=f'{V2}/f5.png', dur=6.3, cam=(0.52, 0.52, 1.05, 1.32), lines=[('v3a', 0.4)], fb=True),
    V('f6', 0.0, 5.04, (0.5, 0.52, 1.0, 1.08), [('bc3', 1.55), ('bd4', 4.2)], speed=0.9, sfx=[('senha', 0.15), ('resposta', 3.4)]),
    V('f7', 0.6, 4.2, (0.5, 0.52, 1.10, 1.18), [('v4', 0.5)]),
    dict(kind='still', img=f'{V2}/f8.png', dur=5.1, cam=(0.5, 0.50, 1.12, 1.30), lines=[], fb=True, fade_out=True),
]

SHOTS = list(B.SHOTS)
# 1) flashback entra depois de "Eu e o ego dele." (plano 18)
assert SHOTS[18]['src'] == 'corvo_show' and SHOTS[18]['lines'][0][0] == 'c3'
# 2) foto explicada (plano 25): duas cameras e falas novas
assert SHOTS[25]['kind'] == 'still' and 'foto_limpa' in SHOTS[25]['img']
SHOTS[25] = dict(kind='still2', img=f'{WK}/foto_limpa.png', dur=12.2, camA=(0.36, 0.35, 1.32, 1.42), camB=(0.36, 0.60, 1.95, 2.05),
                 tswitch=5.75, lines=[('a3n', 0.6), ('d6n', 6.1)])
SHOTS = SHOTS[:19] + FLASH + SHOTS[19:]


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
            subs += [(f'{k}#{i}', tx, t + a, t + b) for i, (tx, a, b) in enumerate(SPLIT[k])]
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
            if not (s.get('fb') or s['kind'] == 'still2'):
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
