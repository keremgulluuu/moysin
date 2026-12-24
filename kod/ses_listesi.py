# Ses efektleri listesi: her satir filmdeki gercek bir hareket. Zamanlar koddan gelir (vurus -> saniye).
import json, os, sys, numpy as np, librosa
from film import kur, B
KS = os.path.abspath('../kaynak/ses').replace('\\', '/') + '/'; LB = {x['id']: x for x in json.load(open('C:/Users/epicu/.claude/skills/real-sfx/library_index.json', encoding='utf8'))['sounds']}
F = kur(); C = []; r = np.random.default_rng(5)
def s(t, ad, rol, dB=0., ank='start', et='', kes=None, **k):           # t: saniye. ad: Mixkit numarasi ya da ('L', no). kes: (bas, uzunluk)
    c = dict(t=round(float(max(t, 0)), 4), label=et or str(ad), role=rol, gain_db=round(float(dB), 1), anchor=ank)
    if isinstance(ad, tuple): c['id'] = ad[1]
    else: c['file'] = f'{KS}{ad}.wav'
    if kes: c['slice'] = [round(float(kes[0]), 3), round(float(kes[1]), 3)]
    c.update(k); C.append(c); return c
# --- b0-b4 calisma odasi
s(.03, 2582, 'click', -1, et='isik dugmesi'); s(.42, 2604, 'whoosh', -8, 'peak', 'odaya yaklasma', max_dur=1.6)
for i, (b, p) in enumerate(((.25, -.35), (.62, -.12), (1.2, .1), (2., .32))): s(B(b) + .05, 1994, 'click', -5, et='kelime', kes=((.005, .16), (.22, .16), (.445, .16), (.675, .16))[i], pan=p, lowpass=5200, pitch=(-2, 0, -1, 1)[i])
s(B(3.94), 1492, 'whoosh', -3, 'peak', 'monitore dalis'); s(B(4), 772, 'hit', -3, 'peak', 'Premiere iner', pitch=-2)
# --- b4-b13 dort uygulama
s(B(4.46), 2364, 'pop', -2, et='dock Pr'); s(B(5) + .06, 1461, 'whoosh', -4, 'peak', 'Kes. yazisi', pan=-.5)
s(B(6.5) - .02, 2158, 'hit', -3, et='bicak', max_dur=.6, pan=-.3, highpass=140); s(B(6.5) + .017, 2152, 'hit', -8, et='bicak govde', kes=(.0, .28), highpass=140)
for b, ad, d, p in ((8, 168, -1, 0), (10, 2607, -1, 1), (12, 2632, -1, -1)): s(B(b) - .01, ad, 'whoosh', d, 'peak', f'pencere b{b}', pan=.25, pitch=p)
for b, a, p in ((8, ('L', 26), 0), (10, 1124, 0), (12, 2354, 1)): s(B(b) + .06, a, 'pop', -3, et='dock', pitch=p)
s(B(10) + .28, 2358, 'pop', 1, et='ekle. hapi', pan=-.1); s(B(12) + .32, 1530, 'paper', -5, 'peak', 'Kapak yap. buyur', pan=-.3)
# --- b13.45-b16 sel: her uc tur kendi sesiyle, giderek siklasir ve yukselir
poz = {'p': [2001, 2380, 1994, 2002, 1530], 'i': [2364, 2925, 2354, 1124, 2358], 'k': [2573, 1110, 2356, 2568, 2354, 1110, 1110]}; say = dict(p=0, i=0, k=0); son = -1
for j, (t, tur, ad) in enumerate(F.sel):
    say[tur] += 1; q = say[tur] - 1
    if t - son < .034 and tur != 'k': continue
    son = t; n = j / len(F.sel); a = poz[tur][q % len(poz[tur])]; ks = {1994: (.005 + .22 * (q % 3), .16), 2001: (.0, .12), 2002: (.17, .14)}.get(a); s(t + .03, a, {'p': 'paper', 'i': 'pop', 'k': 'ui'}[tur], -7 + 7 * n, et=f'sel {ad}', kes=ks, pan=float(r.uniform(-.75, .75)), pitch=int(r.integers(-2, 4)), max_dur=.35)
s(B(15.97), 790, 'riser', 1, 'end', 'sel gerilimi'); s(B(16), 2582, 'click', 5, et='salter kapanir')
# --- b16-b24 sessizlik, yazma
s(B(17.0), 2604, 'whoosh', -9, 'peak', 'dunya bulanir', max_dur=1.4, lowpass=2500)
s(B(18.86), 1471, 'whoosh', -4, 'peak', 'kutu gelir');
y, sr = librosa.load(LB[25]['path'], sr=48000, mono=True); H = 240; e = np.array([np.abs(y[i:i + H]).max() for i in range(0, len(y) - H, H)]); on = [i for i in range(12, len(e) - 20) if e[i] > .16 and e[i] > 2.6 * e[i - 4:i - 1].max() and e[i] >= .5 * e[i:i + 6].max()]; temiz = []
for i in on:
    if not temiz or i - temiz[-1] > 14: temiz.append(i)
T = []; [T.append(t) for t in F.tus if not T or t - T[-1] > .068]; r.shuffle(temiz); print('klavye', len(on), 'temiz vurus', len(temiz), 'tus sesi', len(T))
for i, t in enumerate(T): s(t, ('L', 25), 'click', -1 + float(r.uniform(-3, 1)), et='tus', kes=(max(temiz[i % len(temiz)] * H / sr - .007, 0), .078), pan=-.15 + .3 * float(r.uniform(-1, 1)))
s(B(23) - .012, 2997, 'click', 4, et='gonder tiki', kes=(.0, .24)); s(B(23.84), ('L', 77), 'riser', -3, 'end', 'gerilim'); s(B(23.72), 2625, 'whoosh', 0, 'peak', 'dugmeye dalis')
# --- b24 vurus, b26 parcalanma
s(B(24), ('L', 21), 'hit', 2, 'peak', 'ANA VURUS', fade_out=.8, max_dur=2.2); s(B(24) + .02, 871, 'chime', -5, et='Claude parlar', pan=.1); s(B(24.95), 2605, 'whoosh', -4, 'peak', 'karoya kuculur')
s(B(26), 759, 'hit', 1, et='carpma', highpass=45); s(B(26) + .012, 1693, 'glass', 0, et='cam dagilir', max_dur=1.3, highpass=160)
s(B(26.72), 168, 'whoosh', -6, 'peak', 'Kurgu yazisi', pan=.2, pitch=2); s(B(27.42), 2607, 'whoosh', -6, 'peak', 'monitor cikar', pitch=-1); s(B(27.30), 3175, 'paper', -1, et='klipler dizilir', kes=(.32, .46)); 
for i, b in enumerate((27.92, 28.08, 28.22)): s(B(b), 2001, 'click', -4, et='klip oturur', pan=(-.5, .45, -.1)[i], pitch=(0, 2, -1)[i])
for i, b in enumerate((28.5, 29, 29.5, 30, 30.5, 31)): s(B(b) - .008, 2378, 'click', 3, et='makas', kes=((.225, .10), (.385, .075), (1.755, .065), (.525, .10), (1.915, .11), (2.08, .14))[i], pan=(-.12, .12)[i % 2])
# --- b31.5 kaydirma, gercek top
s(B(31.52) + .10, 1492, 'whoosh', 1, 'peak', 'kaydirma'); [s(B(31.52) + d, 2384, 'paper', -2, et='serit', pitch=p, pan=.4 - i * .4) for i, (d, p) in enumerate(((.02, -2), (.085, 0), (.155, 2)))]
s(B(33) - .003, 2093, 'hit', 1, et='top karoya', kes=(.095, .25)); s(B(33), 2182, 'hit', -1, et='karo devrilir', kes=(.045, .32)); s(B(33) + .10, 1464, 'whoosh', -6, 'peak', 'karo ucar', pan=.6)
TOP = [(2085, .105, .20), (2077, .028, .10), (2091, .115, .16), (2085, .105, .20), (2093, .097, .14), (2077, .028, .10), (2083, .18, .30)]
for i, (a, o_, u) in enumerate(TOP): s(B(34 + i * .5) - .003, a, 'foley', (4, 5, 3, 4, 3, 5, 4)[i], et='top seker', highpass=110, kes=(o_, u), pan=-.55 + i * .18, pitch=(0, 0, -3, 1, -2, 1, -1)[i])
s(B(37) + .14, 1461, 'whoosh', -6, 'peak', 'top yukari', pan=.55, pitch=3); s(B(37.5) + .02, ('L', 26), 'pop', 6, et='CapCut belirir', pan=.45)
s(B(39.3), 2604, 'whoosh', 4, 'peak', 'dev top', pitch=-6, max_dur=2.2, pan=-.15); s(B(39.36), 2091, 'hit', 0, 'peak', et='dev top karoyu ezer', kes=(.115, .2), pitch=-7, pan=.4); s(B(38.93), 2083, 'hit', -4, et='dev top yaziyi ezer', kes=(.18, .3), pitch=-6, pan=-.4)
# --- altyazi
s(B(40.78), 1471, 'whoosh', -5, 'peak', 'yazi ayrilir', pitch=1); s(B(41.30), 1530, 'paper', -2, 'peak', 'srt paneli', pan=-.55)
for i, b in enumerate((41.5, 42, 42.5, 43)): s(B(b), ('L', 25), 'click', 6, et='altyazi kelimesi', kes=(max(temiz[-1 - i] * H / sr - .007, 0), .085), pan=-.12 + i * .08)
s(B(43.22), 1530, 'paper', -1, 'peak', 'dil listesi', pan=.6, pitch=2)
for i, b in enumerate((44, 44.5, 45, 45.5, 45.75, 46, 46.25, 46.5, 46.75)): s(B(b) - .006, (2384, 2002)[i % 2] if i < 4 else (2002, 1994)[i % 2], 'paper', 5 if i < 4 else 4, et='dil', kes=((.02, .2), (.183, .13))[i % 2] if i < 4 else ((.183, .13), (.445, .13))[i % 2], pitch=i // 2, pan=(-.15, .15)[i % 2], highpass=500)
# --- kapak
s(B(47.12), 2584, 'chime', -4, 'peak', 'isik sizar', fade_in=.5, max_dur=3); s(B(47.55), 1436, 'camera', -5, et='netleme', kes=(.13, .075)); s(B(47.80), 1436, 'camera', -5, et='netleme', kes=(.64, .075)); s(B(48) - .012, 1434, 'camera', 4, et='deklansor', kes=(.018, .24)); s(B(48), 1430, 'camera', -2, et='deklansor govde', kes=(.11, .3))
s(B(48.42), 2358, 'pop', -1, et='Canva belirir', pan=-.4, pitch=-1); s(B(48.90), 1465, 'whoosh', -1, 'end', 'TEK iner', max_dur=1.9)
s(B(49), 563, 'hit', 2, 'peak', 'TEK', max_dur=.9, fade_out=.4); s(B(49) - .002, 2182, 'hit', -2, et='TEK tahta', kes=(.045, .3), pan=-.2); s(B(49.5), 563, 'hit', 1, 'peak', 'UYGULAMA', max_dur=.9, fade_out=.4, pitch=2); s(B(49.5) - .002, 2498, 'hit', -4, et='UYGULAMA govde', kes=(.135, .35), highpass=90)
[s(B(49.62) + .02 + i * .09, a, 'pop', -3, et='uygulama simgeleri', kes=ks, pitch=1 + i, pan=.1) for i, (a, ks) in enumerate(((2925, (.045, .11)), (1124, (.1, .09))))]; s(B(49.88), 871, 'chime', -8, et='Claude karosu', pan=.6, pitch=1)
[s(B(b) + .005, 2369, 'paper', 3, et='carpi', kes=(o_, .15), pan=.12) for b, o_ in ((49.98, .02), (50.12, .36))]
s(B(50.98), 2609, 'whoosh', 1, 'peak', 'katmanlar ayrilir', max_dur=1.0, fade_out=.4); [s(B(50.88) + .05 + i * .075, 2568, 'click', -4, et='katman etiketi', pitch=4 - i * 2, pan=.6 - i * .5) for i in range(3)]
s(B(51.97), 2608, 'whoosh', -1, 'end', 'katmanlar toplanir'); s(B(52), 2858, 'hit', 0, et='kilitlenir', kes=(.21, .3)); s(B(52), 773, 'hit', -3, et='kilit govde', max_dur=.7, fade_out=.4)
s(B(52.62), 2607, 'whoosh', -4, 'peak', 'kapaklar gelir', pitch=-2); [s(B(52.45) + i * .078, a, 'paper', 1, et='kapak dizilir', kes=ks, pan=(-.6, .5, -.15, .7)[i], pitch=(0, 2, -1, 1)[i], highpass=400) for i, (a, ks) in enumerate(((1994, (.005, .16)), (2002, (.183, .13)), (2384, (.02, .2)), (1994, (.225, .16))))]
s(B(53.55), 2857, 'click', 3, et='uzerine gelir', kes=(.09, .09)); s(B(54) - .012, 2997, 'click', 3, et='kapak tiki', kes=(.0, .24)); s(B(55.72), 1490, 'whoosh', 1, 'peak', 'T harfine dalis')
# --- kapanis
s(B(56.30), 2605, 'whoosh', -5, 'peak', 'yorunge acilir', pitch=-2); s(B(59.72), 1493, 'whoosh', 0, 'peak', 'girdap', max_dur=2.2); s(B(59.80), 790, 'riser', 2, 'end', 'son gerilim')
for i, b in enumerate((57, 57.5, 58, 58.25, 58.5, 58.75, 59, 59.125, 59.25, 59.375, 59.5, 59.625, 59.75)): s(B(b), (2925, 2364, 1124)[i % 3], 'pop', -4 + i * .28, et='simge emilir', kes=((.045, .1), (.0, .12), (.1, .09))[i % 3], pitch=round(-4 + i * .8), pan=(-.35, .35)[i % 2] * (1 - i / 13))
s(B(60), ('L', 21), 'hit', 2, 'peak', 'SON VURUS', fade_out=1.0, max_dur=2.6); s(B(60) + .01, 939, 'chime', -3, et='cin', max_dur=2.2, fade_out=1.2); s(B(60) + .05, 870, 'chime', -6, et='parilti', max_dur=1.7, fade_out=.8)
s(B(61.82), 1471, 'whoosh', -6, 'peak', 'Bu video dahil.', pan=.2)
[s(B(61.82) + i * .072, a, 'paper', -4, et='kare dizilir', kes=ks, pan=-.6 + i * .4, pitch=(0, 2, 1, 3)[i], highpass=400) for i, (a, ks) in enumerate(((2384, (.02, .2)), (1994, (.225, .16)), (2002, (.183, .13)), (1994, (.675, .16))))]
C.sort(key=lambda c: c['t']); vid = os.path.abspath('../cikti/' + (sys.argv[1] if len(sys.argv) > 1 else 'taslak.mp4')).replace('\\', '/'); muz = os.path.abspath('../kaynak/muzik.wav').replace('\\', '/')
json.dump(dict(video=vid, base_audio=[dict(file=muz, keep_level=True, gain_db=-4.5)], cues=C), open('../kaynak/ses/liste.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(len(C), 'ses')
