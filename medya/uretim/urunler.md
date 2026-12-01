# Noyansis ürün bilgi kartları (senaryo motorunun kaynağı)

Kaynak: kullanıcının 1 Kasım 2026'da gönderdiği canlı noyansis.com, fonrunch.com, Google Play ve uygulama ekran görüntüleri.
Kural: Videoda ve açıklamada yalnız bu dosyadaki bilgiler kullanılır. Burada olmayan özellik, rakam, fiyat yazılmaz.
Ekranlar: `ekranlar/<klasör>/`. Renkler: `ekranlar/<klasör>/renkler.json`. Simge: `ekranlar/<klasör>/simge.png`.

Noyansis: İzmir merkezli bağımsız yazılım stüdyosu. Windows için kurumsal arşiv ve arama yazılımları; Android için finans, vade takibi, sesli çeviri, seyahat ve yaratıcı ses üretimi uygulamaları. Destek: destek@noyansis.com. Web: noyansis.com.

## Fonrunch (klasör: fonrunch)
- Kategori: Portföy koçu / finans. Google Play: https://play.google.com/store/apps/details?id=com.derdihan.portfoykocu (ücretsiz; reklam ve uygulama içi satın alma içerir). Web: fonrunch.com.
- Tek cümle: Hisse senedi, TEFAS fonları, altın, döviz ve kripto varlıklarını tek tabloda toplayıp riskini hesaplayan akıllı portföy koçu.
- Özellikler: otomatik risk ve varlık yoğunlaşma skoru; BIST 100, TEFAS ve TCMB piyasa radarı; banka şifresi istemez, veriler cihazda kalır; stres testleri ve 30 günlük değerleme; Varlıklarım & bütçem (Varlıklar, Gelir–Gider, Ödeme Planı); AI Koç; uygulama arka planı Beyaz / Gece mavisi / Siyah / Mor; web ile eşitleme.
- Premium (Portföy Zekâ Laboratuvarı): yoğunlaşma matematiği (HHI, etkin pozisyon), veri güveni ve kapsama, varlık sınıfı ve kur hassasiyeti, kişisel yoğunlaşma sınırı, stres laboratuvarı ve kayıp bütçesi, Monte Carlo hedef simülatörü, borsalar arası kıyas, tarihsel değerleme. Premium önizlemede analiz yapısı açık, sayısal sonuçlar kilitli.
- Konumlandırma (fonrunch.com): piyasa terminali değil, aracı kurum değil, tahmin makinesi değil; kişisel finansal teşhis ürünü. "Rapor, rakamı değil anlamını gösterir."
- Zorunlu uyarı: "Bilgilendirme amaçlıdır, yatırım tavsiyesi değildir." Piyasa verisi görünen ekranlarda: "Piyasa verileri gösterge niteliğindedir, gecikmeli olabilir."
- Öne çıkarılmaz: "Satış yakında" olan Portföy Check-Up ve Kişisel Senaryo Paketi.

## DİLLİ (klasör: dilli)
- Kategori: Sesli çeviri. Google Play: https://play.google.com/store/apps/details?id=com.dilli.mobile (uygulama içi satın alma; fiyat ve koşullar Play'de).
- Tek cümle: Akıcı karşılıklı diyaloglar için bas-konuş sesli tercüman. "Konuş. Dilli çevirsin."
- Özellikler: bas-konuş ile anlık çift yönlü sesli çeviri; "İki kişi, iki dil": konuşacak kişi kendi düğmesini basılı tutar, konuşur, bırakır, Dilli çevirip karşı tarafa sesli okur; internetsiz çeviri paketleri; ses cihazda işlenir, sunuculara gitmez (Google ML Kit); sıfır analiz ve takip; kulaklık ve Bluetooth ile ses aktarımı; çeviri sesi Varsayılan / Kadın / Erkek; geniş dil listesi.
- Renkler: "Sen" mavi, "Karşı taraf" turuncu.

## Kolay Vize (klasör: kolay-vize)
- Kategori: Seyahat & vize. Google Play: https://play.google.com/store/apps/details?id=com.kolayvize.app
- Tek cümle: Evrak listeni hazırla, randevularını hatırla, konsolosluk bilgilerine tek yerden ulaş. (Vize sürecini planla, belgelerini takip et, güvenilir hizmetleri keşfet.)
- Özellikler: hedef ülke, seyahat amacı, pasaport türü ve tarihlerle hazırlık; evrak kontrol listesi ve hazırlık yüzdesi; seyahat tarihine geri sayım; randevu merkezi (resmî portallara hızlı erişim) ve randevu hatırlatıcısı; hatırlatıcılar; konsolosluk rehberi; seyahat hizmetlerini haritada bulma; özeti paylaşma. Schengen, ABD, İngiltere ve diğer ülkeler.
- ZORUNLU açıklama cümlesi: "Kolay Vize bağımsız bir bilgilendirme uygulamasıdır; hiçbir devlet kurumunu, konsolosluğu veya vize başvuru merkezini temsil etmez, vize onayı ya da randevu garantisi vermez." Resmî kurum logosu kullanılmaz.
- Gizlilik: ana ekranda `app_ana_maskeli.png` kullanılır (ülke/tarih satırı bulanık). Kullanıcı onay verirse `app_ana.png`.

## OpBo (klasör: opbo)
- Kategori: Video oynatıcı ve düzenleyici. Google Play: https://play.google.com/store/apps/details?id=com.derdihan.opbo (Play'deki adı: "OpBo: Metinden Sese-Video Ekle"). DURUM: 8 Kasım 2026'da kullanıcı Play linkini paylaştı; Play'de "OpBo artık herkese açık!" yazıyor. Yapay zekâ ile ses klonlama ve ücretli abonelik henüz aktif değil; videoda bunlar vaat edilmez.
- Tek cümle: Kendi sesiyle özgün ses, vokal ve müzik üretmek isteyen içerik üreticileri için yaratıcı mobil ses stüdyosu.
- Özellikler: uçak modunda internetsiz metinden sese (TTS); üretilen sesi doğrudan videoya senkronize ekleme; ses ve video cihazda işlenir, internet gerektirmez; hafif, pratik arayüz.
- Play açıklamasına göre (8 Kasım 2026): metinden ses (MP3), mikrofonla ses kaydı (M4A), sesi seçilen videoya ekleme, videoya yazı ekleme, MP4 olarak kaydetme; yeniliklerde konuşmayı yazıya çevirme ve 0.5x–2x konuşma hızı.
- Ekran: yok (yalnız simge). Gelene kadar temsili çizim + "temsili" notu.

## PİGES ONE (klasör: piges-one)
- Kategori: Windows masaüstü — kurumsal arşiv & arama. Satış ve indirme: noyansis.com (PayTR ile lisans). Windows 10/11 uyumlu.
- Tek cümle: Windows bilgisayardaki dağınık klasörleri, sektörel arşiv planlarını ve milyonlarca dosyayı saniyeler içinde tarayan, yerel çalışan masaüstü arama ve arşivleme programı.
- Özellikler: derin dosya adı ve sektörel arşiv planı taraması; salt okunur güvenli tarama (orijinal dosyalara dokunmaz); internetsiz ve yerel çalışır; PayTR ile tek tıkla lisans etkinleştirme.
- Ekran: yalnız site kartı (`web_kart.png`). Kullanıcının bilgisayarı yok; Windows arayüzü temsili çizilir + "temsili" notu. Google Play'e yönlendirilmez.

## Vadem (klasör: vadem)
- Kategori: Finans & vade. DURUM: paket com.noyansis.vadem, 1 Kasım 2026'da Google Play sayfası açılmıyor (404). Yayına alınana kadar videosu yapılmaz.
- Tek cümle: Çek, senet, kredi kartı ve kredi taksitlerini tek ekranda toplayan, şirket ve şahıs nakit akışını yöneten akıllı vade ve hatırlatma asistanı.
- Özellikler: alınan ve verilen çekler için ibraz süresi takibi; senetler için vade ve protesto süresi hatırlatıcısı; kredi kartı hesap kesim ve kredi taksit planları; firma bazlı tahsilat ve ödeme nakit akış takvimi.
- Ekran: yalnız site kartı ve simge. Gelene kadar temsili çizim + "temsili" notu.

## Noyansis ERP (klasör: noyansis-erp)
- Kaynak: kullanıcının 30 Kasım 2026'da gönderdiği uygulama ekran görüntüleri (demo şirket "Demo Yaş Meyve Sebze A.Ş."). Bu kartta yalnız ekranlarda GÖRÜNEN modüller var; ekranda olmayan özellik, fiyat, platform yazılmaz.
- Kategori: Muhasebe ve işletme yönetimi (ERP). Şirket, şube ve dönem (yıl) bazında çalışır; kullanıcı ve rol yönetimi var.
- Ekranlardaki modüller: Ana panel (bugünkü satış, bugünkü tahsilat, vadesi gelen alacak, kritik stok, açık tartım; hızlı işlemler: yeni satış faturası, tahsilat, mal kabul); Cari kartlar ve ürün/hizmet kartları; Kasa & Banka (nakit kasa, banka, POS, kredi kartı hesapları; POS valör); Krediler; Teminat mektupları; Çek-senet; Kur değerlemesi; Finans işlemleri ve raporları; İrsaliye; Fatura; e-Belge (e-Fatura / e-Arşiv, gelen e-fatura, kontör); Mali Müşavir Modülü (TDHP hesap planı, onay bekleyen 6xx/7xx gider hesabı talepleri, kod düzeni, eski kartları muhasebe hesabına toplu eşleme, açılış/mahsup/tahsil/tediye/kapanış fişleri, yevmiye, muavin, mizan, dönem kilidi); Hal ve Müstahsil (hal kayıtları, müstahsil faturası); Mal kabul ve kantar (araç kartları: plaka, dorse, şoför, sabit dara; kantar fişleri: 1. ve 2. tartım, kalite, kabul/red; kantar raporları: tartım defteri, fire, gün sonu); Yönetim (çevrimdışı çalışma: bağlantı yokken kayıt, otomatik eşitleme ve cihaz onayı; yönetici kontrol paneli; kullanıcı ve organizasyon; genel ayarlar); ekran, cari ve stok arama; menüde yıldızla favori.
- Öne çıkan kitle (ekranlardan): muhasebe büroları / mali müşavirler ve hal, yaş meyve-sebze, kantarlı mal kabul yapan işletmeler.
- Ekranlar: ekranlar/noyansis-erp/web_*.png (masaüstü/geniş ekran). Telefon çerçevesi yerine dizüstü/ekran çerçevesi kullanılır (sahneler_erp_ornek.py). Ekranlardaki demo IBAN ve tutarlar demodur; yakın planda öne çıkarılmaz.
- Kullanıcının gönderdiği iki "NOYANSIS ERP" afişi (dizüstü maketli, üretilmiş görsel) videoda KULLANILMAZ; yalnız gerçek ekran görüntüleri kullanılır.
- SİTE VE KAMPANYA (kaynak: canlı www.noyansis.com, 1 Aralık 2026 yeni görünüm; kullanıcının telefon ekran görüntüleri ekranlar/noyansis-erp/kaynak_site_*.jpg yalnız arşiv, videoda KULLANILMAZ):
  - Konum: "İşletmenizin bütün süreçleri, tek merkezde." "Muhasebe programından daha fazlası. Ticari yönetim, finans, stok ve işletme süreçleri için bütünleşik bir platform." Bulut hizmetiyle çalışır. Durum: ERKEN ERİŞİM / pilot sürüm ("Modüller pilot testleri tamamlandıkça satışa açılır."). CTA: "Erken erişime katıl" → noyansis.com (form: noyansis.com/on-muhasebe). "Satın al / indir" denmez, Google Play linki yok.
  - LANSMAN KAMPANYASI: "365 GÜN ÜCRETSİZ ERP LİSANSI" — "İlk yıl Temel ERP lisansına ücret ödemeyin." / "Temel ERP lisansı ilk 365 gün ücretsizdir." Bitiş tarihi sitede yok.
  - ZORUNLU EŞLİK (kampanya nerede yazılırsa aynı karede ve aynı açıklamada): "Bulut hizmeti ilk kullanıcı için 199 TL/ay + KDV. Ek modüller ve e-Belge kontörleri ayrıca ücretlendirilir. İkinci yıl ücretli lisans tarifesi uygulanır." "Ücretsiz" kelimesi bu şart olmadan TEK BAŞINA yazılmaz.
  - İkinci yıldan itibaren Temel lisans 599 TL/ay veya 5.990 TL/yıl (+ KDV). Bulut kullanıcı ücreti /ay + KDV: ilk kullanıcı 199 TL, 2-5. 149 TL, 6-10. 99 TL, 11+ 79 TL. Profesyonel ve Kurumsal paket tutarı canlı sitede YOK → yazılmaz.
  - Ek modüller sitede "planlanan tarife" olarak geçer (Finans Asistanı, Akıllı Mutabakat Robotu, Gelişmiş Raporlama, Belge Tanıma, Muhasebe Motoru, Kantar Entegrasyonu, Hal ve Müstahsil, Üretim ve Maliyet). "Modül kapsamı ve kullanılabilirlik durumu satış öncesinde doğrulanır." → Bunlar kampanyaya dahilmiş gibi ya da satışta hazırmış gibi anlatılmaz; ek modül fiyatı yazılmaz.
  - Kampanya karesi/cümlesi yalnız genel ERP ekranlarıyla (ana panel, cari, stok, fatura/irsaliye, kasa-banka, çek-senet) birlikte kullanılır. Kantar, hal/müstahsil, mali müşavir gibi modül sahnelerinde "ücretsiz" iddiası kurulmaz.
  - Site footer'ı: "Resmî muhasebe işlemleri ve dönem kapanışları mali müşavir kontrolündedir."
  - Görüntü notu: "Görüntüler pilot sürümden alınmıştır; ekranlardaki şirket ve veriler demodur."
- YENİ GERÇEK EKRANLAR (sitenin "Programdan gerçek görüntüler" galerisinden, 1 Aralık 2026): web_stok.png (ürün ve hizmet kartları; stok durumu ürün × depo; stok işlemleri: devir, giriş, çıkış, fire, transfer, sayım; stok belgeleri ve tersleme; şube depoları; toplu stok işlemleri: barkod, toplu fiyat, reçete, planlama, yolda depo, transfer, maliyet kapanışı; stok raporları: bakiye, hareket, kritik stok, değer, depo), web_finans.png (kasa & banka: hesaplar, tahsilat/ödeme, virman, POS; krediler: kredi ve taksit planı; teminat mektupları; çek-senet: portföy, ciro, tahsil, iade; banka: ekstre aktarımı ve eşleştirme kuralları; kur değerlemesi; finans işlemleri: reeskont, kur farkı, TCMB kurları, banka mutabakatı; finans raporları: nakit akışı; menüde KDV özeti), web_e_belge.png (e-Fatura / e-Arşiv: gönderim, durum, gelen kutusu, mükellef sorgusu; gelen e-faturayı alış faturasına aktarma; kontör bakiyesi; e-Arşiv iptal).

## Golrunch (klasör: golrunch)
- Kategori: Futbol ve basketbol maç analizi ("Golrunch · Odds Insight"). Google Play'de yayında: https://play.google.com/store/apps/details?id=com.macmercegi.mobile
- Kullanıcının 2 Kasım 2026 tanımı: analiz uygulaması; maç istatistikleri, takım form durumu, maç öncesi analiz, lig ve puan durumu.
- Ekranlardan (2 Kasım 2026): Futbol ve Basketbol (NBA, EuroLeague) bölümleri; "Maç ekle, tercihini seç ve analiz et"; takımların son durumu / form; iç saha–deplasman geçmişi; veri kaynakları; Premium ile günlük analiz hakkı artar; "Reklamsız".
- DİKKAT: Uygulama oran (bahis oranı) karşılaştırması içerir. Tanıtımda ORAN, "tercih/kupon", kazanç, bahis/iddaa çağrışımı YOK; Meta/TikTok/YouTube kumar-bahis reklam kısıtları ve Türkiye mevzuatı nedeniyle yalnız "maç analizi, istatistik, form, puan durumu" düzeyinde anlatılır. Uygulamanın kendi uyarısı: "Sonuç veya kazanç garantisi verilmez."
- Renkler: koyu yeşil-siyah zemin #0B1411, lime vurgu #BCEE8B, basketbol turuncu. Simge: futbol + basketbol topu, lime kare (ekranlar/golrunch/simge.png, düşük çözünürlük).
- Ekran: kullanılabilir gerçek ekran yok (ref_*.jpg oran ve gerçek takım adı içerdiği için videoda kullanılmaz). Temsili çizim + "temsili" notu.
