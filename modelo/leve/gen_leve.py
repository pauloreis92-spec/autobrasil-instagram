import base64,os
R='/home/claude/autobrasil-instagram/'
F='/home/claude/marca/inter_pkg/files/'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
fonts=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{b64(F+f'inter-latin-{w}-normal.woff2')})}}" for w in (300,400,500,600,700))
logo='data:image/png;base64,'+b64(R+'marca/logo.png')
def img(p): return 'data:image/jpeg;base64,'+b64(R+p)
CSS=fonts+"""
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Inter;color:#0F172A;-webkit-font-smoothing:antialiased}
.pg{position:relative;overflow:hidden;background:#F6F5F2}
.eye{display:flex;align-items:center;gap:18px;font-size:24px;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:#2563EB}
.eye:before{content:'';width:48px;height:2px;background:#2563EB}
h1{font-weight:600;letter-spacing:-.035em;line-height:1.02}
h1 em{font-style:normal;color:#2563EB}
.sub{font-weight:400;color:#475569;line-height:1.45}
.card{border-radius:28px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(15,23,42,.35)}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.badge{position:absolute;left:50%;transform:translateX(-50%);background:#0F172A;border-radius:22px;padding:14px 30px}
.badge img{height:62px;display:block}
.cta{display:inline-flex;align-items:center;gap:14px;border:1.5px solid #0F172A;border-radius:999px;padding:20px 38px;font-size:28px;font-weight:500}
.lab{font-size:26px;font-weight:500;color:#64748B;letter-spacing:.02em}
"""
def page(w,h,body): return f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=pg style='width:{w}px;height:{h}px'>{body}</div></body></html>"
P={}
# A duelo
P['a_duelo']=page(1080,1920,f"""
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Duelo de quarta</div>
<h1 style='font-size:92px;margin-top:34px'>Polo ou <em>T-Cross</em>?</h1>
<p class=sub style='font-size:32px;margin-top:22px'>Mesma família, propostas diferentes.<br>Qual combina mais com você?</p>
</div>
<div style='position:absolute;left:90px;right:90px;top:760px'>
 <div class=card style='height:470px'><img src='{img('fotos/estoque/polo.jpg')}'></div>
 <div style='display:flex;justify-content:space-between;margin:18px 6px 0'><span class=lab>A &nbsp;·&nbsp; Polo</span></div>
</div>
<div style='position:absolute;left:90px;right:90px;top:1300px'>
 <div style='display:flex;justify-content:flex-end;margin:0 6px 18px'><span class=lab>B &nbsp;·&nbsp; T-Cross</span></div>
</div>
<div style='position:absolute;left:90px;right:90px;top:1350px'><div class=card style='height:0'></div></div>
""")
# simpler duel layout: side cards
P['a_duelo']=page(1080,1920,f"""
<div style='position:absolute;left:90px;top:300px;right:90px'>
<div class=eye>Duelo de quarta</div>
<h1 style='font-size:96px;margin-top:34px'>Polo ou<br><em>T-Cross</em>?</h1>
<p class=sub style='font-size:32px;margin-top:26px'>Mesma família, propostas diferentes.<br>Qual combina mais com você?</p>
</div>
<div style='position:absolute;left:90px;right:90px;top:840px'>
 <div class=card style='height:330px'><img src='{img('fotos/estoque/polo.jpg')}'></div>
 <div class=lab style='margin:16px 4px 0'><b style='color:#2563EB;font-weight:600'>A</b> &nbsp; Volkswagen Polo</div>
 <div class=card style='height:330px;margin-top:34px'><img src='{img('fotos/estoque/tcrossb.jpg')}'></div>
 <div class=lab style='margin:16px 4px 0'><b style='color:#2563EB;font-weight:600'>B</b> &nbsp; Volkswagen T-Cross</div>
</div>
<div style='position:absolute;left:90px;top:1660px' class=cta>Responde A ou B</div>
<div class=badge style='top:1660px;left:auto;right:90px;transform:none;padding:12px 24px'><img src='{logo}' style='height:56px'></div>
""")
# B feed claro
P['b_feed']=page(1080,1350,f"""
<div class=card style='position:absolute;left:70px;right:70px;top:70px;height:760px;border-radius:24px'><img src='{img('fotos/loja/frontal_horizontal.jpg')}'></div>
<div style='position:absolute;left:90px;right:90px;top:900px'>
<div class=eye>Auto Brasil por dentro</div>
<h1 style='font-size:76px;margin-top:26px'>Desde 2015 em <em>Lages</em>.</h1>
<p class=sub style='font-size:30px;margin-top:20px'>Av. Belizário Ramos, 1540 &nbsp;·&nbsp; passa aqui pra um café.</p>
</div>
<div class=badge style='top:1215px;left:auto;right:90px;transform:none;padding:10px 22px'><img src='{logo}' style='height:48px'></div>
""")
# C foto inteira
P['c_foto']=f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=pg style='width:1080px;height:1920px;background:#000'>"+f"""
<img src='{img('fotos/loja/vitrine_vertical.jpg')}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover'>
<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(8,12,24,.78) 85%)'></div>
<div style='position:absolute;left:90px;right:90px;top:1180px;color:#fff'>
<div class=eye style='color:#fff'><span style='display:none'></span>Fim de tarde na loja</div>
<h1 style='font-size:88px;margin-top:28px;color:#fff'>Tem carro bonito<br>que fica ainda mais<br>bonito assim.</h1>
</div>
<div style='position:absolute;left:90px;top:1650px'><img src='{logo}' style='height:70px'></div>
</div></body></html>"""
P['c_foto']=P['c_foto'].replace(".eye:before{content:'';width:48px;height:2px;background:#2563EB}",".eye:before{content:'';width:48px;height:2px;background:#2563EB}")
# D pergunta
P['d_pergunta']=page(1080,1920,f"""
<div style='position:absolute;left:90px;top:300px;right:90px'>
<div class=eye>Papo de domingo</div>
<h1 style='font-size:104px;margin-top:36px'>Qual foi o seu<br><em>primeiro carro</em>?</h1>
<p class=sub style='font-size:34px;margin-top:30px'>Aquele que ninguém esquece. Conta pra gente a história dele.</p>
</div>
<div class=card style='position:absolute;left:90px;right:90px;top:960px;height:560px'><img src='{img('fotos/estoque/gol12.jpg')}'></div>
<div style='position:absolute;left:90px;top:1600px' class=cta>Responde aqui</div>
<div class=badge style='top:1600px;left:auto;right:90px;transform:none;padding:12px 24px'><img src='{logo}' style='height:56px'></div>
""")
P['e_entrega']=page(1080,1920,f'''
<div class=card style='position:absolute;left:90px;right:90px;top:250px;height:1060px'><img src="{img('fotos/entregas/golf_sab28_2.jpg')}" style='object-position:50% 60%'></div>
<div style='position:absolute;left:90px;right:90px;top:1370px'>
<div class=eye>Quem já levou o seu</div>
<h1 style='font-size:84px;margin-top:26px'>Chave na mão,<br><em>Golf</em> na garagem.</h1>
</div>
<div style='position:absolute;left:90px;top:1660px' class=cta>Parabéns e boas estradas</div>
<div class=badge style='top:1660px;left:auto;right:90px;transform:none;padding:12px 24px'><img src='{logo}' style='height:56px'></div>
''')
for k,v in P.items(): open(k+'.html','w').write(v)
