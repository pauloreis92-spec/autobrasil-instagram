import sys, os, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar2
from plano import ITENS
from playwright.sync_api import sync_playwright

R = gerar2.REPO
S = os.path.dirname(os.path.abspath(__file__))
OUT = S + '/out3/'
os.makedirs(OUT, exist_ok=True)
VIN = {'A': 'trilhas/jingle/vinheta_A_voa_com_a_gente.mp3', 'D': 'trilhas/jingle/vinheta_D_meninas_refrao.mp3'}

# entregas verticais em tela cheia
_orig = gerar2.img_info
def img_info(src, pos):
    if src.startswith('fotos/entregas/'): return src, pos or '50% 45%', False
    return _orig(src, pos)
gerar2.img_info = img_info


def html(body, W=1080, H=1920, transp=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{gerar2.CSS}body{{width:{W}px;height:{H}px'
            f'{";background:transparent" if transp else ""}}}</style></head><body>{body}</body></html>')


def shot(pg, doc, path, W, H, transp=False):
    pg.set_viewport_size({'width': W, 'height': H})
    open(R + '_tmp.html', 'w').write(doc)
    pg.goto('file://' + R + '_tmp.html', wait_until='load'); pg.wait_for_timeout(120)
    pg.screenshot(path=path, type='png' if transp else 'jpeg', omit_background=transp, **({} if transp else {'quality': 92}))


def overlay_video(v):
    if v['kind'] == 'carro':  # texto no alto (céu), para nunca tapar o carro
        return (f'<div class="sombra" style="background:linear-gradient(180deg,rgba(5,8,16,.75) 0,rgba(5,8,16,.35) 30%,rgba(5,8,16,0) 42%)"></div>'
                f'<img class="logo" src="marca/logo.png" style="top:236px">'
                f'<div class="topo" style="top:262px;right:230px"><div class="eye">{v["eye"]}</div><h1 style="font-size:78px;margin-top:18px">{v["h1"]}</h1>'
                f'<div class="sub" style="margin-top:20px">{v["sub2"]}</div></div>')
    return (f'<div class="sombra" style="background:linear-gradient(180deg,rgba(5,8,16,.55) 0,rgba(5,8,16,0) 22%,rgba(5,8,16,0) 58%,rgba(5,8,16,.6) 74%,rgba(5,8,16,.9) 100%)"></div>'
            f'<img class="logo" src="marca/logo.png" style="top:236px">'
            f'<div class="base"><div class="eye">{v["eye"]}</div><h1 style="font-size:78px;margin-top:18px">{v["h1"]}</h1>'
            f'<div class="sub" style="margin-top:20px">{v["sub2"]}</div></div>')


def endcard(carro):
    extra = ('<div style="font-size:34px;font-weight:300;margin-top:40px;color:rgba(255,255,255,.9)">WhatsApp (49) 3225-0065</div>'
             '<div style="font-size:28px;font-weight:300;margin-top:14px;color:rgba(255,255,255,.7)">Av. Belizário Ramos, 1540 · Lages SC</div>') if carro else \
            '<div style="font-size:30px;font-weight:300;margin-top:36px;letter-spacing:.2em;color:rgba(255,255,255,.75)">VOA COM A GENTE</div>'
    return (f'<div style="position:absolute;inset:0;background:radial-gradient(900px 900px at 50% 45%,#16233f 0,#0b0f19 70%)"></div>'
            f'<div style="position:absolute;left:0;right:0;top:640px;text-align:center"><img src="marca/logo.png" style="width:380px">{extra}</div>')


def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)


def video(pg, v, dst):
    tmp = S + '/vtmp/'; os.makedirs(tmp, exist_ok=True)
    shot(pg, html(overlay_video(v), transp=True), tmp + 'ov.png', 1080, 1920, True)
    shot(pg, html(endcard(v['kind'] == 'carro')), tmp + 'end.jpg', 1080, 1920)
    vin = R + VIN[v['vinheta']]; dv = dur(vin)
    if v['kind'] == 'kb':
        T = 9.0
        src = R + v['img']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', src, '-vf',
                        f"scale=2160:-2,zoompan=z='1+0.10*on/{int(T*30)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(T*30)}:s=1080x1920:fps=30",
                        '-t', str(T), '-pix_fmt', 'yuv420p', tmp + 'base.mp4'], check=True)
    else:
        parts = []
        for i, (f, a, d) in enumerate(v['clips']):
            p = tmp + f'c{i}.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(d), '-i', R + f, '-an', '-vf',
                            'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,eq=brightness=0.02:saturation=1.03',
                            '-pix_fmt', 'yuv420p', p], check=True)
            parts.append((p, dur(p)))
        X = 0.45; ins = []; fc = ''; prev = '[0:v]'; off = 0
        for i, (p, d) in enumerate(parts): ins += ['-i', p]
        for i in range(1, len(parts)):
            off += parts[i - 1][1] - X
            fc += f'{prev}[{i}:v]xfade=transition=fade:duration={X}:offset={off:.2f}[x{i}];'; prev = f'[x{i}]'
        T = sum(d for _, d in parts) - X * (len(parts) - 1)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc.rstrip(';'), '-map', prev, '-pix_fmt', 'yuv420p', tmp + 'base.mp4'], check=True)
    E = dv  # fim com a vinheta inteira
    total = T + E - 0.5
    enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp + 'base.mp4', '-loop', '1', '-framerate', '30', '-t', f'{T:.2f}', '-i', tmp + 'ov.png', '-filter_complex',
                    f"[1:v]format=rgba,fade=t=in:st=0.3:d=0.6:alpha=1[o];[0:v][o]overlay=0:0:shortest=0:eof_action=repeat,fade=t=in:st=0:d=0.4,trim=duration={T},setpts=PTS-STARTPTS",
                    *enc, tmp + 'conteudo.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', tmp + 'end.jpg', '-t', f'{E:.2f}',
                    '-vf', 'scale=1080:1920,setsar=1', *enc, tmp + 'fim.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp + 'conteudo.mp4', '-i', tmp + 'fim.mp4', '-filter_complex',
                    f'[0:v]settb=AVTB,setsar=1[x];[1:v]settb=AVTB,setsar=1[y];[x][y]xfade=transition=fade:duration=0.5:offset={T-0.5:.2f}', *enc, tmp + 'video.mp4'], check=True)
    fa = (f"[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=in:d=0.6,afade=t=out:st={T-1.2:.2f}:d=1.2,volume=0.55[m];"
          f"[2:a]volume='min(1,0.35+0.65*t/2.5)':eval=frame,adelay={int((T-0.5)*1000)}|{int((T-0.5)*1000)}[j];"
          f"[m][j]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5[au]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp + 'video.mp4', '-i', R + v['musica'], '-i', vin, '-filter_complex', fa,
                    '-map', '0:v', '-map', '[au]', '-t', f'{total:.2f}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', dst], check=True)
    # quadro de conferência
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.5', '-i', dst, '-frames:v', '1', dst[:-4] + '_chk.jpg'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-2', '-i', dst, '-frames:v', '1', dst[:-4] + '_fim.jpg'])


def main(only=None):
    res = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for it in ITENS:
            key = f"{it['d']}_{it['h'][:2]}{it['h'][3:]}"
            if only and key not in only: continue
            if it['tipo'] == 'video':
                dst = OUT + f"vs_{it['d']}12_{it['h'].replace(':','')}.mp4"
                video(pg, it['v'], dst); res.append((key, 'video', dst)); print(key, 'video', round(dur(dst), 1)); continue
            s = dict(it['s'])
            if it['tipo'] == 'feed': s['t'] = 'feed'
            fs = 86 if s['t'] != 'feed' else 70
            while True:
                s['_fs'] = fs
                W, H, doc = gerar2.pagina(s)
                pg.set_viewport_size({'width': W, 'height': H})
                open(R + '_tmp.html', 'w').write(doc)
                pg.goto('file://' + R + '_tmp.html', wait_until='load'); pg.wait_for_timeout(100)
                r = pg.evaluate(gerar2.CHECK)
                lim = 470 if H == 1350 else (740 if s['t'] in ('carro', 'duelo') else 780)
                ok = (s.get('cena') or r['h1b'] <= lim) and r['bb'] <= H - (300 if H == 1920 else 60) + 2
                if ok or fs <= 58: break
                fs -= 4
            nome = ('feed_' if it['tipo'] == 'feed' else 's_') + f"{it['d']}12_{it['h'].replace(':','')}.jpg"
            pg.screenshot(path=OUT + nome, type='jpeg', quality=92)
            res.append((key, it['tipo'], OUT + nome)); print(key, s['t'], fs, 'OK' if ok else 'ESTOURO')
        b.close()
    os.remove(R + '_tmp.html')
    return res


if __name__ == '__main__':
    main(sys.argv[1:] or None)
