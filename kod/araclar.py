# Sahne araclari: doku yukleme, harf harf yazi, 3B ikon karosu, pencere, zemin, imlec.
from motor import *
KOK = os.path.dirname(os.path.abspath(__file__)); DK, KR = KOK + '/../kaynak/doku/', KOK + '/../kaynak/kare/'
KREM, ACIK, MERCAN, MURK, KUM, GOK, ZEYTIN, MOR = map(renk, ('F0EEE6', 'FAF9F5', 'D97757', '141413', 'E3DCCB', '6A9BCC', '788C5D', 'C46686')); BEYAZ, SIYAH = (1, 1, 1), (0, 0, 0)
SERIF, SERIFI, SANS, SANSK, MONO, DAR = 'Newsreader.ttf@600,72', 'Newsreader.ttf@500,72', 'Inter.ttf@32,800', 'Inter.ttf@20,500', 'JetBrainsMono.ttf@600', 'Archivo.ttf@900,78'

def png(ad):
    a = np.array(Image.open(DK + ad + '.png'))
    if a.ndim == 3 and a.shape[2] == 4: a = a.astype('f4'); a[..., :3] *= a[..., 3:] / 255; a = a.round().astype('u1')
    return a
def tx(F, ad):
    if ad not in F.D: F.D[ad] = lambda: png(ad)
    return ad
def vid(F, ad, dosya, t0, bas=0., hiz=1., fps=24.): F.vid[ad] = (np.load(KR + dosya + '.npy', mmap_mode='r'), bas, hiz, t0, fps); return ad

def harf(F, font, ch, boy):
    """Harf dokusu; (ad, sol, ust, sag, alt) taban cizgisine gore, birim cinsinden"""
    px = 16 * math.ceil(min(boy * OL * 1.25, 900) / 16); ad = f'h|{font}|{ch}|{px}'; f = fnt(font, px); x0, y0, x1, y1 = f.getbbox(ch, anchor='ls'); x0 -= 3; y0 -= 3; x1 += 3; y1 += 3; q = boy / px
    if ad not in F.D:
        def yap(): im = Image.new('L', (int(x1 - x0), int(y1 - y0))); ImageDraw.Draw(im).text((-x0, -y0), ch, font=f, fill=255, anchor='ls'); return np.array(im)
        F.D[ad] = yap
    return ad, x0 * q, y0 * q, x1 * q, y1 * q

class Yazi:
    """Harf harf yazi. g: butun yaziyi tasiyan grup, h: harf katmanlari (capa taban cizgisi), kel: kelime basina harf listeleri"""
    def __init__(s, F, par, metin, font, boy, x=0, y=0, rn=BEYAZ, hiza=.5, ara=-.02, o=0, golge=0, isima=None, el=(0, 0), z=0, cap=True, kelrenk=None, **k):
        s.F, s.boy, s.font = F, boy, font; ort = 0
        if cap: b = fnt(font, 200).getbbox('H', anchor='ls'); ort = -(b[1] / 200 * boy) / 2
        s.g = K(F, par=par, x=x, y=y + ort, z=z, o=o, **k); D_, s.en = dizgi(font, boy, metin, ara); s.h, s.kel, s.x0 = [], [[]], -s.en * hiza; n = 0; s.gl = []
        for i, (ch, px) in enumerate(D_):
            if ch == ' ': s.kel.append([]); n += 1; continue
            ad, a, b, c, d = harf(F, font, ch, boy); rk = kelrenk[n] if kelrenk and n < len(kelrenk) and kelrenk[n] else rn
            t = K(F, par=s.g, x=s.x0 + px + (a + c) / 2, y=0, o=o + i * 1e-4, mod=3, tex=ad, w=c - a, h=d - b, ax=.5, ay=-b / (d - b), renk=rk, el=el)
            if golge: s.gl.append(K(F, par=t, y=boy * .055, z=4, o=o - .4 + i * 1e-4, mod=3, tex=ad, w=c - a, h=d - b, ax=.5, ay=-b / (d - b), renk=SIYAH, a=golge, bl=boy * .07))
            if isima: s.gl.append(K(F, par=t, o=o - .3 + i * 1e-4, mod=3, tex=ad, w=c - a, h=d - b, ax=.5, ay=-b / (d - b), renk=isima[0], a=isima[1], bl=boy * .16, ek=1.))
            s.h.append(t); s.kel[-1].append(t)
    def yuksel(s, t, ad=.028, d=.75, m=None, e='gir', don=0, hs=None):          # taban cizgisinin ardindan cikar (maskeli)
        for i, h in enumerate(hs or s.h):
            q = t + i * ad; h.gir('y', q, d, s.boy * (m or 1.15), 0, e); h.my = s.boy * .28
            if don: h.gir('rz', q, d, don, 0, e)
        return s
    def pat(s, t, ad=.022, d=.7, hs=None, e='yay', a=.01):                      # jole ile patlayarak
        for i, h in enumerate(hs or s.h): q = t + i * ad; h.pop(q, d, e, a); h.t0 = q
        return s
    def sok(s, t, ad=.03, d=.7, dx=0, dy=0, bl=14, hs=None, e='gir', olc=None):  # yandan / asagidan bulaniktan nete
        for i, h in enumerate(hs or s.h):
            q = t + i * ad; h.gir('a', q, d * .6, 0, 1, 'gir-')
            if dx: h.gir('x', q, d, dx, 0, e)
            if dy: h.gir('y', q, d, dy, 0, e)
            if bl: h.gir('bl', q, d * .7, bl, 0, 'gir-')
            if olc: h.gir('s', q, d, olc, 1, e)
        return s
    def cik(s, t, ad=.018, d=.5, dy=0, dx=0, bl=0, a0=True, hs=None, don=0):
        for i, h in enumerate(hs or s.h):
            q = t + i * ad
            if dy: h.cik('y', q + d, d, dy)
            if dx: h.cik('x', q + d, d, dx)
            if bl: h.cik('bl', q + d, d, bl)
            if don: h.cik('rz', q + d, d, don)
            if a0: h.har('a', q + d * .55, q + d, 1, 0, 'cik-')
        return s
    def dalga(s, t, yuk=.2, ad=.045, d=.62, hs=None):                          # harflerden gecen dalga (yukari-asagi, iki ara hareket)
        for i, h in enumerate(hs or s.h): q = t + i * ad; h.har('y', q, q + d * .5, 0, -s.boy * yuk, 'yum'); h.har('y', q + d * .5, q + d, 0, s.boy * yuk, 'yum')
        return s

_kenar = {}
def kenar(ad):
    if ad not in _kenar: a = np.array(Image.open(DK + ad + '.png').convert('RGBA').resize((64, 64))).astype('f4') / 255; m = np.concatenate([a[8:56, 2:5].reshape(-1, 4), a[8:56, 59:62].reshape(-1, 4), a[58:62, 8:56].reshape(-1, 4)]); _kenar[ad] = tuple((m[:, :3] * m[:, 3:]).sum(0) / max(m[:, 3].sum(), 1e-3))
    return _kenar[ad]
R_IK = {'i_pr': .179, 'i_ae': .179, 'i_au': .179, 'i_me': .179}
def karo(F, par, ad, boy, x=0, y=0, z=0, o=0, kal=.15, n=8, golge=.42, el=(0, 0), parla=0, **k):
    """3B kalinligi olan gercek uygulama ikonu. Donen: grup (her sey ona bagli)"""
    g = K(F, par=par, x=x, y=y, z=z, o=o, el=el, w=boy, h=boy, **k); r = R_IK.get(ad, .2237) * boy; e = kenar(ad); q = kal * boy; ku = max(e)
    if golge: K(F, par=g, mod=1, w=boy * .94, h=boy * .94, r=r, p1=boy * .13, y=boy * .16, z=q + 6, renk=(.02, .03, .10), a=golge, o=o - .5)
    if parla: K(F, par=g, mod=1, w=boy, h=boy, r=r, p1=boy * .22, z=q, renk=e, a=parla, o=o - .45, ek=1.)
    for i in range(n, 0, -1): f = i / n; K(F, par=g, mod=2, w=boy, h=boy, r=r, z=q * f, renk=tuple(min((c * .8 + .2 * ku) * (.98 - .52 * f) + .05, 1) for c in e), o=o, zs=True)
    g.yuz = K(F, par=g, mod=0, tex=tx(F, ad), w=boy, h=boy, r=r, o=o, zs=True); g.isik = K(F, par=g, mod=2, w=boy, h=boy, r=r, p2=1., renk=BEYAZ, uv=(1, 1, 1, 1.2), a=0., z=-.4, o=o, zs=True); g.cerc = K(F, par=g, mod=4, w=boy, h=boy, r=r, p1=max(boy * .009, 1.2), renk=BEYAZ, a=.20, z=-.5, o=o, zs=True); g.boy = boy
    return g

def pencere(F, par, tex, w, h, x=0, y=0, z=0, o=0, r=16, golge=.55, isima=None, uv=(0, 0, 1, 1), el=(0, 0), cer=.16, ad=None, **k):
    g = K(F, par=par, x=x, y=y, z=z, o=o, el=el, w=w, h=h, **k)
    if isima: K(F, par=g, mod=1, w=w * .92, h=h * .92, r=r, p1=h * .20, renk=isima[0], a=isima[1], o=o - .6, z=8, ek=1.)
    if golge: K(F, par=g, mod=1, w=w * .97, h=h * .97, r=r, p1=h * .075, y=h * .07, renk=(.01, .015, .06), a=golge, o=o - .5, z=6)
    g.yuz = K(F, par=g, mod=0, tex=tx(F, tex) if tex not in F.vid else tex, w=w, h=h, r=r, uv=uv, o=o)
    if cer: g.cerc = K(F, par=g, mod=4, w=w, h=h, r=r, p1=1.6, renk=BEYAZ, a=cer, o=o + .001)
    return g

def capa(F, par, x, y, **k):                      # ayar katmani: olcek / donme tam hedef noktaya gore
    d = K(F, par=par, x=x, y=y, **k); return d, K(F, par=d, x=-x, y=-y)
def tam(F, par, r1, r2=None, aci=1.2, o=-50, tit=.0, **k): return K(F, par=par, mod=2, w=2700, h=1600, renk=r1, p2=1. if r2 else 0., uv=(*(r2 or r1), aci), o=o, tit=tit, **k)
def hale(F, par, x, y, boy, rn, a, o=-40, ek=1., tit=.006, **k): return K(F, par=par, mod=5, w=boy, h=boy, x=x, y=y, renk=rn, a=a, o=o, ek=ek, tit=tit, **k)
def halka(F, par, x, y, t, r0, r1, d=.6, kal=10, rn=BEYAZ, o=30, a=.9, e='gir'):          # vurus halkasi
    k = K(F, par=par, mod=4, w=r1 * 2, h=r1 * 2, r=r1, p1=kal, x=x, y=y, renk=rn, o=o, a=a, t0=t, t1=t + d); k.har('s', t, t + d, max(r0 / r1, .01), 1, e); k.har('a', t + d * .15, t + d, 1, 0, 'ease'); return k
def sacil(F, par, x, y, t, n, yol, boy, renkler, o=29, d=.8, seed=0, yer=0, aci=(0, 360), sekil=2, bl=0):       # parcacik patlamasi
    r = np.random.default_rng(seed)
    for i in range(n):
        q = math.radians(aci[0] + (aci[1] - aci[0]) * (i + r.uniform(.1, .9)) / n); u = yol * r.uniform(.35, 1.); b = boy * r.uniform(.45, 1.25); e = d * r.uniform(.65, 1.05); c = renkler[i % len(renkler)]
        k = K(F, par=par, mod=sekil, w=b, h=b * (r.uniform(.35, 1) if i % 3 else 1), r=b / 2 if i % 3 == 0 else b * .12, renk=c, x=x, y=y, o=o, t0=t, t1=t + e + .02, rz=r.uniform(0, 360), bl=bl); k.har('x', t, t + e, 0, u * math.cos(q), 'gir-'); k.har('y', t, t + e, 0, u * math.sin(q), 'gir-'); k.har('s', t + e * .35, t + e, 1, .01, 'cik-'); k.har('rz', t, t + e, 0, r.uniform(-300, 300), 'gir-')
        if yer: k.har('y', t, t + e, 0, yer * r.uniform(.6, 1.2), 'yer')
def toz(F, par, n, rn, seed=0, z=(-500, 500), boy=(3, 9), a=(.15, .6), hiz=(-14, -6), o=-20, **k):         # havada suzulen toz: surekli hareket + derinlik
    r = np.random.default_rng(seed)
    for i in range(n): q = r.uniform(*z); b = r.uniform(*boy); K(F, par=par, mod=2, w=b, h=b, r=b / 2, x=r.uniform(-1150, 1150), y=r.uniform(-640, 640), z=q, renk=rn, a=r.uniform(*a), bl=abs(q) / 90, akis=(r.uniform(*hiz), r.uniform(-9, 5), 0, 0), el=(r.uniform(3, 9), 0), o=o + (3 if q < -200 else 0), **k)
def cizgi(F, par, x0, y0, x1, y1, kal, rn, o=0, **k): d = math.hypot(x1 - x0, y1 - y0); return K(F, par=par, mod=2, w=d, h=kal, r=kal / 2, x=x0, y=y0, ax=0., ay=.5, rz=math.degrees(math.atan2(y1 - y0, x1 - x0)), renk=rn, o=o, **k)
def deger(F, k, oz, t):                              # bir katmanin tek ozelliginin t anindaki degeri
    m = oz in MUL; v = k.baz[OZ[oz]]
    for (i, p, a, b, u, w, c) in F.M:
        if i == k.i and p == OZ[oz]: q = min(max((t - a) / (b - a), 0), 1) * 2048; j = min(int(q), 2047); f = LUT[c][j] + (LUT[c][j + 1] - LUT[c][j]) * (q - j); d = u + (w - u) * f; v = v * d if m else v + d
    return v
def dok_uret(F):                                     # uretilen kucuk dokular
    def parilti():
        x = np.linspace(-1, 1, 512)[None]; y = np.linspace(-1, 1, 288)[:, None]; b = np.exp(-((x + y * .35) / .16) ** 2) * .55 + np.exp(-((x + y * .35 - .34) / .04) ** 2) * .3; b = (np.clip(b, 0, 1) * 255).astype('u1'); return np.dstack([b] * 4)
    def vinyet(): x = np.linspace(-1, 1, 640)[None]; y = np.linspace(-1, 1, 360)[:, None]; a = np.clip((np.sqrt(x * x * .8 + y * y * .9) - .45) / .85, 0, 1) ** 1.5; z = np.zeros((360, 640, 4), 'u1'); z[..., 3] = a * 255; return z
    def alt(): y = np.clip((np.linspace(0, 1, 256) - .3) / .7, 0, 1) ** 1.4; z = np.zeros((256, 8, 4), 'u1'); z[..., 3] = (y * 255)[:, None]; return z
    F.D['parilti'], F.D['vinyet'], F.D['alt'] = parilti, vinyet, alt
