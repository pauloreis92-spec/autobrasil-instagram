import cv2,numpy as np,math,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(2)
W,H,FPS=1080,1920,30; T=24.6; C=[4.55,9.35,13.0,15.95]; D=1.35
F='/usr/share/fonts/opentype/inter/'; MA='/home/claude/autobrasil-instagram/marca/'
inter=lambda n,s:ImageFont.truetype(F+n+'.otf',s)
cl=lambda x:0.0 if x<0 else 1.0 if x>1 else x
su=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(cl(x))
def cola(f,st,x,y,al=1.0,mk=None):
    c,a=st; h,w=a.shape; x,y=int(round(x)),int(round(y)); sx,sy=max(0,-x),max(0,-y); X1,Y1=min(f.shape[1],x+w),min(f.shape[0],y+h); x0,y0=max(0,x),max(0,y)
    if X1<=x0 or Y1<=y0 or al<=.01: return
    A=(a[sy:sy+Y1-y0,sx:sx+X1-x0].astype(np.uint16)*int(al*256)>>8)
    if mk is not None: A=A*(255-mk[y0:Y1,x0:X1].astype(np.uint16))//255
    A=A[...,None]; f[y0:Y1,x0:X1]=((c[sy:sy+Y1-y0,sx:sx+X1-x0].astype(np.uint16)*A+f[y0:Y1,x0:X1].astype(np.uint16)*(255-A))//255).astype(np.uint8)
def grad(y0,y1,k,topo):
    g=np.clip((np.arange(H)-y0)/(y1-y0),0,1); g=1-g if topo else g; return (g*g*(3-2*g)*k)[:,None].astype(np.float32)
def escurece(f,g,a):
    if a<=.01: return f
    A=np.repeat(np.repeat((g*a*255).astype(np.uint8),W,1)[...,None],3,2)
    return cv2.add(cv2.multiply(f,255-A,scale=1/255),cv2.multiply(np.full_like(f,(40,26,18)),A,scale=1/255))
def var(n,s,w):
    f=ImageFont.truetype(n+'.ttf',s); f.set_variation_by_axes([w]); return f
def bloco(t,f,esp=0,som=14,forca=150,linhas=0,cor=(255,255,255)):
    d=ImageDraw.Draw(Image.new('L',(9,9))); xs=[0.0]
    for i,c in enumerate(t): xs.append((d.textlength(t[:i+1],font=f) if esp==0 else xs[-1]+d.textlength(c,font=f))+esp)
    w=int(xs[-1]-esp); A,De=f.getmetrics(); m=som*3+8; ex=(linhas+34) if linhas else 0; im=Image.new('L',(w+2*m+2*ex,A+De+2*m),0); q=ImageDraw.Draw(im)
    if esp==0: q.text((m+ex,m),t,font=f,fill=255)
    else:
        for c,x in zip(t,xs): q.text((m+ex+x,m),c,font=f,fill=255)
    if linhas:
        y=m+int(A-f.size*.36)
        for x0 in (m,m+ex+w+34): q.rectangle((x0,y,x0+linhas,y+1),fill=215)
    g=np.array(im).astype(np.float32)/255; sm=cv2.GaussianBlur(g,(0,0),som); s2=cv2.GaussianBlur(g,(0,0),3); so=np.clip(sm*1.5+s2*.5,0,1)*forca/255
    al=g+so*(1-g); c=(np.array(cor[::-1],np.float32)*g[...,None]+np.array([30,16,10],np.float32)*(so*(1-g))[...,None])/np.maximum(al,1e-4)[...,None]
    r=(c.astype(np.uint8),(al*255).astype(np.uint8)); INK[id(r[1])]=(np.where((g>.5).any(1))[0][[0,-1]],np.where((g>.5).any(0))[0][[0,-1]]); return r
INK={}
def mostra(f,st,cx,y,t,a,mk=None,esq=False,sobe=46):   # y = topo da tinta
    if t<a: return
    e=1-(1-cl((t-a)/.9))**4; (i0,_),(j0,j1)=INK[id(st[1])]; c,al=st; h=al.shape[0]
    if e<.98: al=(al*np.clip((h*(.3+e)-np.arange(h))/60,0,1)[:,None]).astype(np.uint8)
    cola(f,(c,al),(cx-j0) if esq else cx-(j0+j1)/2,y-i0+sobe*(1-e),min(1,e*1.3),mk)
# ---------- video em camera lenta
SW,SH=1296,2304; QC={}
def quadro_q(i):
    if i not in QC:
        if len(QC)>3: QC.clear()
        im=cv2.imread(f'q/{i+1:03d}.jpg')
        for (x,y),(rx,ry) in zip(PL[i],((27,13),(34,19))):
            if x is None: continue
            x,y=int(x),int(y); a,b,c,d=max(0,x-rx),min(SW,x+rx),max(0,y-ry),y+ry
            if b-a>4: im[c:d,a:b]=cv2.GaussianBlur(im[max(0,c-20):d+20,max(0,a-20):b+20],(0,0),9)[20:20+d-c,a-max(0,a-20):a-max(0,a-20)+b-a]
        QC[i]=im
    return QC[i]
def rastreia():
    if os.path.exists('pl.npy'): return np.load('pl.npy',allow_pickle=True)
    n=114; g=[cv2.imread(f'q/{i+1:03d}.jpg',0) for i in range(n)]; out=[[(None,None),(None,None)] for _ in range(n)]
    for k,(i0,x0,y0,w,h) in enumerate(((61,834,1105,60,45),(94,1166,1128,70,38))):
        for dr in (1,-1):
            x,y,i=x0,y0,i0; out[i][k]=(x,y)
            while 0<=i+dr<n:
                a=g[i][max(0,y-h):y+h,max(0,x-w):min(SW,x+w)]; ox,oy=x-max(0,x-w),min(y,h); j=i+dr
                X0,Y0=max(0,x-w-30),max(0,y-h-30); b=g[j][Y0:y+h+30,X0:min(SW,x+w+30)]
                if a.shape[1]<50 or b.shape[1]<a.shape[1]: break
                r=cv2.matchTemplate(b,a,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); x,y,i=X0+p[0]+ox,Y0+p[1]+oy,j
                if x>SW+20 or y<0: break
                out[i][k]=(x,y)
    np.save('pl.npy',np.array(out,dtype=object)); return np.array(out,dtype=object)
PL=rastreia()
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX,GY=np.meshgrid(np.arange(SW,dtype=np.float32),np.arange(SH,dtype=np.float32)); fc=[None]
def inter_q(x):
    a=int(x);k=float(x)-a; A=quadro_q(min(a,113))
    if k<.03 or a>=113: return A
    B=quadro_q(a+1)
    if k>.97: return B
    if fc[0]!=a:
        g=[cv2.cvtColor(cv2.resize(z,(SW//2,SH//2),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for z in (A,B)]
        fc[:]=[a]+[cv2.resize(dis.calc(u,v,None),(SW,SH))*2 for u,v in ((g[0],g[1]),(g[1],g[0]))]
    r=cv2.remap(A,GX-k*fc[1][...,0],GY-k*fc[1][...,1],1,borderMode=cv2.BORDER_REPLICATE); s=cv2.remap(B,GX-(1-k)*fc[2][...,0],GY-(1-k)*fc[2][...,1],1,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(r,1-k,s,k,0)
LV=(255*(np.arange(256)/255)**.88).astype(np.uint8)
def vid(x): return cv2.LUT(cv2.resize(inter_q(x),(W,H),interpolation=cv2.INTER_AREA),LV)
KA=([0,.55,1.1,4.0,4.8],[9,17,24,52,58]); KB=([C[2]-.3,C[2]+1.0,C[3]+1.4],[60,72,112.9])
# ---------- fotos
P=[cv2.imread(f'p{i}.png') for i in (1,2,3)]
p=P[2]; r=p[1226:1272,1048:1116]; p[1226:1272,1048:1116]=cv2.GaussianBlur(r,(0,0),9)
MH=cv2.imread('mh.png',0).astype(np.float32); MH=(np.clip((MH-150)/80,0,1)*255); MH[1130:]=0; MH=cv2.GaussianBlur(MH.astype(np.uint8),(0,0),.9)
def foto(i,z,cx,cy,ox,oy,m=None):
    k=z*W/1449; M=np.float32([[k,0,ox-cx*k],[0,k,oy-cy*k]]); f=cv2.warpAffine(P[i],M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    return f if m is None else (f,cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA))
SR,SI='playfair-display-latin-wght-normal','playfair-display-latin-wght-italic'
def larg(t,alvo,w=560):
    d=ImageDraw.Draw(Image.new('L',(9,9))); return var(SR,int(100*alvo/d.textlength(t,font=var(SR,100,w))),w)
med=lambda s:inter('Inter-Medium',s)
A1=bloco('PARABÉNS',med(42),17,linhas=110); A2=bloco('Francisco',larg('Francisco',800,430),som=20); A3=bloco('O CARRO NOVO CHEGOU',inter('Inter-SemiBold',36),8,som=22,forca=250)
M0=bloco('AUTO BRASIL   ·   EDIÇÃO ESPECIAL',med(27),5.5,som=8,forca=170)
M1=bloco('GENTE',var(SR,150,560),10,som=20,forca=170); M2=bloco('FINÍSSIMA',larg('FINÍSSIMA',980),som=24,forca=170)
M3=bloco('Seu Francisco',var(SI,112,460),som=18,forca=190); M4=bloco('O CLIENTE ESPECIAL DA CAPA',med(31),7,som=12,forca=215)
B1=bloco('Boa estrada,',var(SI,132,430),som=18); B2=bloco('seu Francisco',var(SI,132,430),som=18); B3=bloco('COM SAÚDE E ALEGRIA',med(35),9,som=12,forca=215)
V1=bloco('E muita história',var(SI,124,430),som=18); V2=bloco('boa pra contar',var(SI,124,430),som=18)
Z1=bloco('BEM-VINDO À FAMÍLIA',med(42),12,linhas=70); Z2=bloco('LAGES  ·  29 DE DEZEMBRO DE 2026',inter('Inter-Regular',32),6)
_l=Image.open(MA+'logo.png').convert('RGBA'); _l=np.array(_l.resize((215,int(215*_l.height/_l.width)),Image.LANCZOS)); LG=(_l[...,2::-1].copy(),_l[...,3].copy()); INK[id(LG[1])]=((0,_l.shape[0]),(0,215))
# codigo de barras
bc=np.full((128,190,3),252,np.uint8); rg=np.random.default_rng(29); x=14
while x<172:
    w=int(rg.integers(2,6)); bc[12:92,x:x+w]=25; x+=w+int(rg.integers(2,6))
_b=Image.fromarray(bc); ImageDraw.Draw(_b).text((95,110),'29 12 2026',font=med(21),fill=(25,25,25),anchor='mm'); bc=np.array(_b); BC=(bc,np.full(bc.shape[:2],255,np.uint8)); INK[id(BC[1])]=((0,128),(0,190))
GT=grad(150,960,.60,True); GC=grad(60,880,.66,True); GB=grad(1180,1640,.72,False); GT2=grad(150,860,.50,True)
def s1(t):
    f=vid(np.interp(t,*KA)); z=1+.03*t/C[0]; M=cv2.getRotationMatrix2D((540,1150),0,z); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR); f=escurece(f,GT,cl(t/.4))
    mostra(f,A1,540,268,t,.05); mostra(f,A2,540,362,t,.75); mostra(f,A3,540,596,t,2.2); return f
def s2(t):
    q=(t-C[0])/(C[1]-C[0]+D); f,m=foto(1,1+.03*q,724,1700,540,1267+18,MH); f=escurece(f,GC,1)
    f=escurece(f,GB,.8*cl((t-7.4)/.6))
    mostra(f,M0,60,296,t,C[0]+.25,esq=True); mostra(f,M1,54,388,t,5.55,esq=True); mostra(f,M2,540,552,t,5.95,mk=m)
    mostra(f,M3,58,1408,t,7.45,esq=True); mostra(f,M4,62,1548,t,8.0,esq=True); mostra(f,BC,900,1425,t,8.35)
    g=(t-8.9)/.0001 if False else (t-6.9)/1.1
    if 0<g<1: # brilho do papel
        xx=np.arange(W)[None,:]+np.arange(H)[:,None]*.35; b=np.exp(-((xx-(-300+2300*g))/120)**2)*46; f=cv2.add(f,cv2.merge([b.astype(np.uint8)]*3))
    return f
def s3(t):
    q=(t-C[1])/(C[2]-C[1]+D); f=foto(2,1.0+.035*q,724,1500,540,1118); f=escurece(f,GT2,1); c=C[1]
    mostra(f,B1,540,352,t,c+.75); mostra(f,B2,540,502,t,c+.95); mostra(f,B3,540,268,t,c+2.35); return f
def s4(t):
    f=vid(np.interp(t,*KB)); f=escurece(f,GT,.9); c=C[2]; mostra(f,V1,540,350,t,c+.75); mostra(f,V2,540,498,t,c+1.0); return f
def s5(t):
    q=(t-C[3])/(T-C[3]); f=foto(0,1+.035*q,724,1200,540,894); c=C[3]; f=escurece(f,GB,su((t-c-1.0)/.8)); mostra(f,Z1,540,1440,t,c+1.1); mostra(f,LG,540,1505,t,c+1.7); mostra(f,Z2,540,1722,t,c+2.1); return f
# ---------- pagina que vira (cilindro)
TH=math.radians(11); CX,SX=math.cos(TH),math.sin(TH); R=185.0; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); DD=xx*CX+yy*SX; DM=W*CX+H*SX
def vira(a,b,k):
    k=k*k*(3-2*k)*.75+k*.25; c=(DM+20)+(-R-60-(DM+20))*k; u=DD-c; ins=(u<=R); uc=np.clip(u/R,-1,1); asn=np.arcsin(np.clip(uc,0,1))
    sv=np.where(u<0,math.pi*R-u,R*(math.pi-asn)); sx,sy=xx+(sv-u)*CX,yy+(sv-u)*SX; vb=ins&(sx>=0)&(sx<=W-1)&(sy>=0)&(sy<=H-1)
    s1_=np.where(u<0,u,R*asn); fx,fy=xx+(s1_-u)*CX,yy+(s1_-u)*SX; vf=ins&~vb&(fx<=W-1)&(fy<=H-1)
    o=b.astype(np.float32); so=np.clip(1-(u-R*.75)/230,0,1)**2*.5; o*=(1-so)[...,None]
    fr=cv2.remap(a,fx,fy,1).astype(np.float32); sh=np.where(u<0,1-.30*np.exp(-np.maximum(-u,0)/140),.70+.30*np.sqrt(1-np.clip(uc,0,1)**2)-.25); sh=np.where(u<0,sh,np.minimum(sh,.72)); o[vf]=(fr*sh[...,None])[vf]
    bk=cv2.remap(a,sx,sy,1).astype(np.float32); bk=bk*.13+np.array([232,240,244],np.float32)*.87; z=np.sqrt(1-np.clip(uc,0,1)**2); sb=np.where(u<0,.97-.05*np.exp(-np.abs(u)/200),.62+.35*z+.10*np.exp(-((uc-.35)/.18)**2)); o[vb]=(bk*sb[...,None])[vb]
    return np.clip(o,0,255).astype(np.uint8)
# ---------- revista sobre a mesa clara
_y=np.linspace(0,1,H)[:,None]; _x=np.linspace(-1,1,W)[None,:]; _g=(238-34*_y-16*_x*_x); FU=np.dstack([_g*1.0,_g*.985,_g*.97]).astype(np.float32)
def mesa(f,s,rot):
    if s>.999: return f
    M=cv2.getRotationMatrix2D((W/2,H/2),rot,s); M[1,2]+=0
    f=f.copy().astype(np.float32); e=np.arange(W,dtype=np.float32); f*=(1-.34*np.exp(-e/9)-.10*np.exp(-((e-26)/10)**2))[None,:,None]; f=np.clip(f,0,255).astype(np.uint8)
    a=cv2.warpAffine(np.full((H,W),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR); p_=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    q=cv2.resize(a,(W//4,H//4)); q=cv2.GaussianBlur(np.roll(np.roll(q,7,0),5,1),(0,0),9); q=cv2.resize(q,(W,H)).astype(np.float32)/255
    g=FU*(1-.42*q)[...,None]
    for j in (9,6,3): # miolo de paginas
        N=M.copy(); N[0,2]+=j; N[1,2]+=j*.7; m=cv2.warpAffine(np.full((H,W),255,np.uint8),N,(W,H),flags=1).astype(np.float32)[...,None]/255; g=g*(1-m)+m*(250 if j!=6 else 205)
    A=a.astype(np.float32)[...,None]/255; return (g*(1-A)+p_*A).astype(np.uint8)
S=[s1,s2,s3,s4,s5]
def quadro(t):
    i=sum(t>=c for c in C); f=None
    if i>=2 and t<C[i-1]+D: f=vira(S[i-1](t),S[i](t),(t-C[i-1])/D)
    else: f=S[i](t)
    if t>=C[0]:
        e=1-(1-cl((t-C[0])/1.0))**3; o=su((t-C[1]+.1)/1.3); s=(1.06-.18*e)+(1-.88)*o if e<1 or o<1 else 1.0; f=mesa(f,min(1.0,s),(-2.6*(1-e)+1.1*(1-cl((t-C[0])/4.8)))*(1-o))
        w=math.exp(-(t-C[0])/.16) 
        if w>.02: f=cv2.addWeighted(f,1-w,np.full_like(f,255),w,0)
    elif t>C[0]-.07: f=cv2.addWeighted(f,.45,np.full_like(f,255),.55,0)
    return f
if __name__=='__main__':
    if sys.argv[1]=='s':
        r=[cv2.resize(quadro(float(a)),(405,720),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]; n=5; r+=[r[0]*0]*((-len(r))%n); cv2.imwrite('s.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    elif sys.argv[1]=='g': cv2.imwrite(sys.argv[3],quadro(float(sys.argv[2])),[1,95])
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','v_tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T*30)): p.stdin.write(quadro(i/30).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('v_tmp.mp4','v.mp4')
