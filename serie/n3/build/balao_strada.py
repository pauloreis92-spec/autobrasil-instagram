from PIL import Image, ImageDraw, ImageFilter
import numpy as np, subprocess
W,H=1080,1920; fps=24; D=7.0; N=int(D*fps)
bg0=Image.open('k/ari_sonho.png').convert('RGB')
car=Image.open('/home/claude/autobrasil-instagram/fotos/estoque/strada12.jpg').convert('RGB')
bw,bh=640,380
c=car.resize((bw, int(car.height*bw/car.width)),Image.LANCZOS)
c=c.crop((0,(c.height-bh)//2,bw,(c.height-bh)//2+bh)) if c.height>=bh else c.resize((bw,bh))
mask=Image.new('L',(bw,bh),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,bw-1,bh-1),radius=200,fill=255)
bub=Image.new('RGBA',(bw+40,bh+40),(0,0,0,0)); d=ImageDraw.Draw(bub)
d.rounded_rectangle((0,0,bw+39,bh+39),radius=220,fill=(255,255,255,245))
cc=c.convert('RGBA'); cc.putalpha(mask); bub.alpha_composite(cc,(20,20))
sh=Image.new('RGBA',bub.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((0,0,bw+39,bh+39),radius=220,fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(18))
cx,cy=540,290
dots=[(575,590,12),(585,552,16),(595,512,20)]
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','v/sonho_strada.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    t=i/fps; z=1.0-0.08*(t/D)
    s=H/bg0.height; bw0=int(bg0.width*s/z); bh0=int(H/z)
    b=bg0.resize((bw0,bh0),Image.LANCZOS); x=(bw0-W)//2; y=int((bh0-H)*0.45)
    fr=b.crop((x,y,x+W,y+H)).convert('RGBA')
    for k,(dx,dy,r) in enumerate(dots):
        a=ease((t-0.4-0.25*k)/0.3)
        if a>0:
            o=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(o); dd.ellipse((dx-r-3,dy-r-1,dx+r+5,dy+r+7),fill=(0,0,0,int(90*a))); dd.ellipse((dx-r,dy-r,dx+r,dy+r),fill=(255,255,255,int(250*a)),outline=(200,210,225,int(255*a)),width=3); fr.alpha_composite(o)
    a=ease((t-1.2)/0.6)
    if a>0:
        sc=0.6+0.4*a; w2=int(bub.width*sc); h2=int(bub.height*sc)
        bb=bub.resize((w2,h2),Image.LANCZOS); ss=sh.resize((w2,h2))
        al=np.array(bb); al[...,3]=(al[...,3]*a).astype(np.uint8); bb=Image.fromarray(al)
        fr.alpha_composite(ss,(cx-w2//2+8,cy-h2//2+14)); fr.alpha_composite(bb,(cx-w2//2,cy-h2//2))
    p.stdin.write(fr.convert('RGB').tobytes())
p.stdin.close(); p.wait()
