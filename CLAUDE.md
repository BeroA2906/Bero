# Proje Talimatları

## find-skills skill'i (her sohbette)

`.claude/skills/find-skills` skill'i bu repoda kurulu. Her sohbette:

- Kullanıcı bir görev istediğinde veya "X'i nasıl yaparım", "X için skill var mı" gibi bir şey sorduğunda, önce `find-skills` skill'ini kullanarak (`npx skills find <arama>`) işe yarayacak hazır bir skill olup olmadığına bak.
- Uygun bir skill bulursan kullanıcıya adını, ne yaptığını, kurulum sayısını ve kurulum komutunu göster; kurmadan önce onay al.
- Uygun skill yoksa görevi doğrudan yap.

## Yazılım ekibi (ajanlar)

Bu repoda bir yazılım ajan ekibi kurulu:

- `/ekip <görev>`: Yönetici. İşi aşağıdaki ajanlara dağıtır ve sonucu raporlar (`.claude/skills/ekip`).
- `planlayici`: Plan çıkarır, kod yazmaz.
- `gelistirici`: Kodu yazar.
- `testci`: Test yazar ve çalıştırır.
- `inceleyici`: Değişiklikleri inceler, kod yazmaz.

Ajan tanımları `.claude/agents/` altında. Kullanıcı birden fazla adımlı bir yazılım işi verdiğinde `/ekip` iş akışını kullanmayı öner.

## Ajan Evi (kontrol merkezi)

Instagram yönetimi için ajanların masalarını ve sohbeti gösteren sayfa: `ajan-evi/index.html`, yayınlanmış hali https://claude.ai/artifact/Eaj95vJyP3JeTDh8vx8H9n (artifact slug: 6dfc50f9-ef32-4f4a-abc1-5d44212e4fa5). Proje panosundaki işler sayfanın veritabanında `projects/<id>` belgelerinde tutulur (alanlar: title, desk, col = todo/doing/done, at). Masalar (7, her biri kendi odasında, bir de toplantı odası): patron (kullanıcının kendisi, sohbet masası değil), asistan (Patron asistanı: varsayılan sohbet masası; her şeyi özetler, patronun isteğini genel müdüre aktarır, patron yokken ofisten sorumludur ama paylaşım onayı ve geri alınamaz kararları patrona bırakır), yonetici (Genel müdür), planlayici, instagram (hesap rakamları), instagram2 (Metricool’da planlanan paylaşımları takip eder, geciken ya da hata veren paylaşımı sohbete uyarı olarak yazar), gelistirici.

- `instagram-masasi`: @market_boru_profil_ltd hesabını Metricool (marka id 8693392) ile izler.
- Sohbet paneli: Ajan Evi'ndeki canlı sohbetin mesajları sayfanın veritabanında `sohbet/<id>` belgelerinde durur (alanlar: role = user/assistant/event, text, desk, at). Eski komutlar `komutlar/<id>` altında. Kullanıcı "sohbetteki isteklere bak" derse bunları oku; kod veya site gerektiren istekleri ilgili ajanla (`/ekip` ya da masa ajanı) yap ve panodaki işi güncelle.

- Kod işleri: Ajan Evi sohbetinde kod ya da video istenirse sayfa `kod_yaz` ile yeni bir bulut Claude Code oturumu açan tek seferlik görev kurar. O oturum işi doğrudan Ajan Evi artifact'ında yapar (sayfayı düzenleyip yayınlar ya da `videos/` altına dosya yükler) ve sonucu `sohbet/<id>` belgesine yazar; bu oturumlar repoya push edemeyebilir, bu yüzden artifact'taki index.html repodakinden yeni olabilir: değiştirmeden önce read_artifact ile kontrol et. HeyGen kullanılmıyor.
- Arka plan: masaya verilen her iş için sayfa 15 dk sonrasına yedek bir görev kurar; sayfa işi bitirirse görevi siler, kapandıysa yeni bir bulut oturumu işi bitirip sonucu `projects/<id>` ve `sohbet/` belgelerine yazar.
- Video → Instagram: sohbete `video` alanlı bir mesaj gelince sayfa patrona onay kartı açar (açıklama taslağı, ilk boş gün 13:00, düzenlenebilir). Patron onaylayınca video Google Drive klasörüne (1uyBkgXJVW0UHtZoO40ma5sQQ-wVen99z) yüklenir, bağlantıyla paylaşılır ve Metricool'a REEL olarak planlanır. Onaysız hiçbir şey planlanmaz.

## Market Boru paneli (ön muhasebe)

Satış, alış, kasa/banka, cari, stok ve raporlar için panel: `panel/index.html`, yayınlanmış hali https://claude.ai/artifact/XCnwTEsqmAiqLDUm4rozfv (slug: f497a6ee-de32-460a-aec8-260c72850a75). Veritabanı koleksiyonları: `cariler`, `urunler` (stok = acilis + onaylı alış − onaylı satış, sayfada hesaplanır), `belgeler` (tur satis/alis, durum taslak/onayli/iptal, kalemler), `hareketler` (tahsilat/odeme/masraf/virman), `hesaplar`, `ayarlar/sirket`, `ajan` (ajan sohbeti; role user/assistant/event/card). Projeler ve teklifler: `projeler` (ad, cari/musteri, ilce, tur, asama = firsat/teklif/kazanildi/sevkiyat/tamam/kaybedildi, tahmini, sonTakip, ihtiyac, notlar) ve `teklifler` (no T-YYYY-NNNN, cari, proje, kalemler, iskonto, durum taslak/gonderildi/kabul/red, gonderim, takip, satis). Teklif PDF'i sayfada html2canvas + jsPDF ile üretilip `downloads` ile indirilir; e-Fatura XML/PDF/ZIP ve fotoğraf "Fatura yükle" ile okunur. Ajanlar (asistan, teklif, satis, muhasebe, stok, gelistirici) muhasebe kaydı yapan işlemleri yalnızca onay kartıyla yapar; Teklif ajanı proje ve taslak teklifi doğrudan kaydeder (müşteriye göndermez) ve her gün ilk açılışta takip listesini sohbete yazar. Geliştirici ajanı `kod_yaz` ile paneli düzenleyen bulut oturumu açar; artifact'taki index.html repodakinden yeni olabilir, değiştirmeden önce read_artifact ile kontrol et.

- Proje avcısı: her sabah 05:38 (İstanbul) çalışan zamanlanmış görev `trig_018VtLSvD4k1cmAyzVs9takU` yeni bir bulut oturumu açar; İzmir'deki (öncelik Bornova) inşaat projelerini, ihaleleri ve fabrika yatırımlarını internette arayıp `projeler/<id>` olarak ekler (`oto:true`, `buyuk` = yüksek katlı bina, AVM, hastane gibi büyük iş, `mekFirma`/`mekTel`/`mekMail` = mekanik tesisat firması ve kurumsal iletişimi, `tel`/`mail`/`yetkili` = işveren/yüklenici kurumsal iletişimi (görev her fırsatta bunları arar, boş kalanları her gün yeniden dener), `kaynak`, `kaynakAd`, aşama `firsat`), özetini `ajan/` altına teklif masasına yazar ve `ayarlar/tarama {trig, son, bulunan}` belgesini günceller. Paneldeki "Şimdi tara" düğmesi aynı görevi `fire_trigger` ile hemen çalıştırır.
- Netsis stoğu: Ürünler → "Netsis stoğunu güncelle" Netsis stok bakiye raporunu (Excel/CSV ya da yapıştırma) okur, stok kodu ya da ada göre eşleştirir ve farkı ürünün `acilis` değerine ekleyerek stoğu Netsis'e eşitler; her eşitleme `urunler.sayim` geçmişine, son durum `ayarlar/netsis {son, satir, degisen}` belgesine yazılır. Dosyada olmayan ürünlere dokunulmaz.
- Müşteriye ayrılan mal: `urunler.ayrilan = [{cari, miktar, durum, ref, not}]`; durum `siparis` (sipariş alındı, fatura yok) ve `ayrildi` (satma) serbest stoktan düşer, `fatura` (faturası kesildi, depoda teslim bekliyor) stokta zaten düşülmüştür. Panel serbest stoğu gösterir, teklif uyarıları serbest stoğa bakar.
- E-posta kuralı (patronun açık talimatı): Patron izin vermeden hiçbir ajan, zamanlanmış görev ya da oturum kimseye e-posta, mesaj ya da teklif göndermez; firmalarla iletişime geçmez. Paneldeki e-posta adresleri yalnızca bilgi içindir.
- Proje fotoğrafları ve fizibilite: kart kapağı sırası: patronun yüklediği `projeler.foto [{id (asset), tur, ...}]`, sonra 3B "Temsili taslak" (`panel/proje/<projeId>.jpg`, artifact'ta da aynı yolda), sonra ilçe fotoğrafları. `panel/foto.json {taslak:[id], ilce:{<ilçe>:[{src,tur:"bolge",ad,yazar,lisans,kaynak,sayfa}]}}` listeyi tutar; taslağı olmayan yeni projeye sayfa aynı türden bir taslak gösterir (`pTip(p)`). Taslaklar `panel/araclar/taslak3b.py` ile Blender'da çizilir (`/opt/blender-venv/bin/python`, çalışma klasöründe `proj.json` ve `r3/`). Fizibilite puanı ve yazılı analiz sayfada `fiz(p)` ile hesaplanır (84+ öncelikli, 62+ takipte); isteğe bağlı `projeler.fiz {ozet, risk}` proje avcısından gelir. Resmî proje görseli olmayan hiçbir çizim gerçek görsel gibi gösterilmez.
