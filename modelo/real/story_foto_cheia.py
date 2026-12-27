import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="/home/claude/autobrasil-instagram/"; W,H=1080,1920
F="/usr/share/fonts/opentype/inter/"
def font(n,s): return ImageFont.truetype(F+f"Inter-{n}.otf",s)
def make(src,out,eye,h1,sub,cta,blur=()):
    im=Image.open(R+src).convert("RGB")
    if blur:
        bl=im.filter(ImageFilter.GaussianBlur(10)); m=Image.new("L",im.size,0); dm=ImageDraw.Draw(m)
        for b in blur: dm.rounded_rectangle(b,40,fill=255)
        m=m.filter(ImageFilter.GaussianBlur(30)); im=Image.composite(bl,im,m)
    r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    x,y=(im.width-W)//2,(im.height-H)//2; fr=im.crop((x,y,x+W,y+H))
    o=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    for yy in range(0,700): d.line([0,yy,W,yy],fill=(5,8,16,int(190*(1-yy/700)**1.2)))
    for yy in range(1300,H): d.line([0,yy,W,yy],fill=(5,8,16,int(225*((yy-1300)/(H-1300))**1.1)))
    fr.paste(o,(0,0),o); d=ImageDraw.Draw(fr)
    d.line([84,250,132,250],fill=(147,197,253),width=2)
    d.text((150,250),"  ".join(eye),font=font("Medium",25),fill=(226,232,240),anchor="lm")
    yy=292
    for k,(t,bold) in enumerate(h1):
        f=font("SemiBold" if bold else "Light",66); d.text((84,yy),t,font=f,fill=(191,219,254) if bold else (255,255,255)); yy+=78
    yy=1470
    for t in sub: d.text((84,yy),t,font=font("Light",35),fill=(240,244,250)); yy+=50
    f=font("Medium",30); tw=d.textlength(cta,font=f); yy+=30
    d.rounded_rectangle([84,yy,84+tw+68,yy+74],37,fill=(255,255,255)); d.text((118,yy+37),cta,font=f,fill=(15,23,42),anchor="lm")
    L=Image.open(R+"marca/logo.png").convert("RGBA"); L.thumbnail((130,130)); fr.paste(L,(W-210,200),L)
    fr.save(R+out,quality=92)
make("fotos/brutas/polo20/IMG_4053.jpg","artes/2026-12-30/s_3012_1000_polo.jpg","PARCIAL DE DEZEMBRO",
 [("O ",0)] and [("O Polo é o 3º carro",0),("mais vendido do Brasil",1),("em dezembro.",0)],
 ["7.960 emplacamentos até o dia 23 (Fenabrave,","via car.blog.br). Esse aqui é 2020 e está na loja."],"Responde EU QUERO que mandamos fotos",blur=[(880,990,1449,1165),(1190,1095,1400,1250)])
make("fotos/estoque/ka12.jpg","artes/2026-12-30/s_3012_1400_ka.jpg","VIRADA DE ANO",
 [("Primeiro carro",0),("em 2027?",1)],
 ["Ford Ka 2012, 1.0, 2 portas.","Está aqui na loja esperando o dono novo."],"Responde KA que mandamos fotos",blur=[(1000,1100,1449,1330)])
make("fotos/brutas/strada11/IMG_4005.jpg","artes/2026-12-30/s_3012_1630_teaser.jpg","HOJE ÀS 18H45",
 [("Picape ou hatch?",0),("Duelo de quarta",1),("no feed.",0)],
 ["Dois carros reais da loja, uma linha que","troca um pelo outro. Vem votar."],"Ativa as notificações do perfil")
