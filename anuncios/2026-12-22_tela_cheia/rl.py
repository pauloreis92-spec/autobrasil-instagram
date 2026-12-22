s=open('st.py').read(); exec(s[:s.index("out=[]")])
out=[]
for k,e in (('polo',790),('strada',750),('ka',830)):
    p1,p2,t,sp,p,de,it,z=C[k]; b=base(p2,BLUR2.get(k,[])); grad(b,(e,.52),None)
    T(b,(70,170),t,F('Medium',64)); T(b,(70,254),sp,F('Light',37)); T(b,(64,308),p,F('Bold',128)); y=462
    if de: T(b,(70,y),de,F('Medium',40)); y+=68
    else: y+=8
    T(b,(70,y),it,F('Medium',36)); T(b,(70,y+54),z,F('SemiBold',36),fill=(255,255,255)); logo(b,868,176,142)
    b.save(f'RL_{k}_arte.jpg',quality=95,subsampling=0)
    # simulação do Reels, medida no print do Paulo
    m=b.copy(); d=ImageDraw.Draw(m,'RGBA'); d.rounded_rectangle((40,1424,912,1746),30,fill=(70,70,70,215)); d.rounded_rectangle((40,1625,912,1746),30,fill=(56,130,105,255)); d.rectangle((960,1285,1040,1900),fill=(255,255,255,120)); out.append(m)
W=Image.new('RGB',(3*620,1070),'white'); [W.paste(o.resize((600,1067),Image.LANCZOS),(i*620,0)) for i,o in enumerate(out)]; W.save('_rl.jpg',quality=92)
