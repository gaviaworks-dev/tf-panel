"""TF paneli örnek verisi. Sitedeki gerçek içerikten (trabzonfed arayüz paketi) okunur; eksik
kalan panel alanları (tarih, sayı, durum) burada sabit, tekrarlanabilir biçimde üretilir."""
import random, sys
from pathlib import Path

import os
SITE_BUILD = Path(os.environ.get("TF_SITE_BUILD", "/home/claude/tf/build"))
sys.path.insert(0, str(SITE_BUILD))
import core, p_der, p_faal, p_med, p_med2, p_trb, p_kar, p_tf, p_day, p_sis  # noqa: E402

R = random.Random(2026)
ILCE = list(core.ILCE)
GORSEL = ["valley", "lake", "hills", "bokeh1", "bokeh2", "dusk", "haze", "mist", "night", "peaks", "ridge", "river", "rock", "sunset"]

AY = {"Ocak": 1, "Şubat": 2, "Mart": 3, "Nisan": 4, "Mayıs": 5, "Haziran": 6, "Temmuz": 7, "Ağustos": 8, "Eylül": 9, "Ekim": 10, "Kasım": 11, "Aralık": 12}

def tarih(gun_once, saat=True):
    """02.12.2026'dan gün_once gün öncesi (basit takvim, ay 30 gün)."""
    import datetime as dt
    d = dt.datetime(2026, 12, 2, 16, 5) - dt.timedelta(days=gun_once, minutes=R.randint(0, 600))
    return d.strftime("%d.%m.%Y %H.%M") if saat else d.strftime("%d.%m.%Y")

KISILER = ["Ayşe Karadeniz", "Mehmet Haliloğlu", "Fatma Uzun", "Hasan Kalyoncu", "Zeynep Şahin", "Mustafa Yazıcı", "Elif Demirci",
           "Hüseyin Karaosmanoğlu", "Emine Ayvaz", "Ali Kemal Cora", "Seda Bayraktar", "Murat Hacısalihoğlu", "Gül Topal", "Kadir Saral",
           "Merve Ustaoğlu", "Yusuf Bekar", "Hatice Gündoğdu", "Osman Kuloğlu", "Büşra Sarıalioğlu", "İbrahim Çakıroğlu", "Derya Fidan",
           "Ömer Faruk Aksoy", "Nur Kalkavan", "Serkan Mollaoğlu", "Esra Gürsoy", "Recep Yavuz", "Melek Akyüz", "Tuncay Haznedar"]

# ---------------------------------------------------------------- dernekler
DTUR = {"ilce": "İlçe derneği", "koy": "Köy / mahalle", "kultur": "Kültür ve folklor", "meslek": "Meslek", "gurbet": "Gurbet"}
DTUR_RENK = {"ilce": "lacivert", "koy": "yesil", "kultur": "bordo", "meslek": "petrol", "gurbet": "altin"}
DERNEKLER = []
for i, (ad, ilce, tur, sehir, yil) in enumerate(p_der.D):
    DERNEKLER.append(dict(id=f"d{i+1}", ad=ad, ilce=ilce, tur=tur, tur_ad=DTUR[tur], sehir=sehir,
                          uye=R.randint(60, 1400), etkinlik=R.randint(2, 24), baskan=KISILER[i % len(KISILER)],
                          durum="aktif" if i not in (9, 19) else ("pasif" if i == 9 else "onay-bekliyor"),
                          guncel=tarih(R.randint(0, 40)), gorsel=GORSEL[i % len(GORSEL)],
                          kurulus=R.choice([1968, 1974, 1979, 1985, 1988, 1992, 1996, 1999, 2003, 2006, 2009, 2012, 2014, 2017, 2019, 2021, 2023]),
                          buyume=R.randint(-4, 22), gonullu=R.randint(8, 90), burs=R.randint(0, 30), genc=R.randint(12, 41),
                          katilim=R.randint(35, 92), son_etkinlik=tarih(R.randint(2, 70), False)))

# ---------------------------------------------------------------- etkinlikler
EV_KAT = {k: a for k, a, _ in p_faal.KAT}
EV_RENK = {"kultur": "bordo", "egitim": "petrol", "dayanisma": "yesil", "spor": "turuncu", "yayla": "altin"}
def _org(r):
    import re
    if r[6] == "fed":
        return "Trabzonlular Federasyonu"
    for d in p_der.D:
        if d[0].split()[0] in r[8] or d[0].split()[0] in r[4] or d[0].split()[0] in r[5]:
            return d[0]
    return "Üye dernek"
ETKINLIKLER = []
for i, r in enumerate(p_faal.EV):
    g, ay, _, y, bas, yer, tip, kat, acik, img = r
    org = _org(r)
    ilce = next((d["ilce"] for d in DERNEKLER if d["ad"] == org), "Ortahisar")
    ETKINLIKLER.append(dict(id=f"e{i+1}", baslik=bas, yer=yer, tip=tip, org=org, kat=kat, kat_ad=EV_KAT[kat], aciklama=acik, gorsel=img,
                            tarih=f"{g}.{AY[ay]:02d}.{y} {['19.00','14.00','11.00','20.00','18.30'][i % 5]}", ilce=ilce,
                            durum="yayinda" if i % 7 else "taslak", katilim=R.randint(40, 900)))
for i, (t, bas, yer, img) in enumerate(p_faal.PAST):
    g, ay, y = t.split()
    ETKINLIKLER.append(dict(id=f"g{i+1}", baslik=bas, yer=yer, tip="fed", org="Trabzonlular Federasyonu", kat="dayanisma" if i == 0 else ("yayla" if i == 1 else "kultur"),
                            kat_ad="", aciklama="Geçmiş etkinlik; fotoğraf albümü multimedyada.", gorsel=img, tarih=f"{g}.{AY[ay]:02d}.{y} 19.00",
                            ilce="Çaykara" if i == 1 else "Ortahisar", durum="arsiv", katilim=R.randint(300, 1200)))
for x in ETKINLIKLER:
    x["kat_ad"] = EV_KAT[x["kat"]]

# ---------------------------------------------------------------- haberler ve duyurular
HKAT = dict(p_med.NC)
HKAT.update({"diplomasi": "Diplomasi", "kurumsal": "Kurumsal"})
HABERLER = []
for i, (t, c, ct, m, kaynak) in enumerate(p_med2.N):
    dern = None if kaynak == "Federasyondan" else kaynak
    ilce = next((d["ilce"] for d in DERNEKLER if d["ad"] == dern), None) if dern else None
    HABERLER.append(dict(id=f"h{i+1}", baslik=t, kat=c if c in HKAT else "dernek", kat_ad=HKAT.get(c, "Dernek"), gorsel=m, kaynak=kaynak,
                         dernek=dern, ilce=ilce or "Ortahisar", tarih=tarih(i * 2 + 1), durum=("yayinda" if i % 6 else ("taslak" if i % 12 else "zamanli")), okunma=R.randint(200, 9000), yazar=KISILER[(i * 3) % len(KISILER)]))
_EK_H = ["Gençlik Kolları kariyer buluşmasına yoğun ilgi", "Kadın Kolları el sanatları sergisi açıldı", "Burs başvuruları için son hafta",
         "Hemşehri Dayanışma Gecesi'nden kareler", "Yayla yollarının onarımı için valilikle görüşüldü", "Kemençe kursunda yeni dönem başladı",
         "Federasyon heyeti Avrupa derneklerini ziyaret etti", "Köy kütüphanelerine 3.000 kitap ulaştı", "Tanıtım Günleri gönüllü kayıtları açıldı",
         "Ağız arşivi projesinde ilk kayıtlar tamamlandı", "Gurbet dernekleri çevrim içi buluştu", "Trabzon hasırı atölyesi İzmir'de",
         "Federasyon Genel Başkanı İsmail Turgut Öksüz üye dernekleri ziyaret etti", "Olağan genel kurul tarihi açıklandı",
         "Akçaabat köftesi coğrafi işaret tanıtımı yapıldı", "Sürmene bıçağı ustaları gençlerle buluştu", "Yaylalar ve Doğa Yürüyüşü fotoğraf yarışması",
         "Dernekler arası futbol turnuvasında kura çekildi", "Tonya tereyağı günü hazırlıkları", "Profesyoneller rehberine 40 yeni kayıt"]
for j, t in enumerate(_EK_H):
    c = ["genclik", "kadin", "egitim", "dayanisma", "diplomasi", "kultur", "diplomasi", "egitim", "kultur", "kultur", "dernek", "kultur", "kurumsal", "kurumsal", "kultur", "kultur", "kultur", "dernek", "dernek", "egitim"][j]
    HABERLER.append(dict(id=f"h{len(HABERLER)+1}", baslik=t, kat=c, kat_ad=HKAT.get(c, "Dernek"), gorsel=GORSEL[j % len(GORSEL)], kaynak="Federasyondan",
                         dernek=None, ilce=ILCE[j % 18], tarih=tarih(20 + j * 3), durum=("yayinda" if j % 5 else ("taslak" if j % 2 else "arsiv")),
                         okunma=R.randint(200, 9000), yazar=KISILER[(j * 5) % len(KISILER)]))

DUY_KAT = [("genel-kurul", "Genel Kurul"), ("etkinlik", "Etkinlik"), ("burs", "Burs ve Eğitim"), ("kurumsal", "Kurumsal"), ("dayanisma", "Dayanışma")]
_DUY = [("Olağan Genel Kurul çağrısı ve gündem", "genel-kurul"), ("Delege listelerinin ilanı", "genel-kurul"), ("Burs başvuru sonuçları açıklandı", "burs"),
        ("Burs başvuru dönemi başladı", "burs"), ("Tanıtım Günleri stant başvuruları", "etkinlik"), ("Hamsi Şenliği bilet satışları", "etkinlik"),
        ("Genel merkez yılbaşı çalışma saatleri", "kurumsal"), ("Yeni üye derneklerimiz", "kurumsal"), ("Kışlık destek kampanyası teslim takvimi", "dayanisma"),
        ("Acil dayanışma fonu bilgilendirmesi", "dayanisma"), ("Kemençe kursu kayıtları", "etkinlik"), ("Komisyon üyelik başvuruları", "kurumsal"),
        ("Basın akreditasyonu duyurusu", "kurumsal"), ("Yayla şenlikleri ortak takvimi", "etkinlik"), ("Kariyer Günü katılım formu", "burs")]
DUYURULAR = [dict(id=f"u{i+1}", baslik=t, kat=k, kat_ad=dict(DUY_KAT)[k], tarih=tarih(i * 4), durum=("yayinda" if i % 6 else ("taslak" if i % 4 else "arsiv")),
                  oncelik="yuksek" if k == "genel-kurul" else "normal", bitis=tarih(-20 + i, False)) for i, (t, k) in enumerate(_DUY)]

# ---------------------------------------------------------------- kurumsal
YK = [("İsmail Turgut Öksüz", "Genel Başkan", "baskanlik")] + [(KISILER[i], r, "yonetim") for i, r in enumerate(
    ["Genel Başkan Yardımcısı", "Genel Başkan Yardımcısı", "Genel Sekreter", "Genel Sayman", "Kültür ve Sanattan Sorumlu Üye", "Eğitimden Sorumlu Üye", "Basın ve Halkla İlişkiler Üyesi"])]
YK += [(KISILER[8 + i], r, "denetim") for i, r in enumerate(["Denetim Kurulu Başkanı", "Denetim Kurulu Üyesi", "Denetim Kurulu Üyesi"])]
YK += [(KISILER[11 + i], r, "disiplin") for i, r in enumerate(["Disiplin Kurulu Başkanı", "Disiplin Kurulu Üyesi", "Disiplin Kurulu Üyesi"])]
YK += [(KISILER[14 + i], r, "danisma") for i, r in enumerate(["Danışma Kurulu Başkanı", "Danışma Kurulu Üyesi", "Danışma Kurulu Üyesi", "Danışma Kurulu Üyesi"])]
KURUL = [("baskanlik", "Başkanlık", "bordo"), ("yonetim", "Yönetim Kurulu", "lacivert"), ("denetim", "Denetim Kurulu", "petrol"), ("disiplin", "Disiplin Kurulu", "gri"), ("danisma", "Danışma Kurulu", "altin")]

KOMISYON = [("Kültür ve Sanat", "Tanıtım Günleri sahne programı · Kemençe atölyesi"), ("Eğitim ve Burs", "Burs dönemi değerlendirmesi · Okul kütüphaneleri"),
            ("Sosyal Yardım", "Kışlık destek kampanyası · Hasta ziyaretleri"), ("Kurumsal Diplomasi", "Köy okulları protokolü · Ortak tanıtım"),
            ("Basın ve Yayın", "Basın odası · Gurbette Bir Trabzonlu dizisi"), ("Spor", "Dernekler arası futbol turnuvası"),
            ("Ekonomi ve İş Dünyası", "Profesyoneller rehberi · Kariyer günü"), ("Hukuk", "Dernek kurma rehberi güncellemesi"),
            ("Turizm ve Tanıtım", "Yayla şenlikleri ortak takvimi"), ("Gurbet ve Yurt Dışı", "Avrupa dernekleri buluşması")]

KURUMSAL_SAYFA = [("hakkimizda", "Hakkımızda", "hakkimizda.html", "Federasyonun kuruluşu, değerleri ve çalışma alanları"),
                  ("vizyon-misyon", "Vizyon ve Misyon", "hakkimizda.html#vizyon", "Hakkımızda sayfasındaki vizyon, misyon ve değerler blokları"),
                  ("tuzuk", "Tüzük", "seffaflik.html", "Güncel tüzük metni ve PDF"),
                  ("genel-baskan", "Genel Başkan Mesajı", "genel-baskan.html", "İsmail Turgut Öksüz'ün mesajı, öncelikleri ve gündemi"),
                  ("tarihce", "Tarihçe", "hakkimizda.html#tarihce", "Kuruluştan bugüne zaman çizelgesi"),
                  ("trabzon-hakkinda", "Trabzon Hakkında", "trabzon-hakkinda.html", "Kent tarihi zaman çizelgesi ve sayılarla Trabzon"),
                  ("katilim", "Federasyona Katılım", "katilim.html", "Katılım adımları, şartlar, belgeler ve SSS"),
                  ("kadin-kollari", "Kadın Kolları", "kadin-kollari.html", "Kol tanıtımı, yönetim ve çalışma alanları"),
                  ("genclik-kollari", "Gençlik Kolları", "genclik-kollari.html", "Kol tanıtımı, yönetim ve çalışma alanları"),
                  ("burs", "Burs Programı", "burs.html", "Burs koşulları, takvim ve başvuru"),
                  ("sosyal-destek", "Sosyal Destek", "sosyal-destek.html", "Destek alanları ve başvuru"),
                  ("gonullu", "Gönüllü Ol", "gonullu.html", "Gönüllülük alanları ve form"),
                  ("tf-kart", "TF Kart", "tf-kart.html", "Kart avantajları, başvuru ve iş birlikleri")]

BELGE_TUR = [("tuzuk", "Tüzük"), ("rapor", "Faaliyet Raporu"), ("mali", "Mali Tablo"), ("denetim", "Denetim"), ("gk", "Genel Kurul"), ("kurumsal", "Kurumsal")]
BELGELER = [("Tüzük", "tuzuk", "Federasyon Tüzüğü (güncel)", "2026", "PDF · 412 KB"), ("Tüzük", "tuzuk", "Tüzük değişikliği karşılaştırma tablosu", "2025", "PDF · 188 KB"),
            ("Faaliyet raporu", "rapor", "2025 Yılı Faaliyet Raporu", "2025", "PDF · 6,2 MB"), ("Faaliyet raporu", "rapor", "2024 Yılı Faaliyet Raporu", "2024", "PDF · 5,8 MB"),
            ("Mali tablo", "mali", "2025 Gelir–Gider Tablosu", "2025", "PDF · 240 KB"), ("Mali tablo", "mali", "2024 Bilanço ve Gelir Tablosu", "2024", "PDF · 236 KB"),
            ("Denetim", "denetim", "2025 Denetim Kurulu Raporu", "2025", "PDF · 320 KB"), ("Genel kurul", "gk", "Olağan Genel Kurul Tutanağı", "2025", "PDF · 1,1 MB"),
            ("Genel kurul", "gk", "Genel Kurul Hazirun Listesi", "2025", "PDF · 520 KB"), ("Kurumsal", "kurumsal", "Kurumsal Kimlik ve Logo Kılavuzu", "2026", "ZIP · 14 MB"),
            ("Burs", "mali", "Burs Fonu Kullanım Raporu", "2025", "PDF · 410 KB")]

TEMSILCILIK = [("İstanbul Anadolu Yakası", "İstanbul", "yurtici"), ("İstanbul Avrupa Yakası", "İstanbul", "yurtici"), ("Ankara", "Ankara", "yurtici"), ("İzmir", "İzmir", "yurtici"),
               ("Kocaeli", "Kocaeli", "yurtici"), ("Bursa", "Bursa", "yurtici"), ("Trabzon İl Temsilciliği", "Trabzon", "yurtici"), ("Berlin", "Almanya", "yurtdisi"),
               ("Rotterdam", "Hollanda", "yurtdisi"), ("Brüksel", "Belçika", "yurtdisi"), ("Viyana", "Avusturya", "yurtdisi")]

AILE = ([(f"[Sanatçı] · {a}", "sanatci", "Sanatçı", y) for a, _, y in [("Kemençe", 0, "Ortahisar"), ("Horon eğitmeni", 0, "Akçaabat"), ("Ses sanatçısı", 0, "Of"), ("Ressam", 0, "Sürmene"), ("Yazar", 0, "Maçka"), ("Fotoğraf sanatçısı", 0, "Çaykara"), ("Tulum", 0, "Hayrat"), ("Sinema yönetmeni", 0, "Tonya")]]
        + [(f"[Firma adı] · {a}", "sirket", "Şirket", y) for a, y in [("Lojistik", "Arsin"), ("Gıda ve fındık", "Çarşıbaşı"), ("İnşaat", "Yomra"), ("Bilişim", "Ortahisar"), ("Turizm", "Çaykara"), ("Sağlık", "Ortahisar"), ("Tekstil", "Araklı"), ("Enerji", "Sürmene")]]
        + [(a, "kurum", "Kurum", "Tüm ilçeler") for a in ["Vakıflar", "Okullar ve eğitim kurumları", "Kooperatifler", "Sağlık kuruluşları", "Üniversite toplulukları", "Medya kuruluşları"]])

# ---------------------------------------------------------------- kültür ve medya
YAYLALAR = list(p_trb.YAY)
MIRAS = [("Sümela Manastırı", "somut", "Maçka"), ("Ayasofya Camii", "somut", "Ortahisar"), ("Atatürk Köşkü", "somut", "Ortahisar"), ("Trabzon Kalesi", "somut", "Ortahisar"),
         ("Serender ve yayla evleri", "somut", "Tüm ilçeler"), ("Kemençe", "yasayan", "Tüm ilçeler"), ("Horon", "yasayan", "Tüm ilçeler"), ("Trabzon hasırı", "yasayan", "Ortahisar"),
         ("Sürmene bıçakçılığı", "yasayan", "Sürmene"), ("Atma türkü", "yasayan", "Tüm ilçeler"), ("Yayla göçü", "yasayan", "Tüm ilçeler")]
TARIFLER = [("Kuymak (mıhlama)", "kahvalti", "Kahvaltı"), ("Hamsikoli", "ana", "Ana yemek"), ("Karalahana çorbası", "corba", "Çorba"), ("Akçaabat köftesi", "ana", "Ana yemek"),
            ("Laz böreği", "tatli", "Tatlı"), ("Hamsiköy sütlacı", "tatli", "Tatlı")]
BUYUKLER = list(p_trb.KISI)
KC = dict(p_trb.KC)
SOZLUK = list(p_trb.SOZ)
MEDYA = [(t, tur, img, n) for t, tur, img, n in p_med.AL] + [("Kemençe ustasıyla söyleşi", "podcast", "dusk", 1), ("Gurbette Bir Trabzonlu · Bölüm 3", "podcast", "night", 1),
                                                                ("Trabzon Ağzı · Bölüm 1", "podcast", "haze", 1), ("Basın kiti 2026", "belge", "rock", 1), ("Logo paketi", "belge", "ridge", 1)]
TS_KAT = [(k, a) for k, a, _ in p_trb.TSK]
TS_HABER = [(f"[{a} haberi başlığı] {i+1}", k, GORSEL[i % len(GORSEL)]) for i, (k, a) in enumerate(TS_KAT * 3)]

# ---------------------------------------------------------------- kariyer ve TF Kart
ILAN_TUR = {"tam": "Tam zamanlı", "yari": "Yarı zamanlı", "staj": "Staj", "uzak": "Uzaktan"}
ILANLAR = list(p_kar.J)
PROF = list(p_kar.PRO)
URUNLER = list(p_kar.URUN)
TFCAT = {k: a for k, a, _ in p_tf.TFCAT}
FIRMALAR = list(p_tf.FIRMS)
KAMPANYALAR = list(p_day.CAMP)
VEFAT = list(p_day.VEF)

# ---------------------------------------------------------------- iletişim ve başvurular
MESAJ_KONU = [("genel", "Genel bilgi"), ("uyelik", "Üyelik ve katılım"), ("etkinlik", "Etkinlik"), ("basin", "Basın"), ("bagis", "Bağış"), ("oneri", "Öneri ve şikâyet")]
_MS = ["Dernek üyeliği hakkında bilgi", "Tanıtım Günleri stant talebi", "Burs başvurum hakkında", "Basın akreditasyonu", "Bağış makbuzu talebi", "Web sitesinde hatalı bilgi",
       "Köyümüz için kampanya önerisi", "Kemençe kursu kayıt", "Hamsi şenliği bilet", "Yayla yolu sorunu", "Genel kurul katılım", "Gönüllü olmak istiyorum",
       "TF Kart geçmiyor", "Sponsor olmak istiyoruz", "Fotoğraf kullanım izni", "Vefat ilanı yayımlanması"]
MESAJLAR = []
for i in range(64):
    k = MESAJ_KONU[i % len(MESAJ_KONU)]
    d = ["yeni", "yeni", "inceleniyor", "yanitlandi", "yanitlandi", "arsivlendi"][i % 6] if i > 3 else "yeni"
    MESAJLAR.append(dict(id=f"m{i+1}", konu=_MS[i % len(_MS)], tur=k[0], tur_ad=k[1], ad=KISILER[(i * 7) % len(KISILER)], ilce=ILCE[(i * 5) % 18],
                         tarih=tarih(i // 2), durum=d, atanan=["Genel Sekreterlik", "Basın Birimi", "Başvuru Masası", "Dernekler Birimi"][i % 4], kanal=["Site formu", "E-posta", "Telefon"][i % 3]))
BASVURU_TUR = [("katilim", "Dernek katılımı"), ("burs", "Burs"), ("gonullu", "Gönüllü"), ("tfkart", "TF Kart"), ("isyeri", "TF Kart işyeri"), ("ilan", "İş ilanı"),
               ("aile", "Federasyon ailesi"), ("komisyon", "Komisyon görevi"), ("sosyal", "Sosyal destek")]
BASVURULAR = []
# gerçekçi dağılım: burs ve TF Kart en çok, komisyon ve aile en az (ağırlıklar toplamı 29 → 87 kayıtta ×3)
_BT_SIRA = [j for j, w in enumerate([3, 7, 4, 6, 2, 3, 1, 1, 2]) for _ in range(w)]
R.shuffle(_BT_SIRA)
for i in range(87):
    k = BASVURU_TUR[_BT_SIRA[i % len(_BT_SIRA)]]
    d = ["yeni", "inceleniyor", "inceleniyor", "yanitlandi", "arsivlendi", "yeni"][i % 6]
    kim = DERNEKLER[i % len(DERNEKLER)]["ad"] if k[0] == "katilim" else KISILER[(i * 3) % len(KISILER)]
    BASVURULAR.append(dict(id=f"b{2026000 + i + 1}", tur=k[0], tur_ad=k[1], kim=kim, ilce=ILCE[(i * 7) % 18], tarih=tarih(i // 3), durum=d,
                           sonuc=["", "", "Belge bekleniyor", "Onaylandı", "Reddedildi", ""][i % 6]))
ABONELER = [dict(id=f"a{i+1}", eposta=f"{('hemsehri' + str(i+1))}@ornek.com", ilce=ILCE[i % 18], tarih=tarih(i), durum=["abone", "abone", "abone", "onay-bekliyor", "ayrildi"][i % 5],
                 kaynak=["Ana sayfa", "E-bülten sayfası", "Etkinlik formu", "Dernek detayı"][i % 4]) for i in range(46)]

# ---------------------------------------------------------------- sistem
ROLLER = [("super", "Süper Admin", 100), ("gyy", "Genel Sekreter", 80), ("editor", "İçerik Editörü", 50), ("kat-ed", "Dernek Sorumlusu", 40),
          ("sosyal", "Başvuru Sorumlusu", 40), ("analist", "Analist", 30)]
KULLANICILAR = [("Selim Karaosmanoğlu", "super", "selim.karaosmanoglu"), ("Nur Çakıroğlu", "gyy", "nur.cakiroglu"), ("Ayşe Karadeniz", "editor", "ayse.karadeniz"),
                ("Mehmet Haliloğlu", "editor", "mehmet.haliloglu"), ("Fatma Uzun", "kat-ed", "fatma.uzun"), ("Hasan Kalyoncu", "kat-ed", "hasan.kalyoncu"),
                ("Zeynep Şahin", "sosyal", "zeynep.sahin"), ("Mustafa Yazıcı", "sosyal", "mustafa.yazici"), ("Elif Demirci", "analist", "elif.demirci"),
                ("Seda Bayraktar", "editor", "seda.bayraktar"), ("Murat Hacısalihoğlu", "kat-ed", "murat.hacisalihoglu"), ("Gül Topal", "editor", "gul.topal")]

DENETIM = []
_ISLEM = [("guncelle", "Güncelledi"), ("olustur", "Oluşturdu"), ("sil", "Çöpe taşıdı"), ("durum", "Durum değiştirdi"), ("giris", "Giriş yaptı"), ("ayar", "Ayar değiştirdi"), ("disa", "Dışa aktardı")]
_NESNE = [("Etkinlik", "Hamsi Şenliği ve Hemşehri Buluşması"), ("Dernek", "Maçkalılar Derneği"), ("Haber", "Tanıtım Günleri hazırlıkları"), ("Başvuru", "B2026014 · Burs"),
          ("Mesaj", "Tanıtım Günleri stant talebi"), ("Site Ayarı", "Bakım modu"), ("Kategori", "İlçe dernekleri"), ("Kullanıcı", "Zeynep Şahin"), ("Yasal Metin", "Aydınlatma Metni"),
          ("Duyuru", "Olağan Genel Kurul çağrısı"), ("Kurul Üyesi", "Genel Sekreter"), ("Vitrin", "Ana sayfa slaytı 2")]
for i in range(128):
    u = KULLANICILAR[i % len(KULLANICILAR)]
    isl = _ISLEM[i % len(_ISLEM)]
    n = _NESNE[(i * 5) % len(_NESNE)]
    DENETIM.append(dict(id=f"l{1000 + i}", kim=u[0], rol=u[1], islem=isl[0], islem_ad=isl[1], nesne=n[0], ad=n[1], tarih=tarih(i // 6), ip=f"85.105.{(i*13)%255}.{(i*29)%255}",
                        seviye="kritik" if isl[0] in ("sil", "ayar") else "bilgi"))

# aylık toplam üye (son 12 ay) ve etkinlik serisi — örnek
AYLAR12 = ["Ara", "Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas"]
_top = sum(d["uye"] for d in DERNEKLER)
UYE_SERI = [round(_top * (0.86 + 0.012 * i + (0.004 if i % 3 == 0 else 0))) for i in range(12)]
UYE_SERI[-1] = _top
UYE_SERI_ONCE = [round(v * 0.9) for v in UYE_SERI]
ETK_SERI = [14, 9, 11, 17, 21, 26, 31, 38, 22, 19, 16, 18]
ETK_SERI_ONCE = [11, 8, 9, 13, 16, 20, 24, 29, 18, 15, 13, 14]
HUNI = [("Ön başvuru", 41), ("Belge incelemesi", 33), ("Yönetim kurulu kararı", 27), ("Üye oldu", 24)]
