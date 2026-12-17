import subprocess, os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30; F="/usr/share/fonts/opentype/inter/"; R="/tmp/ct/f/"
def font(n,s): return ImageFont.truetype(F+f"Inter-{n}.otf",s)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
# times filled from narration timestamps (seg starts)
T=json.load(open("/tmp/ct/fx/t.json"))
CARS=[("ka-1.0-mpi-8v-flex-2p-manual-2012/0.jpg","ATÉ R$ 25 MIL","Ford Ka","2012","R$ 22.900"),
 ("classic-1.0-mpfi-ls-8v-flex-4p-manual-2014/1.jpg","ATÉ R$ 35 MIL","Chevrolet Classic LS","2014","R$ 33.900"),
 ("celta-1.0-mpfi-lt-8v-flex-4p-manual-2015/1.jpg","ATÉ R$ 35 MIL","Chevrolet Celta LT","2015","R$ 34.900"),
 ("polo-1.0-mpi-total-flex-manual-2020/1.jpg","ATÉ R$ 75 MIL","Volkswagen Polo","2020","R$ 73.900")]
LOGO=Image.open("/home/claude/autobrasil-instagram/marca/logo.png").convert("RGBA"); LOGO.thumbnail((170,170))
def tc(d,y,t,f,fill=(255,255,255),sh=True):
    w=d.textlength(t,font=f)
    if sh: d.text(((W-w)/2+2,y+3),t,font=f,fill=(0,0,0))
    d.text(((W-w)/2,y),t,font=f,fill=fill)
imgs=[];bgs=[];tops=[];bots=[]
for f,fx,n,a,p in CARS:
    im=Image.open(R+f).convert("RGB").resize((1440,1080),Image.LANCZOS); imgs.append(im)
    s=H/1080; b=im.resize((int(1440*s),H)).crop(((int(1440*s)-W)//2,0,(int(1440*s)-W)//2+W,H)).filter(ImageFilter.GaussianBlur(40))
    b=Image.blend(b,Image.new("RGB",(W,H),(15,23,42)),0.4); b.paste(LOGO,(W-230,110),LOGO); bgs.append(b)
    t=Image.new("RGBA",(W,140),(0,0,0,0)); d=ImageDraw.Draw(t); f2=font("SemiBold",54); w=d.textlength(fx,font=f2)
    d.rounded_rectangle([(W-w)/2-40,20,(W+w)/2+40,120],50,fill=(37,99,235,235)); d.text(((W-w)/2,38),fx,font=f2,fill="white"); tops.append(t)
    t=Image.new("RGBA",(W,330),(0,0,0,0)); d=ImageDraw.Draw(t); tc(d,0,n,font("SemiBold",72)); tc(d,95,a,font("Light",54),(226,232,240)); tc(d,180,p,font("Bold",88),(191,219,254)); bots.append(t)
title=Image.new("RGBA",(W,260),(0,0,0,0)); d=ImageDraw.Draw(title)
tc(d,0,"Carro bom em",font("Light",78)); tc(d,95,"cada faixa de preço",font("SemiBold",78),(191,219,254))
end=Image.new("RGB",(W,H),(241,245,249)); d=ImageDraw.Draw(end)
l=Image.open("/home/claude/autobrasil-instagram/marca/logo_escuro.png").convert("RGBA"); l.thumbnail((480,480)); end.paste(l,((W-l.width)//2,420),l)
lines=[("Qual é a sua faixa?",font("SemiBold",70),(15,23,42)),("Aceitamos troca e financiamos",font("Light",50),(51,65,85)),("Tem também Kicks 2019, Renegade 2016",font("Light",44),(51,65,85)),("e mais carros no site",font("Light",44),(51,65,85)),("WhatsApp (49) 3225-0065",font("SemiBold",52),(37,99,235))]
y=980
for t,f,c in lines: d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c); y+=f.size+40
starts=T["cars"]; TEND=T["end"]; TT=T["total"]
def car(i,u,dur):
    b=bgs[i].copy(); s=1.0+0.06*(u/dur); iw,ih=int(1080*s),int(810*s)
    im=imgs[i].resize((iw,ih),Image.BILINEAR).crop(((iw-1080)//2,(ih-810)//2,(iw-1080)//2+1080,(ih-810)//2+810))
    b.paste(im,(0,560))
    if i==0 and u<starts[0]+0.0: pass
    a=ease((u-0.2)/0.4); 
    for ov,y in ((tops[i],400),(bots[i],1420)):
        o=ov.copy(); o.putalpha(o.getchannel("A").point(lambda v:int(v*a))); b.paste(o,(0,y),o)
    return b
def frame(t):
    if t<starts[1]:
        u=t; b=car(0,u,starts[1]) if t>=starts[0] else bgs[0].copy()
        if t<starts[0]:
            b=bgs[0].copy(); b.paste(imgs[0].resize((1080,810)),(0,560))
            o=title.copy(); b.paste(o,(0,1440),o)
        return b
    if t>=TEND: return Image.blend(car(3,t-starts[3],TEND-starts[3]),end,ease((t-TEND)/0.5))
    i=max(k for k in range(4) if starts[k]<=t); nxt=starts[i+1] if i<3 else TEND
    f=car(i,t-starts[i],nxt-starts[i])
    if nxt-t<0.35 and i<3: f=Image.blend(f,car(i+1,0,1),ease(1-(nxt-t)/0.35))
    return f
if sys.argv[1]=="stills":
    fs=[0.5,starts[0]+1.2,starts[1]+1.2,starts[2]+1.2,starts[3]+1.2,TEND+1.5]; sh=Image.new("RGB",(270*6,480))
    for k,t in enumerate(fs): sh.paste(frame(t).resize((270,480)),(k*270,0))
    sh.save("/tmp/ct/fx/sheet.jpg")
else:
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/tmp/ct/fx/v_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(TT*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); p.wait(); os.replace("/tmp/ct/fx/v_tmp.mp4","/tmp/ct/fx/v.mp4")
