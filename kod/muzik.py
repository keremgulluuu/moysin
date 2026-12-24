# Muzigi filmin olculerine gore yeniden kurgular (Deep Urban, Eugenio Mininni, Mixkit). Cikti: kaynak/muzik.wav, muzik.npy
import sys, numpy as np, soundfile as sf, librosa, numba as nb
from scipy.signal import fftconvolve, butter, sosfilt
SR, V, D0, OL = 48000, 60 / 128, 1.932, 240 / 124; B = lambda b: int(round(b * V * SR)); HIZ = OL / (4 * V)
def olcu(y, k): return int(round((D0 + k * OL) / HIZ * SR))
@nb.njit(cache=True)
def svf(x, fc, q, tur):                                   # zamanla degisen suzgec (0: alcak gecir, 1: yuksek gecir)
    o = np.empty_like(x)
    for c in range(x.shape[1]):
        a = b = 0.
        for i in range(x.shape[0]):
            g = np.tan(np.pi * min(fc[i], 21000.) / 48000.); k = 1. / q; h = 1. / (1. + g * (g + k)); v3 = x[i, c] - b; v1 = h * (a + g * v3); v2 = b + g * v1; a = 2 * v1 - a; b = 2 * v2 - b; o[i, c] = v2 if tur == 0 else x[i, c] - k * v1 - v2
    return o
def egri(n, P):                                           # [(ornek, deger)] logaritmik ara deger
    p = np.array(P, 'f8'); return np.exp(np.interp(np.arange(n), p[:, 0], np.log(p[:, 1])))
if __name__ == '__main__':
    y, sr = librosa.load(sys.argv[1], sr=None, mono=False); y = np.stack([librosa.resample(c, orig_sr=sr * HIZ, target_sr=SR, res_type='soxr_hq') for c in y], 1); N = int(30 * SR); o = np.zeros((N + SR, 2)); X = int(.012 * SR); ONCE = int(.004 * SR)
    # (filmde bas, son, sarkida olcu, kazanc dB)
    for a, b, k, db in ((0, 4, 6, 0.), (4, 16, 7, 0.), (16, 24, 57, 0.), (24, 40, 83, 0.), (40, 56, 119, 0.), (56, 60, 123, 1.)):
        n = B(b) - B(a); s = olcu(y, k) - ONCE; p = y[s:s + n + X].copy() * 10 ** (db / 20); w = np.ones(len(p)); w[:X] = np.sin(np.linspace(0, np.pi / 2, X)); w[-X:] = np.cos(np.linspace(0, np.pi / 2, X)); t = max(B(a) - ONCE, 0); q = p * w[:, None] if B(a) > 0 else p * np.r_[np.linspace(0, 1, 200), w[200:]][:, None]; o[t:t + len(q)] += q
    r = np.random.default_rng(1); T = np.arange(int(2.6 * SR)) / SR; ir = np.stack([r.normal(0, 1, len(T)) * np.exp(-T * 2.6) for _ in (0, 1)], 1); ir = sosfilt(butter(2, [180, 5200], 'band', fs=SR, output='sos'), ir, axis=0); ir[:int(.012 * SR)] *= np.linspace(0, 1, int(.012 * SR))[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
    yan = lambda p: np.stack([fftconvolve(p[:, c], ir[:, c]) for c in (0, 1)], 1)
    # b14-b16 gerilim: alt frekans cekilir. b16 hepsi durur, yalniz yankisi kalir
    a, b = B(13.6), B(16); o[a:b] = svf(o[a:b], egri(b - a, [(0, 25), (b - a, 420)]), .8, 1); son = o[B(15.5):B(16)].copy(); son *= np.linspace(0, 1, len(son))[:, None]
    # b16-b24: kapali kapi arkasindan; yavas yavas acilir, vurustan once nefes
    a, b = B(16), B(24); m = svf(o[a:b], egri(b - a, [(0, 260), (B(3), 340), (B(5.5), 900), (B(7.7), 7000), (b - a, 9000)]), .75, 0); n = len(m); kz = np.interp(np.arange(n), [0, B(.25), B(.9), B(3), B(6), B(7.72), B(7.80), n], [0, 0, .50, .56, .74, .95, 0, 0]); o[a:b] = m * kz[:, None]
    e = yan(son) * .22; o[a:a + min(len(e), b - a)] += e[:b - a] * np.linspace(1, 0, min(len(e), b - a))[:, None]
    # b47.5-b49: deklansor icin tam durus; yalniz yankisi kalir, "TEK" vurusunda geri doner
    a, b = B(47.5), B(49) - ONCE; son = o[B(47):a].copy() * np.linspace(0, 1, a - B(47))[:, None]; o[a:b] = 0; o[a:a + 240] = 0; e = yan(son) * .20; L = min(len(e), b - a); o[a:a + L] += e[:L] * np.interp(np.arange(L), [0, L * .75, L], [1, .5, 0])[:, None]
    # b56-b60: bas cekilir, gerilim; b60 son vurus ve uzun yanki
    a, b = B(56), B(60); o[a:b] = svf(o[a:b], egri(b - a, [(0, 2500), (B(2), 5000), (B(3.6), 16000), (b - a, 18000)]), .7, 0); o[B(59.8):B(60)] *= np.linspace(1, 0, B(60) - B(59.8))[:, None] ** 2; o[B(60):] = 0
    s = olcu(y, 115) - ONCE; h = y[s:s + B(1.0)].copy(); h[:96] *= np.linspace(0, 1, 96)[:, None]; h *= np.interp(np.arange(len(h)), [0, B(.55), len(h)], [1, .8, 0])[:, None]; t = B(60) - ONCE; o[t:t + len(h)] += h; e = yan(h) * .34; e *= np.interp(np.arange(len(e)), [0, B(2.6), B(3.95)], [1, .8, 0])[:, None]; L = min(len(e), len(o) - t); o[t:t + L] += e[:L]
    o = o[:N]; o[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]; o *= .89 / np.abs(o).max(); sf.write('../kaynak/muzik.wav', o.astype('f4'), SR, subtype='FLOAT'); np.save('../kaynak/muzik.npy', o.mean(1).astype('f4'))
    # dogrulama: bas vuruslari filmin vuruslarina oturuyor mu
    z = sosfilt(butter(4, 140, 'low', fs=SR, output='sos'), o.mean(1)); 
    for b in (4, 8, 12, 24, 28, 36, 40, 44, 52, 60):
        w = np.abs(z[B(b) - 4800:B(b) + 7200]); w = np.convolve(w, np.ones(240) / 240, 'same'); q = np.diff(w); print(f'b{b}: bas girisi {(np.argmax(q) - 4800) / 48:+.0f} ms', end=' | ')
    print(); db = lambda v: 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-9); print('vurus vurus RMS:', *(f'{b}:{db(o[B(b):B(b + 2)]):.0f}' for b in range(0, 64, 2)))
