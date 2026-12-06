# Noyansis günlük sosyal medya videoları

## Ne, ne zaman
- SATIŞ ODAĞI (6 Aralık 2026 kullanıcı kararı): yalnız Noyansis ERP. Her gün (hafta sonu dahil) TEK ERP videosu: 10:00 (Europe/Istanbul) (6 Aralık 2026 kullanıcı: "günde tek video at"). Fonrunch, DİLLİ, Kolay Vize, Piges One, Golrunch, OpBo ve diğer uygulamalar kullanıcı yeniden isteyene kadar videoya girmez.
- Her video Instagram Reels + TikTok + YouTube Shorts tek gönderi, Metricool markası `noyansis` (blogId 7718336).
- SINIR KONTROLÜ: Kullanıcı Metricool ücretsiz planında (ayda 20 yayın). Her çalışmada getScheduledPosts ile bu ay yayınlanmış + planlanmış gönderileri say (taslaklar sayılmaz). Toplam 20'ye ulaşacaksa sınırı aşan videoyu PLANLAMA; videoyu ve hazır başlık/açıklama/etiket paketini kullanıcıya gönder ve kısaca 'ücretsiz plan sınırı doldu, ücretli plana geçince otomatik devam' de. Toplam 15'e ulaştığında kullanıcıya bir kez hatırlat. Kullanıcı ücretli plana geçtiğini söyleyince bu madde kaldırılır.

## Bilgi her zaman güncel
- Her çalışmanın başında canlı https://www.noyansis.com (ve ERP/ön muhasebe sayfası) WebFetch ile okunur: güncel modüller, durum (pilot / erken erişim / satışta), CTA metni, zorunlu uyarılar. Videoda ve açıklamada yalnız sitede o gün yazan ve urunler.md'de çelişmeyen bilgi kullanılır. Site ile urunler.md çelişirse site, site ile kullanıcının söylediği çelişirse KULLANICI geçerlidir.
- KAMPANYA YOK: Kullanıcı 6 Aralık 2026'da "365 gün ücretsiz lisans yok" dedi. Sitede ne yazarsa yazsın "365 gün", "ilk yıl ücretsiz", "ücretsiz lisans", kampanya ve fiyat videoya ve açıklamaya YAZILMAZ; kullanıcı yeni bir kampanya söylerse yalnız onun söylediği şekilde eklenir.
- Uydurma özellik, sahte rakam, fiyat yazılmaz. Sitede "planlanan" ya da "pilot" denen modül hazır ya da satışta gibi anlatılmaz ("pilot", "yakında" diye anlatılabilir).
- Sitedeki zorunlu uyarılar açıklamaya eklenir (şu an: pilot sürüm / modül kapsamı satış öncesinde doğrulanır; resmî muhasebe işlemleri ve dönem kapanışları mali müşavir kontrolündedir).

## Açı ve kitle (her gün yeni açı)
- Arka arkaya iki gün aynı açıyı/kitleyi kullanma; önceki ERP gönderilerinin kancasını, sahne sırasını ve kırpımlarını tekrar etmez (Metricool'daki geçmiş metinlere bak).
- Açı havuzu (sırayla dön, sitede yeni modül çıktıysa öne al): stok ve depo; hal / kantar / mal kabul; mali müşavir (fiş, yevmiye, muavin, mizan, dönem kilidi, toplu eşleme); e-Belge (e-Fatura / e-Arşiv, gelen e-fatura, kontör); finans (kasa-banka-POS, krediler, teminat mektupları, çek-senet, kur değerlemesi, nakit akışı); günlük ana panel; çevrimdışı çalışma ve yönetim (kullanıcı/rol, şirket/şube/dönem); sitedeki yeni modüller.
- Kitle dönüşümü: esnaf/KOBİ sahibi, muhasebeci/mali müşavir, hal ve yaş meyve-sebze işletmesi, depo/stok sorumlusu.

## Video (motor v2: medya/uretim/v2/)
- Kurulum: `bash medya/uretim/v2/kur.sh`. Müzik: VIKKI_ORTAK/engine/scripts/muzik_uret.py <klasör>. Üretim: storyboard JSON yaz (örnek: v2/ornek_erp_stok.json), `python v2/video_v2.py <json> <çıktı.mp4>`.
- Kalıp (rakip analizi 6 Aralık 2026: TR finans/muhasebe kısa videolarında tutan yapı): ilk karede büyük, net kanca (soru ya da gerçek bir durum) → sorun → uygulamada kanıt (yakın kırpılmış gerçek ekran + vurgu çerçevesi) → yorum sorusu ve CTA. 20-35 sn, sahne başına 3-5 sn, her sahnede tek fikir.
- SİYAH AÇILIŞ/KAPANIŞ YOK: ilk kare tam parlak kanca karesidir (kapak olur), son kare parlak kapanış kartıdır. Kararma/fade yok.
- BÜYÜK HARF YOK: başlık, kart ve altyazılar Türkçe imla kurallarına göre normal yazılır (cümle başı büyük, gerisi küçük; özel adlar ve kısaltmalar kendi yazımıyla: Noyansis ERP, KDV, e-Fatura). Yalnız vurgulanan kelime renkli kutuyla öne çıkar.
- SESLENDİRME OKUNUŞA GÖRE: Piper (çevrimdışı, ücretsiz) yazıldığı gibi okur. Seslendirme metni okunuşa göre yazılır, altyazı doğru yazımla kalır. Sözlük video_v2.py içindeki TELAFFUZ'dadır (ör. ERP → "e er pe"; zorlanırsa "Noyansis'te" de; KDV → "katma değer vergisi"; .com → "nokta kom"; Google Play → "Gugıl Pley"; transfer → "tıransfer"; Barkodla → "Barkotla"). Gerekirse sahneye "okunus" alanıyla özel metin yazılır; altyazı "cap" alanıyla ayrı verilebilir. Yeni bir yabancı kelime/kısaltma çıkarsa sözlüğe eklenir.
- DURAKLAR İMLA KURALINA GÖRE: virgül ve nokta yalnız Türkçe yazım kılavuzunun gerektirdiği yerde; nefes için yapay virgül konmaz. Uzun cümle bölünür. İki nokta sonrası tam cümle büyük harfle başlar.
- SES DENETİMİ: `ASR=only python v2/video_v2.py <json> x.mp4` her sahnenin sesini Whisper'la geri yazıya çevirir. Anahtar kelime (ürün adı, modül adı, CTA) yanlış duyuluyorsa okunuşu düzelt ve tekrar dene. Whisper'ın kendi yabancılaştırmaları (stok → stock gibi) hata sayılmaz.
- Görseller: GERÇEK EKRANLAR (medya/uretim/ekranlar/noyansis-erp/web_*.png). Kırpım yakın olsun, satır yazısı telefonda okunabilsin (kırpım genişliği ≤ 560 px, kart 960 px). Boş/sıfır ekran, demo IBAN ve tutar yakın planda öne çıkarılmaz. Yeni modülün gerçek ekranı yoksa kinetik yazı kartıyla anlatılır ve açıklamaya "Tanıtımda temsili görseller kullanılmıştır." eklenir; kullanıcı yeni ekran gönderirse ekranlar/noyansis-erp/ içine eklenir.
- Üçüncü taraf içerik yok: haber başlıkları, başka kanalların yayınları, gerçek kişi fotoğrafları, resmî kurum logoları. Kullanıcının üretilmiş afişleri kullanılmaz.
- KALİTE KAPISI: render öncesi `PREVIEW=1` ile tam boy kareler gözle kontrol edilir (taşma, üst üste binme, okunurluk). Render sonrası `python v2/kontrol.py <mp4>` GEÇTİ olmalı (1080x1920, ses var, 18-40 sn, ilk/son kare parlak, siyah kare yok, -17…-11 LUFS) ve videodan 6 kare alınıp bakılır. Geçmeyen video planlanmaz; neden kullanıcıya yazılır.

## Üst sınıf kontrol listesi (6 Aralık 2026 kullanıcı: "sağlam, üst sınıf olsun") — 8 maddenin hepsi geçmeden video planlanmaz
1. Kanca: ilk 1 saniyede somut bir dert, rakam ya da durum. Önce 3 kanca adayı yaz, en somut ve en "bu benim derdim" dedirteni seç. "Kolay yönetim", "hepsi bir arada" gibi genel kancalar yasak.
2. Tek mesaj: video tek bir derde ve tek bir çözüme odaklanır; en fazla 3 özellik gösterilir.
3. Kanıt: her iddia gerçek ekranda vurgu çerçevesiyle görünür; gösterilemeyen iddia söylenmez.
4. Okunurluk: 1080 genişlikte ekran yazısı en az ~40 px; kesik/taşan yazı, üst üste binme yok (PREVIEW karelerinde kontrol). Küçük kalan satır için storyboard'da "lens": true (büyüteç) kullanılır.
5. Ritim: 0,5 sn'den uzun ölü an yok; her 2-4 sn'de görüntü değişir; 20-30 sn ideal, 35 sn üstü yok.
6. Ses: ASR denetiminde ürün adı, modül adı ve CTA doğru duyuluyor; altyazı sesle birebir.
7. Kapanış: tek CTA + tek yorum sorusu + site adresi; son kare parlak.
8. Doğruluk: her cümle o günkü sitede ya da urunler.md'de var; kampanya ve fiyat yok.
Kullanıcıya giden raporda bu 8 maddenin sonucu tek satırla yazılır (ör. "8/8 geçti").

## Paylaşım metni (kısa, satış odaklı)
- Açıklama: 1. satır kanca (videodaki soru) + aranan kelime; 2-3 cümle fayda; "Yorumlara yaz: …?" sorusu; CTA sitede o gün yazan haliyle (şu an "Erken erişime katıl: noyansis.com"); zorunlu uyarılar; görüntü notu ("Görüntüler pilot sürümden alınmıştır; ekranlardaki şirket ve veriler demodur." ya da temsili notu); "Seslendirme yapay zekâ ile yapılmıştır."; 6-8 hashtag.
- Hashtag ve etiketler: çok aranan kelimeler önce (YouTube TR: "muhasebe" ~109 bin/ay, "muhasebe programı" ~25 bin, "ön muhasebe" ~18 bin ve yükselişte), sonra konu (#stoktakibi, #eFatura, #KOBİ …), sonra #NoyansisERP #Noyansis. YouTube: 8-10 etiket, kategori SCIENCE_TECHNOLOGY, başlık "<kanca> | Noyansis ERP". TikTok başlığı aynı kanca.
- Yapay zekâ etiketleri: gerçek ekranlı videoda Instagram isAiGenerated, TikTok isAigc, YouTube isAiGeneratedContent false (seslendirme notu açıklamada); temsili görselli videoda Instagram ve TikTok true, YouTube false.

## Teslim
- Video medya/noyansis-erp-YYYY-MM-DD.mp4 olarak bu depoya gönderilir; Metricool raw.githubusercontent.com adresinden çeker (adresin 200 döndüğü doğrulanır).
- Haftalık (pazartesi çalışmasında): Metricool'dan son 7 günün TikTok/Instagram izlenme, ortalama izleme süresi ve 3 sn geçme oranı alınır; en iyi ve en kötü açı kullanıcıya tek satırla bildirilir, iyi açılar sıraya öne alınır.
- Eski VIKKI tabanlı örnekler (sahneler_*_ornek.py, vikki_gorev_*_ornek.json) yalnız arşivdir; günlük üretim v2 ile yapılır.
