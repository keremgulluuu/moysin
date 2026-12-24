# 3: Kurgu (Claude karosu Premiere'i parcalar, klipler dizilir, vurusta kesilir)   4: Hareket (gercek top)
from araclar import *
MCN = kenar('i_claude')

def claude_karo(F, par, boy, o, **k):
    g = karo(F, par, 'i_claude', boy, o=o, n=12, **k); g.yuz.baz[OZ['a']] = 0.; K(F, par=g, mod=2, w=boy, h=boy, r=.2237 * boy, renk=MCN, o=o, zs=True, z=-.1); g.sem = K(F, par=g, mod=3, tex=tx(F, 'sembol'), w=boy * .735, h=boy * .735, renk=renk('FFFDF9'), o=o, zs=True, z=-.8); return g

def dalga_doku(F, ad, t0, t1, en, boy, rn=(255, 255, 255)):                    # filmin kendi muziginin gercek dalgasi
    def yap():
        im = Image.new('L', (en, boy)); d = ImageDraw.Draw(im); y = KOK + '/../kaynak/muzik.npy'
        if not os.path.exists(y): return np.array(im)
        m = np.load(y); sr = 48000; q = np.abs(m[int(t0 * sr):int(t1 * sr)]); n = en // 5; p = np.array([q[int(i * len(q) / n):int((i + 1) * len(q) / n)].max() for i in range(n)]); p = (p / p.max()) ** .9
        for i, v in enumerate(p): u = max(v * boy * .48, 1); d.rounded_rectangle((i * 5 + 1, boy / 2 - u, i * 5 + 4, boy / 2 + u), 1.5, fill=255)
        return np.array(im)
    F.D[ad] = yap; return ad

def kurgu(F):
    g, c = F.sahne('kur', B(24) - .001, B(32.6), 2); F.kes.append(B(24)); T = B(24); kk = K(F, par=g, el=(2.4, .09)); s1, s2 = B(25.02), B(26)
    tam(F, g, KREM, renk('DDD4C0'), 1.0, tit=.003); hale(F, g, -560, -420, 1900, BEYAZ, .42); hb = K(F, par=g, mod=3, tex=tx(F, 'sembol'), w=1500, h=1500, x=560, y=-200, renk=renk('E2D9C6'), o=-45, bl=5, akis=(0, 0, 9, 0)); toz(F, g, 26, renk('C9A98F'), 8, a=(.2, .55), hiz=(-40, -14), boy=(4, 12))
    # patlama: butun ekran Claude ikonu olur, sonra karoya kuculur, kalkar, Premiere'e iner
    k = claude_karo(F, kk, 420, 60, golge=.40); k.sars(T, .5, 15, .7, 12)
    k.har('s', s1 - .52, s1 + .20, 6.3, 1.0, 'ara-'); k.sem.pop(T - .01, .62, 'yay', .01, .02); k.sem.har('s', s1 - .5, s1 + .2, .50, 1, 'ara-'); k.sem.har('rz', T - .02, T + 1.1, -200, 0, 'gir')
    k.har('ry', s1 - .25, s1 + .35, 0, 24, 'ara-').har('rx', s1 - .25, s1 + .35, 0, -13, 'ara-').ara('z', B(25.62), .40, 0, -250, 'ara-').ara('y', B(25.62), .40, 0, -70, 'ara-')
    k.cik('z', s2 + .012, .30, 250, 0, 'cik').cik('y', s2 + .012, .30, 70, 0, 'cik').cik('ry', s2 + .012, .30, -24, 0, 'cik').cik('rx', s2 + .012, .30, 13, 0, 'cik').har('s', s2 - .28, s2 + .012, 1, .72, 'cik'); k.ez(s2 + .02, .16, .55)
    c.har('br', T, T + .42, .34, 0, 'gir'); F.efekt.append((T, .016, .45)); F.efekt.append((s2, .010, .3))
    for q, (r0, r1, d, kal, a) in enumerate(((120, 1250, .85, 46, .55), (60, 900, .75, 20, .8), (20, 620, .62, 8, .9))): halka(F, g, 0, 0, T + q * .035, r0, r1, d, kal, renk('FFF6EE'), 61, a)
    sacil(F, g, 0, 0, T + .01, 46, 1050, 26, [renk('FFF6EE'), renk('F4C6AF'), renk('B4522F'), KREM], o=62, d=.95, seed=1)
    # Premiere penceresi: gercek ekran 7x4 parca, carpmayla dagilir
    pw, ph = 1320, 742; pg = K(F, par=kk, y=10, ry=-9, rx=4, el=(1.5, .06), t1=s2 + 1.3); pg.ara('ry', s2 - .3, .8, 0, 7, 'yum'); K(F, par=pg, mod=1, w=pw * .97, h=ph * .97, p1=52, r=14, y=44, renk=(.12, .08, .05), a=.5, o=9, z=6).har('a', s2, s2 + .12, 1, 0, 'dog'); r = np.random.default_rng(7); nx, ny = 7, 4; tx(F, 'u_pr_ana')
    for i in range(nx):
        for j in range(ny):
            cx, cy = (i + .5) / nx - .5, (j + .5) / ny - .5; q = K(F, par=pg, mod=0, tex='u_pr_ana', w=pw / nx + .6, h=ph / ny + .6, x=cx * pw, y=cy * ph, uv=(i / nx, j / ny, (i + 1) / nx, (j + 1) / ny), o=10 + r.uniform(0, 1), zs=True, z=r.uniform(-2, 0)); m = math.hypot(cx, cy * .7); t = s2 + m * .05; d = r.uniform(.85, 1.15); u = r.uniform(.8, 1.25)
            q.har('x', t, t + d, 0, (cx * 2500 + r.uniform(-120, 120)) * u, 'gir-').har('y', t, t + d, 0, (cy * 1500 - 260) * u, 'gir-').har('y', t, t + d, 0, 1050 * r.uniform(.8, 1.2), 'yer').har('z', t, t + d, 0, r.uniform(-700, 250), 'gir-'); [q.har(o_, t, t + d, 0, r.uniform(150, 430) * r.choice([-1, 1]), 'gir-') for o_ in ('rx', 'ry', 'rz')]; q.har('a', t + d * .8, t + d, 1, 0, 'dog')
    p = karo(F, kk, 'i_pr', 236, 455, 215, -40, 20, el=(2, .4), rz=8, ry=-18, golge=.35, t1=s2 + 1.2); p.gir('s', s1 - .3, .5, .5, 1, 'gir'); p.har('x', s2, s2 + .95, 0, 1150, 'gir-').har('y', s2, s2 + .30, 0, -330, 'at').har('y', s2 + .30, s2 + .95, 0, 1300, 'yer').har('rz', s2, s2 + .95, 0, 520, 'gir-').har('ry', s2, s2 + .95, 0, 260, 'gir-')
    kk.sars(s2, .55, 17, .8, 13); halka(F, kk, 0, 0, s2, 150, 780, .6, 26, MCN, 58, .8); halka(F, kk, 0, 0, s2 + .04, 120, 520, .55, 9, renk('FFFFFF'), 59, .9); sacil(F, kk, 0, 0, s2, 54, 900, 22, [renk('00005B'), renk('9999FF'), renk('232323'), renk('4B32C3'), MCN], o=57, d=.95, seed=3, yer=420)
    # kilit: karo + Kurgu, sonra etiket olur
    lk = K(F, par=kk); k2 = k; L1, L2 = B(26.62), B(27.72); lx = -560; k.ara('x', L1, .72, 0, lx, 'ara'); k.ara('rz', L1, .72, 0, -360, 'ara')
    y = Yazi(F, lk, 'Kurgu', SERIF, 372, 182, 0, ara=-.018, o=40, rn=MURK, el=(1.4, .2)); pitch = [h.baz[0] for h in y.h]
    for i, h in enumerate(y.h): t = L1 - .13 + i * .026; h.t0 = t; h.gir('x', t, .72, -182 - pitch[i] + lx * .35, 0, 'gir').gir('s', t, .72, .55, 1, 'gir').gir('rz', t, .72, -28, 0, 'gir')
    for q in (k, y.g):                                                          # etikete kuculme: ikisi ayni capaya gore
        hx, hy, sk = -732, -442, .174; bx0 = lx if q is k else 182; q.ara('s', L2, .86, 1, sk, 'ara').ara('x', L2, .86, 0, hx - bx0 + bx0 * sk, 'ara').ara('y', L2, .86, 0, hy - (q.baz[1]) * (1 - sk) if q is y.g else hy, 'ara')
    # monitor: kesmeler 8'liklerde. Son plan gercek basketbol, top bir sonraki sahneye tasar
    mw, mh, my_ = 1100, 619, -118; mt = B(27.22); mo = K(F, par=kk, y=my_, el=(1.4, .06), t0=mt - .02); mo.gir('y', mt, 1.0, 1080, 0, 'gir').gir('rx', mt, 1.0, -48, 0, 'gir').gir('s', mt, 1., .8, 1, 'gir')
    K(F, par=mo, mod=1, w=mw * .97, h=mh * .97, r=20, p1=50, y=40, renk=(.16, .10, .06), a=.42, o=69); K(F, par=mo, mod=2, w=mw + 18, h=mh + 18, r=26, renk=MURK, o=70)
    P = [('m_mekik', 27.2, 28.5, 't_a'), ('m_araba', 28.5, 29, 't_b'), ('m_motor', 29, 29.5, 't_c'), ('m_sorf', 29.5, 30, 't_d'), ('m_alev', 30, 30.5, 't_e'), ('m_dans', 30.5, 31, 't_i'), ('m_top', 31, 32.7, 't_k')]
    for q, (ad, a, b, _) in enumerate(P):
        fps = {'m_mekik': 30, 'm_araba': 25, 'm_alev': 25}.get(ad, 24); vid(F, 'v_' + ad, ad, B(a), 0, 1, fps); s = K(F, par=mo, mod=0, tex='v_' + ad, w=mw, h=mh, r=17, o=71 + q * .1, t0=B(a), t1=B(b) + .02); z = .06; s.uv = (z, z, 1 - z, 1 - z)
        if q: s.har('c0', 0, .01, 0, 0); s.gir('u', B(a) - .01, .5, .055 * (1 if q % 2 else -1), 0, 'gir'); mo.vur('s', B(a), .05, .32); mo.vur('rz', B(a), .8 * (1 if q % 2 else -1), .34); fl = K(F, par=mo, mod=2, w=mw, h=mh, r=17, renk=BEYAZ, o=73, t0=B(a) - .005, t1=B(a) + .09); fl.har('a', B(a), B(a) + .08, .30, 0, 'gir-')
    K(F, par=mo, mod=4, w=mw, h=mh, r=17, p1=2, renk=BEYAZ, a=.16, o=74)
    # zaman cizelgesi: her klip ucarak yerine oturur
    PB = 252; tl = K(F, par=kk, y=352, rx=24, el=(1.2, .05), t0=B(27)); tl.gir('y', B(27.02), .95, 560, 0, 'gir'); K(F, par=tl, mod=1, w=2500, h=300, p1=40, y=-20, renk=(.25, .16, .08), a=.30, o=79); K(F, par=tl, mod=2, w=2600, h=322, r=22, y=4, renk=renk('FBF9F3'), o=80); ic = K(F, par=tl); ic.har('x', B(27.6), B(28.46), 0, -PB * .42, 'dog'); ic.gir('x', B(28.46), .42, 0, -PB * .73, 'gir')
    for q in range(5): ic.gir('x', B(29 + q * .5 - .04), .42, 0, -PB * .5, 'gir')                 # kesmeden kesmeye atlar; sinir tam vurusta ibrenin altindan gecer
    ic.har('x', B(28.5), B(33), 0, -PB * .16, 'dog'); X0 = .4 * PB
    for yy, h in ((-92, 62), (-8, 92), (88, 78)): K(F, par=tl, mod=2, w=2600, h=h + 8, y=yy, renk=renk('EFE9DB'), o=81)
    xb = lambda b: (b - 28) * PB + X0
    for q in range(64): K(F, par=ic, mod=2, w=2, h=16 if q % 4 == 0 else 8, x=xb(22 + q * .25), y=-138, renk=renk('A79C86'), o=82)
    kucuk = list('ghjlmnopqrstuvwxyz'); r = np.random.default_rng(21); r.shuffle(kucuk); V1 = []; b = 23.4; i = 0; sure = [.5, .75, .5, 1., .5]
    while b < 27.19: d = min(sure[i % 5], 27.2 - b); V1.append((b, b + d, 't_' + kucuk[i % 18])); b += d; i += 1
    V1 += [(a, min(b_, 32), t) for _, a, b_, t in P]; b = 32.
    while b < 36.6: d = sure[(i + 2) % 5]; V1.append((b, b + d, 't_' + kucuk[i % 18])); b += d; i += 1
    F.klip_sayisi = len(V1); sira = sorted(range(len(V1)), key=lambda q: (abs(V1[q][0] - 28.2) + r.uniform(0, 1.6)))
    def otur(k_, t, j): k_.t0 = t; e = r.uniform; k_.gir('x', t, .62, 900 * e(.7, 1.3), 0, 'gir').gir('y', t, .62, -760 * e(.5, 1.2), 0, 'gir').gir('z', t, .62, -620 * e(.5, 1.2), 0, 'gir').gir('ry', t, .62, e(30, 85), 0, 'gir').gir('rz', t, .62, e(-50, 50), 0, 'gir').gir('rx', t, .62, e(-90, -24), 0, 'gir')
    for n_, q in enumerate(sira):
        a, b_, t_ = V1[q]; x0, x1 = xb(a) + 2, xb(b_) - 2; w = x1 - x0; t = B(27.05) + n_ * .0235; h = 92; as_ = w / (h - 18) / (16 / 9); uv = (.5 - as_ / 2, 0, .5 + as_ / 2, 1) if as_ < 1 else (0, .5 - .5 / as_, 1, .5 + .5 / as_); k_ = K(F, par=ic, x=(x0 + x1) / 2, y=-8, w=w, h=h); otur(k_, t, q); rk = [MCN, GOK, ZEYTIN, MOR, renk('C9A24B')][q % 5]
        K(F, par=k_, mod=1, w=w, h=h, r=9, p1=9, y=9, renk=(.2, .12, .06), a=.35, o=83); K(F, par=k_, mod=2, w=w, h=h, r=9, renk=rk, o=84); K(F, par=k_, mod=0, tex=tx(F, t_), w=w - 5, h=h - 21, y=8, r=6, uv=uv, o=85)
        if any(abs(a - z_[1]) < .01 for z_ in P): ce = K(F, par=k_, mod=4, w=w + 8, h=h + 8, r=12, p1=6, renk=MCN, o=86, a=1, t0=max(B(a), t + .10), t1=B(min(b_, 32))); k_.gir('y', B(a) - .01, .28, 0, -13).gir('y', B(b_), .28, 0, 13).gir('s', B(a) - .01, .28, 1, 1.05).gir('s', B(b_), .28, 1, 1 / 1.05)
    for q, (a, b_, rk, ad) in enumerate(((24.6, 25.6, MOR, 'Başlık'), (26.2, 27.4, GOK, 'Efekt'), (28.5, 29.5, MOR, 'Yazı'), (30, 31, ZEYTIN, 'Renk'), (31.2, 32.4, MOR, 'Yazı'), (33, 34, GOK, 'Efekt'))): x0, x1 = xb(a), xb(b_); k_ = K(F, par=ic, x=(x0 + x1) / 2, y=-92); otur(k_, B(27.45) + q * .05, q); K(F, par=k_, mod=2, w=x1 - x0 - 4, h=56, r=9, renk=rk, o=84); Yazi(F, k_, ad, SANSK, 25, -(x1 - x0) / 2 + 18, 0, hiza=0, ara=0, rn=BEYAZ, o=85)
    dw = dalga_doku(F, 'dalga', B(23.4), B(37), 3400, 132); a0, a1 = xb(23.4), xb(37); s = K(F, par=ic, x=a0, y=88); s.gir('y', B(27.35), .6, 300, 0); K(F, par=s, mod=2, w=a1 - a0, h=78, r=9, ax=0, renk=renk('F3C9B5'), o=84); K(F, par=s, mod=3, tex=dw, w=a1 - a0, h=70, ax=0, renk=renk('B4522F'), o=85)
    ib = K(F, par=tl, o=90, t0=B(27.55)); ib.gir('y', B(27.55), .5, -420, 0, 'gir'); K(F, par=ib, mod=1, w=6, h=300, p1=16, renk=MCN, a=.7, o=89); K(F, par=ib, mod=2, w=5, h=306, r=2.5, renk=renk('C1441E'), o=90); K(F, par=ib, mod=2, w=30, h=30, r=7, y=-150, rz=45, renk=renk('C1441E'), o=91)
    # cikis: yeni slaytlar sagdan gelirken eski sahne sola suruklenir
    kk.ara('x', B(31.86), .95, 0, -900, 'ara')

def hareket(F):
    g, c = F.sahne('har', B(31.4), B(40.62), 3); kk = K(F, par=g, el=(2.4, .09)); T = B(31.52); by = 1080 / 6
    for d_, (rk, t) in enumerate(((MCN, 0), (MURK, .065), (renk('9DBFE0'), .135))):                                    # kaydirma: alti serit, uc renk
        for i in range(6): q = K(F, par=g, y=-540 + by * (i + .5), t0=T, t1=B(33.4), o=-60 + d_ * 6 + i * .1); q.gir('x', T + t + i * .026, .78, 2140, 0, 'gir'); K(F, par=q, mod=1, w=2150, h=by, p1=26, x=-14, renk=SIYAH, a=.35, o=q.o - .05); K(F, par=q, mod=2, w=2150, h=by + 1.5, renk=rk, o=q.o)
    zt = B(32.75); z1 = tam(F, g, renk('B7D2EC'), renk('86B0DA'), 1.1, o=-40, tit=.003, t0=zt - .3); z1.har('a', zt - .3, zt + .1, 0, 1, 'yum'); hl = hale(F, g, -500, -380, 1900, BEYAZ, .38, o=-39, t0=zt - .3); hl.har('a', zt - .3, zt + .2, 0, 1, 'yum')
    for i in range(17):
        for j in range(9): n_ = K(F, par=g, mod=2, w=6, h=6, r=3, x=(i - 8) * 122, y=(j - 4) * 122, renk=BEYAZ, a=.55, o=-38, t0=zt - .3); n_.gir('s', zt - .25 + (i + j) * .014, .5, .01, 1, 'yay')
    toz(F, g, 18, BEYAZ, 31, a=(.4, .9), boy=(5, 14), t0=zt - .2, hiz=(-50, -20))
    # harfler ve topun yolu
    R = 96; y = Yazi(F, kk, 'Hareket', SERIF, 430, 0, 268, ara=-.012, o=20, rn=MURK, el=(1.2, .15)); gy = y.g.baz[1]; de = []
    for h in y.h:
        a = F.D[h.tex](); ys = np.where((a > 100).any(1))[0][0]; ust = a[ys:ys + max(int(a.shape[0] * .02), 3)]; xs = np.where((ust > 100).any(0))[0]; de.append((h.baz[0] + ((xs.min() + xs.max()) / 2 / a.shape[1] - .5) * h.w, gy + (ys / a.shape[0] - h.ay) * h.h - R + 5))
    bt = K(F, par=kk, o=30); N0 = [(32.38, -1240, -380), (33., -218, -52)] + [(34 + i * .5, *de[i]) for i in range(7)]; HI = [30, 400] + [128] * 6; bt.baz[0], bt.baz[1] = N0[0][1], N0[0][2]
    def yay_(k_, a, b, hi):
        (b0, x0, y0), (b1, x1, y1) = a, b; t0, t1 = B(b0), B(b1); k_.har('x', t0, t1, 0, x1 - x0, 'dog'); ya = min(y0, y1) - hi; hu, hd = y0 - ya, y1 - ya; tu = (t1 - t0) * math.sqrt(hu) / (math.sqrt(hu) + math.sqrt(hd)); k_.har('y', t0, t0 + tu, 0, ya - y0, 'at'); k_.har('y', t0 + tu, t1, 0, y1 - ya, 'yer')
    for i in range(len(N0) - 1): yay_(bt, N0[i], N0[i + 1], HI[i])
    tc = B(37); bt.har('y', tc, tc + .46, 0, -1000, 'at'); bt.har('x', tc, tc + .46, 0, 190, 'dog'); tk = K(F, par=bt, mod=6, tex=tx(F, 'deri'), w=2 * R, h=2 * R, renk=renk('9DBFE0'), uv=(.35, .5, .35, .5), o=30, t0=B(32.3), t1=tc + .5)
    for a, b, d_ in ((32.38, 33, 7.5), (33, 34, -5.5), (34, 37, 13), (37, 38, 6)): tk.har('c0', B(a), B(b), 0, -d_, 'dog'); tk.har('u', B(a), B(b), 0, d_ * .13, 'dog')
    K(F, par=bt, mod=1, w=R * 1.8, h=R * 1.8, r=R, p1=30, x=26, y=44, renk=renk('1C3A5E'), a=.42, o=19, t1=tc + .5)
    for i, (b, *_) in enumerate(N0[1:]): (tk.har('sx', B(b) - .03, B(b) + .025, 1, .74, 'at'), tk.har('sx', B(b) + .025, B(b) + .42, 1, 1 / .74, 'yay+'), tk.har('sy', B(b) - .03, B(b) + .025, 1, 1.16, 'at'), tk.har('sy', B(b) + .025, B(b) + .42, 1, 1 / 1.16, 'yay+')) if i == 0 else tk.ez(B(b), .27, .36)
    for i, h in enumerate(y.h): b = 34 + i * .5; t = B(b) - .40; h.t0 = t; h.gir('y', t, .52, 620, 0, 'gir').gir('rz', t, .52, [-16, 14][i % 2], 0, 'gir'); h.ez(B(b) + .01, .17, .55); h.har('y', B(b) - .01, B(b) + .05, 0, 26, 'at').har('y', B(b) + .05, B(b) + .5, 0, -26, 'yay'); halka(F, kk, de[i][0], de[i][1] + R, B(b), 16, 120, .4, 8, BEYAZ, 28, .95); sacil(F, kk, de[i][0], de[i][1] + R, B(b), 9, 190, 15, [renk('E9762B'), BEYAZ, MURK], o=27, d=.5, seed=40 + i, yer=90, aci=(180, 360))
    # hareket yolu: AE'deki gibi her nokta bir kare, elmaslar anahtar kare
    sl = B(37.95); yl = K(F, par=kk, t0=B(32.3), t1=B(38.9)); q = 0; tt = B(32.42)
    while tt < tc + .30: k_ = K(F, par=yl, mod=2, w=9, h=9, r=4.5, x=deger(F, bt, 'x', tt), y=deger(F, bt, 'y', tt), renk=BEYAZ if q % 2 else renk('1F4E86'), o=12, t0=tt); k_.gir('s', tt, .25, .01, 1, 'yay').cik('s', sl + q * .0024 + .16, .2, .01, 1, 'cik-'); q += 1; tt += 1 / 60
    F.yol_nokta = q
    for i, (b, px, py) in enumerate(N0[1:]):
        t = B(b); e = K(F, par=yl, x=px, y=py, o=14, t0=t); e.pop(t + .02, .5, 'yay').cik('s', sl + i * .03 + .2, .2, .01, 1, 'cik-'); K(F, par=e, mod=2, w=30, h=30, r=4, rz=45, renk=renk('1F4E86'), o=15); K(F, par=e, mod=2, w=19, h=19, r=2.5, rz=45, renk=renk('FFD34D'), o=15.2)
        if i in (0, 1, 3, 5): u = 150 if i < 2 else 96; [(cizgi(F, e, 0, 0, sx * u, -u * .34 * sx * (1 if i % 2 else -1), 3, renk('1F4E86'), 13.5).gir('sx', t + .06, .5, .01, 1), K(F, par=e, mod=2, w=15, h=15, r=7.5, x=sx * u, y=-u * .34 * sx * (1 if i % 2 else -1), renk=renk('1F4E86'), o=15.4).pop(t + .14, .5)) for sx in (-1, 1)]
    for i, tt in enumerate(np.linspace(B(33.25), B(36.9), 9)): e = K(F, par=yl, mod=6, tex='deri', w=2 * R, h=2 * R, x=deger(F, bt, 'x', tt), y=deger(F, bt, 'y', tt), renk=renk('9DBFE0'), uv=(.35 + i, .5, .35 + i, .5), clip=(i * .7, 0, 1, 1), a=.20, o=11, t0=tt); e.cik('a', sl + .1 + i * .02, .25, 0, 1, 'cik-')
    # After Effects karosu: seritle gelir, top devirir
    th = B(33); k = karo(F, kk, 'i_ae', 332, 62, -40, 0, 25, el=(2.5, .4), golge=.4, n=12, t0=B(31.7), t1=B(35.2)); k.gir('x', B(31.78), .92, 1700, 0, 'gir').gir('ry', B(31.78), 1.1, -150, -20, 'gir').gir('rz', B(31.78), 1.0, 16, 0, 'gir'); d_ = 1.05
    k.har('x', th, th + d_, 0, 1500, 'gir-').har('y', th, th + .30, 0, -300, 'at').har('y', th + .30, th + d_, 0, 1500, 'yer').har('rz', th, th + d_, 0, 560, 'gir-').har('ry', th, th + d_, 0, 330, 'gir-').har('rx', th, th + d_, 0, 160, 'gir-'); k.har('sx', th, th + .05, 1, .84, 'at').har('sx', th + .05, th + .5, 1, 1.19, 'yay')
    kk.sars(th, .5, 15, .7, 13); halka(F, kk, -110, -50, th, 20, 420, .55, 18, BEYAZ, 31, .95); halka(F, kk, -110, -50, th + .03, 10, 250, .5, 8, renk('E9762B'), 31, .9); sacil(F, kk, -110, -50, th, 34, 620, 24, [renk('00005B'), renk('9999FF'), BEYAZ, renk('E9762B')], o=26, d=.8, seed=9, yer=300, aci=(-70, 70)); F.efekt.append((th, .009, .3))
    # top tepeye kacinca harfler dalgalanir
    for i, h in enumerate(y.h): t = B(37.06) + i * .04; h.har('y', t, t + .20, 0, -74, 'yum').har('y', t + .20, t + .46, 0, 74, 'yum'); h.har('rz', t, t + .23, 0, 7, 'yum').har('rz', t + .23, t + .48, 0, -7, 'yum')
    # CapCut karosu bakinirken dev top gelir: ekran silme
    BR, t0, t1 = 800, B(38.42), B(40.5); xa, xb_ = -960 - BR - 60, 960 + BR + 60; F.silme = (t0, t1, xa, xb_, BR); byy = 40
    cc = karo(F, kk, 'i_capcut', 262, 600, -262, 0, 26, el=(2.5, .5), golge=.38, n=10, t0=B(37.45)); cc.pop(B(37.5), .6, 'yay').gir('ry', B(37.5), .9, 240, 18, 'gir').ara('ry', B(38.5), .5, 0, -52, 'ara-').ara('ry', B(38.95), .34, 0, 26, 'ara-')
    for z in range(5): cc.sars(B(38.85) + z * .06, .2, 4 + z * 1.6, .8, 17)
    def varis(x, yy):
        ts = np.linspace(t0, t1, 900); u = np.interp((ts - t0) / (t1 - t0), np.linspace(0, 1, 2049), EG['yum']); on = xa + (xb_ - xa) * u + math.sqrt(max(BR * BR - (yy - byy) ** 2, 0)); return ts[np.argmax(on >= x)]
    r = np.random.default_rng(3); d_ = .62
    for h in y.h: t = varis(h.baz[0] - h.w / 2, gy - 90); h.har('x', t, t + d_, 0, 2100, 'gir-').har('y', t, t + d_, 0, r.uniform(-620, -120), 'gir-').har('rz', t, t + d_, 0, r.uniform(120, 380), 'gir-')
    t = varis(600 - 131, -262); cc.har('x', t, t + d_, 0, 1700, 'gir-').har('y', t, t + d_, 0, -420, 'gir-').har('rz', t, t + d_, 0, 330, 'gir-').har('ry', t, t + d_, 0, 200, 'gir-'); F.ezme = t

def silici(F):                                    # dev top: her iki sahnenin ustunde, silme cizgisini kapatir
    t0, t1, xa, xb_, BR = F.silme; g, c = F.sahne('sil', t0, t1, 8); b = K(F, par=g, x=xa, y=40, el=(1, 0)); b.har('x', t0, t1, 0, xb_ - xa, 'yum').har('y', t0, t1, 0, 0, 'dog')
    K(F, par=b, mod=1, w=BR * 1.9, h=BR * 1.9, r=BR, p1=90, x=70, y=60, renk=SIYAH, a=.55, o=0); k = K(F, par=b, mod=6, tex=tx(F, 'deri'), w=2 * BR, h=2 * BR, renk=renk('8AA9C8'), uv=(.35, .4, .35, .4), o=1); k.har('c0', t0, t1, 0, -(xb_ - xa) / BR, 'yum'); g.sars(t0 + .2, 1.1, 9, .25, 9)
