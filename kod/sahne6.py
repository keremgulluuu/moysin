# 8: kapanis. Butun uygulamalar Claude'un yorungesinde doner, hizlanarak icine cekilir, vurusta gercek logo acilir
from sahne5 import *
YZ = json.load(open(DK + 'yazi.json')); N_SERIT = 11
IKONLAR = ['i_photoshop', 'i_vn', 'i_finalcut', 'i_lightroom', 'i_inshot', 'i_motion', 'i_filmora', 'i_illustrator', 'i_edits', 'i_figma', 'i_procreate', 'i_compressor', 'i_express', 'i_bmcamera', 'i_fresco', 'i_logic', 'i_pixelmator', 'i_me', 'i_davinci', 'i_canva', 'i_capcut', 'i_ae', 'i_pr']
EMME = [(57, 1), (57.5, 1), (58, 1), (58.25, 1), (58.5, 1), (58.75, 2), (59, 2), (59.125, 2), (59.25, 2), (59.375, 2), (59.5, 2), (59.625, 3), (59.75, 3)]

def final(F):
    g, c = F.sahne('fin', B(56), 30.3, 6); T0, TV = B(56), B(60); kk = K(F, par=g, el=(2., .06))
    tam(F, g, renk('F4F2EB'), renk('DCD0B8'), 1.05, tit=.003); hale(F, g, -520, -420, 2000, BEYAZ, .40); K(F, par=g, mod=3, tex=tx(F, 'sembol'), w=1900, h=1900, x=330, y=60, renk=renk('E3DAC7'), o=-45, bl=6, akis=(0, 0, 7, .012), a=.75).gir('s', T0, 1.6, .55, 1); toz(F, g, 40, renk('CFA58F'), 18, a=(.2, .55), hiz=(-30, -10), boy=(4, 13))
    or_ = K(F, par=g, mod=2, w=2100, h=1300, renk=KREM, o=90, t1=T0 + .5); or_.har('a', T0, T0 + .20, 1, 0, 'yum')
    # yorunge: mil doner, ikon ters donup hep kameraya bakar
    n = len(IKONLAR); R = 700; RX = 19; yo = K(F, par=kk, rx=RX, y=-6); yo.gir('s', T0, 1.25, .16, 1); yo.gir('rz', T0, 1.4, -26, -7); z0 = []
    for b, k in EMME: z0 += [B(b) + .022 * j for j in range(k)]
    bg = K(F, par=yo, o=50, rx=-RX, rz=7); bo = K(F, par=bg, mod=3, tex=tx(F, 'y_0'), w=330, h=330 * 594 / 597, renk=MERCAN, o=50, zs=True); bo.gir('s', T0 + .02, 1., .02, 1); bo.har('rz', T0, TV, 0, 540, 'cik-'); byu = (1 / .62) ** (1 / n); bo.baz[OZ['s']] = .62
    K(F, par=bg, mod=1, w=190, h=190, r=95, p1=46, y=70, renk=(.35, .16, .08), a=.34, o=49)
    hl = hale(F, kk, 0, 0, 1100, renk('F2A07E'), .0, o=-30, ek=0.); hl.baz[OZ['a']] = .55; hl.har('a', B(57), TV, .15, 1, 'yum')
    for i, ad in enumerate(IKONLAR):
        t = z0[i]; th = (i * 7 % n) * 360 / n; br = 158 if ad in ANA else 128; p = K(F, par=yo, ry=th, t1=t); q = K(F, par=p, z=-R, y=r_y(i), t1=t); k = karo(F, q, ad, br, 0, 0, 0, 50, n=7, golge=.30, ry=-th, t1=t); k.baz[OZ['rx']] = -RX
        for u, isr in ((p, 1), (k, -1)): u.har('ry', T0, T0 + 1.5, -250 * isr, 0, 'gir').har('ry', T0, TV, 0, 118 * isr, 'dog').har('ry', B(57.4), TV, 0, 250 * isr, 'cik-'); u.cik('ry', t, .46, 120 * isr, 0, 'cik')
        q.cik('z', t, .46, R, 0, 'cik').cik('y', t, .46, -r_y(i), 0, 'cik'); k.cik('s', t, .30, .10, 1, 'cik-').har('a', t - .05, t - .005, 1, 0, 'dog'); k.gir('rz', T0, 1.4, 40 * (-1) ** i, 0)
        bo.har('s', t, t + .09, 1, byu, 'at'); bo.vur('s', t, .085, .2)
        if i in (0, 1, 2, 3, 4, 5, 7, 11, 15, 19, 22): halka(F, bg, 0, 0, t, 110 + i * 3, 300 + i * 14, .42, 10, MERCAN, 48, .55)
    kk.sars(B(59), .48, 5, .15, 16); kk.sars(B(59.5), .3, 10, .3, 18); bo.har('s', B(59.80), TV, 1, .80, 'cik-')
    # vurus: gercek Claude logosu
    W_ = 1240; q = W_ / YZ['boy'][0]; orx = lambda b: (b[0] + b[2] / 2) * q - W_ / 2; ory = lambda b: (b[1] + b[3] / 2 - YZ['boy'][1] / 2) * q; b0 = YZ['k'][0]; hd = b0[2] * q / 330; lg = K(F, par=kk, y=-64, t0=TV); lg.gir('s', TV, 1.5, 1.07, 1, 'gir'); lg.akis = (0, 0, 0, .006)
    bo.t1 = TV; F.L[bg.i + 2].t1 = TV; bb = K(F, par=lg, mod=3, tex='y_0', w=b0[2] * q, h=b0[3] * q, x=orx(b0), y=ory(b0), renk=MERCAN, o=50); bb.gir('x', TV, .62, -orx(b0), 0).gir('y', TV, .5, 64, 0); bb.gir('s', TV, .5, 1.75, 1).gir('rz', TV, .95, 330, 0, 'gir'); bb.akis = (0, 0, 2.2, 0)
    for i, b in enumerate(YZ['k'][1:]): t = TV + .02 + i * .026; h = K(F, par=lg, mod=3, tex=tx(F, f'y_{i + 1}'), w=b[2] * q, h=b[3] * q, x=orx(b), y=ory(b), renk=MURK, o=45, t0=t); h.gir('x', t, .70, -orx(b) + orx(b0) * .3, 0).gir('s', t, .7, .4, 1).gir('rz', t, .7, -35, 0).gir('a', t, .12, 0, 1)
    kk.sars(TV, .6, 24, .7, 13); F.efekt.append((TV, .016, .45)); fl = K(F, par=g, mod=2, w=2100, h=1300, renk=BEYAZ, o=88, t0=TV, t1=TV + .3); fl.har('a', TV, TV + .28, .78, 0, 'gir-')
    for r0, r1, d, kal, rk in ((160, 1300, .85, 52, MERCAN), (100, 980, .75, 20, renk('F2A07E')), (60, 640, .62, 9, MURK)): halka(F, g, 0, -40, TV, r0, r1, d, kal, rk, 40, .8)
    RK = [MERCAN, renk('00005B'), renk('9999FF'), renk('27E0D8'), renk('7D2AE8'), renk('FFD23F'), MURK]; sacil(F, g, 0, -20, TV, 90, 1250, 24, RK, o=41, d=1.25, seed=77, yer=260); sacil(F, g, 0, -20, TV + .02, 40, 640, 13, RK, o=51, d=.9, seed=78)
    # kapanis cumleleri: ikinci cumle gelince satir kendini ortalar
    al = K(F, par=kk, y=176, t0=B(60.6)); m1, m2 = 'Hepsi tek yerde.', 'Bu video dahil.'; bo_ = 92; y1 = Yazi(F, al, m1, SERIFI, bo_, 0, 0, hiza=0, ara=-.012, rn=renk('3B3933'), el=(.7, .1)); bosl = bo_ * .30; y2 = Yazi(F, al, m2, SERIF, bo_, y1.en + bosl, 0, hiza=0, ara=-.012, rn=renk('C4572F'), el=(.7, .1)); T2 = B(61.75)
    al.baz[0] = -y1.en / 2; al.ara('x', T2 - .02, .55, 0, -(bosl + y2.en) / 2, 'ara-')
    for w, t in zip(y1.kel, (B(60.62), B(60.85), B(61.05))): y1.sok(t, .014, .62, dy=70, bl=12, hs=w)
    for w, t in zip(y2.kel, (T2, T2 + .10, T2 + .22)): y2.sok(t, .012, .6, dx=170, bl=12, hs=w)
    # filmin kendi kareleri
    se = K(F, par=kk, y=398, t0=T2 - .05, akis=(-34, 0, 0, 0)); lg.ara('y', T2 + .05, .62, 0, -56, 'ara-'); al.ara('y', T2 + .05, .62, 0, -40, 'ara-'); fw, fh = 296, 166.5
    for i in range(N_SERIT): t = T2 + .02 + abs(i - 4) * .032; k = K(F, par=se, x=(i - (N_SERIT - 1) / 2) * (fw + 20) + 40, t0=t, el=(1., .15)); k.gir('y', t, .75, 330).gir('rz', t, .8, (-1) ** i * 14, 0).gir('rx', t, .8, -50); K(F, par=k, mod=1, w=fw - 6, h=fh - 6, r=15, p1=15, y=12, renk=(.25, .15, .08), a=.35, o=52); K(F, par=k, mod=0, tex=tx(F, f'ff_{i:02d}'), w=fw, h=fh, r=15, o=53)
def r_y(i): return (-1) ** i * (18 + (i * 37 % 5) * 9)
KARE_T = [1.05, 3.02, 4.42, 7.74, 10.36, 12.02, 13.22, 17.35, 21.02, 24.1, 25.3]
