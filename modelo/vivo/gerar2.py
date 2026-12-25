"""VISUAL VIVO v2 (06/12/2026): imagem ocupando a tela inteira, texto fino por cima."""
import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from specs import SPECS
from playwright.sync_api import sync_playwright

REPO = '/home/claude/autobrasil-instagram/'
OUT = os.path.dirname(__file__) + '/out2/'
os.makedirs(OUT, exist_ok=True)
ITENS = dict(json.load(open(os.path.dirname(__file__) + '/itens.json')))

# fotos verticais reais quando existem (carro inteiro, sem corte)
VERT = {'fotos/estoque/tcrossb.jpg': ('fotos/estoque/tcross22_v.jpg', '50% 50%'),
        'fotos/estoque/ka12_h.jpg': ('fotos/estoque/ka12.jpg', '50% 55%'),
        'fotos/estoque/strada11.jpg': ('fotos/estoque/strada11.jpg', '50% 50%'),
        'fotos/entregas/cobalt_rosangela_h.jpg': ('fotos/entregas/cobalt_rosangela.jpg', '45% 50%')}
# enquadramento vertical das imagens de IA (16:9 -> 9:16)
POSV = {'nostalgia_viagem_anos90': '62%', 'inverno_parabrisa_neblina': '55%', 'chuva_parabrisa_noite': '50%',
        'parada_estrada_cafe': '72%', 'churrasco_quintal': '30%', 'painel_noite_luzes': '55%',
        'lavando_carro_sabado': '58%', 'janela_cidade_noite': '42%', 'serra_curvas_entardecer': '78%'}

FONT = ''.join(f"@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-{n}.otf);font-weight:{w}}}"
               for n, w in [('ExtraLight', 200), ('Light', 300), ('Regular', 400), ('Medium', 500), ('SemiBold', 600)])
CSS = FONT + """
*{margin:0;box-sizing:border-box}
body{font-family:Inter;color:#fff;overflow:hidden;position:relative;background:#0b0f19}
.bg,.blur{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.blur{filter:blur(38px) brightness(.62) saturate(1.1);transform:scale(1.15)}
.carro{position:absolute;left:0;width:100%;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 86%,transparent 100%)}
.sombra{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,8,16,.70) 0,rgba(5,8,16,.30) 34%,rgba(5,8,16,0) 48%,rgba(5,8,16,0) 56%,rgba(5,8,16,.55) 72%,rgba(5,8,16,.9) 100%)}
.topo{position:absolute;left:84px;right:84px}
.eye{font-size:25px;font-weight:500;letter-spacing:.3em;color:rgba(255,255,255,.82);display:flex;align-items:center;gap:18px}
.eye:before{content:"";width:48px;height:2px;background:#93C5FD}
.logo{position:absolute;right:76px;width:132px;opacity:.92}
h1{font-weight:300;letter-spacing:-.035em;line-height:1.06;margin-top:26px;text-shadow:0 2px 24px rgba(0,0,0,.35)}
h1 b{font-weight:600;color:#BFDBFE}
.base{position:absolute;left:84px;right:84px;bottom:310px}
.sub{font-size:35px;font-weight:300;line-height:1.36;color:rgba(255,255,255,.9);text-shadow:0 2px 14px rgba(0,0,0,.4)}
.lbl{font-size:27px;font-weight:500;letter-spacing:.14em;color:rgba(255,255,255,.75);margin-top:34px}
.chips{display:flex;gap:14px;flex-wrap:wrap;margin-top:18px}
.chip{border:1.5px solid rgba(255,255,255,.55);background:rgba(255,255,255,.12);backdrop-filter:blur(12px);border-radius:99px;padding:15px 30px;font-size:30px;font-weight:400}
.cta{display:inline-flex;gap:14px;align-items:center;margin-top:32px;background:rgba(255,255,255,.95);color:#0F172A;border-radius:99px;padding:18px 34px;font-size:29px;font-weight:500}
.vidro{background:rgba(15,23,42,.42);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.18);border-radius:30px;padding:28px 32px}
.mod{font-size:40px;font-weight:400;letter-spacing:-.02em}
.det{display:flex;gap:12px;align-items:center;margin-top:12px;flex-wrap:wrap;font-size:27px;font-weight:300;color:rgba(255,255,255,.85)}
.ano{border:1.5px solid #93C5FD;color:#DBEAFE;border-radius:99px;padding:6px 18px;font-weight:500}
.tag{display:inline-block;border:1.5px solid rgba(245,210,122,.8);color:#F5D27A;border-radius:99px;padding:10px 22px;font-size:24px;font-weight:500;letter-spacing:.16em;margin-bottom:22px}
.metade{position:absolute;left:0;width:100%;height:50%;overflow:hidden}
.let{position:absolute;left:84px;font-size:120px;font-weight:200;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.5)}
.abn{position:absolute;right:84px;font-size:32px;font-weight:400}
"""
BOOK = '<svg width="24" height="28" viewBox="0 0 26 30"><path d="M3 2h20v26l-10-7-10 7z" fill="none" stroke="#0F172A" stroke-width="3" stroke-linejoin="round"/></svg>'


OVERLAY = {'on': False}


def fundo(src, pos=None, larga=False, H=1920, ytop=None):
    """larga=True: foto horizontal de carro -> fundo desfocado + carro inteiro por cima."""
    if OVERLAY['on']: return ''
    if larga:
        h = round(1080 * 607 / 1024)
        y = ytop if ytop is not None else (H - h) // 2
        return f'<img class="blur" src="{src}"><img class="carro" src="{src}" style="top:{y}px;height:{h}px">'
    return f'<img class="bg" src="{src}" style="object-position:{pos or "50% 50%"}">'


def chips(s):
    if s.get('chips'):
        return f'<div class="lbl">{s["lbl"].upper().rstrip(":")}</div><div class="chips">' + ''.join(f'<span class="chip">{c}</span>' for c in s['chips']) + '</div>'
    return f'<div class="cta">{s["lbl"]}</div>'


def img_info(src, pos_spec):
    if src in VERT: return VERT[src][0], VERT[src][1], False
    if os.path.basename(src).startswith('v_') or src.endswith('_v.jpg'):
        return src, pos_spec or '50% 50%', False
    if src.startswith('imagens/ia/'):
        k = os.path.basename(src)[:-4]
        return src, f'{POSV.get(k, "50%")} 50%', False
    if src.startswith('artes/serie/'):
        return src, '50% 50%', False
    return src, pos_spec, True


def story(s):
    t = s['t']
    topo = f'<div class="topo" style="top:262px"><div class="eye">{s["eye"]}</div><h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1></div>'
    logo = '<img class="logo" src="marca/logo.png" style="top:236px">'
    if t == 'duelo':
        def meia(top, x):
            return f'<div class="metade" style="top:{top}"><img class="blur" src="{x[0]}"></div>'
        def carro(y, l, x):
            return (f'<img class="carro" src="{x[0]}" style="top:{y}px;height:440px;width:742px;left:169px;-webkit-mask-image:radial-gradient(ellipse 72% 70% at 50% 50%,#000 62%,transparent 100%)">'
                    f'<div style="position:absolute;top:{y+430}px;left:0;right:0;text-align:center;font-size:30px;font-weight:300"><b style="font-weight:600;color:#BFDBFE;margin-right:14px">{l}</b>{x[1]}</div>')
        h = f'<img class="blur" src="{s["a"][0]}"><div class="sombra"></div>'
        h += carro(500, 'A', s['a']) + carro(1000, 'B', s['b']) + topo + logo
        h += f'<div class="base"><div class="cta">{s["lbl"]}</div></div>'
        return h
    if s.get('cena'):
        h = f'<img class="bg" src="{s["cena"]}"><div class="sombra" style="background:linear-gradient(180deg,rgba(5,8,16,0) 0,rgba(5,8,16,0) 66%,rgba(5,8,16,.7) 76%,rgba(5,8,16,.92) 100%)"></div>'
        h += (f'<div class="base"><div class="eye">{s["eye"]}</div><h1 style="font-size:66px;margin-top:16px">{s["h1"]}</h1>' +
              (f'<div class="sub" style="margin-top:18px">{s["sub2"]}</div>' if s.get('sub2') else '') + chips(s) + '</div>')
        return h
    if t == 'serie' and s.get('chips'):
        src = s['img']
        h = f'<img class="bg" src="{src}"><div class="sombra" style="background:linear-gradient(180deg,rgba(5,8,16,.65) 0,rgba(5,8,16,0) 30%,rgba(5,8,16,0) 80%,rgba(5,8,16,.6) 100%)"></div>'
        h += f'<div class="topo" style="top:262px"><div class="eye">{s["eye"]} · EPISÓDIO NOVO</div><div class="chips" style="margin-top:26px">' + ''.join(f'<span class="chip">{c}</span>' for c in s['chips']) + '</div></div>' + logo
        return h
    src, pos, larga = img_info(s['img'], s.get('pos'))
    if src.endswith('capa_ep00.jpg'):
        h = f'<img src="{src}" style="position:absolute;width:1659px;height:2949px;left:-170px;top:0">' + '<div class="sombra"></div>' + topo + logo
        h += f'<div class="base"><div class="vidro"><div class="sub" style="text-shadow:none">{s["sub"]}</div></div><div class="cta">{s["lbl"]}</div></div>'
        return h
    h = fundo(src, pos, larga, ytop=690 if larga else None) + '<div class="sombra"></div>' + topo + logo
    if t in ('q', 'serie'):
        tag = f'<div class="tag">{s["tag"]}</div>' if s.get('tag') else ''
        h += f'<div class="base">{tag}<div class="sub">{s["sub"]}</div>{chips(s)}</div>'
    elif t == 'dica':
        h += f'<div class="base"><div class="vidro"><div class="sub" style="text-shadow:none">{s["sub"]}</div></div><div class="cta">{BOOK}{s["lbl"]}</div></div>'
    elif t == 'carro':
        h += (f'<div class="base"><div class="vidro"><div class="mod">{s["modelo"]}</div><div class="det"><span class="ano">{s["ano"]}</span>{s["extra"]}</div></div>'
              f'<div class="cta">Responde <b style="font-weight:600">EU QUERO</b> que mandamos fotos</div></div>')
    elif t == 'entrega':
        h += f'<div class="base"><div class="vidro"><div class="sub" style="text-shadow:none">{s["sub"]}</div></div><div class="cta">{s["lbl"]}</div></div>'
    return h


def feed(s):
    if s.get('a'):  # duelo no feed
        h = '' if OVERLAY['on'] else f'<img class="blur" src="{s["a"][0]}">'
        h += '<div class="sombra"></div>'
        for y, l, x in ((300, 'A', s['a']), (800, 'B', s['b'])):
            h += (f'<img class="carro" src="{x[0]}" style="top:{y}px;height:420px;width:709px;left:186px;-webkit-mask-image:radial-gradient(ellipse 72% 70% at 50% 50%,#000 62%,transparent 100%)">'
                  f'<div style="position:absolute;top:{y+405}px;left:0;right:0;text-align:center;font-size:30px;font-weight:300"><b style="font-weight:600;color:#BFDBFE;margin-right:14px">{l}</b>{x[1]}</div>')
        h += f'<div class="topo" style="top:80px"><div class="eye">{s["eye"]}</div><h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1></div>'
        h += '<img class="logo" src="marca/logo.png" style="top:60px;width:118px">'
        return h
    src, pos, larga = img_info(s['img'], s.get('pos'))
    if not s.get('modelo'):  # feed de clima/curiosidade
        h = fundo(src, pos, larga, H=1350, ytop=470) + '<div class="sombra"></div>'
        h += f'<div class="topo" style="top:80px"><div class="eye">{s["eye"]}</div><h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1></div>'
        h += '<img class="logo" src="marca/logo.png" style="top:60px;width:118px">'
        if s.get('sub'): h += f'<div class="base" style="bottom:70px"><div class="sub">{s["sub"]}</div></div>'
        return h
    if src == 'fotos/estoque/ka12.jpg': pos = '50% 62%'
    h = fundo(src, pos, larga, H=1350, ytop=470) + '<div class="sombra"></div>'
    h += f'<div class="topo" style="top:80px"><div class="eye">{s["eye"]}</div><h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1></div>'
    h += '<img class="logo" src="marca/logo.png" style="top:60px;width:118px">'
    h += f'<div class="base" style="bottom:70px"><div class="mod">{s["modelo"]}</div><div class="det" style="margin-top:10px">{s["extra"]}</div></div>'
    return h


def pagina(s):
    W, H = (1080, 1350) if s['t'] == 'feed' else (1080, 1920)
    corpo = feed(s) if s['t'] == 'feed' else story(s)
    return W, H, f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{W}px;height:{H}px{';background:transparent' if OVERLAY['on'] else ''}}}</style></head><body>{corpo}</body></html>'


CHECK = '''()=>{const q=document.querySelector('.topo h1')||document.querySelector('.topo')||document.querySelector('.base');const t=q.getBoundingClientRect();const b=document.querySelector('.base');
const bb=b?b.getBoundingClientRect():{top:9999,bottom:0};return {h1b:t.bottom,bt:bb.top,bb:bb.bottom,
w:0}}'''


def main(only=None):
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, s in SPECS.items():
            if only and k not in only: continue
            fs = 86 if s['t'] != 'feed' else 70
            limite = {'carro': 740, 'duelo': 700}.get(s['t'], 760) if s['t'] != 'feed' else 470
            while True:
                s['_fs'] = fs
                W, H, doc = pagina(s)
                pg.set_viewport_size({'width': W, 'height': H})
                open(REPO + '_tmp_arte.html', 'w').write(doc)
                pg.goto('file://' + REPO + '_tmp_arte.html', wait_until='load'); pg.wait_for_timeout(80)
                r = pg.evaluate(CHECK)
                ok = (s.get('cena') or r['h1b'] <= limite) and r['bb'] <= H - (300 if H == 1920 else 60) + 2
                if ok or fs <= 60: break
                fs -= 4
            pg.screenshot(path=OUT + os.path.basename(ITENS[k]), type='jpeg', quality=93)
            print(k, s['t'], fs, int(r['h1b']), int(r['bt']), 'OK' if ok else 'ESTOURO')
        b.close()
    os.remove(REPO + '_tmp_arte.html')


if __name__ == '__main__':
    main(sys.argv[1:] or None)
