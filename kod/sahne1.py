# 1: tek bir video icin acilan uygulamalar  2: istem kutusu
from araclar import *
LAC, LAC2, MAVI, EFL = renk('0B1335'), renk('04060F'), renk('3565FF'), renk('7A4DFF')

def ofis(F):
    """b0-b4: gercek kurgucu masasi. Dar girer, agir agir yaklasir, vurusta monitore dalar."""
    g, c = F.sahne('ofis', 0, B(4) + .12, 0); vid(F, 'v_ofis', 'ofis', 0, 0, 1, 24); hx, hy = -612, -238      # sol monitorun ortasi
    d, i = capa(F, g, hx, hy, el=(3.2, .12)); d.gir('s', -.10, 1.5, 1.42, 1.06, 'gir').gir('rz', -.10, 1.5, 2.2, 0, 'gir').ara('s', B(1.6), 2.6, 1, 1.07, 'yum'); d.cik('s', B(4) + .03, 1.05, 7.2, 1, 'cik').cik('rz', B(4) + .03, 1.05, -7, 0, 'cik').cik('x', B(4), .9, 330, 0, 'cik').cik('y', B(4), .9, 150, 0, 'cik')
    v = K(F, par=i, mod=0, tex='v_ofis', w=1960, h=1102.5, o=0); v.gir('br', 0, .8, -.52, 0, 'gir'); v.cik('bl', B(4), .5, 9, 0, 'cik')
    K(F, par=g, mod=0, tex='alt', w=2100, h=760, y=250, o=1, a=.72); K(F, par=g, mod=0, tex='vinyet', w=2050, h=1160, o=2, a=.75)
    y = Yazi(F, g, 'Tek bir video için', SANS, 176, y=285, ara=-.035, o=5, golge=.65, el=(1.6, .35)); W_ = y.kel; T = [B(.25), B(.62), B(1.2), B(2)]
    for w, t in zip(W_, T): y.sok(t, .022, .8, dy=150, bl=16, hs=w); [h.gir('rz', t + k * .022, .8, 9, 0, 'gir') for k, h in enumerate(w)]
    W_[2] and [h.ez(B(1.2) + .30 + k * .02, .10, .4) for k, h in enumerate(W_[2])]
    y.g.ara('s', B(1.9), 2.2, .94, 1.0, 'yum').cik('z', B(4) + .02, .95, -1290, 0, 'cik').cik('y', B(4) + .02, .95, 170, 0, 'cik').cik('bl', B(4), .5, 16, 0, 'cik').har('a', B(3.78), B(4), 1, 0, 'cik-')
    c.har('a', B(4) - .05, B(4) + .11, 1, 0, 'dog'); F.efekt.append((0, .012, .5))

def dilim(y, yc, ust):                          # yaziyi yatay bicak cizgisinden ikiye ayir
    for k in y.h + y.gl: f = min(max(k.ay + yc / k.h, 0), 1); k.clip = (0, 0, 1, f) if ust else (0, f, 1, 1)

def uygulama(F):
    """b4-b16: pencereler birbirini geriye iter, araliklar kisalir, b13.5'ten sonra bilerek bogar. b16'da her sey durur."""
    g, c = F.sahne('uyg', B(4) - .06, B(24) + .06, -1); kk = K(F, par=g, el=(4, .14)); T0 = B(4)
    tam(F, g, LAC, LAC2, 1.1, tit=.004); a1 = hale(F, g, -620, -420, 1900, MAVI, .50); a2 = hale(F, g, 760, 420, 1800, EFL, .42); a3 = hale(F, g, 200, -100, 1500, renk('1BB6FF'), .12)
    a1.akis = (26, 14, 0, 0); a2.akis = (-30, -12, 0, 0); a3.akis = (18, 0, 0, 0)
    for i in range(15): k = cizgi(F, g, -1500, 330 + (i / 14) ** 2.2 * 560, 1500, 330 + (i / 14) ** 2.2 * 560, 1.5, renk('6F8BFF'), o=-30, a=.10)
    w = K(F, par=kk); w.gir('s', T0 - .10, 1.35, .30, 1, 'gir').gir('rz', T0 - .10, 1.35, 7, 0, 'gir').gir('bl', T0 - .1, .6, 10, 0, 'gir-'); toz(F, w, 46, renk('A9BCFF'), 3, hiz=(-46, -18))
    w.ara('s', B(14.8), 1.5, 1, .90, 'ara-').ara('ry', B(6), 3.2, -3, 4, 'yum').ara('y', B(6), 3., 14, -8, 'yum')
    def ist(t, tn, tnn, son):
        s = K(F, par=w)
        if t > T0: s.gir('x', t - .115, 1.0, 2250, 0, 'gir').gir('ry', t - .115, 1.0, -34, 0, 'gir').gir('rz', t - .115, 1., 3, 0, 'gir')
        for q, (dx, dz, dy, r, bl, br) in ((tn, (-830, 760, -40, 17, 9, -.40)), (tnn, (-330, 620, -30, 6, 6, -.22)), (son, (-240, 420, -20, 4, 4, -.14))):
            if q: s.ara('x', q, .92, 0, dx).ara('z', q, .92, 0, dz).ara('y', q, .92, 0, dy).ara('ry', q, .92, 0, r).ara('bl', q, .92, 0, bl).ara('br', q, .92, 0, br)
        return s
    # --- Premiere: Kes.
    s = ist(T0, B(8), B(10), B(12)); vid(F, 'v_pr', 'pr', T0 - .1, 0, 1, 24)
    p = pencere(F, s, 'v_pr', 1240, 697, 235, -70, 130, 10, r=14, isima=(EFL, .55), el=(2.4, .10), ry=-13, rx=3); p.ara('ry', B(6), 2.6, 0, 7, 'yum').ara('x', B(6), 2.6, 0, -26, 'yum')
    k = karo(F, s, 'i_pr', 262, -640, -215, -70, 14, el=(3, .5), parla=.5, rz=-5); k.gir('x', B(4.35), .95, -900, 0).gir('ry', B(4.35), 1.15, -210, 26).gir('s', B(4.35), .8, .3, 1).ara('ry', B(6.6), 2.2, 0, -14, 'yum')
    BC = -.355 * 300; Y1, Y2 = (Yazi(F, s, 'Kes.', SANS, 300, -792, 268, hiza=0, ara=-.045, o=20 + q, golge=.55, el=(1.4, .25), z=-120) for q in (0, 1)); dilim(Y1, BC, True); dilim(Y2, BC, False)
    for Y in (Y1, Y2):
        for q, h in enumerate(Y.h): t = B(5) - .03 + q * .035; h.gir('y', t, .8, 330).gir('a', t, .3, 0, 1, 'gir-').gir('rz', t, .8, 14, 0)
    tc = B(6.5); Y1.g.gir('x', tc, .75, 0, -26, 'gir').gir('y', tc, .75, 0, -15, 'gir').gir('rz', tc, .75, 0, -1.6, 'gir'); Y2.g.gir('x', tc, .75, 0, 30, 'gir').gir('y', tc, .75, 0, 15, 'gir').gir('rz', tc, .75, 0, .9, 'gir')
    for Y in (Y1, Y2): Y.g.cik('x', B(8) + .05, .55, -1250).cik('bl', B(8) + .05, .4, 14)
    yk = Y1.g.baz[OZ['y']] + BC; b = K(F, par=s, mod=2, w=980, h=7, r=3.5, x=-330, y=yk, z=-122, rz=-.6, renk=BEYAZ, o=24, t0=tc - .09, t1=tc + .42); b.har('x', tc - .09, tc + .12, -1500, 1500, 'dog'); b.har('sy', tc + .05, tc + .4, 1, .05, 'gir-'); b.har('a', tc + .1, tc + .4, 1, 0, 'dog')
    b2 = K(F, par=s, mod=1, w=900, h=10, r=5, p1=26, x=-330, y=yk, z=-121, renk=MAVI, o=23, ek=1., a=.9, t0=tc - .09, t1=tc + .3); b2.har('x', tc - .09, tc + .12, -1500, 1500, 'dog'); sacil(F, s, -500, yk, tc + .01, 18, 420, 13, [BEYAZ, renk('B9C6FF'), renk('9999FF')], o=25, d=.6, seed=4, yer=260, aci=(-60, 60)); w.sars(tc + .02, .32, 7, .25)
    # --- After Effects: Hareketlendir.
    t = B(8); s = ist(t, B(10), B(12), B(13.6)); vid(F, 'v_ae', 'ae', B(10) - 23 / 24, 0, 1, 24)
    pencere(F, s, 'v_ae', 1240, 697, 235, -70, 130, 40, r=14, isima=(MAVI, .55), el=(2.4, .10), ry=-12, rx=3); k = karo(F, s, 'i_ae', 262, -640, -215, -70, 44, el=(3, .5), parla=.5, rz=-5); k.gir('x', t + .02, .95, 900, 0).gir('ry', t + .02, 1.05, 220, 26)
    y = Yazi(F, s, 'Hareketlendir.', SANS, 205, -792, 268, hiza=0, ara=-.04, o=50, golge=.55, el=(1.4, .25), z=-120); y.sok(t + .03, .016, .65, dx=520, bl=12); y.dalga(t + .34, .30, .026, .46)
    y.g.cik('x', B(10) + .05, .5, -1700).cik('bl', B(10) + .05, .36, 14)
    # --- CapCut: Altyazi ekle.
    t = B(10); s = ist(t, B(12), B(13.6), None); pencere(F, s, 'u_cc', 1200, 707, 235, -70, 130, 70, r=14, isima=(renk('27E0D8'), .42), el=(2.4, .10), ry=-12, rx=3); k = karo(F, s, 'i_capcut', 262, -640, -215, -70, 74, el=(3, .5), parla=.25, rz=-5); k.gir('x', t + .02, .95, 900, 0).gir('ry', t + .02, 1.05, 220, 26)
    y = Yazi(F, s, 'Altyazı ekle.', SANS, 215, -792, 268, hiza=0, ara=-.04, o=82, golge=.55, el=(1.2, .2), z=-120, kelrenk=[BEYAZ, renk('0A0A0A')]); y.sok(t + .03, .018, .6, dx=460, bl=10, hs=y.kel[0]); y.pat(t + .30, .014, .55, hs=y.kel[1])
    y.g.cik('x', B(12) + .05, .5, -1700).cik('bl', B(12) + .05, .36, 14)
    a, z = y.kel[1][0], y.kel[1][-1]; x0, x1 = a.baz[0] - a.w / 2 - 30, z.baz[0] + z.w / 2 + 34; pl = K(F, par=y.g, mod=2, w=x1 - x0, h=232, r=40, x=(x0 + x1) / 2, y=-70, z=3, renk=renk('E9FF4F'), o=81); pl.pop(t + .27, .6, 'yay', .01, .03).gir('rz', t + .27, .7, -9, -1.5); [q.har('a', 0, .01, 1, 0) for q in y.gl[len(y.kel[0]):]]
    # --- Canva: Kapak yap.
    t = B(12); s = ist(t, None, None, None); s.ara('z', B(14.6), 1.4, 0, 420, 'ara-').ara('bl', B(14.6), 1.4, 0, 7, 'ara-').ara('br', B(14.6), 1.4, 0, -.34, 'ara-'); vid(F, 'v_cv', 'cv', B(13) - 17 / 30 / 1.2, 0, 1.2, 30)
    pencere(F, s, 'v_cv', 1240, 697, 235, -70, 130, 100, r=14, isima=(renk('9B5CFF'), .5), el=(2.4, .10), ry=-12, rx=3); k = karo(F, s, 'i_canva', 262, -640, -215, -70, 104, el=(3, .5), parla=.4, rz=-5); k.gir('x', t + .02, .95, 900, 0).gir('ry', t + .02, 1.05, 220, 26)
    d, i = capa(F, s, -792, 150); d.gir('s', t + .22, .55, .62, 1, 'ara-'); y = Yazi(F, i, 'Kapak yap.', SANS, 225, -792, 268, hiza=0, ara=-.04, o=110, golge=.55, el=(1.2, .2), z=-120); y.sok(t + .03, .016, .55, dx=460, bl=10)
    x0, x1, y0, y1 = -820, -792 + y.en + 26, 148, 402; cv = renk('A970FF'); q = K(F, par=i, mod=4, w=x1 - x0, h=y1 - y0, r=4, p1=6, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=-121, renk=cv, o=111); q.gir('a', t + .12, .3, 0, 1)
    K(F, par=i, mod=2, w=x1 - x0, h=y1 - y0, r=6, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=-119, renk=renk('1A0F3E'), a=.76, o=109).gir('a', t + .10, .22, 0, 1)      # yazinin arkasi: beyaz Canva sayfasinda okunsun
    for ux in (x0, x1):
        for uy in (y0, y1): K(F, par=q, mod=2, w=30, h=30, r=15, x=ux - (x0 + x1) / 2, y=uy - (y0 + y1) / 2, renk=BEYAZ, o=113); K(F, par=q, mod=4, w=30, h=30, r=15, p1=5, x=ux - (x0 + x1) / 2, y=uy - (y0 + y1) / 2, renk=cv, o=114)
    im = K(F, par=i, mod=0, tex=tx(F, 's_imlec'), w=66, h=88, ax=.05, ay=.04, x=x1, y=y1, z=-125, o=116); im.gir('x', t + .03, .45, 520, 0).gir('y', t + .03, .45, 260, 0).gir('a', t + .03, .2, 0, 1)
    # --- sel: butun oteki uygulamalar (bilerek bogucu)
    PN = ['u_dv', 'u_pr_3', 'u_ae_4', 'u_cc2', 'u_cv1', 'u_ai1', 'u_dv2', 'u_ae_3', 'u_cv3', 'u_pr_4', 'u_ae_acilis', 'u_ai2', 'u_cv2', 'u_pr_5', 'u_ae_2', 'u_ai3', 'u_ae_5', 'u_pr_ana']
    IK = ['i_davinci', 'i_photoshop', 'i_finalcut', 'i_me', 'i_lightroom', 'i_motion', 'i_illustrator', 'i_logic', 'i_figma', 'i_filmora', 'i_vn', 'i_edits', 'i_inshot', 'i_procreate', 'i_express', 'i_compressor', 'i_fresco', 'i_pixelmator', 'i_bmcamera']
    KE = ['Renk düzelt.', 'Ses temizle.', 'Dışa aktar.', 'Kaydet.', 'Güncelle.', 'Bekle.', 'Tekrar dene.']
    r = np.random.default_rng(12); gr = [(x, y) for y in (-330, 20, 340) for x in (-820, -490, -160, 170, 500, 830)]; r.shuffle(gr); gi = [(x, y) for y in (-400, -140, 130, 390) for x in (-760, -380, 10, 390, 770)]; r.shuffle(gi)
    L = []; [L.append(('p', PN[j])) or (L.append(('i', IK[j])) if j < 20 else 0) or (L.append(('k', KE[j // 3])) if j % 3 == 2 and j // 3 < 7 else 0) for j in range(18)]; L += [('i', q) for q in IK[18:]] + [('k', KE[-1])]; n = len(L); ip = ii = ik = 0; Z = []
    for j, (tur, ad) in enumerate(L):
        t = B(13.45) + (B(15.86) - B(13.45)) * (j / (n - 1)) ** .66; o = 130 + j; Z.append((t, tur, ad)); dr = r.uniform(-1, 1)
        if tur == 'p':
            x, y = gr[ip]; ip += 1; b = r.uniform(640, 860); q = pencere(F, w, ad, b, b * 9 / 16, x + r.uniform(-50, 50), y + r.uniform(-40, 40), 260 - j * 11, o, r=12, golge=.6, el=(2, .1), ry=r.uniform(-20, 20), rx=r.uniform(-10, 10), rz=r.uniform(-7, 7), uv=(0, 0, 1, 1) if ad[:4] != 'u_cc' else (0, 0, 1, .96), t0=t - .08)
            if ip % 3: q.gir('x', t - .07, .6, 1900 if ip < 11 or ip % 2 else -1900).gir('rz', t - .07, .6, 14 * dr)
            else: q.gir('y', t - .07, .6, 1150 if ip % 2 else -1150).gir('rz', t - .07, .6, 20 * dr)
        elif tur == 'i':
            x, y = gi[ii % 20]; ii += 1; q = karo(F, w, ad, r.uniform(150, 250), x + r.uniform(-60, 60), y + r.uniform(-40, 40), -40 - j * 7, o, n=6, el=(3, .5), rx=r.uniform(-14, 14), rz=r.uniform(-16, 16), t0=t - .06); q.pop(t - .05, .5, 'yay').gir('ry', t - .05, .7, 260 * (1 if dr > 0 else -1), r.uniform(-28, 28)).gir('z', t - .05, .5, -520)
        else: ik += 1; q = Yazi(F, w, ad, SANS, r.uniform(120, 175), [-430, 470, -300, 380, -480, 420, 0][(ik - 1) % 7], [-250, 300, 60, -90, 380, -390, 170][(ik - 1) % 7], ara=-.04, o=o, golge=.7, z=-160 - j * 4, rz=r.uniform(-8, 8), t0=t - .08); q.g.gir('x', t - .07, .55, 1500 * (1 if ik % 2 else -1)); q.g.gir('bl', t - .07, .3, 10, 0)
        w.sars(t, .30, 2.5 + 10 * (j / n) ** 1.6, .08 + .45 * (j / n) ** 2, f=15)
    # --- dock: her acilan uygulama buraya da eklenir
    dk = K(F, par=kk, y=473, el=(1.2, 0)); dk.gir('y', B(4.3), .9, 190, 0); sp, bo = 88, 72; Q = [(B(4.45), 'i_pr'), (B(8) + .05, 'i_ae'), (B(10) + .05, 'i_capcut'), (B(12) + .05, 'i_canva')] + [(t, ad) for t, tur, ad in Z if tur == 'i']; N = len(Q)
    ds = K(F, par=dk); ds.baz[OZ['s']] = .92; ds.har('s', B(14.4), B(16), 1, .92, 'yum'); bg = K(F, par=ds, mod=2, w=sp + 18, h=100, r=30, renk=renk('2A3566'), a=.86, o=400); bc = K(F, par=ds, mod=4, w=sp + 18, h=100, r=30, p1=1.6, renk=BEYAZ, a=.30, o=401); bs = K(F, par=ds, mod=1, w=sp + 18, h=90, r=30, p1=28, y=18, renk=SIYAH, a=.55, o=399); D_ = []
    for n_, (t, ad) in enumerate(Q):
        if n_:
            for q in (bg, bc, bs): q.gir('r2', t - .03, .4, 0, sp)
            for q in D_: q.gir('x', t - .03, .4, 0, -sp / 2)
        u = K(F, par=ds, x=n_ * sp / 2); D_.append(u); q = K(F, par=u, mod=0, tex=tx(F, ad), w=bo, h=bo, r=R_IK.get(ad, .2237) * bo, o=402 + n_); q.pop(t, .5, 'yay'); q.har('y', t + .05, t + .19, 0, -46, 'at'); q.har('y', t + .19, t + .33, 0, 46, 'yer'); K(F, par=q, mod=1, w=bo, h=bo, r=16, p1=9, y=6, renk=SIYAH, a=.4, o=401.5)
    # --- b16: dur. Dunya bulaniklasir, kararir, geri cekilir
    kk.ara('s', B(16.95), 1.35, 1, .90, 'ara'); c.ara('bl', B(16.95), 1.2, 0, 30, 'ara').ara('br', B(16.95), 1.2, 0, -.66, 'ara'); F.sel = Z

def istem(F):
    """b16.4-b24: sessizlik, "Ya da sadece yaz.", gercek istem yazilir, gonder tusunun mercanina zoom."""
    g, c = F.sahne('ist', B(16.2), B(24) + .02, 1); kk = K(F, par=g, el=(2.2, .07)); bx, by, bw, bh = 0, 78, 1290, 268; dx_, dy_ = bx + bw / 2 - 66, by + bh / 2 - 64; tk = B(23)
    d, i = capa(F, kk, dx_ - 17, dy_ + 15); d.ara('s', B(20.6), 3.3, 1, 1.13, 'yum').cik('s', B(24) - .012, .92, 56, 1, 'cik+').cik('rz', B(24), .9, 24, 0, 'cik+').cik('x', B(24) - .02, .9, -(dx_ - 17), 0, 'cik').cik('y', B(24) - .02, .9, -(dy_ + 15), 0, 'cik')
    y = Yazi(F, i, 'Ya da sadece yaz.', SERIF, 210, 0, 0, ara=-.02, o=3, rn=KREM, el=(1.2, .15), isima=(MERCAN, .30), kelrenk=[KREM, KREM, KREM, renk('F08A63')]); T = [B(16.55), B(16.75), B(17.1), B(17.65)]
    for w, t in zip(y.kel, T): y.sok(t, .02, .85, dy=95, bl=20, hs=w, olc=1.12)
    y.g.ara('y', B(18.85), 1.0, 0, -262, 'ara').ara('s', B(18.85), 1.0, 1, .56, 'ara'); hale(F, i, 0, by, 2300, MERCAN, .0, o=-5).ara('a', B(18.9), 1.2, 1, 1); h = hale(F, i, 0, by + 40, 2100, MERCAN, .34, o=-4); h.gir('a', B(18.6), 1.1, 0, 1)
    k = K(F, par=i, x=bx, y=by, w=bw, h=bh, el=(1., .05)); k.gir('y', B(18.62), 1.05, 780, 0, 'gir').gir('rx', B(18.62), 1.05, -42, 0, 'gir').gir('s', B(18.62), 1.05, .86, 1, 'gir')
    K(F, par=k, mod=1, w=bw * .97, h=bh * .95, r=36, p1=60, y=34, renk=SIYAH, a=.6, o=5); K(F, par=k, mod=2, w=bw, h=bh, r=36, renk=BEYAZ, o=6); K(F, par=k, mod=4, w=bw, h=bh, r=36, p1=2, renk=renk('CFCBBE'), o=7)
    alt = bh / 2 - 64; K(F, par=k, mod=0, tex=tx(F, 's_arti'), w=46, h=46, x=-bw / 2 + 58, y=alt, o=8); sg = K(F, par=k, mod=2, w=250, h=58, r=17, x=-bw / 2 + 232, y=alt, renk=renk('F3F1EA'), o=8); K(F, par=k, mod=2, w=118, h=52, r=15, x=-bw / 2 + 169, y=alt, renk=BEYAZ, o=9); K(F, par=k, mod=4, w=118, h=52, r=15, p1=1.6, x=-bw / 2 + 169, y=alt, renk=renk('DAD6C9'), o=9.2)
    Yazi(F, k, 'Chat', SANSK, 27, -bw / 2 + 169, alt, ara=0, rn=MURK, o=10); Yazi(F, k, 'Cowork', SANSK, 27, -bw / 2 + 291, alt, ara=0, rn=renk('87857C'), o=10); Yazi(F, k, 'Opus 5.6', SANSK, 27, bw / 2 - 158, alt, hiza=1, ara=0, rn=renk('6B695F'), o=10); K(F, par=k, mod=0, tex=tx(F, 's_asagi'), w=28, h=28, x=bw / 2 - 134, y=alt + 2, o=10)
    bt = K(F, par=k, x=bw / 2 - 66, y=alt, w=66, h=66); bz = K(F, par=bt, mod=2, w=66, h=66, r=18, renk=MERCAN, o=11, a=.42); bz.gir('a', B(19.3), .4, 1, 2.381); ok = K(F, par=bt, mod=0, tex=tx(F, 's_ok'), w=40, h=40, o=12); ok.har('a', B(23.45), B(23.8), 1, 0, 'dog'); bt.har('s', tk - .05, tk + .03, 1, .80, 'at'); bt.har('s', tk + .03, tk + .45, 1, 1.25, 'yay+'); halka(F, k, bw / 2 - 66, alt, tk + .02, 30, 120, .5, 7, MERCAN, 10.5)
    # istem: Kerem'in gercek cumlesi, harf harf
    S = ['30 saniyelik, inanılmaz fazla animasyon', 'içeren bir video hazırla']; t = B(18.98); im = K(F, par=k, mod=2, w=4, h=54, r=2, x=-bw / 2 + 46, y=-bh / 2 + 62, renk=MERCAN, o=13); im.gir('a', B(18.9), .1, 0, 1); r = np.random.default_rng(2); X = -bw / 2 + 46; sonx, sony = X, 0
    for si, m in enumerate(S):
        q = Yazi(F, k, m, SANSK, 52, X, -bh / 2 + 62 + si * 66, hiza=0, ara=-.012, rn=MURK, o=10); q.tus = []
        for kl in q.kel:
            for h in kl: h.t0 = t; h.gir('y', t, .22, 16).gir('a', t, .12, .1, 1).gir('s', t, .24, .7, 1); nx = h.baz[0] + h.w / 2 + 6 + X; im.har('x', t - .012, t + .02, sonx, nx, 'at') if 0 else im.har('x', t - .008, t + .022, 0, nx - sonx, 'at'); sonx = nx; F.tus.append(t); t += .0205 * r.uniform(.7, 1.3)
            t += .013
        if si == 0: im.har('x', t - .008, t + .022, 0, X - sonx, 'at'); im.har('y', t - .008, t + .022, 0, 66, 'at'); sonx = X
    F.yazi_son = t
    c1 = K(F, par=k, mod=0, tex=tx(F, 's_imlec'), w=60, h=80, ax=.05, ay=.04, x=bw / 2 - 62, y=alt + 4, o=20); c1.ara('x', B(22.0), 1.0, 430, 0, 'ara').ara('y', B(22.0), 1.0, 420, 0, 'ara').har('s', tk - .06, tk + .02, 1, .84, 'at'); c1.har('s', tk + .02, tk + .3, 1, 1.19, 'gir'); c1.har('a', B(23.5), B(23.8), 1, 0, 'dog')
