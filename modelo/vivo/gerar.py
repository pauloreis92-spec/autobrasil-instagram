import sys, json, os, html
sys.path.insert(0, os.path.dirname(__file__))
from specs import SPECS
from playwright.sync_api import sync_playwright

REPO = '/home/claude/autobrasil-instagram/'
OUT = os.path.dirname(__file__) + '/out/'
os.makedirs(OUT, exist_ok=True)
ITENS = dict(json.load(open(os.path.dirname(__file__) + '/itens.json')))

FONT = ''.join(f"@font-face{{font-family:Inter;src:url(file:///usr/share/fonts/opentype/inter/Inter-{n}.otf);font-weight:{w}}}"
               for n, w in [('Regular', 400), ('Medium', 500), ('SemiBold', 600), ('Bold', 700)])
BGS = [
 'radial-gradient(1100px 800px at 92% 0%,#F3E6CF 0,rgba(243,230,207,0) 60%),radial-gradient(900px 700px at 0% 100%,#DCE7FB 0,rgba(220,231,251,0) 60%),#F6F5F2',
 'radial-gradient(1200px 900px at 8% 4%,#DCE7FB 0,rgba(220,231,251,0) 60%),radial-gradient(900px 700px at 100% 100%,#F1E4CC 0,rgba(241,228,204,0) 60%),#F6F5F2',
 'radial-gradient(1000px 800px at 100% 30%,#E3EAF9 0,rgba(227,234,249,0) 60%),radial-gradient(1000px 700px at 0% 90%,#F4E9D6 0,rgba(244,233,214,0) 60%),#F7F6F3',
]
CSS = FONT + """
*{margin:0;box-sizing:border-box}
body{font-family:Inter;color:#0F172A;overflow:hidden;position:relative}
.main{position:absolute;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center}
.eye{font-size:27px;font-weight:600;letter-spacing:.22em;color:#2563EB;display:flex;align-items:center;gap:18px}
.eye:before{content:"";width:56px;height:3px;background:#2563EB}
.logo{width:150px}
h1{font-weight:700;letter-spacing:-.045em;line-height:1.03;margin-top:26px}
h1 b{color:#2563EB;font-weight:700}
.sub{font-size:36px;color:#475569;line-height:1.32}
.ph{position:relative;border-radius:40px;overflow:hidden;box-shadow:0 30px 60px rgba(15,23,42,.18),0 4px 10px rgba(15,23,42,.06);background:#e9e7e2}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.flex{flex:1;min-height:0}
.lbl{font-size:31px;font-weight:600}
.chips{display:flex;gap:16px;flex-wrap:wrap;margin-top:20px}
.chip{background:#fff;border-radius:99px;padding:16px 30px;font-size:31px;font-weight:500;box-shadow:0 8px 20px rgba(15,23,42,.08)}
.cta{align-self:flex-start;background:#2563EB;color:#fff;border-radius:99px;padding:20px 36px;font-size:31px;font-weight:600;box-shadow:0 14px 30px rgba(37,99,235,.28);display:flex;gap:14px;align-items:center}
.cta.claro{background:#fff;color:#0F172A;box-shadow:0 8px 20px rgba(15,23,42,.08)}
.card{background:#fff;border-radius:34px;padding:30px 36px;box-shadow:0 18px 40px rgba(15,23,42,.08),0 2px 6px rgba(15,23,42,.05)}
.dicacard{display:flex;gap:26px;align-items:flex-start}
.ico{flex:none;width:64px;height:64px;border-radius:20px;background:#EAF1FE;color:#2563EB;font-weight:700;font-size:40px;display:flex;align-items:center;justify-content:center}
.info{position:relative;margin:-70px 34px 0;z-index:2}
.mod{font-size:44px;font-weight:700;letter-spacing:-.02em}
.linha{display:flex;gap:12px;align-items:center;margin-top:14px;flex-wrap:wrap}
.ano{background:#EAF1FE;color:#1D4ED8;border-radius:99px;padding:8px 20px;font-size:28px;font-weight:600}
.ex{font-size:28px;color:#475569}
.tag{position:absolute;left:28px;bottom:28px;background:rgba(15,23,42,.72);color:#F5D27A;border-radius:99px;padding:12px 24px;font-size:26px;font-weight:600;letter-spacing:.14em}
.ab{display:flex;flex-direction:column;gap:26px;width:740px;align-self:center}
.abi{position:relative}
.let{position:absolute;left:22px;top:22px;width:72px;height:72px;border-radius:50%;background:#2563EB;color:#fff;font-size:40px;font-weight:700;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(37,99,235,.35)}
.abn{position:absolute;right:22px;bottom:22px;background:#fff;border-radius:99px;padding:12px 24px;font-size:28px;font-weight:600;box-shadow:0 8px 20px rgba(15,23,42,.15)}
.polar{background:#fff;padding:22px 22px 30px;border-radius:24px;box-shadow:0 30px 60px rgba(15,23,42,.18);transform:rotate(-2deg)}
.polar{height:100%;display:flex}.polar img{width:100%;height:100%;object-fit:cover;object-position:50% 30%;display:block;border-radius:12px}
.heart{position:absolute;right:-14px;top:-24px;background:#2563EB;color:#fff;border-radius:99px;padding:14px 26px;font-size:28px;font-weight:700;transform:rotate(6deg);box-shadow:0 10px 24px rgba(37,99,235,.35)}
"""

def esc(s): return s  # textos já são controlados aqui

def bloco_top(s, logo=True):
    return f'<div class="top"><div class="eye">{s["eye"]}</div>' + ('<img class="logo" src="marca/logo_escuro.png">' if logo else '') + '</div>'

def chips_html(s, mt=34):
    if s.get('chips'):
        return f'<div style="margin-top:{mt}px"><div class="lbl">{s["lbl"]}</div><div class="chips">' + ''.join(f'<span class="chip">{c}</span>' for c in s['chips']) + '</div></div>'
    return f'<div class="cta" style="margin-top:{mt}px">{s["lbl"]}</div>'

def img(s, src=None, extra=''):
    pos = s.get('pos', '50% 50%')
    return f'<img src="{src or s["img"]}" style="object-position:{pos}" {extra}>'

def story(s):
    t = s['t']
    h = bloco_top(s) + f'<h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1>'
    if t == 'q':
        h += f'<div class="ph flex" style="margin-top:44px">{img(s)}</div>'
        h += f'<div class="sub" style="margin-top:34px">{s["sub"]}</div>' + chips_html(s, 30)
    elif t == 'dica':
        h += f'<div class="ph flex" style="margin-top:44px">{img(s)}</div>'
        h += f'<div class="card dicacard" style="margin:-60px 30px 0;position:relative"><div class="ico">!</div><div class="sub" style="font-size:34px;color:#334155">{s["sub"]}</div></div>'
        h += f'<div class="cta" style="margin-top:34px"><svg width="26" height="30" viewBox="0 0 26 30"><path d="M3 2h20v26l-10-7-10 7z" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>{s["lbl"]}</div>'
    elif t == 'carro':
        foto = f'<div><div class="ph" style="aspect-ratio:1024/607;margin:0 -24px">{img(s)}</div>' + \
               f'<div class="card info"><div class="mod">{s["modelo"]}</div><div class="linha"><span class="ano">{s["ano"]}</span><span class="ex">{s["extra"]}</span></div></div></div>'
        cta = '<div class="cta" style="margin-top:40px">Responde <b style="font-weight:700">EU QUERO</b> que mandamos fotos</div>'
        if s.get('v') == 'b':
            h = bloco_top(s) + f'<div style="margin-top:44px">{foto}</div><h1 style="font-size:{s["_fs"]}px;margin-top:50px">{s["h1"]}</h1>' + cta
        else:
            h += f'<div style="margin-top:56px">{foto}</div>' + cta
    elif t == 'serie':
        h += f'<div class="ph flex" style="margin-top:44px"><img src="{s["img"]}" style="object-position:{s.get('pos','50% 18%')}"><span class="tag">{s["tag"]}</span></div>'
        h += f'<div class="sub" style="margin-top:34px">{s["sub"]}</div>' + chips_html(s, 30)
    elif t == 'entrega':
        h += f'<div style="margin:56px 30px 0;position:relative" class="flex"><div class="polar"><img src="{s["img"]}"></div><span class="heart">Parabéns!</span></div>'
        h += f'<div class="sub" style="margin-top:30px">{s["sub"]}</div>' + f'<div class="cta claro" style="margin-top:30px">{s["lbl"]}</div>'
    elif t == 'duelo':
        def abi(l, x): return f'<div class="abi"><div class="ph" style="aspect-ratio:1024/607">{img(s, x[0])}</div><span class="let">{l}</span><span class="abn">{x[1]}</span></div>'
        h += f'<div class="ab" style="margin-top:44px">{abi("A", s["a"])}{abi("B", s["b"])}</div>'
        h += f'<div class="cta" style="margin-top:40px">{s["lbl"]}</div>'
    return h

def feed(s):
    h = bloco_top(s) + f'<h1 style="font-size:{s["_fs"]}px">{s["h1"]}</h1>'
    h += f'<div style="margin-top:44px"><div class="ph" style="aspect-ratio:1024/607;margin:0 -24px">{img(s)}</div>'
    h += f'<div class="card info" style="display:flex;justify-content:space-between;align-items:center"><div><div class="mod" style="font-size:38px">{s["modelo"]}</div><div class="ex" style="margin-top:8px">{s["extra"]}</div></div></div></div>'
    return h

def pagina(s, i):
    W, H = (1080, 1350) if s['t'] == 'feed' else (1080, 1920)
    box = 'top:96px;left:84px;right:84px;bottom:96px' if s['t'] == 'feed' else 'top:270px;left:84px;right:84px;bottom:310px'
    corpo = feed(s) if s['t'] == 'feed' else story(s)
    return W, H, f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{W}px;height:{H}px;background:{BGS[i % 3]}}}</style></head><body><div class="main" id="m" style="{box}">{corpo}</div></body></html>'

def main(only=None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for i, (k, s) in enumerate(SPECS.items()):
            if only and k not in only: continue
            fs = 92 if s['t'] != 'feed' else 76
            while True:
                s['_fs'] = fs
                W, H, doc = pagina(s, i)
                pg.set_viewport_size({'width': W, 'height': H})
                open(REPO+'_tmp_arte.html','w').write(doc); pg.goto('file://'+REPO+'_tmp_arte.html', wait_until='load')
                pg.wait_for_timeout(60)
                r = pg.evaluate('''()=>{const m=document.getElementById('m');const mb=m.getBoundingClientRect().bottom;let mx=0;
                  m.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect().bottom;if(b>mx)mx=b});
                  const f=m.querySelector('.flex');return {mb,mx,fh:f?f.getBoundingClientRect().height:999}}''')
                ok = r['mx'] <= r['mb'] + 1 and r['fh'] >= 430
                if ok or fs <= 62: break
                fs -= 4
            dst = OUT + os.path.basename(ITENS[k])
            pg.screenshot(path=dst, type='jpeg', quality=92)
            print(k, s['t'], fs, int(r['mx']), int(r['mb']), int(r['fh']), 'OK' if ok else 'ESTOURO')
        b.close()

if __name__ == '__main__':
    main(sys.argv[1:] or None)
