import cv2, numpy as np, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
F="/usr/share/fonts/opentype/inter/"
def font(n,s): return ImageFont.truetype(F+f"Inter-{n}.otf",s)
R="/tmp/ct/f/"
CARS=[ # file, plate box, taillight crop (3:2), badge boxes, name
 ("ka-1.0-mpi-8v-flex-2p-manual-2012/3.jpg",(975,555,1145,685),(640,457,977,682),[(955,465,1085,565)],"Ford Ka 2012"),
 ("classic-1.0-mpfi-ls-8v-flex-4p-manual-2014/4.jpg",(346,486,540,634),(610,515,850,675),[(530,660,680,710)],"Chevrolet Classic 2014"),
 ("polo-1.0-mpi-total-flex-manual-2020/4.jpg",(1130,705,1275,835),(760,500,1000,660),[],"Volkswagen Polo 2020"),
 ("celta-1.0-mpfi-lt-8v-flex-4p-manual-2015/4.jpg",(174,495,356,672),(450,525,780,745),[],"Chevrolet Celta 2015"),
]
LOGO=Image.open("/home/claude/autobrasil-instagram/marca/logo.png").convert("RGBA")
def blurbox(im,b,r=28):
    x0,y0,x1,y1=b; reg=im.crop(b).filter(ImageFilter.GaussianBlur(r)); im.paste(reg,(x0,y0))
def bg_from(im):
    b=im.copy(); s=max(W/b.width,H/b.height); b=b.resize((int(b.width*s)+2,int(b.height*s)+2)); 
    b=b.crop(((b.width-W)//2,(b.height-H)//2,(b.width-W)//2+W,(b.height-H)//2+H)).filter(ImageFilter.GaussianBlur(40))
    return Image.blend(b,Image.new("RGB",(W,H),(15,23,42)),0.45)
def rr_paste(base,img,xy,rad=36):
    m=Image.new("L",img.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,img.width,img.height],rad,fill=255)
    base.paste(img,xy,m)
def text_c(d,y,t,f,fill=(255,255,255)):
    w=d.textlength(t,font=f); d.text(((W-w)/2+2,y+3),t,font=f,fill=(0,0,0,110)); d.text(((W-w)/2,y),t,font=f,fill=fill)
def logo(base,w=170,y=110):
    l=LOGO.copy(); l.thumbnail((w,w)); base.paste(l,(W-w-60,y),l)
src=[];zooms=[];full=[]
for f,pl,cr,bd,nm in CARS:
    im=Image.open(R+f).convert("RGB")
    s=1440/im.width
    if s!=1: im=im.resize((1440,int(im.height*s)))
    k=s  # coords given in 1440-space already for ka? ka coords were computed in original*1.42 -> already 1440 space
    blurbox(im,pl)
    z=im.copy()
    for b in bd: blurbox(z,b,22)
    zooms.append(z.crop(cr).resize((960,640),Image.LANCZOS)); full.append(im)
def scene_intro():
    b=bg_from(full[2]).convert("RGBA"); d=ImageDraw.Draw(b)
    text_c(d,700,"Só pela",font("Light",92)); text_c(d,810,"LANTERNA",font("Bold",150),(191,219,254))
    text_c(d,1010,"você acerta os 4?",font("Light",84)); text_c(d,1180,"Resposta no final",font("Regular",46),(226,232,240))
    logo(b); return b.convert("RGB")
def scene_round(i,n):
    b=bg_from(full[i]).convert("RGBA"); d=ImageDraw.Draw(b)
    text_c(d,330,f"{i+1} de 4",font("Regular",52),(191,219,254)); text_c(d,410,"Que carro é esse?",font("SemiBold",80))
    rr_paste(b,zooms[i],(60,640)); d.rounded_rectangle([60,640,1020,1280],36,outline=(255,255,255),width=4)
    text_c(d,1360,str(n),font("Bold",160)); text_c(d,1560,"Comenta o seu palpite",font("Light",50),(226,232,240))
    logo(b); return b.convert("RGB")
def scene_reveal(i):
    b=bg_from(full[i]).convert("RGBA"); d=ImageDraw.Draw(b)
    text_c(d,360,f"Resposta {i+1}",font("Regular",52),(191,219,254))
    im=full[i].resize((1000,750),Image.LANCZOS); rr_paste(b,im,(40,560))
    text_c(d,1380,CARS[i][4],font("SemiBold",74)); text_c(d,1480,"tá aqui na Auto Brasil",font("Light",50),(226,232,240))
    logo(b); return b.convert("RGB")
def scene_end():
    b=Image.new("RGB",(W,H),(241,245,249)); d=ImageDraw.Draw(b)
    l=Image.open("/home/claude/autobrasil-instagram/marca/logo_escuro.png").convert("RGBA"); l.thumbnail((520,520)); b.paste(l,((W-l.width)//2,520),l)
    f=font("SemiBold",72); t="Acertou quantos?"; d.text(((W-d.textlength(t,font=f))/2,1130),t,font=f,fill=(15,23,42))
    f=font("Light",50)
    for k,t in enumerate(["Conta aí nos comentários","Av. Belizário Ramos, 1540 · Lages","WhatsApp (49) 3225-0065"]):
        d.text(((W-d.textlength(t,font=f))/2,1250+k*72),t,font=f,fill=(37,99,235) if k==2 else (51,65,85))
    return b
if __name__=="__main__" and sys.argv[1]=="stills":
    os.makedirs("/tmp/ct/lan/st",exist_ok=True)
    scene_intro().save("/tmp/ct/lan/st/0.jpg"); 
    for i in range(4): scene_round(i,3).save(f"/tmp/ct/lan/st/r{i}.jpg"); scene_reveal(i).save(f"/tmp/ct/lan/st/v{i}.jpg")
    scene_end().save("/tmp/ct/lan/st/e.jpg")

def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
class Sc:
    def __init__(s,base,el=None,pos=None): s.base=base; s.el=el; s.pos=pos
def build_round(i):
    b=bg_from(full[i]).convert("RGBA"); d=ImageDraw.Draw(b)
    text_c(d,330,f"{i+1} de 4",font("Regular",52),(191,219,254)); text_c(d,410,"Que carro é esse?",font("SemiBold",80))
    text_c(d,1560,"Comenta o seu palpite",font("Light",50),(226,232,240)); logo(b); return b.convert("RGB")
def frame(t):
    if t<3.0:
        return scene_intro_c
    if t<17.0:
        k=int((t-3)//3.5); u=(t-3)-k*3.5; b=rounds_c[k].copy()
        z=zooms[k]; s=1.0+0.07*ease(u/3.5); zw,zh=int(960*s),int(640*s)
        zz=z.resize((zw,zh),Image.BILINEAR).crop(((zw-960)//2,(zh-640)//2,(zw-960)//2+960,(zh-640)//2+640))
        if u<0.35: zz=Image.blend(Image.new("RGB",zz.size,(255,255,255)),zz,ease(u/0.35))
        rr_paste(b,zz,(60,640)); d=ImageDraw.Draw(b); d.rounded_rectangle([60,640,1020,1280],36,outline=(255,255,255),width=4)
        n=3-min(2,int(u//1.1)); f=font("Bold",160); uu=(u%1.1)/1.1; sz=int(160*(1.25-0.25*ease(uu*3)))
        f=font("Bold",sz); w=d.textlength(str(n),font=f); d.text(((W-w)/2,1440-sz/2),str(n),font=f,fill=(255,255,255))
        return b
    if t<26.0:
        k=int((t-17)//2.25); u=(t-17)-k*2.25; b=reveal_bg[k].copy()
        a=ease(u/0.45); s=0.9+0.1*a; im=full_small[k]; iw,ih=int(1000*s),int(750*s)
        ii=im.resize((iw,ih),Image.BILINEAR); ii=Image.blend(reveal_bg[k].crop((540-iw//2,935-ih//2,540-iw//2+iw,935-ih//2+ih)),ii,a)
        rr_paste(b,ii,(540-iw//2,935-ih//2))
        txt=reveal_txt[k]; 
        if u>0.3: b.paste(txt,(0,1360),txt)
        return b
    a=ease((t-26)/0.5); return Image.blend(rounds_c[3] if False else Image.new("RGB",(W,H),(241,245,249)),end_c,a)
def build_reveal_bg(i):
    b=bg_from(full[i]).convert("RGBA"); d=ImageDraw.Draw(b); text_c(d,360,f"Resposta {i+1}",font("Regular",52),(191,219,254)); logo(b); return b.convert("RGB")
def build_reveal_txt(i):
    t=Image.new("RGBA",(W,200),(0,0,0,0)); d=ImageDraw.Draw(t)
    text_c(d,20,CARS[i][4],font("SemiBold",74)); text_c(d,120,"tá aqui na Auto Brasil",font("Light",50),(226,232,240)); return t
if __name__=="__main__" and sys.argv[1]=="video":
    scene_intro_c=scene_intro(); rounds_c=[build_round(i) for i in range(4)]; reveal_bg=[build_reveal_bg(i) for i in range(4)]
    reveal_txt=[build_reveal_txt(i) for i in range(4)]; full_small=[f.resize((1000,750),Image.LANCZOS) for f in full]; end_c=scene_end()
    T=31.0; N=int(T*FPS)
    if len(sys.argv)>2:
        for tt in [1.5,4.0,8.0,18.0,19.5,27.5]: frame(tt).save(f"st/t{tt}.jpg"); 
        sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","v_tmp.mp4"],stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(n/FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); os.replace("v_tmp.mp4","v.mp4")
