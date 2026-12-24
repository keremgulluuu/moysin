# Temel hareket

## Üç hareket
Bir öge ya ekrana girer, ya ekrandan çıkar, ya da ekranda kalıp yer değiştirir. Karmaşık görünen her animasyon bu üçünün üst üste binmiş hâlidir.

| Hareket | Ne zaman | Hız | Filmde ortanca süre |
|---|---|---|---|
| Giriş | Öge önce yoktu, sonra var | En hızlı anı ilk kare, sonra uzun iniş | 0,52 sn (`gir`), 0,72 sn (`gir-`) |
| Çıkış | Öge vardı, sonra yok | Önce belli belirsiz kıpırdar, sonra fırlar | 0,46 sn (`cik`), 0,42 sn (`cik-`) |
| Ara | Öncesinde de sonrasında da ekranda | Ortada keskin S | 0,92 sn (`ara`), 0,60 sn (`ara-`) |

Aynı ayrım yalnız konumda değil ölçekte, dönüşte, opaklıkta, bulanıklıkta ve parlaklıkta da geçerlidir. Opaklık bile düz çizgiyle açılmaz.

## Eğriler
![Eğriler](../ornekler/egriler.png)

| Ad | Yolun yarısı | Yolun yüzde 90'ı | Tepe hız (düz harekete göre) | Kullanım |
|---|---|---|---|---|
| `gir` | sürenin %11'inde | %37'sinde | 6,2 kat | Standart giriş |
| `gir-` | %16 | %52 | 4,2 kat | Opaklık, bulanıklık, savrulan parça |
| `cik` | %89 | %98 | 6,2 kat | Standart çıkış |
| `cik-` | %84 | %98 | 4,2 kat | Düşen ağır yazı, küçülerek yok olma |
| `cik+` | %92 | %99 | 9 kat | Ekranı dolduran zoom |
| `ara` | %50 | %63 | 6,2 kat | Standart yer değiştirme |
| `ara-` | %50 | %70 | 3,9 kat | Yumuşak yer değiştirme |
| `yum` | %50 | %80 | 1,5 kat | Ağır kamera, dalga |
| `yay` | %6 | %10 | %21 aşar | Jöleli belirme |
| `yay+` | %5 | %8 | %38 aşar | Çarpma sonrası titreşim |
| `at`, `yer` | | | 2 kat | Yukarı atılma ve düşme |

Girişte sürenin ilk üçte birinde yolun yüzde 90'ı biter. Geri kalan üçte iki yalnızca yerleşmedir ve akıcılık hissi oradan gelir.

## Uzun ve keskin
- Anahtar kareleri birbirinden uzaklaştır, eğriyi keskinleştir. Tepe an aynı yerde kaldığı için zamanlama değişmez, ama öge daha uzun süre kıpırdar.
- Hareketin başladığı ve bittiği kareyi gösterebiliyorsan yeterince uzun değildir.
- Fazla sertleşirse eğriyi yumuşatma, önce süreyi uzat.

## Üst üste bindirme
- Her hareket ayrı bir katman gibi toplanır. Yeni hareket öncekinin anahtar karelerine dokunmaz.
- Filmde 3.277 katman ve 6.038 hareket var. Bir katmanda ortanca 4, bir harfte en çok 15 hareket üst üste biner.
- Yerleşen öge aynı anda bir sonraki hareketine başlar. Örnek: Premiere penceresi b4'te girer, inişi sürerken b6'da ağır dönüşe geçer, b8'de geriye itilir.
- Konum, ölçek ve dönüş toplanır ya da çarpılır; biri ötekini kesmez.

## Tek özellikle yetinme
Pencere yalnızca kaymaz: 2.250 pikselden gelirken 34 derece yandan döner, 3 derece yatar ve gelince bir öncekini derine iter. En az iki özellik birlikte hareket eder, aynı anda başlamaları gerekmez.

## Hareket bulanıklığı
- Bulanıklık hep açık ve 360 derecedir. Filmde pozlama **1/30 saniye**; 30 fps'de 360, 60 fps'de 720 dereceye denk gelir. 60 fps'de 360 kullanırsan filmdekinin yarısı kadar bulanıklık olur.
- Kare başına en az 20, en çok 80 ara an toplanır. Hızlı şey daha çok örnek ister, yoksa ikiz görüntü oluşur.
- Toplama doğrusal ışıkta yapılır (gamma 2,2 açılıp sonra kapatılır). Parlak şeyler böylece gerçek kameradaki gibi iz bırakır.
- Sert kesmenin iki yanı birbirine bulaşmaz: pozlama aralığı kesmede kırpılır.

## Zoom tam hedefe
- Çapa noktasını hedefin üstüne koy, ölçeği oradan büyüt. Konumla ölçeği ayrı ayrı eşlemeye çalışma, yol eğrilir.
- Hedef ekranın kenarındaysa aynı süre ve eğriyle ortaya da taşı.
- Ağır yaklaşma 1,00'dan 1,055-1,13'e, 2,6-5 saniyede, `yum` ile.

## Jöleli belirme
- Ölçek %1'den başlar, `yay` eğrisi, 0,45-0,75 sn.
- En önce, boy 35 ms sonra açılır. Kayıklık jöle hissini verir.
- Yanına küçük bir dönüş ekle: simgeler 200-260 derece dönerek belirir.

## Çarpma ve ağırlık
- **Ezilme:** çarpmadan 35 ms önce başlar, çarpmadan 20 ms sonra en ezik hâldedir, 0,36-0,55 sn'de titreyerek düzelir. Boy %10-27 kısalırken en, kısalmanın 0,7'si kadar genişler.
- **Sarsıntı:** 5-24 piksel, 0,3-0,6 sn, 12-18 Hz, sona doğru söner. 0,15-0,8 derece dönüş de taşır.
- **Vuruş zıplaması:** 1 karede %5-8,5 büyür, 0,2-0,5 sn'de iner.
- **Halka:** 0,4-0,85 sn, içten dışa. Büyük vuruşta 35-40 ms arayla iki üç halka.
- **Parçacık:** 9-130 adet, 0,5-1,25 sn, döner, küçülür, bir kısmı yer çekimiyle düşer.
- **Işık:** beyaz parlama 0,08-0,28 sn. Büyük vuruşta renk kanalları 0,25-0,5 sn hafifçe ayrılır.

## Fizik
Sıçrayan ya da düşen şeye giriş eğrisi verme. Yatayda sabit hızla gider, dikeyde `at` ile yükselir, `yer` ile düşer. Tepe noktasına göre sürenin payı karekökle bölünür; kod: `yay_` işlevi, `kod/sahne2.py`.
