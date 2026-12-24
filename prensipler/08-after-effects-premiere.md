# After Effects, Premiere ve CSS karşılığı

Filmin eğrileri üstel fonksiyondur. Aşağıdaki değerler onlara en yakın bezier karşılıklarıdır; en büyük sapma sütunda yazar.

| Eğri | CSS / bezier | AE ilk anahtar kare (çıkış) | AE ikinci anahtar kare (giriş) | Sapma |
|---|---|---|---|---|
| `gir` | 0.16, 0.95, 0.34, 1 | etki %16, hız ortalamanın 5,9 katı | etki %66, hız 0 | %0,5 |
| `gir-` | 0.13, 0.53, 0.29, 1 | etki %13, 4,1 kat | etki %71, hız 0 | %0,7 |
| `gir+` | 0.15, 0.86, 0, 1 | etki %15, 5,7 kat | etki %100, hız 0 | %5 |
| `cik` | 0.64, 0.01, 0.84, 0.02 | etki %64, hız 0 | etki %16, 6,1 kat | %0,2 |
| `cik-` | 0.52, 0.04, 0.80, 0.15 | etki %52, hız 0'a yakın | etki %20, 4,3 kat | %0,3 |
| `cik+` | 0.84, 0, 0.87, 0 | etki %84, hız 0 | etki %13, 7,7 kat | %1,5 |
| `ara` | 0.87, 0, 0.13, 1 | etki %87, hız 0 | etki %87, hız 0 | %3 |
| `ara-` | 0.71, 0, 0.29, 0.99 | etki %71, hız 0 | etki %71, hız 0 | %0,7 |
| `ara+` | 0.95, 0, 0.05, 1 | etki %95, hız 0 | etki %95, hız 0 | %6 |
| `yum` | 0.33, 0, 0.67, 1 | Easy Ease | Easy Ease | 0 |
| `at` | 0.33, 0.67, 0.67, 1 | etki %33, 2 kat | etki %33, hız 0 | 0 |
| `yer` | 0.33, 0, 0.67, 0.33 | etki %33, hız 0 | etki %33, 1 kat | 0 |

"Ortalama hız" = toplam mesafe / süre. Örnek: 0,8 sn'de 400 px giden `gir` için ortalama 500 px/sn, ilk anahtar karede hız 2.950 px/sn olur.

## Premiere
- Hareketi Motion yerine **Transform** efektiyle ver. "Use Composition's Shutter Angle" kapalı, Shutter Angle 360.
- Her giriş, çıkış ve ara hareketi **ayrı bir Transform** olsun; böylece üst üste binebilir.
- Ölçek 0 yerine 1'den başlasın.
- Bütün sahneye zoom için ayar katmanı kullan: Anchor Point'i hedefe getir, aynı değeri Position'a yaz, yalnız Scale'i oynat.
- Jöle: Uniform Scale'i kapat, yükseklik anahtar karelerini genişliğinkinden 2 kare sonraya koy.
- Sevdiğin hareketi preset yap: girişte "Anchor to In Point", çıkışta "Anchor to Out Point".

## After Effects
- Kompozisyon ayarı: 30 fps'de Shutter Angle 360, Phase -180. Filmdeki bulanıklık için 60 fps'de Shutter Angle 720, Phase -360. Samples Per Frame 32 ve üstü.
- Her yeni hareket için katmanı bir Null'a bağla. Null zinciri, üst üste binen Transform'ların karşılığıdır.
- Harf harf hareket: Text Animator, Based On: Characters. Uçuşa geçen harfler için 3B gerekiyorsa Per-character 3D aç.

Hazır ifadeler [kod/ae-ifadeler.js](../kod/ae-ifadeler.js) içinde: harflerin sağa sola sallanması, jöle, sönen sarsıntı ve üç eğri. Formüllerin sonucu filmin motoruyla karşılaştırıldı; After Effects içinde denenmedi.
