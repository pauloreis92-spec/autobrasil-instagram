from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy import ndimage as nd
L={'celta':[(1150,560),(1250,500),(1380,447),(1480,425),(1550,408),(1650,398),(1780,394),(1960,400),(2050,409),(2150,421),(2230,436),(2300,447),(2380,455),(2430,472),(2500,560)],
'classic':[(1490,622),(1540,606),(1600,594),(1640,591),(1720,590),(1980,591),(2100,600),(2200,606),(2250,615),(2290,642),(2330,685),(2360,732),(2385,785),(2440,792)],
'polo':[(1460,456),(1530,442),(1600,433),(1700,430),(1750,430),(2000,433),(2100,441),(2160,446),(2220,451),(2290,463),(2350,480),(2400,503),(2440,550)]}
out=[]
for c,p in L.items():
    im=Image.open(f'n/{c}_raw.png'); a=np.array(im.split()[3]).astype(float)
    xs=np.arange(p[0][0],p[-1][0]); ys=np.interp(xs,*zip(*p))
    for x,y in zip(xs,ys): a[:int(y)+2,x]=0
    if c=='celta': a[:440,:1400]=0
    lab,n=nd.label(a>128); s=nd.sum(a>128,lab,range(1,n+1)); k=lab==(1+np.argmax(s))
    k=nd.binary_fill_holes(k); k=nd.binary_erosion(k,iterations=2)
    al=Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))
    im.putalpha(al); im=im.crop(al.getbbox()); im.save(f'n/{c}.png'); print(c,im.size)
    g=Image.new('RGB',im.size,(90,150,220)); g.paste(im,(0,0),im); g.thumbnail((1000,800)); out.append(g)
w=Image.new('RGB',(3000,800)); [w.paste(g,(1000*i,0)) for i,g in enumerate(out)]; w.save('/tmp/cl.jpg',quality=90)
