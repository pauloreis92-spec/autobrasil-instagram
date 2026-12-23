import cv2,numpy as np,math,sys,subprocess,os
sys.argv_=sys.argv; from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30; T=17.2; C=[4.8,8.16,11.52]
F='/usr/share/fonts/opentype/inter/'; MA='/home/claude/autobrasil-instagram/marca/'
inter=lambda n,s:ImageFont.truetype(F+n+'.otf',s)
def mao(s):
    f=ImageFont.truetype('Caveat.ttf',s); f.set_variation_by_axes([600]); return f
cl=lambda x:0.0 if x<0 else 1.0 if x>1 else x
su=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))
def pm(im): a=np.array(im); return a[...,2::-1].copy(),a[...,3].copy()
def cola(f,st,x,y,al=1.0):
    c,a=st; h,w=a.shape; x,y=int(round(x)),int(round(y)); sx,sy=max(0,-x),max(0,-y); X1,Y1=min(f.shape[1],x+w),min(f.shape[0],y+h); x0,y0=max(0,x),max(0,y)
    if X1<=x0 or Y1<=y0 or al<=.01: return
    A=(a[sy:sy+Y1-y0,sx:sx+X1-x0].astype(np.uint16)*int(al*256)>>8)[...,None]; f[y0:Y1,x0:X1]=((c[sy:sy+Y1-y0,sx:sx+X1-x0].astype(np.uint16)*A+f[y0:Y1,x0:X1].astype(np.uint16)*(255-A))//255).astype(np.uint8)
def txt(t,f,cor=(255,255,255),som=10):
    d=ImageDraw.Draw(Image.new('L',(9,9))); b=d.textbbox((0,0),t,font=f); m=som*3+4; im=Image.new('RGBA',(b[2]-b[0]+2*m,b[3]-b[1]+2*m),(8,14,30,0)); p=(m-b[0],m-b[1])
    if som:
        ImageDraw.Draw(im).text((p[0],p[1]+3),t,font=f,fill=(8,14,30,200)); im=im.filter(ImageFilter.GaussianBlur(som)); im=Image.alpha_composite(im,im)
    ImageDraw.Draw(im).text(p,t,font=f,fill=cor+(255,)); return pm(im)
def grad(y0,y1,k,topo):
    g=np.clip((np.arange(H)-y0)/(y1-y0),0,1); g=1-g if topo else g; return (g*g*(3-2*g)*k)[:,None].astype(np.float32)
def escurece(f,g,a):
    if a<=.01: return f
    n=np.full_like(f,(52,30,18)); A=np.repeat(np.repeat((g*a*255).astype(np.uint8),W,1)[...,None],3,2)
    return cv2.add(cv2.multiply(f,255-A,scale=1/255),cv2.multiply(n,A,scale=1/255))
# ---- cena 1: video com camera lenta (fluxo optico)
SW,SH=1296,2304
KT=[0,.32,3.0,3.42,5.3]; KF=[25,34.5,59,71,109]
_t=np.arange(0,5.4,1/300); _f=np.interp(_t,KT,KF); _k=np.hanning(61); _k/=_k.sum(); _f=np.convolve(np.pad(_f,30,'edge'),_k,'valid')
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
qc={}
def q(i):
    if i not in qc:
        if len(qc)>3: qc.clear()
        qc[i]=cv2.resize(cv2.imread(f'q/{i+1:03d}.jpg'),(SW,SH),interpolation=cv2.INTER_AREA)
    return qc[i]
GX,GY=np.meshgrid(np.arange(SW,dtype=np.float32),np.arange(SH,dtype=np.float32)); fc=[None]
def inter_q(x):
    a=int(x);k=float(x)-a
    if k<.03: return q(a)
    if k>.97: return q(a+1)
    A,B=q(a),q(a+1)
    if fc[0]!=a:
        g=[cv2.cvtColor(cv2.resize(z,(SW//2,SH//2),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for z in (A,B)]
        fc[:]=[a]+[cv2.resize(dis.calc(u,v,None),(SW,SH))*2 for u,v in ((g[0],g[1]),(g[1],g[0]))]
    r=cv2.remap(A,GX-k*fc[1][...,0],GY-k*fc[1][...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); s=cv2.remap(B,GX-(1-k)*fc[2][...,0],GY-(1-k)*fc[2][...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(r,1-k,s,k,0)
# ---- fotos com profundidade
PI=[]
for i in (1,2,3):
    p=cv2.imread(f'p{i}.png'); 
    if i==1:
        r=p[1078:1110,1018:1080]; p[1078:1110,1018:1080]=cv2.GaussianBlur(r,(0,0),7)
    m=np.array(Image.open(f'm{i}.png')).astype(np.float32); m=np.clip((m-95)/110,0,1); n,lb,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); j=1+np.argmax(st[1:,4]); keep=cv2.dilate((lb==j).astype(np.uint8),np.ones((5,5))); m=(m*keep*255).astype(np.uint8); m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.0)
    k=4; mm=cv2.dilate(cv2.resize(m,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA),np.ones((9,9)))
    peq=cv2.inpaint(cv2.resize(p,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA),(mm>8).astype(np.uint8)*255,5,cv2.INPAINT_TELEA); ch=cv2.resize(peq,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(cv2.dilate(m,np.ones((13,13))),(0,0),2.5); a=(a*np.clip((1420-np.arange(a.shape[0]))/120,0,1)[:,None]).astype(np.uint8); A=cv2.merge([a]*3); fun=cv2.add(cv2.multiply(p,255-A,scale=1/255),cv2.multiply(ch,A,scale=1/255)); PI.append((p,m,fun))
def aff(z,cx,cy,ox,oy): # foto->tela: ponto (cx,cy) da foto cai em (ox,oy) com zoom z
    k=z*W/1449; return np.float32([[k,0,ox-cx*k],[0,k,oy-cy*k]])
def cena(i,z,r,cx,cy,ox,oy,ax,ay,t,meio=None):
    p,m,fun=PI[i-1]; M=aff(z,cx,cy,ox,oy); f=cv2.warpAffine(fun,M,(W,H),flags=cv2.INTER_AREA if z<1.3 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if meio: f=meio(f)
    neve(f,t,0)
    k=M[0,0]*r; X=M[0,0]*ax+M[0,2]; Y=M[1,1]*ay+M[1,2]; N=np.float32([[k,0,X-ax*k],[0,k,Y-ay*k]])
    a=cv2.warpAffine(m,N,(W,H),flags=cv2.INTER_AREA); g=cv2.warpAffine(p,N,(W,H),flags=cv2.INTER_AREA if z<1.3 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A=cv2.merge([a]*3); f=cv2.add(cv2.multiply(f,255-A,scale=1/255),cv2.multiply(g,A,scale=1/255)); return f
# ---- luzinhas caindo
rg=np.random.default_rng(23); NV=[(rg.uniform(0,W),rg.uniform(0,H),rg.uniform(45,105),rg.uniform(10,34),rg.uniform(0,6.3),int(rg.integers(0,4)),rg.uniform(.35,.8),0 if j<34 else 1) for j in range(44)]
SP=[]
for r in (5,8,12,18):
    s=6*r; y,x=np.mgrid[0:s,0:s]-s/2+.5; d=np.hypot(x,y)/r; a=np.clip(np.exp(-d*d*.9)*1.0,0,1); SP.append((np.full((s,s,3),(205,235,255),np.uint8),(a*255).astype(np.uint8)))
def neve(f,t,l,lim=9999):
    for x,y,v,am,ph,s,al,ly in NV:
        if ly!=l: continue
        Y=(y+v*t)%(H+80)-40; X=x+am*math.sin(ph+t*1.1); q_=SP[s]; cola(f,q_,X-q_[1].shape[1]/2,Y-q_[1].shape[0]/2,cl((lim-Y)/150)*al*(.75+.25*math.sin(ph*3+t*2.3)))
# ---- textos
def var(n,s,w):
    f=ImageFont.truetype(f'ft/{n}.ttf',s); f.set_variation_by_axes([w]); return f
def bloco(t,f,esp=0,som=14,forca=150,linhas=0):   # texto com espacamento fino, sombra larga e suave, fios opcionais
    d=ImageDraw.Draw(Image.new('L',(9,9))); xs=[0.0]
    for i,c in enumerate(t): xs.append((d.textlength(t[:i+1],font=f) if esp==0 else xs[-1]+d.textlength(c,font=f))+esp)
    w=int(xs[-1]-esp); A,D=f.getmetrics(); m=som*3+8; ex=(linhas+34) if linhas else 0; im=Image.new('L',(w+2*m+2*ex,A+D+2*m),0); q=ImageDraw.Draw(im)
    if esp==0: q.text((m+ex,m),t,font=f,fill=255)
    else:
        for c,x in zip(t,xs): q.text((m+ex+x,m),c,font=f,fill=255)
    if linhas:
        y=m+int(A-f.size*.36)
        for x0 in (m,m+ex+w+34): q.rectangle((x0,y,x0+linhas,y+1),fill=215)
    g=np.array(im).astype(np.float32)/255; sm=cv2.GaussianBlur(g,(0,0),som); s2=cv2.GaussianBlur(g,(0,0),3); so=np.clip(sm*1.5+s2*.5,0,1)*forca/255
    al=g+so*(1-g); c=(np.array([255,255,255],np.float32)*g[...,None]+np.array([30,16,10],np.float32)*(so*(1-g))[...,None])/np.maximum(al,1e-4)[...,None]
    return c.astype(np.uint8),(al*255).astype(np.uint8)
SR,SI='playfair-display-latin-wght-normal','playfair-display-latin-wght-italic'
def mostra(f,st,cx,y,t,a,b,sobe=46):   # y = topo do bloco; surge de baixo com mascara
    e=1-(1-cl((t-a)/.9))**4
    if t<a: return
    c,al=st; h=al.shape[0]; k=np.clip((h*(.30+1.0*e)-np.arange(h))/60,0,1)[:,None] if e<.98 else 1
    cola(f,(c,(al*k).astype(np.uint8)),cx-al.shape[1]/2,y+sobe*(1-e),min(1,e*1.3))
P1=bloco('PARABÉNS',inter('Inter-Medium',42),17,linhas=110); P1b=bloco('Ivan',var(SR,290,430),som=20); P2=bloco('O NATAL CHEGOU MAIS CEDO',inter('Inter-Medium',35),8,som=12,forca=215)
P3=bloco('Boas estradas',var(SI,138,430),som=18); P3b=bloco('COM SAÚDE E ALEGRIA',inter('Inter-Medium',35),9,som=12,forca=215)
P4=bloco('BEM-VINDO À FAMÍLIA',inter('Inter-Medium',42),12,linhas=70); P5=bloco('LAGES  ·  23 DE DEZEMBRO DE 2026',inter('Inter-Regular',32),6)
def cxt(st,y): return y-(st[1].shape[0])/2   # centraliza na altura
def larg(t,alvo):
    d=ImageDraw.Draw(Image.new('L',(9,9))); return var(SR,int(100*alvo/d.textlength(t,font=var(SR,100,480))),480)
GIG=bloco('IVAN',larg('IVAN',985),som=26,forca=170)
_l=Image.open(MA+'logo.png').convert('RGBA'); LG=pm(_l.resize((215,int(215*_l.height/_l.width)),Image.LANCZOS))
_r=np.where(GIG[1].max(1)>235)[0]; GY0=758-_r[-1]
GT=grad(120,1000,.62,True); GT3=grad(150,900,.55,True); GB=grad(1180,1640,.70,False)
def s1(t):
    f=inter_q(_f[min(int(t*300),len(_f)-1)]); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA); f=escurece(f,GT,cl(t/.4)); neve(f,t,0,720)
    mostra(f,P1,540,cxt(P1,235),t,.3,99); mostra(f,P1b,540,cxt(P1b,385),t,.75,99); mostra(f,P2,540,cxt(P2,572),t,1.95,99); return f
def s2(t):
    p=(t-C[0]+.4)/(C[1]-C[0]+.8); e=su((t-C[0]+.05)/.7)
    def meio(f): f=escurece(f,GT,.45); cola(f,GIG,(W-GIG[1].shape[1])/2,GY0+110*(1-e),e); return f
    return cena(3,1+.02*p,1+.022*p,724,1288,540,960,470,1720,t,meio)
def s3(t):
    p=su((t-C[1]+.25)/2.3); z=1.62-.62*p; cx=520+(724-520)*p; cy=1190+(1288-1190)*p; f=cena(1,z,1.03-.02*p,cx,cy,540,960,430,1700,t,lambda f:escurece(f,GT3,p))
    mostra(f,P3,540,cxt(P3,335),t,C[1]+1.1,99); mostra(f,P3b,540,cxt(P3b,462),t,C[1]+1.5,99); return f
def s4(t):
    p=(t-C[2]+.4)/(T-C[2]+.4); f=cena(2,1+.035*p,1+.03*p,724,1200,540,894,440,1720,t); a=su((t-C[2]-.7)/.8); f=escurece(f,GB,a)
    mostra(f,P4,540,cxt(P4,1440),t,C[2]+.7,99); mostra(f,LG,540,1500,t,C[2]+1.05,99); mostra(f,P5,540,cxt(P5,1712),t,C[2]+1.4,99); return f
# ---- fita de cetim que troca as cenas
TH=math.radians(24); DX,DY=math.cos(TH),math.sin(TH); HW=430; PAD=700
yy,xx=np.mgrid[0:H+2*PAD,0:W+2*PAD].astype(np.float32); u=(xx-PAD-W/2)*DX+(yy-PAD-H/2)*DY; v=-(xx-PAD-W/2)*DY+(yy-PAD-H/2)*DX
B=u+26*np.sin(v/210); n=B/HW
sh=.80+.16*np.sin(B/62+1.3*np.sin(v/330))+.12*np.sin(B/145+v/520)+.05*np.sin(B/23+v/95); sh=np.clip(sh,.45,1.18)
COR=np.stack([sh*x for x in (48,26,206)],-1)+np.clip(sh-1,0,1)[...,None]*190
ou=np.exp(-((np.abs(n)-.93)/.013)**2)[...,None]*.95; COR=COR*(1-ou)+np.array([120,196,236],np.float32)*(.8+.3*np.sin(v/40))[...,None]*ou
al=np.clip((HW-np.abs(B))/1.5,0,1); so=np.clip(1-(np.abs(B)-HW)/70,0,1)**2*.38*(np.abs(B)>=HW); 
FT=np.clip(COR*al[...,None],0,255).astype(np.uint8); FA=(np.maximum(al,so)*255).astype(np.uint8); FM=((B<0)*255).astype(np.uint8); del yy,xx,u,v,B,n,sh,COR,ou,al,so
LM=(W/2)*DX+(H/2)*DY+HW+80; DUR=.95
def fita(a,b,k):
    c=-LM+2*LM*(k*k*(3-2*k)*.6+k*.4); M=np.float32([[1,0,-PAD+c*DX],[0,1,-PAD+c*DY]])
    m=cv2.warpAffine(FM,M,(W,H),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    # fora da textura: decide pelo lado
    ok=cv2.warpAffine(np.full_like(FM,255),M,(W,H),flags=cv2.INTER_NEAREST)
    y,x=np.ogrid[0:H,0:W]; lado=((x-W/2)*DX+(y-H/2)*DY<c); m=np.where(ok>0,m>0,lado)
    f=np.where(m[...,None],b,a); A=cv2.warpAffine(FA,M,(W,H),flags=cv2.INTER_LINEAR); K=cv2.warpAffine(FT,M,(W,H),flags=cv2.INTER_LINEAR); A=cv2.merge([A]*3); return cv2.add(cv2.multiply(f,255-A,scale=1/255),K)
S=[s1,s2,s3,s4]
def quadro(t):
    i=sum(t>=c for c in C)
    for j,c in enumerate(C):
        k=(t-c)/DUR+.5
        if 0<k<1: return fita(S[j](t),S[j+1](t),k)
    return S[i](t)
if __name__=='__main__':
    if sys.argv[1]=='s':
        r=[cv2.resize(quadro(float(a)),(405,720),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]; n=5; r+=[r[0]*0]*((-len(r))%n); cv2.imwrite('s.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    elif sys.argv[1]=='g': cv2.imwrite('g.jpg',quadro(float(sys.argv[2])),[1,94])
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','v_tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T*FPS)): p.stdin.write(quadro(i/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('v_tmp.mp4','v.mp4')
