"""TF paneli modül kaydı (moduller.json) ve panel verisi (veri/panel.json)."""
import json, os
from pathlib import Path
from tf_ortak import KOK, SITE_URL
import tf_veri as V

HEPSI = ["super", "gyy", "editor", "kat-ed", "sosyal", "analist"]
ICERIK = ["super", "gyy", "editor"]

def s(id_, baslik, ikon, dosya, menude=True, roller=None, rozet=None):
    d = {"id": id_, "baslik": baslik, "ikon": ikon, "dosya": dosya, "hazir": True, "menude": menude}
    if roller:
        d["roller"] = roller
    if rozet:
        d["rozet"] = rozet
    return d

def zr(taslak, yayin, sistem=()):
    return {"taslak": list(taslak), "yayin": list(yayin), "sistem": list(sistem)}

def mod(id_, ad, grup, sira, klasor, roller, sayfalar, zorunlu=None, cekirdek=False, gorsel=None):
    a = {"zorunlu": zorunlu or {}}
    if gorsel:
        a["gorsel_alanlari"] = gorsel
    return {"id": id_, "ad": ad, "cekirdek": cekirdek, "acik": True, "grup": grup, "sira": sira, "klasor": klasor, "roller": roller,
            "bagimli": [], "bilesenler": [], "ayarlar": a, "sayfalar": sayfalar}

KART = {"web": {"kart": {"oran": "16:10", "px": [400, 250]}, "detay": {"oran": "2.4:1", "px": [1384, 576]}}, "mobil": {"kart": {"oran": "16:10", "px": [358, 224]}}, "mobil_webden_kirpilir": True}
PORTRE = {"web": {"kart": {"oran": "4:5", "px": [320, 400]}}, "mobil": {"kart": {"oran": "4:5", "px": [280, 350]}}, "mobil_webden_kirpilir": True}
LOGO = {"web": {"kart": {"oran": "1:1", "px": [160, 160]}}, "mobil": {"kart": {"oran": "1:1", "px": [96, 96]}}, "mobil_webden_kirpilir": True}

M = "moduller/"
C = "cekirdek/"
MODULLER = [
    mod("kontrol-paneli", "Kontrol Paneli", "panel", 1, M + "kontrol-paneli/", HEPSI, [s("ana", "Kontrol Paneli", "fa-gauge-high", M + "kontrol-paneli/index.html")]),
    mod("kurumsal", "Federasyon ve Kurumsal Yapı", "federasyon", 1, M + "kurumsal/", ["super", "gyy", "editor"], [
        s("sayfalar", "Kurumsal Sayfalar", "fa-building-columns", M + "kurumsal/index.html"),
        s("sayfa", "Kurumsal Sayfa Düzenle", "fa-building-columns", M + "kurumsal/sayfa.html", False),
        s("yonetim", "Başkanlık ve Kurullar", "fa-user-tie", M + "kurumsal/yonetim.html"),
        s("kisi", "Kurul Üyesi Düzenle", "fa-user-tie", M + "kurumsal/kisi.html", False),
        s("komisyonlar", "Komisyonlar", "fa-people-roof", M + "kurumsal/komisyonlar.html"),
        s("komisyon", "Komisyon Düzenle", "fa-people-roof", M + "kurumsal/komisyon.html", False),
        s("kollar", "Kadın ve Gençlik Kolları", "fa-people-group", M + "kurumsal/kollar.html"),
        s("aile", "Federasyon Ailesi", "fa-handshake", M + "kurumsal/aile.html"),
        s("belgeler", "Şeffaflık ve Belgeler", "fa-file-shield", M + "kurumsal/belgeler.html"),
        s("temsilcilikler", "Temsilcilikler", "fa-map-location-dot", M + "kurumsal/temsilcilikler.html"),
        s("kayit", "Kayıt Düzenle", "fa-pen-to-square", M + "kurumsal/kayit.html", False)],
        zorunlu={"sayfa": zr(["baslik"], ["baslik", "metin"], ["adres"]), "kisi": zr(["ad"], ["ad", "gorev", "kurul"]), "komisyon": zr(["baslik"], ["baslik", "metin"]),
                 "kayit": zr(["baslik"], ["baslik"]), "kategori": zr(["ad"], ["ad"])},
        gorsel={"kapak": KART, "portre": PORTRE}),
    mod("dernekler", "Bağlı Dernekler ve 18 İlçe", "dernekler", 1, M + "dernekler/", ["super", "gyy", "kat-ed", "analist"], [
        s("liste", "Dernekler", "fa-landmark-flag", M + "dernekler/index.html", roller=["super", "gyy", "kat-ed"]),
        s("duzenle", "Dernek Düzenle", "fa-landmark-flag", M + "dernekler/duzenle.html", False, roller=["super", "gyy", "kat-ed"]),
        s("ilceler", "18 İlçe", "fa-map", M + "dernekler/ilceler.html", roller=["super", "gyy", "kat-ed"]),
        s("ilce", "İlçe Düzenle", "fa-map", M + "dernekler/ilce.html", False, roller=["super", "gyy", "kat-ed"]),
        s("uyeler", "Dernek Üyeleri", "fa-address-book", M + "dernekler/uyeler.html", roller=["super", "gyy", "kat-ed", "analist"]),
        s("istatistik", "Dernek İstatistikleri", "fa-chart-column", M + "dernekler/istatistik.html", roller=["super", "gyy", "kat-ed", "analist"])],
        zorunlu={"dernek": zr(["baslik"], ["baslik", "ilce", "tur", "eposta"]), "ilce": zr(["baslik"], ["baslik", "metin"]), "kategori": zr(["ad"], ["ad"])},
        gorsel={"kapak": KART, "logo": LOGO}),
    mod("faaliyet", "Etkinlik, Program, Gündem ve Duyuru", "faaliyet", 1, M + "faaliyet/", ["super", "gyy", "editor", "kat-ed"], [
        s("etkinlikler", "Etkinlikler ve Takvim", "fa-calendar-days", M + "faaliyet/index.html"),
        s("etkinlik", "Etkinlik Düzenle", "fa-calendar-days", M + "faaliyet/etkinlik.html", False),
        s("duyurular", "Duyurular", "fa-bullhorn", M + "faaliyet/duyurular.html"),
        s("haberler", "Haberler ve Gündem", "fa-newspaper", M + "faaliyet/haberler.html"),
        s("icerik", "Haber ve Duyuru Düzenle", "fa-pen-to-square", M + "faaliyet/icerik.html", False),
        s("projeler", "Projeler ve Kampanyalar", "fa-hand-holding-heart", M + "faaliyet/projeler.html"),
        s("dayanisma", "Taziye ve Mutlu Günler", "fa-dove", M + "faaliyet/dayanisma.html"),
        s("vitrin", "Ana Sayfa Vitrini", "fa-table-cells-large", M + "faaliyet/vitrin.html", roller=["super", "gyy", "editor"]),
        s("kayit", "Kayıt Düzenle", "fa-pen-to-square", M + "faaliyet/kayit.html", False)],
        zorunlu={"etkinlik": zr(["baslik"], ["baslik", "tarih", "yer", "kategori"]), "icerik": zr(["baslik"], ["baslik", "spot", "metin", "kapak"]),
                 "kayit": zr(["baslik"], ["baslik"]), "kategori": zr(["ad"], ["ad"])},
        gorsel={"kapak": KART}),
    mod("kultur", "Kültür, Yayla, Tarih ve Gastronomi", "kultur", 1, M + "kultur/", ICERIK, [
        s("yaylalar", "Yaylalar", "fa-mountain-sun", M + "kultur/index.html"),
        s("miras", "Kültürel Miras ve Tarih", "fa-monument", M + "kultur/miras.html"),
        s("mutfak", "Trabzon Mutfağı", "fa-utensils", M + "kultur/mutfak.html"),
        s("buyuklerimiz", "Büyüklerimiz", "fa-user-clock", M + "kultur/buyuklerimiz.html"),
        s("sozluk", "Trabzon Ağzı Sözlüğü", "fa-book-open", M + "kultur/sozluk.html"),
        s("kayit", "Kültür Kaydı Düzenle", "fa-pen-to-square", M + "kultur/kayit.html", False)],
        zorunlu={"kayit": zr(["baslik"], ["baslik", "metin"]), "kategori": zr(["ad"], ["ad"])}, gorsel={"kapak": KART}),
    mod("medya", "Medya, Galeri ve Arşiv", "kultur", 2, M + "medya/", ICERIK, [
        s("galeri", "Foto, Video ve Belge", "fa-photo-film", M + "medya/index.html"),
        s("duzenle", "Medya Düzenle", "fa-photo-film", M + "medya/duzenle.html", False),
        s("basin", "Basın Odası", "fa-id-badge", M + "medya/basin.html"),
        s("trabzonspor", "Trabzonspor Haberleri", "fa-futbol", M + "medya/trabzonspor.html")],
        zorunlu={"medya": zr(["baslik"], ["baslik", "tur", "kapak"]), "kategori": zr(["ad"], ["ad"])}, gorsel={"kapak": KART}),
    mod("basvuru", "İletişim, Başvuru, Üyelik ve Talep", "basvuru", 1, M + "basvuru/", ["super", "gyy", "sosyal"], [
        s("mesajlar", "Gelen Mesajlar", "fa-envelope", M + "basvuru/index.html", rozet="mesaj_yeni"),
        s("mesaj", "Mesaj Ayrıntısı", "fa-envelope", M + "basvuru/mesaj.html", False),
        s("basvurular", "Başvurular ve Talepler", "fa-file-signature", M + "basvuru/basvurular.html", rozet="basvuru_yeni"),
        s("basvuru", "Başvuru Ayrıntısı", "fa-file-signature", M + "basvuru/basvuru.html", False),
        s("bulten", "E-Bülten Aboneleri", "fa-envelope-open-text", M + "basvuru/bulten.html"),
        s("formlar", "Site Formları", "fa-rectangle-list", M + "basvuru/formlar.html", roller=["super", "gyy"])],
        zorunlu={"yanit": zr([], ["yanit"]), "not": zr([], ["not"])}),
    mod("kariyer", "Kariyer, Ürünler ve TF Kart", "basvuru", 2, M + "kariyer/", ["super", "gyy", "editor", "sosyal"], [
        s("ilanlar", "İş ve Staj İlanları", "fa-briefcase", M + "kariyer/index.html"),
        s("profesyoneller", "Profesyoneller Rehberi", "fa-user-graduate", M + "kariyer/profesyoneller.html"),
        s("urunler", "Memleket Ürünleri", "fa-basket-shopping", M + "kariyer/urunler.html"),
        s("tfkart", "TF Kart İşletmeleri", "fa-id-card", M + "kariyer/tfkart.html"),
        s("kayit", "Kariyer Kaydı Düzenle", "fa-pen-to-square", M + "kariyer/kayit.html", False)],
        zorunlu={"kayit": zr(["baslik"], ["baslik", "kategori"]), "kategori": zr(["ad"], ["ad"])}, gorsel={"kapak": KART}),
]

GRUPLAR = [{"id": "panel", "ad": None, "sira": 1}, {"id": "federasyon", "ad": "Federasyon ve Kurumsal", "sira": 2}, {"id": "dernekler", "ad": "Dernekler ve İlçeler", "sira": 3},
           {"id": "faaliyet", "ad": "Etkinlik ve Gündem", "sira": 4}, {"id": "kultur", "ad": "Kültür, Trabzon ve Medya", "sira": 5},
           {"id": "basvuru", "ad": "İletişim ve Başvurular", "sira": 6}, {"id": "sistem", "ad": "Sistem", "sira": 7}]

REF = Path(os.environ.get("TF_REF", "/home/claude/ref-panel"))
_REFK = json.loads((REF / "moduller.json").read_text(encoding="utf-8"))
SAYFA_AD = {"okurlar": "Site Üyeleri", "okur": "Site Üyesi"}
def cekirdek_moduller():
    out = []
    for m in _REFK["moduller"]:
        if not m.get("cekirdek"):
            continue
        m = json.loads(json.dumps(m))
        for s_ in m["sayfalar"]:
            s_["baslik"] = SAYFA_AD.get(s_["id"], s_["baslik"])
        m["bilesenler"] = [b for b in m.get("bilesenler") or []]
        if m["id"] == "sayfalar":
            m["sayfalar"].append({"id": "eslesme", "baslik": "Site ve Panel Eşlemesi", "ikon": "fa-diagram-project", "dosya": "cekirdek/sayfalar/eslesme.html", "hazir": True, "menude": False})
        out.append(m)
    return out
MODULLER += cekirdek_moduller()

IZIN_AD = {"ai-maliyet": ("mali", "Bağış ve Mali Kayıt", "Bağış tahsilatı, kampanya ve mali tablolar"), "cron-saglik": ("cron-saglik", "Cron ve Sistem Sağlığı", "Cron, kuyruk, entegrasyon hataları"),
           "icerik": ("icerik", "İçerik", "Haber, duyuru, etkinlik, kültür ve medya kaydı oluşturma, düzenleme, yayınlama"), "vitrin": ("vitrin", "Vitrin ve Duyurular", "Ana sayfa vitrini ve öncelikli duyurular"),
           "yorum": ("yorum", "Mesaj ve Başvuru", "Mesaj ve başvuruları görme, yanıtlama, not ekleme"), "ai-havuz": ("ai-havuz", "Dernek ve İlçe", "Dernek profilleri, yetkililer, ilçe sayfaları"),
           "spor": ("spor", "Kültür ve Medya", "Yayla, miras, mutfak, sözlük ve medya arşivi"), "sosyal": ("sosyal", "Etkinlik ve Takvim", "Etkinlik takvimi ve katılım kayıtları"),
           "bulten-push": ("bulten-push", "E-bülten ve Bildirim", "E-bülten ve SMS hatırlatma"), "rapor": ("rapor", "Raporlar", "Rapor görüntüleme ve dışa aktarım")}
IZIN = [("icerik", "İçerik", "Haber, duyuru, etkinlik ve kültür içeriği oluşturma, düzenleme, yayımlama"),
        ("kurumsal", "Kurumsal Yapı", "Kurumsal sayfalar, kurullar, komisyonlar, belgeler"),
        ("dernek", "Dernek ve İlçe", "Dernek profilleri, yetkililer, ilçe sayfaları"),
        ("basvuru", "Başvuru ve Mesaj", "Gelen mesaj ve başvuruları görme, yanıtlama, not ekleme"),
        ("vitrin", "Ana Sayfa Vitrini", "Slayt ve vitrin bloklarını düzenleme"),
        ("rapor", "Raporlar", "Rapor ve istatistik görüntüleme, dışa aktarım"),
        ("cron-saglik", "Sistem Sağlığı", "Cron, kuyruk, entegrasyon hataları"),
        ("kullanici", "Kullanıcı Yönetimi", "Kullanıcı davet etme, rol atama")]
ROL_IZIN = {r["id"]: [IZIN_AD.get(z, (z,))[0] for z in r["izin_gruplari"]] for r in _REFK["roller"]}

def yaz():
    kayit = {
        "proje": "trabzonfed", "proje_adi": "Trabzonlular Federasyonu", "tema": "tema/trabzonfed.css",
        "site_adresi": SITE_URL + "anasayfa.html", "yakinda_sayfasi": "cekirdek/yakinda.html",
        "menu": {"katlanir": True, "etkin_grup_acik": True, "durumu_hatirla": True, "daraltma": "ikon"},
        "roller": [{"id": r, "ad": a, "seviye": sv, "izin_gruplari": ROL_IZIN[r]} for r, a, sv in V.ROLLER],
        "rol_degistirici": [r for r, _, _ in V.ROLLER],
        "etkilesim": {"satir": "sayfa", "kucuk_tanim": "cekmece", "onay": "pencere"},
        "izin_gruplari": [{"id": v[0], "ad": v[1], "aciklama": v[2]} for v in IZIN_AD.values()],
        "dogrulama": {"yontem": "eposta-kodu", "giriste_sorulmayan_roller": ["super"], "hassas_islemler": ["rol-degistir", "toplu-silme", "bakim-modu-ac", "sifre-degistir", "disa-aktarim"]},
        "gruplar": GRUPLAR,
        "sosyal_baglantilar": {"platformlar": [
            {"id": "facebook", "ad": "Facebook", "ikon": "fa-brands fa-facebook", "onek": "facebook.com/", "acik": True},
            {"id": "instagram", "ad": "Instagram", "ikon": "fa-brands fa-instagram", "onek": "instagram.com/", "acik": True},
            {"id": "youtube", "ad": "YouTube", "ikon": "fa-brands fa-youtube", "onek": "youtube.com/@", "acik": True},
            {"id": "x", "ad": "X", "ikon": "fa-brands fa-x-twitter", "onek": "x.com/", "acik": True},
            {"id": "linkedin", "ad": "LinkedIn", "ikon": "fa-brands fa-linkedin", "onek": "linkedin.com/company/", "acik": True}]},
        "moduller": MODULLER,
    }
    (KOK / "moduller.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
    yeni_m = sum(1 for m in V.MESAJLAR if m["durum"] == "yeni")
    yeni_b = sum(1 for b in V.BASVURULAR if b["durum"] == "yeni")
    pers = {"super": ("Selim Karaosmanoğlu", "SK", "Süper Admin", "selim.karaosmanoglu"), "gyy": ("Nur Çakıroğlu", "NÇ", "Genel Sekreter", "nur.cakiroglu"),
            "editor": ("Ayşe Karadeniz", "AK", "İçerik Editörü", "ayse.karadeniz"), "kat-ed": ("Fatma Uzun", "FU", "Dernek Sorumlusu", "fatma.uzun"),
            "sosyal": ("Zeynep Şahin", "ZŞ", "Başvuru Sorumlusu", "zeynep.sahin"), "analist": ("Elif Demirci", "ED", "Analist", "elif.demirci")}
    veri = {
        "_aciklama": "Trabzonlular Federasyonu paneline özgü örnek veri. İçerik başlıkları ve adlar sitedeki arayüz paketinden okunur.",
        "simdi": {"tarih": "2026-12-02", "gun": "Çarşamba", "saat": "16.05"},
        "personalar": {k: {"ad": a, "bas_harf": b, "unvan": u, "eposta": f"{ep}@trabzonlularfederasyonu.org"} for k, (a, b, u, ep) in pers.items()},
        "rozetler": {"mesaj_yeni": yeni_m, "basvuru_yeni": yeni_b},
        "bildirimler": [
            {"hedef": "basvuru.mesajlar", "tur": "warm", "ikon": "fa-envelope", "baslik": f"{yeni_m} yeni mesaj", "metin": "Tanıtım Günleri stant talebi ve 3 üyelik sorusu bekliyor", "saat": "15.58", "okunmadi": True},
            {"hedef": "basvuru.basvurular", "tur": "info", "ikon": "fa-file-signature", "baslik": f"{yeni_b} yeni başvuru", "metin": "Dernek katılımı, burs ve TF Kart başvuruları", "saat": "15.20", "okunmadi": True},
            {"hedef": "faaliyet.etkinlikler", "tur": "ok", "ikon": "fa-calendar-check", "baslik": "Etkinlik yarın yayına çıkıyor", "metin": "Akçaabat Horon Ekibi Yıl Sonu Gösterisi · 06.12.2026", "saat": "14.40", "okunmadi": True},
            {"hedef": "dernekler.liste", "tur": "warm", "ikon": "fa-landmark-flag", "baslik": "Dernek onay bekliyor", "metin": "Rotterdam Karadeniz Trabzon Derneği profili gönderildi", "saat": "12.10", "okunmadi": False},
            {"hedef": "sistem-sagligi.ana", "tur": "warm", "ikon": "fa-triangle-exclamation", "baslik": "SMS servisi uyarısı", "metin": "Son 1 saatte 2 gönderim yeniden denendi", "saat": "11.05", "okunmadi": False},
            {"hedef": "denetim-izi.liste", "tur": "info", "ikon": "fa-clipboard-list", "baslik": "Toplu dışa aktarım yapıldı", "metin": "Başvurular · CSV · Genel Sekreterlik", "saat": "Dün", "okunmadi": False}],
    }
    (KOK / "veri" / "panel.json").write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
