from rembg import remove, new_session
from PIL import Image
import glob, numpy as np
s=new_session('isnet-general-use')
prev=[]
for c,i in (('celta',2),('classic',2),('polo',2)):
    f=sorted(glob.glob(f'f_{c}/*.jpg'))[i]; im=Image.open(f).convert('RGB'); print(c,f,im.size)
    im=im.resize((im.width*2160//im.height,2160),Image.LANCZOS) if im.height<2160 else im
    o=remove(im,session=s,alpha_matting=False,post_process_mask=True)
    o.save(f'n/{c}_raw.png'); 
    bg=Image.new('RGB',o.size,(255,0,200)); bg.paste(o,(0,0),o); prev.append(bg.resize((800,600)))
w=Image.new('RGB',(2400,600))
for k,p in enumerate(prev): w.paste(p,(800*k,0))
w.save('/tmp/cut.jpg',quality=88)
