import base64,os
R='/home/claude/autobrasil-instagram/'
F='/home/claude/marca/inter_pkg/files/'
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
fonts=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(data:font/woff2;base64,{b64(F+f'inter-latin-{w}-normal.woff2')})}}" for w in (300,400,500,600,700))
logo='data:image/png;base64,'+b64(R+'marca/logo.png')
logoD='data:image/png;base64,'+b64(R+'marca/logo_escuro.png')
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
.card img{width:100%;height:auto;display:block}
.wm{position:absolute;opacity:.92}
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
P['a_duelo']=page(1080,1920,f"""
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Duelo de quarta</div>
<h1 style='font-size:84px;margin-top:28px'>Polo ou <em>T-Cross</em>?</h1>
<p class=sub style='font-size:31px;margin-top:18px'>Mesma família, propostas diferentes. <b style='color:#0F172A;font-weight:600'>Responde A ou B.</b></p>
</div>
<div style='position:absolute;left:130px;right:130px;top:590px'>
 <div class=card><img src='{img('fotos/estoque/polo.jpg')}'></div>
 <div class=lab style='margin:14px 4px 0'><b style='color:#2563EB;font-weight:600'>A</b> &nbsp; Volkswagen Polo</div>
 <div class=card style='margin-top:30px'><img src='{img('fotos/estoque/tcrossb.jpg')}'></div>
 <div class=lab style='margin:14px 4px 0'><b style='color:#2563EB;font-weight:600'>B</b> &nbsp; Volkswagen T-Cross</div>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
""")
P['b_feed']=page(1080,1350,f"""
<div class=card style='position:absolute;left:70px;right:70px;top:70px;border-radius:24px'><img src='{img('fotos/loja/frontal_horizontal.jpg')}'></div>
<div style='position:absolute;left:90px;right:90px;top:880px'>
<div class=eye>Auto Brasil por dentro</div>
<h1 style='font-size:76px;margin-top:26px'>Desde 2015 em <em>Lages</em>.</h1>
<p class=sub style='font-size:30px;margin-top:20px'>Av. Belizário Ramos, 1540 &nbsp;·&nbsp; passa aqui pra um café.</p>
</div>
<img class=wm src='{logoD}' style='right:90px;bottom:60px;width:190px'>
""")
# C foto inteira
P['c_foto']=f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=pg style='width:1080px;height:1920px;background:#000'>"+f"""
<img src='{img('fotos/loja/vitrine_vertical.jpg')}' style='position:absolute;inset:0;width:100%;height:100%;object-fit:cover'>
<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(8,12,24,.78) 85%)'></div>
<div style='position:absolute;left:90px;right:90px;top:1180px;color:#fff'>
<div class=eye style='color:#fff'><span style='display:none'></span>Fim de tarde na loja</div>
<h1 style='font-size:88px;margin-top:28px;color:#fff'>Tem carro bonito<br>que fica ainda mais<br>bonito assim.</h1>
</div>
<img src='{logo}' style='position:absolute;right:90px;top:1640px;width:220px;opacity:.9;filter:drop-shadow(0 4px 14px rgba(0,0,0,.5))'>
</div></body></html>"""
P['c_foto']=P['c_foto'].replace(".eye:before{content:'';width:48px;height:2px;background:#2563EB}",".eye:before{content:'';width:48px;height:2px;background:#2563EB}")
# D pergunta
P['d_pergunta']=page(1080,1920,f"""
<div style='position:absolute;left:90px;top:300px;right:90px'>
<div class=eye>Papo de domingo</div>
<h1 style='font-size:104px;margin-top:36px'>Qual foi o seu<br><em>primeiro carro</em>?</h1>
<p class=sub style='font-size:34px;margin-top:30px'>Aquele que ninguém esquece. Conta pra gente a história dele.</p>
</div>
<div class=card style='position:absolute;left:90px;right:90px;top:880px'><img src='{img('fotos/estoque/gol12.jpg')}'></div>
<div style='position:absolute;left:90px;top:1480px' class=cta>Responde aqui</div>
<img class=wm src='{logoD}' style='right:90px;top:1455px;width:200px'>
""")
P['e_entrega']=page(1080,1920,f'''
<div class=card style='position:absolute;left:150px;right:150px;top:250px'><img src="{img('fotos/entregas/golf_sab28_2.jpg')}"></div>
<div style='position:absolute;left:90px;right:90px;top:1330px'>
<div class=eye>Quem já levou o seu</div>
<h1 style='font-size:84px;margin-top:26px'>Chave na mão,<br><em>Golf</em> na garagem.</h1>
</div>
<img class=wm src='{logoD}' style='right:90px;top:1560px;width:200px'>
''')
P['f_semana']=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Semana de laço vermelho</div>
<h1 style='font-size:84px;margin-top:28px'>Mais duas chaves<br><em>entregues</em>.</h1>
<p class=sub style='font-size:31px;margin-top:20px'>Obrigado pela confiança. Boas estradas!</p>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
<div style='position:absolute;left:90px;right:90px;top:720px;display:flex;gap:30px'>
 <div style='flex:1'><div class=card><img src="{img('fotos/entregas/ka_sab28_3.jpg')}"></div><div class=lab style='margin:16px 4px 0'><b style='color:#0F172A;font-weight:600'>Carmem</b> &nbsp;·&nbsp; Ford Ka</div></div>
 <div style='flex:1'><div class=card><img src="{img('fotos/entregas/golf_sab28_2.jpg')}"></div><div class=lab style='margin:16px 4px 0'><b style='color:#0F172A;font-weight:600'>Gustavo</b> &nbsp;·&nbsp; VW Golf</div></div>
</div>
<div style='position:absolute;left:90px;top:1440px' class=cta>Quer ser o próximo? Responde aqui</div>
''')
def cel(f,l): return f"<div><div class=card style='border-radius:20px'><img src=\"{img('fotos/estoque/'+f)}\"></div><div class=lab style='margin:12px 4px 0;font-size:24px'><b style='color:#0F172A;font-weight:600'>{l}</b></div></div>"
P['g_enquete']=page(1080,1350,f'''
<div style='position:absolute;left:90px;top:80px;right:90px'>
<div class=eye>Enquete de domingo</div>
<h1 style='font-size:72px;margin-top:24px'>Seu próximo carro<br>vai ser <em>qual estilo</em>?</h1>
<p class=sub style='font-size:28px;margin-top:16px'>Vota aqui embaixo, na legenda.</p>
</div>
<img class=wm src='{logoD}' style='right:90px;top:70px;width:160px'>
<div style='position:absolute;left:90px;right:90px;top:520px;display:grid;grid-template-columns:1fr 1fr;gap:34px 30px'>
{cel('gol20.jpg','Hatch')}{cel('prisma.jpg','Sedã')}{cel('tcrossb.jpg','SUV')}{cel('strada17.jpg','Picape')}
</div>
''')
def ico(n,sz=120,c='#2563EB'):
    t=open('/home/claude/marca/inter_pkg/icons/'+n+'.svg').read()
    t=t.replace('width="24"',f'width="{sz}"').replace('height="24"',f'height="{sz}"').replace('stroke="currentColor"',f'stroke="{c}"').replace('stroke-width="2"','stroke-width="1.4"')
    return t
def pergunta(nome,eye,titulo,sub,icone):
    P[nome]=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:300px'>{ico(icone,130)}</div>
<img class=wm src='{logoD}' style='right:90px;top:290px;width:170px'>
<div style='position:absolute;left:90px;right:90px;top:560px'>
<div class=eye>{eye}</div>
<h1 style='font-size:108px;margin-top:36px'>{titulo}</h1>
<div style='width:120px;height:2px;background:#CBD5E1;margin:60px 0 50px'></div>
<p class=sub style='font-size:38px'>{sub}</p>
</div>
<div style='position:absolute;left:90px;top:1470px' class=cta>Responde aqui</div>
''')
pergunta('n_musica','Trilha da estrada','Qual música<br><em>não pode faltar</em><br>na viagem?','Manda o nome aqui. Vale tudo, do sertanejo ao rock.','music')
pergunta('n_sonho','Carro dos sonhos','Se pudesse ter<br><em>qualquer carro</em>,<br>qual seria?','Sem limite de orçamento. Responde aqui com o seu.','star')
P['n_golf']=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Nostalgia</div>
<h1 style='font-size:88px;margin-top:28px;margin-right:200px'>Quem é da época em que o <em>Golf</em> era sonho?</h1>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
<div class=card style='position:absolute;left:90px;right:90px;top:700px'><img src="{img('fotos/estoque/golf.jpg')}"></div>
<p class=sub style='position:absolute;left:90px;right:90px;top:1290px;font-size:34px'>Fabricado no Brasil, virou objeto de desejo no começo dos anos 2000. Você teve ou queria ter um?</p>
<div style='position:absolute;left:90px;top:1470px' class=cta>Responde aqui</div>
''')
P['n_passeio']=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Fim de domingo</div>
<h1 style='font-size:88px;margin-top:28px;margin-right:180px'>Qual foi o <em>melhor passeio</em> de carro da sua vida?</h1>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
<div class=card style='position:absolute;left:90px;right:90px;top:760px'><img src="{img('fotos/estoque/strada17.jpg')}"></div>
<p class=sub style='position:absolute;left:90px;right:90px;top:1350px;font-size:34px'>Pra onde, com quem e em qual carro. Conta pra gente.</p>
<div style='position:absolute;left:90px;top:1480px' class=cta>Responde aqui</div>
''')
def linha(n,t): return f"<div style='display:flex;align-items:baseline;gap:34px;padding:30px 0;border-top:1px solid #E2E8F0'><div style='font-size:84px;font-weight:600;letter-spacing:-.04em;color:#2563EB;min-width:330px'>{n}</div><div style='font-size:32px;color:#334155;line-height:1.3'>{t}</div></div>"
P['n_serra']=page(1080,1350,f'''
<div style='position:absolute;left:90px;top:90px;right:90px'>
<div class=eye>Papo de estrada</div>
<h1 style='font-size:84px;margin-top:26px'>Serra do<br><em>Rio do Rastro</em></h1>
<p class=sub style='font-size:31px;margin-top:20px'>A estrada mais famosa de SC fica pertinho da gente.</p>
</div>
<img class=wm src='{logoD}' style='right:90px;top:80px;width:170px'>
<div style='position:absolute;left:90px;right:90px;top:520px'>
{linha('284','curvas na SC-390')}{linha('+1.400 m','de altitude no mirante')}{linha('+100 km','de vista: em dia limpo, dá pra ver o mar')+"<p class=sub style='font-size:30px;margin-top:40px'>Já subiu? Conta nos comentários qual carro te levou.</p>"}
<div style='border-top:1px solid #E2E8F0'></div>
</div>
''')
P['c2_ceu']=f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=pg style='width:1080px;height:1920px;background:#000'>"+f'''
<img src="{img('fotos/loja/frontal_vertical_alta.jpg')}" style='position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:fill'>
<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(8,12,24,.75) 88%)'></div>
<img src='{logo}' style='position:absolute;right:80px;top:280px;width:200px;opacity:.92;filter:drop-shadow(0 4px 14px rgba(0,0,0,.45))'>
<div style='position:absolute;left:90px;right:90px;top:1300px;color:#fff'>
<div class=eye style='color:#fff'>Fim de tarde na loja</div>
<h1 style='font-size:76px;margin-top:24px;color:#fff'>O céu de Lages caprichou.<br>A vitrine também.</h1>
<p style='font-size:32px;margin-top:20px;color:#E2E8F0'>Av. Belizário Ramos, 1540. Passa pra ver de perto.</p>
</div></div></body></html>'''
def duo(lA,lB,extraA='',extraB=''):
    return f'''<div style='position:absolute;left:130px;right:130px;top:640px'>
 <div class=card><img src="{img('fotos/estoque/polo.jpg')}"></div>
 <div class=lab style='margin:14px 4px 0'><b style='color:#2563EB;font-weight:600'>A</b> &nbsp; {lA}{extraA}</div>
 <div class=card style='margin-top:30px'><img src="{img('fotos/estoque/strada17.jpg')}"></div>
 <div class=lab style='margin:14px 4px 0'><b style='color:#2563EB;font-weight:600'>B</b> &nbsp; {lB}{extraB}</div>
</div>'''
P['j_pergunta']=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Chuta aí</div>
<h1 style='font-size:84px;margin-top:28px;margin-right:180px'>Qual dos dois é <em>mais caro</em>?</h1>
<p class=sub style='font-size:31px;margin-top:18px'>Os dois estão aqui na loja. <b style='color:#0F172A;font-weight:600'>Responde A ou B.</b> Resposta às 20h.</p>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
'''+duo('VW Polo 2019/2020','Fiat Strada Adventure 2017'))
P['j_resposta']=page(1080,1920,f'''
<div style='position:absolute;left:90px;top:290px;right:90px'>
<div class=eye>Resposta do desafio</div>
<h1 style='font-size:84px;margin-top:28px;margin-right:180px'>Deu <em>Strada</em>, por só R$ 2 mil.</h1>
<p class=sub style='font-size:31px;margin-top:18px'>Acertou? Aceitamos troca e financiamos.</p>
</div>
<img class=wm src='{logoD}' style='right:90px;top:270px;width:170px'>
'''+duo('VW Polo 2019/2020','Fiat Strada Adventure 2017',"<span style='float:right;color:#0F172A;font-weight:600'>R$ 73.900</span>","<span style='float:right;color:#2563EB;font-weight:600'>R$ 75.900</span>"))
for k,v in P.items(): open(k+'.html','w').write(v)
