#!/usr/bin/env python3
# Ep5 v2 - montagem. python3 build2.py [--stills]
import sys, os, json, subprocess
sys.path.insert(0, '/home/claude/ep5work')
sys.argv_saved = list(sys.argv); sys.argv = sys.argv[:1]
import build as B
sys.argv = sys.argv_saved
import cv2, numpy as np
from PIL import ImageFont

WK = '/home/claude/ep5work'; V2 = f'{WK}/v2'
W, H, FPS = 1080, 1920, 24
FEND = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 54)
FEND2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 84)
FEND3 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Light.otf', 44)

T2 = {'A_b1': 'Acho que tá na hora dele saber, Dom.', 'A_d': 'Tu acha?', 'A_b2': 'Já passou da hora.',
      'B_c': 'Tudo isso pra quê?', 'B_b': 'Olha as etiquetas.', 'D_c': 'Tu comprou um presente pra mim… todo ano?',
      'E_d': 'Todo Natal… eu achava que tu ia voltar.', 'F_c': 'Eu achei que tu tinha me esquecido…', 'F_d': 'Nunca.',
      'G_ck': 'Quando a gente crescer, vai ter uma árvore dessas?', 'G_dk': 'Vai ter uma maior ainda!',
      'H_ck': 'E presente? … Promete?', 'H_dk': 'Todo ano! … Prometo, irmão.',
      'I_c': 'Tu cumpriu…', 'I_d': 'Eu prometi.', 'J_f1': 'Tu tá chorando, Tião?', 'J_t1': 'Não. É alergia.',
      'J_f2': 'A quê?', 'J_t2': 'A família feliz, aparentemente.', 'Z_c': 'Que foi?',
      'Z_d': 'O melhor presente que eu ganhei este ano… entrou por aquela porta.', 'H2_d': 'Ninguém sabe do galho velho.'}
SEG = {}
for c in ('L_dom', 'L_corvo', 'L_ck', 'L_dk', 'L_tiao'):
    for k, v in json.load(open(f'{V2}/lip/{c}.json')).items(): SEG[k] = (c, v[0], v[1])


def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def LN(line, pre=0.2, post=0.35, cam=(0.5, 0.45, 1.05, 1.12), **kw):  # fala com boca (clipe novo)
    c, a, b = SEG[line]; t0 = max(0.0, a - pre)
    return dict(kind='clip', src=f'{V2}/cl/{c}.mp4', t0=t0, t1=b + post, cam=cam,
                subs=[(T2[line], a - t0, b - t0 + 0.15)], voice=[(f'{V2}/lip/{line}.wav', a - t0)], **kw)


def VN(src, t0, t1, cam=(0.5, 0.5, 1.0, 1.06), **kw):
    return dict(kind='clip', src=f'{V2}/cl/{src}.mp4', t0=t0, t1=t1, cam=cam, subs=[], voice=[], **kw)


def SI(img, d, cam=(0.5, 0.5, 1.0, 1.08), **kw):
    return dict(kind='still', src=f'{V2}/img/{img}', dur=d, cam=cam, subs=[], voice=[], **kw)


def OFF2(shot, line, at, wav=None, txt=None):
    f = wav or f'{V2}/lip/{line}.wav'
    shot['voice'].append((f, at)); shot['subs'].append((txt or T2[line], at, at + dur(f) + 0.15)); return shot


# partes da Fox e do Tião
os.makedirs(f'{V2}/parts', exist_ok=True)
def cut(src, a, b, out):
    if not os.path.exists(out): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ss', str(a), '-to', str(b), out], check=True)
    return out
JF1 = cut(f'{V2}/lip/J_f.wav', 0, 1.62, f'{V2}/parts/J_f1.wav'); JF2 = cut(f'{V2}/lip/J_f.wav', 1.88, 2.58, f'{V2}/parts/J_f2.wav')

CD = (0.45, 0.38, 1.12, 1.2)          # close do Dom
CC = (0.44, 0.27, 1.6, 1.66)          # Corvo só rosto (sem o porta-retrato)
CC2 = (0.5, 0.42, 1.08, 1.15)         # Corvo com o porta-retrato
CK = (0.36, 0.62, 1.55, 1.62); CDK = (0.42, 0.56, 1.5, 1.58); CT = (0.47, 0.42, 1.12, 1.2)
SH = []
# ---------- Bloco 1: chuva (v1) com chamada ----------
s = B.L('01c', pre=0.02); s['sfx'] = [('chuva', 0)]; s['title'] = 'ELE FOI EMBORA SEM SE DESPEDIR…'; SH.append(s)
SH.append(B.L('01d', pre=0.25, post=0.55))
SH.append(B.L('02c'))
SH.append(B.L('02d', post=0.5, sfx_at=[('chaves', 1.7)]))
SH.append(B.L('03t1')); SH.append(B.L('03d')); SH.append(B.L('03t2', post=0.45))
SH.append(B.L('04d1'))
SH.append(B.L('04c')); SH.append(B.L('04d2', post=0.9, sfx_at=[('piano2', 0.8)]))
SH.append(B.L('05c', pre=0.3)); SH.append(B.L('05d', post=0.25))
SH.append(B.V('k_porta', 0.0, 2.5, cam=(0.5, 0.45, 1.05, 1.12), fade_out=0.4, sfx_at=[('sino', 1.9)]))
# ---------- Bloco 2: showroom 24/12 (v1) ----------
s = B.L('06t1', pre=0.5); s['title'] = '24 DE DEZEMBRO • LAGES'; s['fade_in'] = 0.35; SH.append(s)
SH.append(B.L('06f', post=0.1)); SH.append(B.L('06t2', post=0.45))
SH.append(B.L('07l1')); SH.append(B.L('07a')); SH.append(B.L('07l2', post=0.25))
SH.append(B.L('08f')); SH.append(B.L('08a', post=0.15))
SH.append(B.V('k_foto', 1.2, 5.0, cam=(0.5, 0.48, 1.05, 1.15), sfx_at=[('click', 3.2)]))
SH.append(B.L('09a', post=0.4)); SH.append(B.L('09l')); SH.append(B.L('09c', post=0.12))
SH.append(B.L('10d')); SH.append(B.L('10c')); SH.append(B.L('10l', post=0.8, sfx_at=[('bipes', 1.15)]))
# ---------- Bloco 3: a porta dos fundos e os presentes ----------
s = B.V('k_cadeira', 0.0, 2.7, cam=(0.5, 0.5, 1.0, 1.06), sfx_at=[('chaves', 0.0)]); OFF2(s, 'A_b1', 0.35); SH.append(s)
SH.append(LN('A_d', pre=0.15, post=0.45, cam=CD))
s = VN('k_sala', 0.0, 2.6, cam=(0.5, 0.5, 1.0, 1.05), sfx_at=[('porta', 0.0), ('sino', 0.4)], music=0.2); OFF2(s, 'A_b2', 0.3); SH.append(s)
SH.append(VN('k_sala', 2.6, 4.3, cam=(0.5, 0.5, 1.05, 1.12)))
SH.append(LN('B_c', pre=0.15, post=0.3, cam=CC))
s = SI('presentes.png', 2.0, cam=(0.5, 0.72, 1.6, 1.75)); OFF2(s, 'B_b', 0.2); SH.append(s)
SH.append(SI('tag_2018.png', 2.6, cam=(0.42, 0.62, 2.0, 2.3), sfx_at=[('papel', 0.1), ('piano2', 0.5)]))
SH.append(SI('tag_2019.png', 0.75, cam=(0.42, 0.62, 2.4, 2.5)))
SH.append(SI('tag_2020.png', 0.75, cam=(0.42, 0.62, 2.4, 2.5)))
SH.append(SI('tag_2021.png', 0.75, cam=(0.42, 0.62, 2.4, 2.5)))
SH.append(SI('presentes.png', 1.8, cam=(0.5, 0.78, 1.9, 1.3), subs_fixed=[('…e assim até 2026.', 0.2, 1.75)]))
SH.append(LN('D_c', pre=0.2, post=0.6, cam=CC))
SH.append(LN('E_d', pre=0.3, post=0.8, cam=CD))
s = SI('retrato.png', 2.8, cam=(0.5, 0.42, 1.05, 1.25), sfx_at=[('papel', 0.0)]); SH.append(s)
SH.append(LN('F_c', pre=0.2, post=0.35, cam=CC2))
SH.append(LN('F_d', pre=0.15, post=0.8, cam=CD))
# flashback de Natal
SH.append(SI('flash.png', 2.5, cam=(0.5, 0.5, 1.12, 1.0), old=True, dissolve=0.6))
SH.append(LN('G_ck', pre=0.25, post=0.3, cam=CK, old=True))
SH.append(LN('G_dk', pre=0.15, post=0.35, cam=CDK, old=True))
SH.append(LN('H_ck', pre=0.15, post=0.3, cam=CK, old=True))
SH.append(LN('H_dk', pre=0.15, post=0.5, cam=CDK, old=True))
SH.append(SI('flash.png', 1.9, cam=(0.5, 0.42, 1.0, 1.25), old=True, glow_out=1.2))
# promessa cumprida
SH.append(LN('I_c', pre=0.3, post=0.5, cam=CC2, glow_in=0.5))
SH.append(LN('I_d', pre=0.2, post=0.4, cam=CD))
SH.append(VN('k_abraco', 0.0, 5.0, cam=(0.5, 0.45, 1.0, 1.1)))
# Tião e Fox
s = SI('tiao_porta.png', 1.9, cam=(0.47, 0.42, 1.12, 1.15), music_end=True); OFF2(s, 'J_f1', 0.15, JF1, T2['J_f1']); SH.append(s)
s = VN('L_tiao', 0.0, 7.35, cam=CT)
s['voice'].append((f'{V2}/lip/J_t.wav', 0.0))
s['subs'] += [(T2['J_t1'], 1.0, 2.95), (T2['J_t2'], 4.1, 7.3)]
OFF2(s, 'J_f2', 3.05, JF2, T2['J_f2']); SH.append(s)
# o pão (v1)
SH.append(B.L('12c'))
SH.append(B.V('k_pao', 0.8, 3.8, cam=(0.5, 0.42, 1.15, 1.22), sfx_at=[('papel', 0.2)]))
SH.append(B.L('12d2', post=0.6))
SH.append(B.L('13c', post=0.9, sfx_at=[('ronco', 2.05)]))
SH.append(B.L('13d', post=0.2))
SH.append(dict(kind='senha'))
# ---------- Bloco 4: canção de Natal (15 s) ----------
s = SI('estrela.png', 3.2, cam=(0.45, 0.35, 1.05, 1.15), lightup=0.9, song=0.0)
s['subs'] = [('Auto Brasil, ê-ê! Feliz Natal pra gente!', 0.2, 3.2)]; SH.append(s)
s = B.V('k_familia', 0.2, 3.9, cam=(0.5, 0.48, 1.25, 1.35))
s['subs'] = [('Auto Brasil, ê-ê! Feliz Natal pra gente!', 0.0, 1.0), ('Auto Brasil, ê-ê! Lages vai pra frente!', 1.0, 3.7)]; SH.append(s)
s = B.V('k_trio', 0.0, 4.0, cam=(0.5, 0.45, 1.0, 1.08))
s['subs'] = [('Auto Brasil, ê-ê! Lages vai pra frente!', 0.0, 0.6), ('Feliz Natal a todos, de coração!', 0.7, 4.0)]; SH.append(s)
s = SI('cantam.png', 3.9, cam=(0.5, 0.4, 1.05, 1.15))
s['subs'] = [('Feliz Natal a todos, de coração!', 0.0, 3.6)]; SH.append(s)
# ---------- a frase final ----------
SH.append(LN('Z_c', pre=0.3, post=0.3, cam=CC2, inst=0.0))
SH.append(LN('Z_d', pre=0.2, post=1.0, cam=CD))
SH.append(SI('cantam.png', 4.6, cam=(0.5, 0.4, 1.15, 1.22), endcard=True, dim=0.45))
# ---------- gancho ----------
SH.append(SI('celular_msg.png', 3.2, cam=(0.46, 0.45, 2.0, 2.2), sfx_at=[('vibra', 0.0)], hook=0.0))
s = SI('leem.png', 3.0, cam=(0.5, 0.4, 1.1, 1.2)); OFF2(s, 'H2_d', 0.45); SH.append(s)
SH.append(dict(kind='black', dur=0.9, cam=(0.5, 0.5, 1, 1), subs=[], voice=[], sfx_at=[('piano2', 0.0)]))

STILL = {}


def get_still(p):
    if p not in STILL: STILL[p] = cv2.imread(p)
    return STILL[p]


def render(s, u):
    if s['kind'] == 'black': return np.zeros((H, W, 3), np.uint8)
    if s['kind'] == 'still':
        d = s['dur']; p = u / d
        f = get_still(s['src'])
        cx, cy, z0, z1 = s['cam']
        f = B.view(f, cx, cy, z0 + (z1 - z0) * B.ease(p))
        if s.get('old'):
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            f = cv2.addWeighted(f, 0.6, cv2.merge([(g * 0.8).astype(np.uint8), (g * 0.93).astype(np.uint8), g]), 0.4, 0)
        if s.get('lightup') is not None:
            k = B.ease((u - s['lightup']) / 1.2)
            small = cv2.resize(f, (W // 4, H // 4)); bl = cv2.GaussianBlur(small, (0, 0), 9); bl = cv2.resize(bl, (W, H))
            warm = cv2.addWeighted(f, 1.0, bl, 0.9 * k, 12 * k)
            f = warm
        if s.get('dim'): f = (f.astype(np.float32) * (1 - s['dim'])).astype(np.uint8)
        f = cv2.multiply(f, B.VIG, scale=1 / 255)
        for txt, a, b in s['subs'] + s.get('subs_fixed', []):
            if a - 0.05 <= u <= b: f = B.apply_text(f, B.text_layer(txt, B.FONT, 1530))
        if s.get('endcard'):
            al = min(1, max(0, (u - 0.3) / 0.6))
            f = B.apply_text(f, B.text_layer('Que neste Natal', FEND, 700), al)
            f = B.apply_text(f, B.text_layer('ninguém falte na sua mesa.', FEND, 772), al)
            al2 = min(1, max(0, (u - 1.4) / 0.6))
            f = B.apply_text(f, B.text_layer('Feliz Natal, Lages!', FEND2, 900), al2)
            al3 = min(1, max(0, (u - 2.3) / 0.6))
            f = B.apply_text(f, B.text_layer('Família Auto Brasil', FEND3, 1060), al3)
            if al3 > 0: f = paste_logo(f, al3)
    else:
        f = B.render(s, u)
    d = B.sdur(s) if s['kind'] != 'still' else s['dur']
    if s.get('glow_out') and u > d - s['glow_out']:
        k = (u - (d - s['glow_out'])) / s['glow_out']
        f = cv2.addWeighted(f, 1 - 0.7 * k, np.full_like(f, (120, 200, 255)), 0.7 * k, 0)
    if s.get('glow_in') and u < s['glow_in']:
        k = 1 - u / s['glow_in']
        f = cv2.addWeighted(f, 1 - 0.7 * k, np.full_like(f, (120, 200, 255)), 0.7 * k, 0)
    if s.get('dissolve') and u < s['dissolve']:
        f = (f.astype(np.float32) * (u / s['dissolve'])).astype(np.uint8)
    return f


LOGO = None


def paste_logo(f, al):
    global LOGO
    if LOGO is None:
        lg = cv2.imread('/home/claude/autobrasil-instagram/marca/logo.png', cv2.IMREAD_UNCHANGED)
        h = 190; w = int(lg.shape[1] * h / lg.shape[0]); LOGO = cv2.resize(lg, (w, h), interpolation=cv2.INTER_AREA)
    h, w = LOGO.shape[:2]; x = (W - w) // 2; y = 1150
    a = LOGO[..., 3:4].astype(np.float32) / 255 * al
    roi = f[y:y + h, x:x + w].astype(np.float32)
    f[y:y + h, x:x + w] = (roi * (1 - a) + LOGO[..., :3] * a).astype(np.uint8)
    return f


def sd(s): return s['dur'] if s['kind'] in ('still', 'black') else B.sdur(s)


def main():
    stills = '--stills' in sys.argv
    for i, s in enumerate(SH):
        if s['kind'] == 'senha':
            info = json.load(open(f'{WK}/senha.json'))
            n = dict(kind='seq', src=f'{WK}/cl/k_maos.mp4', seq=info['seq'], dur=len(info['seq']) / 24, cam=(0.5, 0.5, 1.0, 1.04), subs=[], voice=[])
            n['sfx_at'] = [('toc', t) for t in info['toc']] + [('toc2', t) for t in info['xic']]
            SH[i] = n
    t = 0.0; tl = {'shots': [], 'voice': [], 'sfx': [], 'subs': []}
    for s in SH:
        d = sd(s)
        for f_, a in s['voice']: tl['voice'].append((f_, round(t + a, 3)))
        for nm, a in s.get('sfx_at', []) + s.get('sfx', []): tl['sfx'].append((nm, round(t + a, 3)))
        for key in ('song', 'music', 'inst', 'hook'):
            if key in s: tl[key] = round(t + s[key], 3)
        if s.get('music_end'): tl['music_end'] = round(t, 3)
        for txt, a, b in s['subs'] + s.get('subs_fixed', []): tl['subs'].append((txt, round(t + a, 2), round(t + b, 2)))
        tl['shots'].append((s.get('src', s['kind']).split('/')[-1], round(t, 2), round(d, 2), s.get('muffle', False)))
        t += d
    tl['total'] = round(t, 3)
    json.dump(tl, open(f'{V2}/timeline2.json', 'w'), ensure_ascii=False, indent=0)
    print('total', round(t, 1), 'planos', len(SH))
    if stills:
        os.makedirs(f'{V2}/st', exist_ok=True)
        for i, s in enumerate(SH):
            d = sd(s)
            for j, u in enumerate((min(0.4, d / 2), d * 0.8)):
                cv2.imwrite(f'{V2}/st/{i:03d}_{j}.jpg', cv2.resize(render(s, u), (216, 384)))
        return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'{V2}/video2.mp4'], stdin=subprocess.PIPE)
    for s in SH:
        n = int(round(sd(s) * FPS))
        for k in range(n): p.stdin.write(render(s, k / FPS).tobytes())
        if len(B.CAPS) > 2: B.CAPS.clear()
        if len(STILL) > 6: STILL.clear()
    p.stdin.close(); p.wait(); print('video ok')


if __name__ == '__main__':
    main()
