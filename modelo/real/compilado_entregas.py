import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30; F="/usr/share/fonts/opentype/inter/"; E="/home/claude/autobrasil-instagram/fotos/entregas/"
def font(n,s): return ImageFont.truetype(F+f"Inter-{n}.otf",s)
ITEMS=[("cobalt_rosangela.jpg","Rosângela e família","Chevrolet Cobalt"),
 ("cruze_matheus.jpg","Matheus, Juliani e Leonardo","Chevrolet Cruze"),
 ("gol2012_fernando_1.jpg","Fernando","Volkswagen Gol"),
 ("ka_sab28_1.jpg","Carmem e o irmão","Ford Ka"),
 ("golf_sab28_2.jpg","Gustavo","Volkswagen Golf")]
LOGO=Image.open("/home/claude/autobrasil-instagram/marca/logo.png").convert("RGBA"); LOGO.thumbnail((170,170))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def tc(d,y,t,f,fill=(255,255,255)):
    w=d.textlength(t,font=f); d.text(((W-w)/2+2,y+3),t,font=f,fill=(0,0,0)); d.text(((W-w)/2,y),t,font=f,fill=fill)
def bg(im):
    s=max(W/im.width,H/im.height); b=im.resize((int(im.width*s)+2,int(im.height*s)+2))
    b=b.crop(((b.width-W)//2,(b.height-H)//2,(b.width-W)//2+W,(b.height-H)//2+H)).filter(ImageFilter.GaussianBlur(38))
    return Image.blend(b,Image.new("RGB",(W,H),(15,23,42)),0.35)
photos=[];bgs=[];caps=[]
for f,n,c in ITEMS:
    im=Image.open(E+f).convert("RGB"); r=min(900/im.width,1150/im.height); im=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
    pol=Image.new("RGB",(im.width+36,im.height+36),"white"); pol.paste(im,(18,18)); photos.append(pol)
    b=bg(im); b.paste(LOGO,(W-230,110),LOGO); bgs.append(b)
    t=Image.new("RGBA",(W,230),(0,0,0,0)); d=ImageDraw.Draw(t); tc(d,10,n,font("SemiBold",64)); tc(d,100,c,font("Light",48),(191,219,254)); caps.append(t)
intro_t=Image.new("RGBA",(W,330),(0,0,0,0)); d=ImageDraw.Draw(intro_t)
tc(d,0,"OBRIGADO, 2026",font("Bold",92),(191,219,254)); tc(d,120,"Quem já levou o seu",font("Light",60))
end=Image.new("RGB",(W,H),(241,245,249)); d=ImageDraw.Draw(end)
l=Image.open("/home/claude/autobrasil-instagram/marca/logo_escuro.png").convert("RGBA"); l.thumbnail((500,500)); end.paste(l,((W-l.width)//2,470),l)
for k,(t,f,c) in enumerate([("Cada chave entregue",font("SemiBold",66),(15,23,42)),("é uma história que começa.",font("SemiBold",66),(15,23,42)),("Obrigado pela confiança.",font("Light",52),(51,65,85)),("WhatsApp (49) 3225-0065",font("Light",50),(37,99,235))]):
    d.text(((W-d.textlength(t,font=f))/2,1060+k*88+(30 if k>1 else 0)),t,font=f,fill=c)
SEG=3.4; T0=0.0; N=len(ITEMS); TEND=N*SEG; TT=TEND+4.6
def scene(i,u):
    b=bgs[i].copy(); p=photos[i]; s=1.0+0.05*(u/SEG); pw,ph=int(p.width*s),int(p.height*s)
    pp=p.resize((pw,ph),Image.BILINEAR); y=300+(1220-ph)//2
    ang=(-2.2 if i%2 else 2.0)*(1-ease(u/0.8))
    if abs(ang)>0.05: pp=pp.rotate(ang,expand=True,resample=Image.BILINEAR,fillcolor=None)
    b.paste(pp,((W-pp.width)//2,y))
    if i==0 and u<2.6:
        a=1-ease((u-2.1)/0.5); ov=intro_t.copy(); ov.putalpha(ov.getchannel("A").point(lambda v:int(v*a)))
        b.paste(ov,(0,1560),ov)
    else:
        a=ease((u-(2.4 if i==0 else 0.3))/0.4); c=caps[i].copy(); c.putalpha(c.getchannel("A").point(lambda v:int(v*a))); b.paste(c,(0,1590),c)
    return b
def frame(t):
    if t>=TEND:
        a=ease((t-TEND)/0.5); return Image.blend(scene(N-1,SEG),end,a)
    i=int(t//SEG); u=t-i*SEG; f=scene(i,u)
    if u>SEG-0.4 and i<N-1: f=Image.blend(f,scene(i+1,0),ease((u-(SEG-0.4))/0.4))
    return f
if sys.argv[1]=="stills":
    for t in [0.5,2.9,5.0,9.0,15.5,TEND+2]: frame(t).resize((270,480)).save(f"/tmp/ct/comp/s{t}.jpg")
else:
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/tmp/ct/comp/v_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(int(TT*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); p.wait(); os.replace("/tmp/ct/comp/v_tmp.mp4","/tmp/ct/comp/v.mp4"); print(TT)
