# 6: kapak (canli)   7: isik sizmasi   8: kapanis
from sahne4 import *
ANA = ('i_capcut', 'i_pr', 'i_ae', 'i_canva')      # acik ve koyu simgeler capraz: carpi kucukken bayraga benzemesin

def kapak(F):
    g, c = F.sahne('kap', B(46.85), B(56), 4); F.kes.append(B(56)); TE, TK, TP = B(50.88), B(52), B(52.66); D0 = 1.06
    tam(F, g, renk('33291F'), renk('0E0C0B'), 1.1, t0=B(50.2)); hale(F, g, -420, -360, 2100, MERCAN, .22, t0=B(50.2)); hale(F, g, 700, 420, 1700, renk('6A9BCC'), .10, t0=B(50.2)); toz(F, g, 34, renk('F2C4A8'), 12, hiz=(-40, -16), t0=B(50.2))
    # son zoom: "T" harfinin gobegine
    bt = 486; tx0, ty0 = -802, -150; ad_, a0, b0, c0, d0 = harf(F, DAR, 'T', bt); im = F.D[ad_](); hh, ww = im.shape; orta = im[int(hh * .7)] > 128; xs = np.where(orta)[0]; sx_ = (xs.min() + xs.max()) / 2 / ww; sut = im[:, int(ww * .15)] > 128; ys = np.where(sut)[0]; q_ = (d0 - b0) / hh; kal_y = (ys.max() - ys.min()) * q_; kal_x = (xs.max() - xs.min()) * (c0 - a0) / ww
    KS = .2; HV = 1.13; capb = -fnt(DAR, 200).getbbox('H', anchor='ls')[1] / 200 * bt; TX = (tx0 + a0 + sx_ * (c0 - a0)) * KS * HV; TY = (ty0 + capb / 2 + b0 + (ys.min() + ys.max()) / 2 * q_) * KS * HV; Z = max(1920 * 1.12 / (kal_x * KS * HV), 1080 * 1.12 / (kal_y * KS * HV)); F.zoomZ = Z
    zd, zi = capa(F, g, TX, TY); zd.cik('s', B(56) + .004, 1.0, Z, 1, 'cik+').cik('x', B(56), .95, -TX, 0, 'cik').cik('y', B(56), .95, -TY, 0, 'cik').cik('rz', B(56), 1.0, -14, 0, 'cik+')
    gk = K(F, par=zi); [gk.ara(oz, TP, .95, 0, v) for oz, v in (('rx', 20), ('ry', -17), ('rz', -6))]; [gk.ara(oz, B(54.7), .80, 0, -v) for oz, v in (('rx', 20), ('ry', -17), ('rz', -6))]; gk.ara('z', TP, .95, 0, -150).ara('z', B(54.7), .8, 0, 150); gk.har('x', B(52.4), B(54.3), 0, -46, 'yum').har('x', B(54.3), B(55.2), 0, 46, 'yum')
    ka = kam(K(F, par=gk, o=50)); ka.baz[OZ['s']] = D0
    ka.ara('s', TE, .66, 1, .50).ara('ry', TE, .66, 0, 44).ara('rx', TE, .66, 0, 15).ara('x', TE, .66, 0, 20).ara('y', TE, .66, 0, 34); ka.har('ry', B(50.9), B(51.9), 0, -10, 'yum').har('s', B(50.9), B(51.9), 1, 1.07, 'yum')
    ka.cik('ry', TK, .46, -34).cik('rx', TK, .46, -15).cik('x', TK, .46, -20).cik('y', TK, .46, -34).cik('s', TK, .46, 1.10); son = D0 * 1.055 * .50 * 1.07 * 1.10; ka.ara('s', TP, .90, 1, KS / son)
    P = {}
    for i, (ad, z) in enumerate((('Zemin', 1480), ('Işık', 1090), ('Kişi', 700), ('Uygulamalar', -520), ('Yazı', -1100))):
        p = P[ad] = K(F, par=ka, o=50 + i * 2); p.ara('z', TE + .02 * (i - 2), .66, 0, z); p.cik('z', TK, .46 - .02 * i, -z); fr = K(F, par=p, mod=4, w=1920, h=1080, r=46, p1=7, renk=BEYAZ, o=p.o + 1.9, t0=TE - .3, t1=TK + .02); fr.har('a', TE - .05, TE + .3, 0, .85, 'yum').har('a', TK - .2, TK, 1, .0, 'cik-')
        if i: K(F, par=p, mod=2, w=1920, h=1080, r=46, renk=BEYAZ, o=p.o - .9, t0=TE - .3, t1=TK + .02).har('a', TE - .05, TE + .3, 0, .07, 'yum').har('a', TK - .2, TK, 1, .0, 'cik-')
        en = dizgi(SANSK, 62, ad, 0)[1] + 64; e = K(F, par=p, x=(560, 330, 60, -330, -545)[i], y=-540 - 74, z=-2, o=p.o + 1.95, t0=TE - .1, t1=TK + .02); e.pop(TE + .02 + i * .045, .5); e.cik('s', TK - .02, .22, .01, 1, 'cik-'); K(F, par=e, mod=2, w=en, h=100, r=26, renk=ACIK, o=e.o); Yazi(F, e, ad, SANSK, 62, ara=0, rn=MURK, o=e.o + .01)
    K(F, par=ka, mod=1, w=1900, h=1060, r=46, p1=110, y=110, z=1120, renk=SIYAH, a=.6, o=49, t0=TE - .2).har('a', TE - .2, TE + .3, 0, 1, 'yum').har('z', TP - .4, TP + .4, 0, -1100, 'yum')
    ze = K(F, par=P['Zemin'], mod=7, w=1920, h=1080, renk=renk('CF5F37'), uv=(*renk('F39B75'), 18), p1=AX / D0, p2=-70, o=50); ze.har('r1', TE - .1, TE + .3, 0, 46, 'yum'); ze.har('c1', B(48.24), B(49), 0, 478, 'ara'); ze.har('c0', B(46.8), B(56), 0, .62, 'dog').gir('c0', DUR, .9, 0, .42).gir('c0', B(49), .6, 0, .16).gir('c0', B(49.5), .6, 0, .16)
    q = 1 / D0; aw, ah, ax, ay = AW * q, AH * q, AX * q, AY * q; pw, ph = aw * 1000 / 920, ah * 1104 / 1064
    hx = K(F, par=P['Işık'], x=ax, y=-60, o=52); hx.ara('x', B(48.62), .62, 0, 474); hale(F, hx, 0, 0, 1500, renk('FFD9A0'), .17, o=52); sb = K(F, par=hx, mod=3, tex=tx(F, 'sembol'), w=880, h=880, renk=renk('FFE9DC'), a=.20, o=52.2, akis=(0, 0, 14, 0)); sb.gir('s', DUR, .7, .6, 1)
    # baslik: "Alt|yazi" -> "Ka|pak" ayni yarikta erir
    y = Yazi(F, ka, 'Kapak', SERIF, 322 * q, 0, -176 * q, ara=-.012, o=52.6, rn=ACIK, golge=.30); sol, sag, dl, dr = yarik(y, 2, ax, 500 * q)
    for hs, d_, yn in ((sol, dl, -1), (sag, dr, 1)):
        for i, h in enumerate(hs): h.baz[0] += d_; h.cik('x', B(48.84) + .02 * (len(hs) - i if yn > 0 else i), .56, yn * 1500, 0, 'cik').cik('rz', B(48.84), .56, yn * 16, 0, 'cik'); h.ez(DUR + .01, .10, .45)
    for h in y.h + y.gl: h.t1 = B(49)
    # adam: b48'de donar, beyaz kesim cizgisi cikar
    A = K(F, par=P['Kişi'], x=ax, y=ay, o=54); K(F, par=A, mod=0, tex='v_adam', w=aw, h=ah, ay=1., x=30 * q, y=16 * q, rk=2., renk=SIYAH, a=.42, bl=30 * q, o=53.2, t1=DUR); K(F, par=A, mod=0, tex='v_adam', w=aw, h=ah, ay=1., o=54, t1=DUR)
    K(F, par=A, mod=3, tex=tx(F, 'adam_k'), w=pw, h=ph, ay=1., x=26, y=16, renk=SIYAH, a=.45, bl=26, o=53.2, t0=DUR); ol = K(F, par=A, mod=3, tex='adam_k', w=pw, h=ph, ay=1., renk=BEYAZ, o=53.6, t0=DUR); ol.gir('a', DUR, .12, 0, 1, 'gir-'); K(F, par=A, mod=0, tex=tx(F, 'adam_d'), w=pw, h=ph, ay=1., o=54, t0=DUR)
    A.vur('s', DUR, .085, .5); A.ara('x', B(48.62), .62, 0, 474).ara('s', B(48.62), .62, 1, 1.09); [A.vur('x', B(b), 16, .35) for b in (49, 49.5)]
    # Canva karosu gelir, "TEK" ona carpar
    k = karo(F, ka, 'i_canva', 350, -480, -70, -30, 57.4, el=(2.5, .4), golge=.4, n=12, t0=B(48.36), t1=B(50.2)); k.pop(B(48.4), .55).gir('ry', B(48.4), .8, 250, -16); th = B(49); d_ = .95
    th -= .012; k.har('x', th, th + d_, 0, -420, 'gir-').har('y', th, th + d_, 0, 1250, 'gir-').har('rz', th, th + d_, 0, -260, 'gir-').har('rx', th, th + d_, 0, -150, 'gir-').har('z', th, th + d_, 0, -380, 'gir-'); th += .012
    PY = P['Yazı']; s1 = kalin(F, PY, 'TEK', bt, tx0, ty0, KREM, renk('5A1D0A'), 58.6, n=28); DU = .26; s1.g.t0 = th - DU; [setattr(h, 't0', th - DU) for h in s1.h + s1.yan]; ga = s1.en / 2 + tx0; bir = s1.g
    bir.har('y', th - DU, th, -1040, 0, 'cik-').har('s', th - DU, th, 1.34, 1, 'cik-').har('x', th - DU, th, -(s1.en / 2) * .34 + 60, 0, 'cik-').har('rz', th - DU, th, 13, 0, 'cik-').har('rx', th - DU, th, 38, 0, 'cik-'); [h.ez(th + .012, .13, .5) for h in s1.h]
    b2 = 214; e2 = dizgi(DAR, b2, 'UYGULAMA', -.004)[1]; t2 = B(49.5); r = K(F, par=PY, x=tx0 + e2 / 2 + 30, y=178, rz=-2.6, o=59, t0=t2 - .24); K(F, par=r, mod=1, w=e2 + 84, h=b2 * .98, r=16, p1=26, y=18, renk=SIYAH, a=.5, o=58.9)
    for i in range(8, 0, -1): K(F, par=r, mod=2, w=e2 + 84, h=b2 * .98, r=16, x=i * 3, y=i * 4, z=i * 5, renk=tuple(v * (.62 - i * .03) for v in SARI), o=59 - i * .001)
    K(F, par=r, mod=2, w=e2 + 84, h=b2 * .98, r=16, renk=SARI, o=59); Yazi(F, r, 'UYGULAMA', DAR, b2, ara=-.004, rn=MURK, o=59.1, z=-6); r.har('x', t2 - .24, t2, -1500, 0, 'cik-').har('x', t2, t2 + .5, 34, 0, 'yay').har('sx', t2 - .24, t2, 1.35, 1, 'cik-').har('sx', t2, t2 + .45, .93, 1, 'yay').har('sy', t2, t2 + .45, 1.12, 1, 'yay').har('rz', t2, t2 + .5, 4, 0, 'yay'); s1.g.vur('y', t2, -26, .4, 'yay')
    for t, x, yy, a_ in ((th, ga, ty0, (150, 390)), (t2, tx0 + e2 + 60, 178, (-70, 70))): ka.sars(t, .45, 20, .7, 14); halka(F, PY, x, yy, t, 140, 820, .5, 22, BEYAZ, 58.2, .8); sacil(F, PY, x, yy, t, 26, 760, 24, [SARI, BEYAZ, renk('7D2AE8'), renk('00C4CC'), MURK], o=60, d=.75, seed=int(t * 7), yer=260, aci=a_); ze.vur('br', t, .16, .3)
    F.efekt += [(DUR, .012, .3), (th, .010, .3), (t2, .008, .25), (TK, .010, .3)]
    # parmak uclari: solda dort uygulama (ustu cizilir), sagda Claude
    ug = P['Uygulamalar']; ix, iy = 164, -222
    for i, ad in enumerate(ANA): t = B(49.62) + i * .045; k = karo(F, ug, ad, 116, ix + (i % 2 * 2 - 1) * 66, iy + (i // 2 * 2 - 1) * 66, -10, 56.2 + i * .02, n=6, golge=.35, el=(2, .4), t0=t - .03); k.pop(t, .45).gir('y', t, .5, 130).gir('rz', t, .55, -50 if i % 2 else 50, (-4, 5, 4, -3)[i]); k.har('br', B(50.02), B(50.02) + .3, 0, -.42, 'yum')
    for i, (a_, t) in enumerate(((45, B(49.98)), (-45, B(50.12)))):
        for rk, w_, h_, o_ in ((BEYAZ, 350, 42, 56.5), (KIRMIZI, 334, 26, 56.6)): K(F, par=ug, mod=2, w=w_, h=h_, r=h_ / 2, x=ix, y=iy, z=-40, rz=a_, renk=rk, o=o_ + i * .02, t0=t).gir('sx', t, .3, .02, 1)
    t = B(49.86); cl = karo(F, ug, 'i_claude', 246, 704, -196, -10, 56.4, n=12, golge=.4, el=(2, .4), rz=5, parla=.5, t0=t - .02); cl.pop(t, .5).gir('ry', t, .55, -200, -14).gir('y', t, .5, 200); halka(F, ug, 704, -196, t + .03, 60, 300, .5, 14, BEYAZ, 56.3, .9)
    # deklansor: vizor koseleri + flas
    vz = K(F, par=g, o=80, t0=B(47.35), t1=B(48.6)); vz.gir('s', B(47.4), .55, 1.35, 1).gir('a', B(47.4), .2, 0, 1, 'gir-'); vz.har('s', DUR, DUR + .24, 1, 1.22, 'gir-').har('a', DUR + .02, DUR + .22, 1, 0, 'dog')
    for sx in (-1, 1):
        for sy in (-1, 1): K(F, par=vz, mod=2, w=120, h=9, r=4.5, x=sx * 760, y=sy * 420, renk=BEYAZ, o=80); K(F, par=vz, mod=2, w=9, h=120, r=4.5, x=sx * 815.5, y=sy * 364.5, renk=BEYAZ, o=80)
    od = K(F, par=vz, mod=4, w=300, h=330, r=22, p1=5, x=AX * 1.05, y=-228, renk=SARI, o=81); od.gir('s', B(47.5), .4, 1.7, 1).gir('a', B(47.5), .15, 0, 1); od.vur('s', B(47.82), -.06, .12); fl = K(F, par=g, mod=2, w=2000, h=1200, renk=BEYAZ, o=90, t0=DUR - .001, t1=DUR + .26); fl.har('a', DUR, DUR + .25, .92, 0, 'gir-')
    # duvar: 34 kapak daha
    r_ = np.random.default_rng(4)
    for i in range(-3, 4):
        for j in range(-2, 3):
            if i == 0 and j == 0: continue
            m = max(abs(i) / 1.4, abs(j)); t = B(52.10) + m * .09 + r_.uniform(0, .07); k = K(F, par=gk, x=i * 414, y=j * 246, o=20 + r_.uniform(0, 1), t0=t); e = r_.uniform; k.gir('z', t, .95, -1050).gir('x', t, .95, i * 900 + e(-200, 200)).gir('y', t, .95, j * 620 + e(-200, 200)).gir('rz', t, .95, e(-60, 60)).gir('ry', t, .95, e(-90, 90)).gir('rx', t, .95, e(-60, 60))
            K(F, par=k, mod=1, w=380, h=212, r=15, p1=20, y=16, renk=SIYAH, a=.6, o=k.o - .3); v = K(F, par=k, mod=0, tex=tx(F, f'kv_{((i + 3) + (j + 2) * 5) % 12:02d}'), w=384, h=216, r=15, o=k.o); v.har('br', B(53.45), B(53.95), 0, -.42, 'yum'); k.har('bl', B(53.45), B(53.95), 0, 2.2, 'yum'); K(F, par=k, mod=4, w=384, h=216, r=15, p1=1.6, renk=BEYAZ, a=.18, o=k.o + .01)
    tv = B(53.52); ka.har('s', tv, tv + .5, 1, HV, 'yay'); hv = K(F, par=ka, mod=4, w=1920 + 76, h=1080 + 76, r=80, p1=24, renk=BEYAZ, o=62, t0=tv); hv.gir('a', tv, .12, 0, 1).gir('s', tv, .4, .96, 1); tk = B(54); ka.vur('s', tk, -.07, .35, 'yay'); halka(F, zi, 62, 46, tk, 12, 150, .45, 9, BEYAZ, 70, .95)
    im_ = K(F, par=zi, mod=0, tex=tx(F, 's_imlec'), w=62, h=82, ax=.05, ay=.04, x=58, y=42, z=-200, o=75, t0=B(52.9)); im_.ara('x', B(53.42), .80, 760, 0).ara('y', B(53.42), .80, 560, 0).har('s', tk - .06, tk + .02, 1, .82, 'at').har('s', tk + .02, tk + .3, 1, 1.22, 'gir').har('a', B(54.75), B(55.1), 1, 0, 'dog')
    ka.sars(TK, .5, 22, .6, 13); halka(F, g, 0, 0, TK, 420, 1300, .6, 24, renk('FFD9C6'), 45, .8); sacil(F, g, 0, 0, TK, 50, 1150, 18, [SARI, MERCAN, BEYAZ, renk('F39B75')], o=46, d=.9, seed=31); fl2 = K(F, par=ka, mod=2, w=1920, h=1080, r=46, renk=BEYAZ, o=61, t0=TK, t1=TK + .2); fl2.har('a', TK, TK + .19, .75, 0, 'gir-')

def sizinti(F):
    t0, t1 = B(46.55), B(49.1); g, c = F.sahne('siz', t0, t1, 9); vid(F, 'v_isik', 'isik', t0, .1, 1, 72 / (t1 - t0) * .92); k = K(F, par=g, mod=0, tex='v_isik', w=2000, h=1125, ek=1.); k.har('a', t0, B(47.2), 0, .62, 'yum').har('a', B(47.25), B(48.3), 1, .18, 'yum').har('a', B(48.3), t1, 1, 0, 'yum')
