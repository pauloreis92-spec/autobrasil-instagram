import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-0/-home-claude/1256a3c6-c322-56ec-9495-4440e659888a/scratchpad/fecha/'
REPO = '/home/claude/autobrasil-instagram/'
W, H, FPS = 1080, 1920, 30
NAVY, BLUE, LB, GREEN = (15, 23, 42), (37, 99, 235), (191, 219, 254), (37, 211, 102)
def F(w, s): return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % w, s)

CARS = {
 'polo': dict(nome='Volkswagen Polo 1.0 MPI', ano='2020', de='73.900', por='69.900', hook=('Baixou', 'R$ 4.000'), fotos=[1, 3, 5, 7], cx={1: .49, 3: .52, 5: .5},
   placa={5: (.74, .65, .89, .78)}, itens=['Ar-condicionado', 'Direção elétrica', 'Rodas de liga', 'Vidros elétricos'], trilha='trilha3_premium_eletronica', vin='A',
   sent=['Baixou quatro mil reais!', 'Polo dois mil e vinte, no Fecha Ano Auto Brasil: de setenta e três mil e novecentos, por sessenta e nove mil e novecentos.', 'E o presente, você escolhe: transferência por nossa conta, ou tanque cheio.', 'Aceitamos seu carro na troca.', 'Chama no WhatsApp!'],
   cenas=['hook', 'preco', 'presente', 'troca', 'cta']),
 'prisma': dict(nome='Chevrolet Prisma 1.0 LT', ano='2014', de='48.900', por='45.900', hook=('Sedã completo por', 'R$ 45.900'), fotos=[1, 2, 1, 2], cx={1: .5, 2: .5},
   placa={}, itens=['Ar-condicionado', 'Multimídia', 'Direção hidráulica', 'Vidros elétricos'], trilha='trilha5_familia_alegre', vin='D',
   sent=['Sedã completo, com ar e multimídia, por quarenta e cinco mil e novecentos!', 'Prisma dois mil e catorze, no Fecha Ano Auto Brasil: baixou três mil reais.', 'E você ainda escolhe o presente: transferência por nossa conta, ou tanque cheio.', 'Seu carro entra na troca.', 'Chama no WhatsApp!'],
   cenas=['hook', 'preco', 'presente', 'troca', 'cta']),
 'ka': dict(nome='Ford Ka 1.0', ano='2012', de='22.900', por='21.900', hook=('Carro por', 'R$ 21.900?'), fotos=[1, 3, 2, 4, 6], cx={1: .5, 2: .5, 3: .5, 4: .5},
   placa={4: (.68, .51, .82, .65)}, itens=['Econômico', 'Motor 1.0 flex', 'Perfeito pro dia a dia'], trilha='trilha1_pop_animado', vin='A',
   sent=['Carro por vinte e um mil e novecentos? Tem, sim!', 'Ford Ka dois mil e doze, no Fecha Ano Auto Brasil.', 'Econômico, perfeito pro dia a dia.', 'E você escolhe o presente: transferência por nossa conta, ou tanque cheio.', 'Aceitamos troca e financiamos.', 'Chama no WhatsApp!'],
   cenas=['hook', 'preco', 'itens', 'presente', 'troca', 'cta']),
 'gol': dict(nome='Volkswagen Gol 1.0', ano='2020', de='49.900', por='46.900', hook=('Olha o', 'Gol vermelho!'), fotos=[1, 3, 2, 5, 6], cx={1: .5, 2: .5, 3: .5, 5: .52},
   placa={5: (.15, .55, .27, .70)}, itens=['Ar-condicionado', 'Direção hidráulica', 'Vidros e travas', 'IPVA pago'], trilha='trilha4_rock_aventura', vin='D',
   sent=['Olha o Gol vermelho!', 'Dois mil e vinte, com ar-condicionado e direção.', 'No Fecha Ano Auto Brasil, baixou três mil: de quarenta e nove mil e novecentos, por quarenta e seis mil e novecentos.', 'E o presente é você quem escolhe: transferência por nossa conta, ou tanque cheio.', 'Chama no WhatsApp!'],
   cenas=['hook', 'itens', 'preco', 'presente', 'cta']),
 'celta': dict(nome='Chevrolet Celta 1.0 LT', ano='2015', de=None, por='34.900', hook=('R$ 34.900', 'com ar e direção'), fotos=[1, 3, 5, 7], cx={1: .49, 3: .52, 5: .47},
   placa={5: (.11, .45, .26, .64)}, itens=['Ar-condicionado', 'Direção hidráulica', 'Vidros elétricos', 'Alarme'], trilha='trilha2_brasil_leve', vin='A',
   sent=['Trinta e quatro mil e novecentos, com ar-condicionado e direção!', 'Celta dois mil e quinze, no Fecha Ano Auto Brasil.', 'E tem presente: você escolhe entre transferência por nossa conta, ou tanque cheio.', 'Aceitamos seu carro na troca e financiamos.', 'Chama no WhatsApp!'],
   cenas=['hook', 'preco', 'presente', 'troca', 'cta']),
 'classic': dict(nome='Chevrolet Classic 1.0 LS', ano='2014', de='33.900', por='31.900', hook=('Sedã por', 'R$ 31.900'), fotos=[1, 3, 2, 4, 7], cx={1: .5, 2: .5, 3: .5, 4: .5},
   placa={4: (.74, .53, .86, .67)}, itens=['Direção hidráulica', 'Sedã com porta-malas', 'Motor 1.0 flex'], trilha='trilha1_pop_animado', vin='D',
   sent=['Sedã por trinta e um mil e novecentos!', 'Classic dois mil e catorze, com direção hidráulica.', 'No Fecha Ano Auto Brasil, baixou dois mil reais.', 'E o presente, você escolhe: transferência por nossa conta, ou tanque cheio.', 'Seu carro entra na troca.', 'Chama no WhatsApp!'],
   cenas=['hook', 'itens', 'preco', 'presente', 'troca', 'cta']),
}
car = sys.argv[1]; MODE = sys.argv[2] if len(sys.argv) > 2 else 'full'; C = CARS[car]
VIN = REPO + 'trilhas/jingle/' + ('vinheta_A_voa_com_a_gente.mp3' if C['vin'] == 'A' else 'vinheta_D_meninas_refrao.mp3')
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

# ---------- fotos
def load(i):
    im = Image.open(D + f'fotos/{car}/{i}.jpg').convert('RGB')
    if im.size != (1440, 1080): im = im.resize((1440, 1080), Image.Resampling.LANCZOS)
    if i in C['placa']:
        x0, y0, x1, y1 = [int(v * s) for v, s in zip(C['placa'][i], (1440, 1080, 1440, 1080))]
        reg = im.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(22))
        m = Image.new('L', reg.size, 0); ImageDraw.Draw(m).rounded_rectangle([6, 6, reg.width - 6, reg.height - 6], 18, fill=255); m = m.filter(ImageFilter.GaussianBlur(6))
        im.paste(reg, (x0, y0), m)
    return im
PH = {i: load(i) for i in set(C['fotos'])}
def bg_of(im, size):
    w, h = size; s = max(w / im.width, h / im.height) * 1.25
    b = im.resize((int(im.width * s), int(im.height * s))); b = b.crop(((b.width - w) // 2, (b.height - h) // 2, (b.width - w) // 2 + w, (b.height - h) // 2 + h)).filter(ImageFilter.GaussianBlur(45))
    g = np.zeros((h, w, 3), np.float32); yy = np.linspace(0, 1, h)[:, None]; k = np.abs(yy - .5) * 2
    for ch, (c0, c1) in enumerate(zip((23, 37, 84), (10, 16, 32))): g[..., ch] = c0 + (c1 - c0) * k
    return Image.blend(b, Image.fromarray(g.astype(np.uint8)), 0.80)
BG = {i: bg_of(PH[i], (W, H)) for i in PH}
SPAN = {3: .83, 5: .79, 4: .76}
C['cx'].update({3: .485}); C['cx'].update({'polo': {5: .51}, 'gol': {5: .515}, 'celta': {5: .47}, 'classic': {4: .505}}.get(car, {}))
SCL = min(0.96, 1080 / (max([SPAN.get(i, .73) for i in C['fotos']]) * 1440 * 1.07))
PHH = int(1080 * SCL); PY = 470 + (1030 - PHH) // 2
FE = Image.new('L', (W, PHH), 255); _d = ImageDraw.Draw(FE)
for k in range(110): _d.line([(0, k), (W, k)], fill=int(255 * (k / 110) ** 1.3)); _d.line([(0, PHH - 1 - k), (W, PHH - 1 - k)], fill=int(255 * (k / 110) ** 1.3))
def photo(i, p):
    im = PH[i]; z = 1.0 + 0.035 * p; cx = C['cx'].get(i, .5); sw, sh = 1080 / SCL / z, 1080 / z
    x0 = min(max(cx * 1440 - sw / 2, 0), 1440 - sw); y0 = (1080 - sh) * 0.55
    return im.transform((W, PHH), Image.Transform.EXTENT, (x0, y0, x0 + sw, y0 + sh), Image.Resampling.BICUBIC)

# ---------- textos
def shadowed(lay, blur=9, k=.5):
    sh = lay.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * k))
    out = Image.composite(Image.new('RGBA', lay.size, (0, 0, 0, 255)), Image.new('RGBA', lay.size, (0, 0, 0, 0)), sh); out.alpha_composite(lay); return out
def badge(w=W):
    lay = Image.new('RGBA', (w, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('SemiBold', 27); t = 'FECHA ANO AUTO BRASIL'
    tw = sum(d.textlength(ch, font=f) + 5 for ch in t); x0 = (w - tw - 56) / 2
    d.rounded_rectangle([x0, 6, x0 + tw + 56, 62], 28, fill=BLUE + (255,)); x = x0 + 30
    for ch in t: d.text((x, 17), ch, font=f, fill=(255, 255, 255, 255)); x += d.textlength(ch, font=f) + 5
    return lay
def headline(l1, l2, w=W, s1=74, s2=132, maxw=None):
    maxw = maxw or w - 90; d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    while d0.textlength(l2, font=F('Bold', s2)) > maxw: s2 -= 4
    while d0.textlength(l1, font=F('Light', s1)) > maxw: s1 -= 3
    lay = Image.new('RGBA', (w, s1 + s2 + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text(((w - d.textlength(l1, font=F('Light', s1))) / 2, 4), l1, font=F('Light', s1), fill=(255, 255, 255, 255))
    d.text(((w - d.textlength(l2, font=F('Bold', s2))) / 2, s1 + 14), l2, font=F('Bold', s2), fill=(255, 255, 255, 255))
    return shadowed(lay)
def price(w=W, big=112):
    lay = Image.new('RGBA', (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); fb = F('Bold', big); fs = F('Regular', 44 if big > 100 else 40); fp = F('Light', 44)
    por = 'R$ ' + C['por']; pw = d.textlength(por, font=fb); pill = pw + 76
    if C['de']:
        de = 'de R$ ' + C['de']; dw = d.textlength(de, font=fs); tot = dw + 34 + pill; x = max(36, (w - tot) / 2)
        d.text((x, 76), de, font=fs, fill=(203, 213, 225, 255)); d.line([(x - 4, 102), (x + dw + 4, 96)], fill=(248, 113, 113, 255), width=4)
        d.text((x + dw - d.textlength('por', font=fp), 24), 'por', font=fp, fill=(255, 255, 255, 0))
        x += dw + 34
    else:
        t = 'oferta'; dw = d.textlength(t, font=fp); tot = dw + 30 + pill; x = (w - tot) / 2
        d.text((x, 74), t, font=fp, fill=(226, 232, 240, 255)); x += dw + 30
    d.rounded_rectangle([x, 22, x + pill, 22 + big + 40], 34, fill=BLUE + (255,)); d.text((x + 38, 22 + 10), por, font=fb, fill=(255, 255, 255, 255))
    return shadowed(lay, 12, .45)
def chips(items, w=W):
    lay = Image.new('RGBA', (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('Medium', 40); rows = [items[:2], items[2:]] if len(items) > 3 else [items[:2], items[2:]] if len(items) == 3 else [items]
    y = 8
    for r in rows:
        if not r: continue
        ws = [d.textlength(t, font=f) + 56 for t in r]; x = (w - sum(ws) - 18 * (len(r) - 1)) / 2
        for t, cw in zip(r, ws):
            d.rounded_rectangle([x, y, x + cw, y + 72], 36, fill=(255, 255, 255, 235)); d.text((x + 28, y + 14), t, font=f, fill=NAVY + (255,)); x += cw + 18
        y += 90
    return shadowed(lay, 10, .35)
def presente(w=W):
    lay = Image.new('RGBA', (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('SemiBold', 44); fo = F('Light', 38)
    a, b = 'Transferência por nossa conta', 'Tanque cheio'; aw, bw = d.textlength(a, font=f) + 60, d.textlength(b, font=f) + 60
    x = (w - aw) / 2; d.rounded_rectangle([x, 4, x + aw, 80], 38, fill=(255, 255, 255, 240)); d.text((x + 30, 16), a, font=f, fill=NAVY + (255,))
    ow = d.textlength('ou', font=fo); tot = ow + 22 + bw; x = (w - tot) / 2; d.text((x, 108), 'ou', font=fo, fill=(255, 255, 255, 255)); x += ow + 22
    d.rounded_rectangle([x, 96, x + bw, 172], 38, fill=(255, 255, 255, 240)); d.text((x + 30, 108), b, font=f, fill=NAVY + (255,))
    return shadowed(lay, 10, .35)
def line(t, sub=None, w=W, s=54):
    lay = Image.new('RGBA', (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('Medium', s)
    d.text(((w - d.textlength(t, font=f)) / 2, 30), t, font=f, fill=(255, 255, 255, 255))
    if sub: f2 = F('Light', 38); d.text(((w - d.textlength(sub, font=f2)) / 2, 108), sub, font=f2, fill=LB + (255,))
    return shadowed(lay)
def cta(w=W):
    lay = Image.new('RGBA', (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('SemiBold', 58); t = 'Chama no WhatsApp'; tw = d.textlength(t, font=f) + 110
    x = (w - tw) / 2; d.rounded_rectangle([x, 0, x + tw, 112], 56, fill=GREEN + (255,)); d.text((x + 55, 20), t, font=f, fill=(255, 255, 255, 255))
    f2 = F('Regular', 27); s = 'Válido até 31/12/2026 ou enquanto durar o estoque.'; d.text(((w - d.textlength(s, font=f2)) / 2, 132), s, font=f2, fill=(226, 232, 240, 255))
    return shadowed(lay, 10, .4)
LOGO = Image.open(REPO + 'marca/logo.png').convert('RGBA'); LOGO = LOGO.resize((150, int(LOGO.height * 150 / LOGO.width)), Image.Resampling.LANCZOS)
mod = C['nome'] + ' ' + C['ano']
TOP = {'hook': headline(*C['hook']), 'preco': headline(C['nome'], C['ano'], s1=64, s2=132), 'itens': headline(C['nome'] + ' ' + C['ano'], 'vem com', s1=58, s2=118),
       'presente': headline('O presente', 'você escolhe'), 'troca': headline('Seu carro', 'entra na troca'), 'cta': headline(mod, 'R$ ' + C['por'], s1=58, s2=140)}
BOT = {'hook': line(mod, 'Aceitamos troca · Financiamos'), 'preco': price(), 'itens': chips(C['itens']), 'presente': presente(), 'troca': line('Avaliamos seu usado na hora', 'e financiamos o restante'), 'cta': cta()}
BADGE = badge()

def compose(scene, fi, p, a=1.0, punch=1.0):
    fr = BG[fi].copy().convert('RGBA'); fr.paste(photo(fi, p), (0, PY), FE)
    fr.alpha_composite(LOGO, (W - 150 - 40, PY + PHH - LOGO.height - 150)); fr.alpha_composite(BADGE, (0, 262))
    def put(lay, y):
        L = lay
        if punch != 1.0: L = lay.resize((int(lay.width * punch), int(lay.height * punch)), Image.Resampling.BILINEAR)
        if a < 1: arr = np.asarray(L).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); L = Image.fromarray(arr)
        x = (W - L.width) // 2; yy = int(y + 26 * (1 - a) - (L.height - lay.height) / 2)
        fr.alpha_composite(L, (x, yy), (max(0, -x), 0, min(L.width, max(0, -x) + W), L.height)) if x < 0 else fr.alpha_composite(L, (x, yy))
    t = TOP[scene]; put(t, 338); put(BOT[scene], 1392)
    return fr.convert('RGB')

# ---------- arte 4:5
def arte():
    w, h = 1080, 1350; i = C['fotos'][0]; fr = bg_of(PH[i], (w, h)).convert('RGBA'); ph = PH[i].resize((1080, 810), Image.Resampling.LANCZOS); m = Image.new('L', (1080, 810), 255); d = ImageDraw.Draw(m)
    for k in range(40): d.line([(0, k), (w, k)], fill=int(255 * k / 40)); d.line([(0, 809 - k), (w, 809 - k)], fill=int(255 * k / 40))
    fr.paste(ph, (0, 300), m); fr.alpha_composite(badge(), (0, 40)); hl = headline(*C['hook'], s1=58, s2=96); fr.alpha_composite(hl, (0, 112))
    fr.alpha_composite(LOGO, (w - 190, 300 + 810 - LOGO.height - 50))
    d = ImageDraw.Draw(fr); f = F('Medium', 34); d.text(((w - d.textlength(mod, font=f)) / 2, 1098), mod, font=f, fill=(255, 255, 255, 255))
    fr.alpha_composite(price(big=92), (0, 1128)); f2 = F('Regular', 29); s = 'Você escolhe: transferência por nossa conta ou tanque cheio'
    d.text(((w - d.textlength(s, font=f2)) / 2, 1292), s, font=f2, fill=LB + (255,))
    fr.convert('RGB').save(D + f'out/arte_{car}.jpg', quality=93)

# ---------- tempos
NARR = D + f'narr/{car}.mp3'; nd = dur(NARR); OFF = 0.15
raw = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', NARR, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, dtype=np.float32)
fr_ = raw[:len(raw) // 320 * 320].reshape(-1, 320); rms = np.sqrt((fr_ ** 2).mean(1)); sil = rms < 0.07 * np.percentile(rms, 95)
gaps = []; s0 = None
for k, v in enumerate(list(sil) + [False]):
    if v and s0 is None: s0 = k
    if not v and s0 is not None:
        if k - s0 >= 5 and s0 > 5: gaps.append((s0 + k) / 2 * 0.02)
        s0 = None
cum = np.cumsum([len(s) for s in C['sent']]) / sum(len(s) for s in C['sent']) * nd; bounds = [0.0]
for e in cum[:-1]:
    near = [g for g in gaps if abs(g - e) < 1.0]; bounds.append(min(near, key=lambda g: abs(g - e)) if near else float(e))
vd = dur(VIN); TOTAL = OFF + nd + 0.25 + vd; T = [0.0] + [b + OFF for b in bounds[1:]] + [TOTAL]
print(car, 'narr', round(nd, 2), 'total', round(TOTAL, 2), 'cortes', [round(x, 2) for x in T], flush=True)
SC = []  # (cena, foto, ini, fim)
nf = len(C['fotos']); cur = 0
for k, cena in enumerate(C['cenas']):
    a, b = T[k], T[k + 1]
    if cena == 'cta': SC.append((cena, C['fotos'][0], a, b))
    else:
        n = max(1, int(round((b - a) / 2.4))); st = (b - a) / n
        for j in range(n): SC.append((cena, C['fotos'][cur % nf], a + j * st, a + (j + 1) * st)); cur += 1
def frame(t):
    for cena, fi, a, b in SC:
        if a <= t < b or (b == TOTAL and t >= a):
            first = all(not (c2 == cena and b2 == a) for c2, f2, a2, b2 in SC)
            a0 = min(a2 for c2, f2, a2, b2 in SC if c2 == cena) if not first else a
            al = 1.0 if a0 == 0 else (min(1.0, (t - a0) / 0.22) if (t - a0) < 0.22 else 1.0)
            pu = 1.0 + 0.10 * max(0, 1 - (t - a0) / 0.18) if cena == 'preco' else (1.0 + 0.035 * min(1, t / 0.9) if cena == 'hook' and max(TOP['hook'].getbbox()[2] - TOP['hook'].getbbox()[0], 1) * 1.04 < W - 30 else 1.0)
            img = compose(cena, fi, (t - a) / (b - a), max(al, .05), pu)
            if t - a < 0.07 and a > 0: img = Image.blend(img, Image.new('RGB', (W, H), (255, 255, 255)), 0.35)
            return img
import os; os.makedirs(D + 'out', exist_ok=True)
arte()
if MODE == 'chk':
    ts = [0.0] + [(a + b) / 2 for c, f, a, b in SC[1:]]; ims = [frame(t) for t in ts][-7:]
    sh = Image.new('RGB', (270 * len(ims) + 384, 480), 'white')
    for k, im in enumerate(ims): sh.paste(im.resize((270, 480)), (k * 270, 0))
    sh.paste(Image.open(D + f'out/arte_{car}.jpg').resize((384, 480)), (270 * len(ims), 0)); sh.save(D + f'out/chk_{car}.jpg', quality=82); sys.exit()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', D + f'out/mudo_{car}.mp4'], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)): ff.stdin.write(frame(n / FPS).tobytes())
ff.stdin.close(); ff.wait()
vs = OFF + nd + 0.25
fc = (f"[0:a]adelay={int(OFF*1000)}|{int(OFF*1000)},apad=whole_dur={TOTAL},asplit=2[nv][sc];"
      f"[1:a]atrim=0:{vs+0.4},afade=t=in:d=0.3,afade=t=out:st={vs-0.5}:d=0.9,volume=0.42,apad=whole_dur={TOTAL}[bed];"
      f"[bed][sc]sidechaincompress=threshold=0.03:ratio=7:attack=15:release=300[duck];"
      f"[2:a]afade=t=in:d=0.25,adelay={int(vs*1000)}|{int(vs*1000)},apad=whole_dur={TOTAL}[vin];"
      f"[nv][duck][vin]amix=inputs=3:duration=longest:normalize=0,atrim=0:{TOTAL},afade=t=out:st={TOTAL-0.35}:d=0.35,loudnorm=I=-14:TP=-1.5[a]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', NARR, '-i', REPO + f"trilhas/{C['trilha']}.mp3", '-i', VIN, '-filter_complex', fc, '-map', '[a]', '-ar', '44100', D + f'out/mix_{car}.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', D + f'out/mudo_{car}.mp4', '-i', D + f'out/mix_{car}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', D + f'out/FechaAno_{car}.mp4'], check=True)
print('ok', car, flush=True)
