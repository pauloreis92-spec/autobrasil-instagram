from rembg import remove, new_session
from PIL import Image
import glob
s=new_session('isnet-general-use'); w=Image.new('RGB',(2700,700),(255,0,200))
for k,c in enumerate(('celta','classic','polo')):
    best=None
    for j,i in enumerate((0,1)):
        im=Image.open(sorted(glob.glob(f'f_{c}/*.jpg'))[i]).convert('RGB').resize((2880,2160),Image.LANCZOS)
        o=remove(im,session=s,post_process_mask=True); o.save(f'n/{c}_f{i}.png'); t=o.resize((450,338)); w.paste(t,(900*k+450*j,0),t)
        t=im.resize((450,338)); w.paste(t,(900*k+450*j,345))
w.save('/tmp/cut0.jpg',quality=90)
