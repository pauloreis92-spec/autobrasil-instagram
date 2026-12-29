import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R="/home/claude/autobrasil-instagram/"; W,H=1080,1920
F="/usr/share/fonts/opentype/inter/"
def font(n,s): return ImageFont.truetype(F+f"Inter-{n}.otf",s)
def make(src,out,eye,h1,sub,cta,blur=(),baixo=False,logo=True):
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
    yy=292 if not baixo else 1180
    for k,(t,bold) in enumerate(h1):
        f=font("SemiBold" if bold else "Light",66); d.text((84,yy),t,font=f,fill=(191,219,254) if bold else (255,255,255)); yy+=78
    yy=1470 if not baixo else yy+30
    for t in sub: d.text((84,yy),t,font=font("Light",35),fill=(240,244,250)); yy+=50
    f=font("Medium",30); tw=d.textlength(cta,font=f); yy+=30
    d.rounded_rectangle([84,yy,84+tw+68,yy+74],37,fill=(255,255,255)); d.text((118,yy+37),cta,font=f,fill=(15,23,42),anchor="lm")
    if logo: L=Image.open(R+"marca/logo.png").convert("RGBA"); L.thumbnail((130,130))
    if logo: fr.paste(L,(W-210,200),L)
    fr.save(R+out,quality=92)
