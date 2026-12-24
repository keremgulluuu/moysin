# Her an hareket

Doğada hiçbir şey tam durmaz. Donmuş kare, video duraklamış gibi görünür. Yan yana iki kare hiçbir zaman aynı olmamalı.

## Filmin ölçüleri
| Ölçü | Değer |
|---|---|
| Yeni hareketin başladığı ayrı an | 1.763 (saniyede ortalama 59) |
| İki başlangıç arası | ortanca 7 ms, yüzde 90'ı 26 ms'nin altında |
| Hiç yeni hareket başlamayan en uzun an | 0,59 sn (25,66'da, son zoomdan önce); o sırada süren hareketler devam eder |
| Aynı anda süren hareket | ortalama 117, ortanca 49, en çok 682 (28,69 sn) |
| Bir öncekiyle aynı kare | 0 / 1.800 |

"Her salise bir hareket" ortalamada tam olarak bu: 60 fps'de her kareye yaklaşık bir yeni başlangıç düşer. Hepsi göze sokulmaz, çoğu titreme, yerleşme ve arka plan hareketidir.

## Ekranı durdurmayan yedi katman
1. **Üst üste binen eğriler.** Bir hareketin yerleşmesi bitmeden sıradaki başlar.
2. **El titremesi.** 362 katman üç sinüslü titreme taşır: kamera 2-4 px ve 0,06-0,14°, simge 2-3 px ve 0,4-0,5°, pencere 2,4 px ve 0,1°, harf 0,7-1,6 px ve 0,1-0,35°. Her katmanın fazı ayrıdır.
3. **Ağır kamera.** Durağan sahnede bile 1,00'dan 1,055'e süren yaklaşma, birkaç derecelik yavaş dönüş.
4. **Zemin titreşimi.** Zemin parlaklığı 6,5 ve 10,7 Hz iki sinüsle binde 3-6 oynar; ışık lekeleri saniyede 18-32 px kayar.
5. **Havadaki toz.** Sahne başına 18-46 parçacık, farklı derinlikte, saniyede 10-50 px süzülür. Yakındaki ve uzaktaki bulanıktır.
6. **Akan dokular.** Dil duvarının satırları ters yönlere, saniyede 52-80 px akar. Zemindeki sembol saniyede 7-14 derece döner.
7. **Canlı görüntü.** Pencere ve ekranların içinde mümkünse gerçek video oynar, ekran görüntüsü durmaz.

## Dozu
- Titreme fark ediliyorsa fazladır. Küçük yazıda en küçük değeri kullan.
- Sessiz ve duygusal yerde ana hareketi azalt, titremeyi ve ağır kamerayı bırak.
- Aynı sahnedeki her şeye aynı titremeyi verme. Hepsi birlikte sallanırsa yalnız kamera sallanmış gibi olur.

## Ölçme
`python kod/olc_hareket.py video.mp4` donan kareyi, tek karelik sıçramayı ve istenmeyen parlamayı bulur. Donan kare listesi boş olmalı; sıçramalar yalnızca bilerek yapılan vuruşlarda çıkmalı.
