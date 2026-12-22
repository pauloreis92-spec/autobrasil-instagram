import cv2,numpy as np,math,sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
W,H,FPS=1080,1920,30; T=17.6
F='/usr/share/fonts/opentype/inter/'; NAVY,AZUL=(15,23,42),(37,99,235); MA='/home/claude/autobrasil-instagram/marca/'
inter=lambda n,s:ImageFont.truetype(F+n+'.otf',s)
def mao(s):
    f=ImageFont.truetype('Caveat.ttf',s); f.set_variation_by_axes([600]); return f
cl=lambda x:0.0 if x<0 else 1.0 if x>1 else x
su=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))
_x=np.arange(256,dtype=np.float32)/255; LUT=(np.clip((_x+.022*np.sin(2*np.pi*(_x-.5)))*1.05+.012,0,1)*255).astype(np.uint8)
def viva(im):
    im=cv2.LUT(im,LUT); g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return cv2.addWeighted(im,1.08,g,-.08,0)
fr={}
def q(i):
    i=max(0,min(163,i))
    if i not in fr:
        if len(fr)>3: fr.clear()
        fr[i]=viva(cv2.imread(f'{i:03d}.jpg'))
    return fr[i]
def lento(f):
    a=int(f);k=f-a; return q(a) if k<.03 or a>=163 else cv2.addWeighted(q(a),1-k,q(a+1),k,0)
def win(s,x0,y0,w):   # janela 9:16 em pixels da fonte
    k=W/w; return cv2.warpAffine(s,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,H),flags=cv2.INTER_AREA if k<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(242,247,249))
def pm(im): a=np.array(im); return a[...,2::-1].astype(np.uint16),a[...,3].astype(np.uint16)
def cola(f,st,x,y,al=1.0):
    c,a=st; h,w=a.shape; x,y=int(round(x)),int(round(y)); sx,sy=max(0,-x),max(0,-y); X1,Y1=min(f.shape[1],x+w),min(f.shape[0],y+h); x0,y0=max(0,x),max(0,y)
    if X1<=x0 or Y1<=y0 or al<=.01: return
    A=(a[sy:sy+Y1-y0,sx:sx+X1-x0]*int(al*256)>>8)[...,None]; f[y0:Y1,x0:X1]=((c[sy:sy+Y1-y0,sx:sx+X1-x0]*A+f[y0:Y1,x0:X1].astype(np.uint16)*(255-A))//255).astype(np.uint8)
def txt(t,f,cor=(255,255,255),som=9):
    d=ImageDraw.Draw(Image.new('L',(9,9))); b=d.textbbox((0,0),t,font=f); m=som*3+4; im=Image.new('RGBA',(b[2]-b[0]+2*m,b[3]-b[1]+2*m),(8,14,30,0)); p=(m-b[0],m-b[1])
    if som:
        ImageDraw.Draw(im).text((p[0],p[1]+3),t,font=f,fill=(8,14,30,220)); im=im.filter(ImageFilter.GaussianBlur(som)); im=Image.alpha_composite(im,im)
    ImageDraw.Draw(im).text(p,t,font=f,fill=cor+(255,)); return im
# ---- cena 1: video
def base(t,s): return ImageFont and None
N1=[('Alex',.35),('Dayse',.85),('Manoela',1.35),('Giovana',1.95)]
fn=inter('InterDisplay-Light',104); GAP=[]
def medir(ts): return ImageDraw.Draw(Image.new('L',(9,9))).textlength(ts,font=fn)
nomes=[]
for lin,(a,b,y) in enumerate((('Alex','Dayse',1470),('Manoela','Giovana',1590))):
    tot=medir(f'{a} e {b}'); x=(W-tot)/2; ii=lin*2
    nomes.append((pm(txt(a,fn)),x,y,N1[ii][1])); nomes.append((pm(txt('e '+b,fn)),x+medir(a+' '),y,N1[ii+1][1]))
parab=pm(txt('Parabéns,',mao(96)))
gr=np.clip((np.arange(H)-1120)/520,0,1); GR=(gr*gr*(3-2*gr)*.52)
_l=Image.open(MA+'logo.png').convert('RGBA'); LG=pm(_l.resize((176,int(176*_l.height/_l.width)),Image.LANCZOS))
T1=6.3
def cena1(t):
    s=lento(t*163/T1); k=su((t-1.2)/3.9); w=1010+(1620-1010)*k; x0=70*(1-k); y0=(1150-60)*(1-k)*.92+0*k
    y0=min(y0,2880-w*16/9); f=win(s,x0,y0,w)
    a=cl(t/.3)*cl((T1-.35-t)/.5)
    if a>0: f=(f*(1-GR*a)[:,None,None]).astype(np.uint8)
    o=cl((T1-.45-t)/.4); e=su(t/.45); cola(f,parab,(W-parab[1].shape[1])/2,1330+18*(1-e),e*o)
    for st,x,y,t0 in nomes:
        e=su((t-t0)/.5); cola(f,st,x-31,y-31+22*(1-e),e*o)
    cola(f,LG,872,60,.92); return f
# ---- album (tela 2x)
Z=2; CW,CH=W*Z,H*Z
rng=np.random.default_rng(3); n=cv2.GaussianBlur(rng.normal(0,1,(CH//2,CW//2)).astype(np.float32),(0,0),1.2); n=cv2.resize(n,(CW,CH)); PAP=np.clip(np.array([242,247,249],np.float32)+n[...,None]*3.2,0,255).astype(np.uint8)
def foto(p,b): return viva(cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open(p)).convert('RGB').crop(b)),cv2.COLOR_RGB2BGR))
U='/mnt/user-data/uploads/'
IM=[viva(cv2.imread('163.jpg'))[1000:2215,0:1620],foto(U+'4c93c729-image.jpg',(60,360,1449,1980)),foto(U+'9a35dade-image.jpg',(90,900,1449,1960))]
PR=[(IM[0],560,(345,448),-3.5,'o grande dia'),(IM[1],470,(790,762),3.5,'a chave já tem dona'),(IM[2],540,(316,1136),-2.5,'família completa')]
def cartao(im,w,rot,leg):
    w*=Z; h=int(w*im.shape[0]/im.shape[1]); b=20*Z; ab=78*Z; P=Image.new('RGBA',(w+2*b,h+b+ab),(255,255,255,255)); P.paste(Image.fromarray(cv2.cvtColor(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA if w<im.shape[1] else cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB)),(b,b))
    d=ImageDraw.Draw(P); f=mao(54*Z); d.text(((P.width-d.textlength(leg,font=f))/2,h+b+4*Z),leg,font=f,fill=NAVY)
    m=70*Z; Q=Image.new('RGBA',(P.width+2*m,P.height+2*m),(15,23,42,0)); s=Image.new('RGBA',Q.size,(15,23,42,0)); ImageDraw.Draw(s).rectangle((m,m+10*Z,m+P.width,m+P.height+10*Z),fill=(15,23,42,95)); Q=Image.alpha_composite(Q,s.resize((Q.width//4,Q.height//4)).filter(ImageFilter.GaussianBlur(9)).resize(Q.size)); Q.paste(P,(m,m))
    fita=Image.new('RGBA',(190*Z,46*Z),(37,99,235,120)); Q.alpha_composite(fita,((Q.width-fita.width)//2,m-24*Z)); return Q.rotate(rot,resample=Image.BICUBIC,expand=True)
CA=[cartao(i,w,r,l) for i,w,c,r,l in PR]; CS=[pm(c) for c in CA]
def fundo():
    im=Image.new('RGBA',(CW,CH),(247,249,242,0)); d=ImageDraw.Draw(im)
    def c(t,f,y,cor): d.text(((CW-d.textlength(t,font=f))/2,y*Z),t,font=f,fill=cor)
    c('um dia pra guardar',mao(92*Z),52,NAVY)
    c('Alex, Dayse, Manoela e Giovana',inter('Inter-Medium',55*Z),1462,NAVY)
    d.rounded_rectangle((CW/2-40*Z,1556*Z,CW/2+40*Z,1561*Z),6,fill=AZUL)
    c('Lages, 22 de dezembro de 2026',inter('Inter-Light',38*Z),1586,(51,65,85))
    l=Image.open(MA+'logo_escuro.png').convert('RGBA'); w=250*Z; l=l.resize((w,int(w*l.height/l.width)),Image.LANCZOS); im.alpha_composite(l,((CW-w)//2,1660*Z)); return pm(im)
TX=fundo()
# estrada tracejada ligando as fotos
def bez(p,n=90): p=np.array(p,float); t=np.linspace(0,1,n)[:,None]; return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3]
PT=np.vstack([bez([(-20,250),(180,170),(860,210),(985,380)]),bez([(985,380),(1080,520),(1050,640),(990,760)]),bez([(990,760),(900,1180),(760,1290),(770,1370)]),bez([(770,1370),(800,1440),(960,1400),(1110,1330)])])
S=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(PT,axis=0).T))]); L=S[-1]
def estrada(f,p):
    s=0
    while s<L*p:
        a=[np.interp(s,S,PT[:,i])*Z for i in (0,1)]; b=[np.interp(min(s+26,L*p),S,PT[:,i])*Z for i in (0,1)]; cv2.line(f,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(235,99,37)[:3],5*Z,cv2.LINE_AA); s+=46
TD=[T1,8.55,10.85]; pg={}
def pagina(k,p):   # fundo + k fotos ja pousadas
    f=PAP.copy(); estrada(f,p)
    for i in range(k): cola(f,CS[i],PR[i][2][0]*Z-CS[i][1].shape[1]/2,PR[i][2][1]*Z-CS[i][1].shape[0]/2)
    return f
CAM=[(T1,345,455,1.58),(8.1,345,448,1.65),(9.0,790,770,1.58),(10.4,790,762,1.66),(11.35,316,1142,1.6),(12.85,316,1136,1.68),(14.2,540,960,1.0),(T,540,960,1.0)]
def cam(t):
    for a,b in zip(CAM,CAM[1:]):
        if t<=b[0]:
            k=(t-a[0])/(b[0]-a[0]); long=(b[0]-a[0])>1.36 and a[1:3]!=(316,1136); k=k if long else su(k); z=1/((1-k)/a[3]+k/b[3]); return a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k,z
    return 540,960,1
def album(t):
    k=sum(t>=x+.5 for x in TD); p=su((t-T1-.2)/6.6); f=pagina(k,p)
    if k<3 and t>=TD[k]:
        e=cl((t-TD[k])/.5); e2=1-(1-e)**3; esc=1.35-.35*e2; c=CA[k]; g=pm(c.resize((int(c.width*esc),int(c.height*esc)),Image.BILINEAR)) if esc>1.003 else CS[k]
        cola(f,g,PR[k][2][0]*Z-g[1].shape[1]/2,PR[k][2][1]*Z-g[1].shape[0]/2-(1-e2)*60*Z,1.0 if k==0 else cl(e/.35))
    if t>13.0: cola(f,TX,0,0,su((t-13.0)/1.0))
    x,y,z=cam(t); w=CW/z; h=CH/z; X=x*Z-w/2; Y=y*Z-h/2; return win(f,X,Y,w)
def quadro(t):
    if t<T1: f=cena1(t)
    else: f=album(t)
    b=max(0,1-abs(t-T1)/(.12 if t<T1 else .42))   # clarao de foto
    if b>0: f=cv2.addWeighted(f,1-b*.95,np.full_like(f,255),b*.95,0)
    return f
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(a) for a in sys.argv[2:]]; r=[cv2.resize(quadro(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts]; n=6; r+=[r[0]*0]*((-len(r))%n); cv2.imwrite('s.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T*FPS)): p.stdin.write(quadro(i/FPS).tobytes())
        p.stdin.close(); p.wait()
