"""Referans panelin çekirdek (SİSTEM) ekranlarını birebir iskeletle TF'ye uyarlar.
Kaynak: dadahaber-panel-prototip/cekirdek/*  →  tfpanel/cekirdek/*
1) metin eşlemesi (marka, rol, unvan, izin grubu, modül adları) — GENEL, sonra sayfaya özgü SAYFA_ESLEME
2) TF'de olmayan modül kutuları (data-modul) çıkarılır, bağlantıları TF ekranlarına eşlenir
3) iskelet değişmez: sınıflar, sekmeler, kartlar, sütun düzeni referansla aynı kalır"""
import os, re, shutil, sys
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tf_ortak import KOK, SITE, SITE_URL
from tf_cekirdek_sayfa import SAYFA, ORTAK
from tf_cekirdek_veri import ISLEYICI

REF = Path(os.environ.get("TF_REF", "/home/claude/ref-panel"))
KALDIR = {"ai-havuz", "etkilesim", "haberler", "multimedya", "ozel-dikeyler", "sosyal-medya"}
HEDEF = {"haberler.liste": "faaliyet.haberler", "haberler.duzenle": "faaliyet.icerik", "haberler.vitrin": "faaliyet.vitrin",
         "etkilesim.yorumlar": "basvuru.mesajlar", "etkilesim.geri": "basvuru.mesajlar", "etkilesim.bulten": "basvuru.bulten", "etkilesim.push": "basvuru.bulten",
         "sosyal-medya.hesaplar": "entegrasyonlar.liste", "sosyal-medya.kuyruk": "faaliyet.etkinlikler", "ai-havuz.havuz": "basvuru.basvurular", "ai-havuz.motor": "entegrasyonlar.liste",
         "multimedya.video": "medya.galeri", "multimedya.galeri": "medya.galeri"}

GENEL = [
    ("Dada Haber Yönetim Paneli", "Trabzonlular Federasyonu Yönetim Paneli"), ("https://gaviaworks-dev.github.io/dadahaber-prototip/", SITE_URL),
    ("dadahaber-prototip", "trabzonfed-arayuz"), ("dadahaber.ornek", SITE), ("dadahaber.com", SITE), ("tema/dadahaber.css", "tema/trabzonfed.css"),
    ("@dadahaber", "@trabzonfed"), ("Dada Haber", "Trabzonlular Federasyonu"), ("Dada", "Trabzonlular Federasyonu"),
    # roller
    ("Genel Yayın Yönetmeni", "Genel Sekreter"), (">GYY<", ">GS<"), ("Spor/Kategori Editörü", "Dernek Sorumlusu"), ("Spor/Kategori", "Dernek Sor."),
    ("Sosyal Medya Uzmanı", "Başvuru Sorumlusu"), ("Kategori Editörü", "Dernek Sorumlusu"),
    # unvanlar
    ("Haber Müdürü", "Genel Sekreter"), ("Gündem Editörü", "İçerik Editörü"), ("Spor Editörü", "Dernekler Sorumlusu"), ("Finans Editörü", "Kurumsal İletişim Editörü"),
    ("Piyasa Muhabiri", "Etkinlik Sorumlusu"), ("Dünya Editörü", "Gurbet Dernekleri Sorumlusu"), ("Diplomasi Muhabiri", "Kurumsal Diplomasi Sorumlusu"),
    ("Kadın Editörü", "Kadın Kolları Editörü"), ("Savunma Sanayii Muhabiri", "Dernek İlişkileri Sorumlusu"), ("Savunma Editörü", "Kültür Editörü"),
    ("Kampüs Editörü", "Gençlik Kolları Editörü"), ("Keşfet Editörü", "Medya Editörü"), ("Saha Muhabiri", "Saha Koordinatörü"), ("Enerji Muhabiri", "Yayla Etkinlikleri Sorumlusu"),
    ("Futbol Yorumcusu", "Trabzonspor İçerik Editörü"), ("Spor Muhabiri", "Spor ve Turnuva Sorumlusu"), ("Yaşam Muhabiri", "Kültür Muhabiri"),
    # izin grupları
    ("Vitrin ve son dakika", "Vitrin ve duyurular"), ("Vitrin ve Son Dakika", "Vitrin ve Duyurular"), ("Yorum moderasyonu", "Mesaj ve başvuru"), ("Yorum Moderasyonu", "Mesaj ve Başvuru"),
    ("AI Haber Havuzu", "Dernek ve İlçe"), ("AI haber havuzu", "Dernek ve ilçe"), ("Spor verisi", "Kültür ve medya"), ("Spor Verisi", "Kültür ve Medya"),
    ("Bülten ve push", "E-bülten ve bildirim"), ("Bülten ve Push", "E-bülten ve Bildirim"), ("Maliyet ve token", "Bağış ve mali kayıt"), ("Maliyet ve Token", "Bağış ve Mali Kayıt"),
    ('data-izin="ai-maliyet"', 'data-izin="mali"'), ('data-izin-yok="ai-maliyet"', 'data-izin-yok="mali"'),
]


# ikinci tur: küçük ekranlardaki haber/okur/spor kavramları (uzun ifadeler önce)
GENEL2 = [
    ("Trabzonlular Federasyonu’ya Sor kutusunda sorduğunuz soruya haberin kaynaklarına dayanan yanıt üretmek", "Etkinlik ve burs başvurularınızı değerlendirmek ve size dönüş yapmak"),
    ("Trabzonlular Federasyonu’ya Sor soruları: habere sorduğunuz soru ve verilen yanıt · Trabzonlular Federasyonu’ya Sor kutusunu kullandığınızda", "Başvuru bilgileri: burs, gönüllü ve TF Kart formlarına yazdıklarınız · başvuru yaptığınızda"),
    ("habere sorduğunuz soru ve verilen yanıt · Trabzonlular Federasyonu’ya Sor kutusunu kullandığınızda", "başvuru formlarına yazdıklarınız · başvuru yaptığınızda"),
    ("Trabzonlular Federasyonu’ya Sor için yeni veri türü, amaç, yurt dışına aktarım ve 30 günlük saklama süresi eklendi. Esaslı değişiklik: okurlardan yeniden onay istenecek.", "TF Kart başvurusu için yeni veri türü, amaç ve 2 yıllık saklama süresi eklendi. Esaslı değişiklik: üyelerden yeniden onay istenecek."),
    ("(ör. Trabzonlular Federasyonu’ya Sor, kişiselleştirme)", "(ör. TF Kart kampanya bildirimleri)"),
    ("AI havuzu, Trabzonlular Federasyonu Özet, Trabzonlular Federasyonu'ya Sor", "başvuru değerlendirme, e-bülten, TF Kart"),
    ("okunan haberler, oturum süresi · siteyi kullandığınızda, çerez izninize bağlı olarak", "ziyaret edilen sayfalar, oturum süresi · siteyi kullandığınızda, çerez izninize bağlı olarak"),
    ("Hafta sonu maç nöbetleri Burak'ta; Pazar 19.00 derbisi için canlı anlatımı o yönetir.", "Hafta sonu dernek ziyaretleri Burak'ta; Pazar 19.00 Hamsi Şenliği koordinasyonunu o yürütür."),
    ("Arda, savunma sanayii masasına hoş geldin. Girişten sonra Haberler › Savunma'daki taslakları görebileceksin.", "Arda, dernek ilişkileri ekibine hoş geldin. Girişten sonra Dernekler ekranında sorumlu olduğun dernekleri görebileceksin."),
    ("yalnız Spor. Savunma taslaklarına erişimi yok.", "yalnız atandığı dernekler. Diğer derneklerin kayıtlarına erişimi yok."),
    ("Yalnız atandığı kategoride içerik ve spor verisi · kategori sınırlı", "Yalnız atandığı derneklerde profil, etkinlik ve haber · dernek sınırlı"),
    ("Yalnız atandığı kategoride içerik ve spor verisi", "Yalnız atandığı derneklerde profil, etkinlik ve haber"),
    ("Yayın kararları, vitrin, ekip üzerinde yayın yetkisi", "Federasyon içeriği, vitrin, başvurular ve ekip üzerinde yetki"),
    ("Haber yazar, düzenler, yayımlar; AI taslaklarını onaylar", "Haber, duyuru, etkinlik ve kültür içeriği yazar, düzenler, yayımlar"),
    ("Gönderi, yayın takvimi, bülten ve push", "Mesaj, başvuru, e-bülten ve TF Kart talepleri"),
    ("Sosyal medya, E-bülten ve bildirim", "Mesaj ve başvuru, E-bülten ve bildirim"),
    ("Haber ve multimedya oluşturma, düzenleme, yayınlama.", "Haber, duyuru, etkinlik, kültür ve medya kaydı oluşturma, düzenleme, yayınlama."),
    ("Ekip: 20 kişi · 3 davet bekliyor · 1 askıda · site okurları ayrı ekranda", "Ekip: 20 kişi · 3 davet bekliyor · 1 askıda · site üyeleri ayrı ekranda"),
    ("Kategoriler Haberler › Kategoriler'den gelir; burada yeni kategori açılmaz.", "Dernekler Dernekler › Kategoriler'den gelir; burada yeni dernek açılmaz."),
    ("Yalnız seçilen kategorilerde (Dernek Sorumlusu gibi)", "Yalnız seçilen derneklerde (Dernek Sorumlusu gibi)"),
    ("Yalnız kategori sınırlı rollerde (Dernek Sorumlusu) geçerli.", "Yalnız dernek sınırlı rollerde (Dernek Sorumlusu) geçerli."),
    ("Kategori Sınırlı", "Dernek Sınırlı"), ("Kapsam · kategoriler", "Kapsam · dernekler"), ("Bütün kategorilerde çalışır", "Bütün derneklerde çalışır"),
    ("Dernek Sorumlusu › Spor", "Dernek Sorumlusu › Maçkalılar Derneği"), ("Dernek Sorumlusu › Savunma", "Dernek Sorumlusu › Ofluların Dayanışma Derneği"),
    ("Okurlara E-postayla Duyur", "Üyelere E-postayla Duyur"), ("Okurlara e-postayla duyur", "Üyelere e-postayla duyur"),
    ("Okurdan Yeniden Onay İste", "Üyeden Yeniden Onay İste"), ("Okurdan yeniden onay iste", "Üyeden yeniden onay iste"),
    ("Okur onay kayıtları", "Üye onay kayıtları"), ("Okur Onayı", "Üye Onayı"), ("Okur onayı", "Üye onayı"), ("okur onayı", "üye onayı"),
    ("Okur listesi, onay kayıtları (KVKK)", "Site üyeleri, onay kayıtları (KVKK)"), ("Okur e-postası ve telefonu", "Üye e-postası ve telefonu"),
    ("Okur ve trafik kutuları", "Üye ve trafik kutuları"), ("Okur hesabının şifresi", "Site üyelerinin şifresi"), ("Okur hesabı", "Üye hesabı"),
    ("okur kişisel verisi", "üye kişisel verisi"), ("Onay veren okur", "Onay veren üye"), ("Yorum ve Okur", "Mesaj ve Üye"),
    ("okur bu sürümü onayladı", "üye bu sürümü onayladı"), ("okur 1.0–1.3'ü onayladı", "üye 1.0–1.3'ü onayladı"),
    ("Okurlar", "Site Üyeleri"), ("okurlara", "üyelere"), ("Okura ", "Üyeye "), ("okura ", "üyeye "), ("okurun", "üyenin"), ("Okurun", "Üyenin"),
    ("okurlardan", "üyelerden"), ("okurları", "üyeleri"), ("Okurdan", "Üyeden"), ("okurdan", "üyeden"), ("okur lehine", "üye lehine"), ("okurlar", "üyeler"),
    ("Kurumsal sayfalar üye onayı", "Kurumsal sayfalar üye onayı"),
    ("Topluluk Kuralları", "Katılım Kuralları"), ("Yorum ve başvurularda dil, nefret, spam ve yaptırımlar", "Form ve başvurularda dil, spam ve yaptırımlar"),
    ("topluluk-kurallari", "katilim-kurallari"),
    ("Yayın İlkeleri", "Yayın ve İçerik İlkeleri"), ("Doğrulama, kaynak kullanımı, yapay zekâ kullanımı ve şikâyet süreci", "Doğrulama, görsel kullanımı ve şikâyet süreci"),
    ("Abonelik Sözleşmesi", "TF Kart Kullanım Sözleşmesi"), ("abonelik sistemi ertelendi", "TF Kart dijital başvurusu ertelendi"),
    ("Reklam anlayışı, alan ölçüleri, kabul edilmeyen reklamlar", "Sponsorluk ilkeleri, logo kullanımı, kabul edilmeyen iş birlikleri"),
    ("trabzonlularfederasyonu.org/reklam", "trabzonlularfederasyonu.org/sponsorluk"), (">Reklam<", ">Sponsorluk<"), ("Seç: Reklam", "Seç: Sponsorluk"), ("@data-ara:Reklam", "@data-ara:Sponsorluk"),
    ('data-ara="Reklam ', 'data-ara="Sponsorluk '), ('data-baslik="Reklam"', 'data-baslik="Sponsorluk"'),
    ("Masalar, açık roller ve başvuru süreci", "Gönüllülük alanları, açık görevler ve başvuru süreci"), ("İnsan Kaynakları", "Gönüllülük"),
    ("insan-kaynaklari", "gonulluluk"),
    ("Hesap, kaydetme, Haber Dinle, bildirim ve görünüm soruları", "Üyelik, TF Kart, başvuru durumu ve e-bülten soruları"),
    ("Yardım Merkezi", "Sık Sorulan Sorular"), ("yardim-merkezi", "sik-sorulan-sorular"),
    ("Haber Dinle, Sesli Haber", "Etkinlik hatırlatma, TF Kart"), ("Metinden sese · Haber Dinle", "SMS · etkinlik hatırlatma"),
    ("Trabzonlular Federasyonu Spiker · sesli haber", "Etkinlik hatırlatma · SMS"),
    ("Trabzonlular Federasyonu ailesi siteleri · haber akışı", "Üye dernek siteleri · etkinlik akışı"), ("ör. Trabzonlular Federasyonu Gastro haber akışı", "ör. Maçkalılar Derneği etkinlik akışı"),
    ("Ajans Entegrasyon Denemesi", "Dernek Sitesi Entegrasyon Denemesi"), ("Ajans entegrasyon denemesi", "Dernek sitesi entegrasyon denemesi"),
    ("Reklam sunucusu · gösterim raporu", "Bağış ödeme sağlayıcısı · tahsilat raporu"),
    ("Haber, kategori, yazar, medya", "Haber, etkinlik, dernek, medya"), ("İçerik okuma", "İçerik okuma"), ("Rapor okuma", "Rapor okuma"),
    ("haberler:yayinla", "icerik:yayinla"), ("Haber yayımladı", "İçerik yayımladı"),
    ("Spor veri API’sinde hata", "SMS servisinde hata"), ("Spor veri API bağlantısı", "SMS servisi bağlantısı"), ("Spor Veri API", "SMS Servisi"),
    ("Spor veri API 15.58'den beri yanıt vermiyor.", "SMS servisi 15.58'den beri yanıt vermiyor."),
    ("Sitedeki skor bandı ve maç merkezi son alınan veriyi gösteriyor; sistem her dakika yeniden deniyor.", "Etkinlik hatırlatma SMS'leri kuyrukta bekliyor; sistem her dakika yeniden deniyor."),
    ("Zaman aşımı: GET /v3/fixtures?league=super-lig (30 sn).", "Zaman aşımı: POST /v1/sms/send (30 sn)."),
    ("GET https://api.sporveri.ornek/v3/fixtures?league=super-lig&week=13", "POST https://api.smsservisi.ornek/v1/sms/send"),
    ('App\\Services\\SporVeri\\Istemci->fiksturler(lig: "super-lig", hafta: 13) · Istemci.php:142', 'App\\Services\\Sms\\Istemci->gonder(kuyruk: "etkinlik-hatirlatma") · Istemci.php:142'),
    ("SporVerisiniGuncelle", "SmsKuyrugunuIsle"), ("App\\Services\\SporVeri\\Esitleyici", "App\\Services\\Sms\\Kuyruk"), ("SporVeri", "Sms"),
    ("Hata · API · spor-veri", "Hata · API · sms-servisi"), ("API · spor-veri", "API · sms-servisi"), ("spor-veri", "sms-servisi"), ("spor-api", "sms-api"),
    ("Zaman aşımı (30 sn) · 3 deneme · 21.58’den beri", "Zaman aşımı (30 sn) · 3 deneme · 15.58’den beri"),
    ("Skorlar güncellendi: 4 canlı maç, 212 ms", "SMS kuyruğu işlendi: 42 gönderim, 212 ms"),
    ("Süper Lig 13. hafta · skor 2-1 → 2-2", "Hamsi Şenliği · tarih 17.01 → 24.01"), ("Maç verisini düzeltti", "Etkinlik tarihini düzeltti"),
    ("Canlı skor gecikir", "Hatırlatmalar gecikir"), ("Canlı skor için önerilir", "Etkinlik günü için önerilir"), ("Canlı Skor", "Etkinlik Hatırlatma"),
    ("Kapalıysa skor bandı ve maç merkezi hata sürerken gizlenir", "Kapalıysa hatırlatma kutusu hata sürerken gizlenir"),
    ("Skor bandı, maç merkezi", "Etkinlik hatırlatma, kayıt onayı"), ("Spor sayfası · puan durumu", "Etkinlik sayfası · katılım"),
    ("Her Dakika (Maç Saatinde)", "Her Dakika (Etkinlik Günü)"), ("Maç yokken saatte bire iner.", "Etkinlik yokken saatte bire iner."),
    ("Maç Olayları (Gol, Kart)", "Etkinlik Değişiklikleri (Saat, Yer)"), ("Maç merkezi", "Etkinlik merkezi"),
    ("Liste sağlayıcının planından gelir. Her lig dakikada yaklaşık 4 istek harcar.", "Liste sağlayıcının planından gelir. Her gönderim yaklaşık 1 kredi harcar."),
    ("Trendyol Süper Lig", "Etkinlik hatırlatma"), ("Trendyol 1. Lig", "Kayıt onayı"), ("Lig ekle", "Kuyruk ekle"), ("Lig ara", "Kuyruk ara"),
    ("Özel Widgetlar · Spor", "Etkinlikler · Hatırlatma"), ("Push servisi", "SMS servisi"), ("Cihazı push listesine ekler", "Cihazı bildirim listesine ekler"),
    ("Bildirim sekmesi, son dakika", "Bildirim sekmesi, duyurular"), ("Finans sayfaları, döviz bandı", "Bağış sayfaları, kampanya bandı"),
    ("/finans/asgari-ucret-ilk-toplanti", "/haberler/tanitim-gunleri-hazirliklari"), ("Asgari ücret görüşmelerinde ilk toplantı", "Tanıtım Günleri için hazırlıklar başladı"),
    ("Asgari Ücret Tespit Komisyonu 2027 için ilk kez", "18 ilçe derneği Mayıs'taki Tanıtım Günleri için ilk kez"),
    ("Haber · Gündem › Türkiye · #ek-4471", "Haber · Kültür · #ek-4471"), ("· taslak · Gündem › Türkiye", "· taslak · Kültür"),
    ("Haber güncellendi ·", "İçerik güncellendi ·"), ("3 adres · haber sayfası, Gündem, ana sayfa", "3 adres · haber sayfası, Haberler, ana sayfa"),
    ("Haber detayı, kategori, ana sayfa HTML'i", "Haber, etkinlik, dernek detayı ve ana sayfa HTML'i"), ("Haber düzenle · Detay, SEO", "Haber düzenle · Detay, SEO"),
    ("Haberi Aç", "İçeriği Aç"), ("13–19 Kasım · 5.212 haber · 41,8 Mn görüntülenme", "13–19 Kasım · 42 içerik · 89 bin görüntülenme"),
    ("Yayımlanan ve güncellenen haberin sayfası zaten kendiliğinden yenilenir", "Yayımlanan ve güncellenen içeriğin sayfası zaten kendiliğinden yenilenir"),
    ("Gerisini AI ile üret", "Gerisini metinden üret"),
    ("Metnin kendisi AI ile yazılmaz; hukuki metni siz girersiniz. AI, yeni sürümün değişiklik özetini ve SEO alanlarını metinden çıkarır; her bölüm “AI önerisi” etiketiyle gelir.", "Hukuki metni siz girersiniz. Değişiklik özeti ve SEO alanları metinden önerilir; her öneri “Öneri” etiketiyle gelir ve onaylanmadan yayımlanmaz."),
    ("Yayına almadan önce yazın ya da “Gerisini metinden üret” ile metinden çıkarın.", "Yayına almadan önce yazın ya da “Gerisini metinden üret” ile metinden çıkarın."),
    ("AI bölümlerini onayladı", "Önerilen bölümleri onayladı"), ("AI taslağını onayladı", "Başvuruyu onayladı"), ("Yedek AI sağlayıcısı", "Yedek e-posta sağlayıcısı"),
    ("$ 412,80 · 41,2 Mn token", "₺ 1.280 · 8.400 SMS"), ("(ör. maliyet ve token)", "(ör. bağış ve mali kayıt)"), ("maliyet, token ve sistem sağlığı", "mali kayıtlar ve sistem sağlığı"),
    ("maliyet ve token, cron ve sistem sağlığı", "bağış ve mali kayıt, cron ve sistem sağlığı"),
    ("Podcast: çöpe taşıma kaldırıldı", "Medya: çöpe taşıma kaldırıldı"), ("148 haber", "148 içerik"), ("5 reklam alanı", "5 sponsor alanı"),
    ("Panelde, denetim izinde ve yorum yanıtlarında kullanılır.", "Panelde, denetim izinde ve mesaj yanıtlarında kullanılır."),
    ("sistem yöneticisine haber verin", "sistem yöneticisine bildirin"), ("E-postayla Haber Ver", "E-postayla Bildir"), ("e-postayla haber ver", "e-postayla bildir"),
    ("Mobil uygulama 3.2 (eski)", "Dernek sitesi eklentisi 3.2 (eski)"), ("Mobil uygulama (iOS, Android)", "Dernek sitesi eklentisi"),
    ("Bildirim kaydı Okur hesabı", "Bildirim kaydı Üye hesabı"),
]

def _varyant(s):
    return [s, s.replace("'", "&#x27;"), s.replace("'", "&#39;"), s.replace("&", "&amp;").replace("'", "&#x27;").replace('"', "&quot;"), s.replace('"', "&quot;").replace("'", "&#x27;")]

def eslestir(t, liste):
    for a, b in liste:
        for va, vb in zip(_varyant(a), _varyant(b)):
            if va in t:
                t = t.replace(va, vb)
    return t

def donustur(rel, sayfa_ozel=()):
    kaynak = REF / rel
    t = kaynak.read_text(encoding="utf-8")
    t = eslestir(t, GENEL)
    t = eslestir(t, GENEL2)
    t = eslestir(t, ORTAK)
    t = eslestir(t, sayfa_ozel)
    for a, b in (("kullanicilar.üyeler", "kullanicilar.okurlar"), ("üyeler.html", "okurlar.html"), ("kullanicilar.üye\"", "kullanicilar.okur\"")):
        t = t.replace(a, b)
    _g = iter([])
    GOR = ["valley", "lake", "hills", "bokeh1", "bokeh2", "dusk", "haze", "mist", "night", "peaks", "ridge", "river", "rock", "sunset"]
    t = re.sub(r'veri/gorsel/(?:kucuk/)?p(\d+)\.jpg', lambda m: f"veri/gorsel/{GOR[int(m.group(1)) % len(GOR)]}.jpg", t)
    s = BeautifulSoup(t, "html.parser")
    for el in s.select("[data-modul]"):
        if el.get("data-modul") in KALDIR:
            el.decompose()
    for el in s.select("[data-hedef]"):
        h = el["data-hedef"]
        if h.split(".")[0] in KALDIR:
            if h in HEDEF:
                el["data-hedef"] = HEDEF[h]
            else:
                el.decompose()
    if rel in ISLEYICI:
        ISLEYICI[rel](s)
    hedef = KOK / rel
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(str(s), encoding="utf-8")
    return rel

def hepsi(ozel=None):
    ozel = ozel or SAYFA
    yazilan = []
    for p in sorted((REF / "cekirdek").glob("*/*.html")) + [REF / "cekirdek/yakinda.html"]:
        rel = p.relative_to(REF).as_posix()
        yazilan.append(donustur(rel, ozel.get(rel, ())))
    return yazilan
