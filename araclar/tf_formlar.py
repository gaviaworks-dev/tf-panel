"""Site formları kaydı — sitedeki HER formun panelde düştüğü yer.
Form alanları ve başarı metinleri doğrudan sitenin çıktısından okunur (site değişirse kayıt da değişir; tf_denetim_esleme.py çelişkiyi yakalar).
İçe aktarıldığında başvuru türlerini (V.BASVURU_TUR) ve örnek başvuruları (V.BASVURULAR) yeni form türleriyle genişletir."""
import random, re
from pathlib import Path
from bs4 import BeautifulSoup
import tf_veri as V
from tf_sis import SITE_OUT

# (sayfa, sıra) → (kod, ad, grup, hedef, birim, yanıt süresi)
# hedef: basvuru (Başvurular) · mesaj (Gelen Mesajlar) · bulten (E-Bülten) · sistem (panele kayıt düşmez: arama/sorgu)
META = {
    ("acil-dayanisma", 0): ("acil", "Acil dayanışma bildirimi", "Bildirim", "basvuru", "Nöbetçi koordinatör", "1 saat"),
    ("acil-dayanisma", 1): ("kan", "Kan bağışçısı ağı", "Kayıt", "basvuru", "Sosyal Yardım Komisyonu", "—"),
    ("anma-vefa-geceleri", 0): ("anma", "Anılma önerisi", "Öneri", "basvuru", "Kültür Komisyonu", "15 iş günü"),
    ("bakim", 0): ("bakim", "Yayına geçince haber ver", "Abonelik", "bulten", "Sistem", "—"),
    ("basin-odasi", 0): ("basin", "Basın desteği talebi", "Talep", "basvuru", "Basın ve Yayın Komisyonu", "3 iş günü"),
    ("burs", 0): ("burs", "Burs", "Başvuru", "basvuru", "Eğitim Komisyonu", "Kasım sonu"),
    ("dernek-detay", 0): ("dernek-mesaj", "Derneğe mesaj", "Mesaj", "mesaj", "İlgili derneğin sorumlusu", "3 iş günü"),
    ("e-bulten", 0): ("bulten", "E-bülten aboneliği", "Abonelik", "bulten", "Basın ve Yayın Komisyonu", "—"),
    ("etkinlik-detay", 0): ("etk-katilim", "Etkinlik katılım kaydı", "Kayıt", "basvuru", "Etkinliği düzenleyen birim", "—"),
    ("etkinlikler", 0): ("etk-talep", "Etkinliği takvime ekletme", "Talep", "basvuru", "İlgili komisyon", "7 iş günü"),
    ("federasyon-ailesi", 0): ("aile", "Federasyon ailesi", "Başvuru", "basvuru", "İlgili komisyon", "15 iş günü"),
    ("genclik-katil", 0): ("genclik", "Gençlik Kolları başvurusu", "Başvuru", "basvuru", "Gençlik Kolları", "7 iş günü"),
    ("gonullu", 0): ("gonullu", "Gönüllü", "Kayıt", "basvuru", "Gönüllü koordinatörü", "3 iş günü"),
    ("ilan-detay", 0): ("ilan-basvuru", "İlana başvuru", "Başvuru", "basvuru", "İlanı veren işveren", "İşveren"),
    ("ilan-ver", 0): ("ilan", "İş ilanı", "Talep", "basvuru", "İş ve Kariyer Komisyonu", "1 iş günü"),
    ("iletisim", 0): ("iletisim", "İletişim formu", "Mesaj", "mesaj", "Konuya göre birim", "3 iş günü"),
    ("kadin-katil", 0): ("kadin", "Kadın Kolları başvurusu", "Başvuru", "basvuru", "Kadın Kolları", "7 iş günü"),
    ("kampanya-detay", 0): ("bagis", "Bağış talimatı", "Bağış", "basvuru", "Mali İşler", "Anında"),
    ("katilim-sorgula", 0): ("sorgu", "Başvuru durumu sorgulama", "Sorgu", "sistem", "Başvurular kaydından okunur", "—"),
    ("komisyonlar", 0): ("komisyon", "Komisyon görevi", "Başvuru", "basvuru", "Komisyon başkanı", "2 hafta"),
    ("kvkk", 0): ("kvkk", "KVKK başvurusu", "Yasal", "basvuru", "Veri sorumlusu irtibat kişisi", "30 gün (yasal)"),
    ("memleket-urunleri", 0): ("urun", "Ürün talebi", "Talep", "basvuru", "Üretici (doğrudan)", "Üretici"),
    ("memleket-urunleri", 1): ("uretici", "Üretici başvurusu", "Başvuru", "basvuru", "İş ve Kariyer Komisyonu", "15 iş günü"),
    ("mutlu-gunler", 0): ("mutlu", "Mutlu haber bildirimi", "Bildirim", "basvuru", "Basın ve Yayın Komisyonu", "Teyit sonrası"),
    ("profesyoneller", 0): ("uzman", "Uzmana iletişim talebi", "Talep", "basvuru", "Uzman (doğrudan)", "Uzman"),
    ("profesyoneller", 1): ("rehber", "Profesyoneller rehberi başvurusu", "Başvuru", "basvuru", "İş ve Kariyer Komisyonu", "Doğrulama sonrası"),
    ("projeler", 0): ("proje", "Proje önerisi", "Öneri", "basvuru", "İlgili komisyon", "15 iş günü"),
    ("sosyal-destek", 0): ("sosyal", "Sosyal destek", "Talep", "basvuru", "Sosyal Yardım Komisyonu", "3 iş günü"),
    ("sozluk", 0): ("sozluk", "Sözlüğe kelime önerisi", "Öneri", "basvuru", "Kültür Komisyonu", "Teyit sonrası"),
    ("spor", 0): ("spor", "Trabzonspor organizasyonu", "Kayıt", "basvuru", "Spor Komisyonu", "Organizasyon"),
    ("tanitim-gunleri", 0): ("stand", "Tanıtım Günleri stand başvurusu", "Başvuru", "basvuru", "Tanıtım Günleri ekibi", "İlçe yerleşimi"),
    ("taziye", 0): ("vefat", "Vefat bildirimi", "Bildirim", "basvuru", "Sosyal Yardım Komisyonu", "Aile teyidi"),
    ("tf-kart-isyeri-basvuru", 0): ("isyeri", "TF Kart işyeri", "Başvuru", "basvuru", "TF Kart iş birliği ekibi", "7 iş günü"),
    ("tf-kart", 0): ("tfkart", "TF Kart", "Başvuru", "basvuru", "TF Kart ekibi", "2–3 hafta"),
    ("uyelik", 0): ("katilim", "Dernek katılımı", "Başvuru", "basvuru", "Genel Sekreterlik", "10 iş günü"),
    ("vefat-detay", 0): ("taziye-defter", "Taziye defteri mesajı", "Moderasyon", "basvuru", "Aile onayı", "Aile onayı"),
    ("yayla-senlikleri", 0): ("ulasim", "Yayla şenliği ulaşım kaydı", "Kayıt", "basvuru", "Kültür Komisyonu", "Sefer kesinleşince"),
    ("404", 0): ("arama", "Site içi arama", "Sorgu", "sistem", "Arama dizini", "—"),
    ("arama", 0): ("arama", "Site içi arama", "Sorgu", "sistem", "Arama dizini", "—"),
}
KAPALI = {"burs": "Dönem 15.12.2026’da kapanır", "stand": "Tanıtım Günleri 2027 başvuruları Şubat’ta açılır", "spor": "Organizasyon duyurulunca açılır"}


def site_formlari():
    """Sitedeki formlar: (sayfa, sıra, alan etiketleri, başarı başlığı, alt metin, kvkk onayı var mı)"""
    out = []
    for p in sorted(SITE_OUT.glob("*.html")):
        if p.stem == "index":
            continue
        s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")
        for i, f in enumerate((s.find("main") or s.body).find_all("form")):
            alan = []
            for l in f.find_all("label"):
                t = re.sub(r"\s+", " ", l.get_text(" ", strip=True)).replace(" *", "").strip()
                if t and not t.startswith(("Aydınlatma Metni", "Kişisel verilerimi", "Dosya seçin")) and len(t) < 60:
                    alan.append(t)
            kvkk = bool(f.find(string=re.compile("Aydınlatma Metni|Kişisel verilerimi")))
            dosya = bool(f.find("input", attrs={"type": "file"})) or "Dosya seçin" in f.get_text()
            out.append((p.stem, i, alan, f.get("data-ok", ""), f.get("data-sub", ""), kvkk, dosya))
    return out


def kayit():
    """Kayıt: her site formu + META. META'da olmayan form → çelişki (denetim yakalar)."""
    r = []
    for sayfa, i, alan, ok, sub, kvkk, dosya in site_formlari():
        m = META.get((sayfa, i))
        r.append({"sayfa": sayfa, "sira": i, "alanlar": alan, "ok": ok, "sub": sub, "kvkk": kvkk, "dosya": dosya,
                  "kod": m[0] if m else None, "ad": m[1] if m else None, "grup": m[2] if m else None, "hedef": m[3] if m else None,
                  "birim": m[4] if m else None, "sure": m[5] if m else None, "kapali": KAPALI.get(m[0]) if m else None})
    return r


FORMLAR = kayit()

# ---- başvuru türlerini site formlarıyla tamamla (mevcut 9 tür ve 87 örnek başvuru korunur)
_var = {k for k, _ in V.BASVURU_TUR}
for f in FORMLAR:
    if f["hedef"] == "basvuru" and f["kod"] and f["kod"] not in _var:
        V.BASVURU_TUR.append((f["kod"], f["ad"]))
        _var.add(f["kod"])
_R = random.Random(2027)
_n = len(V.BASVURULAR)
for j, (k, ad) in enumerate([t for t in V.BASVURU_TUR if t[0] not in {b["tur"] for b in V.BASVURULAR}]):
    for x in range(_R.choice([1, 2, 2, 3])):
        i = _n + 1
        _n += 1
        d = _R.choice(["yeni", "yeni", "inceleniyor", "yanitlandi", "arsivlendi"])
        V.BASVURULAR.append(dict(id=f"b{2026000 + i}", tur=k, tur_ad=ad, kim=V.KISILER[(i * 5) % len(V.KISILER)], ilce=V.ILCE[(i * 11) % 18],
                                 tarih=V.tarih(_R.randint(0, 40)), durum=d, sonuc={"yanitlandi": "Onaylandı", "arsivlendi": "Sonuçlandı"}.get(d, "")))


# ===================================================================== panel ekranları
def _sayac():
    from collections import Counter
    c = Counter(b["tur"] for b in V.BASVURULAR)
    return c


def ekran():
    """Başvuru ve İletişim › Site Formları: sitedeki her form, panelde düştüğü yer, alıcı birim, yanıt süresi, alanlar, başarı metni (düzenlenebilir)."""
    from tf_ortak import sayfa, sayfa_basi, btn_hedef, e, ico
    from tf_istat_ortak import istat_liste, hucre_ad, pstat, bant, sayi
    c = _sayac()
    HEDEF = {"basvuru": ("Başvurular", "basvuru.basvurular"), "mesaj": ("Gelen Mesajlar", "basvuru.mesajlar"), "bulten": ("E-Bülten Aboneleri", "basvuru.bulten"), "sistem": ("Kayıt düşmez", None)}
    rows = []
    for i, f in enumerate(FORMLAR):
        hed = HEDEF.get(f["hedef"], ("—", None))
        adet = c.get(f["kod"], 0) if f["hedef"] == "basvuru" else (len(V.MESAJLAR) if f["kod"] == "iletisim" else (len(V.ABONELER) if f["kod"] == "bulten" else 0))
        durum = "kapali" if f["kapali"] else ("sistem" if f["hedef"] == "sistem" else "acik")
        veri = {"ad": f["ad"], "sayfa": f["sayfa"], "grup": f["grup"], "hedef": f["hedef"], "adet": adet, "alan": len(f["alanlar"]),
                "hedefad": hed[0], "birim": f["birim"], "sure": f["sure"], "alanlar": " · ".join(f["alanlar"]) or "—", "ok": f["ok"] or "—", "sub": f["sub"] or "—",
                "kvkk": "Var · Aydınlatma Metni onayı zorunlu" if f["kvkk"] else "Yok", "dosya": "Var" if f["dosya"] else "Yok", "kod": f["kod"],
                "durumad": {"kapali": "Kapalı · " + (f["kapali"] or ""), "sistem": "Sistem formu", "acik": "Açık"}[durum], "adres": f'{f["sayfa"]}.html'}
        hs = [hucre_ad(f["ad"], f'{e(f["sayfa"])}.html{" · " + str(f["sira"] + 1) + ". form" if f["sira"] else ""}', "fa-rectangle-list"),
              f'<td class="kb-gizle-m">{e(f["grup"])}</td>',
              f'<td class="kb-gizle-m">{("<a class=" + chr(34) + "kb-bag" + chr(34) + " data-hedef=" + chr(34) + hed[1] + chr(34) + " href=" + chr(34) + "#icerik" + chr(34) + ">" + e(hed[0]) + "</a>") if hed[1] else e(hed[0])}</td>',
              f'<td class="kb-gizle-t">{e(f["birim"])}</td>', f'<td class="kb-gizle-t">{e(f["sure"])}</td>',
              f'<td class="say">{adet or "—"}</td>',
              f'<td>{pstat("off", "Kapalı") if durum == "kapali" else (pstat("info", "Sistem") if durum == "sistem" else pstat("ok", "Açık"))}</td>']
        rows.append((veri, hs, f'{f["ad"]} {f["sayfa"]} {f["birim"]} {f["grup"]}', durum))
    gruplar = sorted({f["grup"] for f in FORMLAR})
    liste = istat_liste("fr", "form", "Sitedeki Formlar", "fa-rectangle-list", f"{len(FORMLAR)} form · {len({f['sayfa'] for f in FORMLAR})} sayfa",
                        [("Form", "kb-ana", "ad", "metin"), ("Tür", "kb-gizle-m", "grup", "metin"), ("Panelde Düştüğü Yer", "kb-gizle-m", "hedefad", "metin"),
                         ("Alıcı Birim", "kb-gizle-t", "birim", "metin"), ("Yanıt Süresi", "kb-gizle-t"),
                         ("Kayıt · 30 gün", "say", "adet", "sayi"), ("Durum", "")],
                        rows, [("grup", "Tür:", [(g, g, sum(1 for f in FORMLAR if f["grup"] == g)) for g in gruplar], "Bütün Türler"),
                               ("hedef", "Düştüğü yer:", [(k, v[0], sum(1 for f in FORMLAR if f["hedef"] == k)) for k, v in HEDEF.items()], "Her Yer")],
                        ara_yer="Form, sayfa ya da birim ara", sayfa_boy=25, karne="frAyar",
                        cipler=[("acik", "Açık"), ("kapali", "Kapalı"), ("sistem", "Sistem")])
    alan = lambda etk, k: f'<div class="kb-karne-s"><span>{e(etk)}</span><b data-oz="{k}">—</b></div>'
    inp = lambda etk, k, iid: f'<div class="frow"><label for="{iid}">{e(etk)}</label><input class="finput" id="{iid}" data-oz-deger="{k}" type="text"></div>'
    sablon = f"""
<template id="frAyar" data-baslik="Form Ayarları" data-alt="Sitedeki form · panelde düştüğü yer, alıcı birim ve kullanıcıya gösterilen metinler">
  <div class="kb-karne-bas"><div><h3 data-oz="ad">—</h3><p><span data-oz="adres">—</span> · <span data-oz="grup">—</span></p></div>
    <div class="kb-karne-skor"><b data-oz="adet">—</b><small>kayıt · 30 gün</small><span data-oz="durumad">—</span></div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Yönlendirme</div>
    {inp("Alıcı birim", "birim", "frBirim")}{inp("Yanıt süresi (kullanıcıya söz verilen)", "sure", "frSure")}
    <div class="kb-karne-izgara">{alan("Panelde düştüğü yer", "hedefad")}{alan("Başvuru türü kodu", "kod")}{alan("KVKK onayı", "kvkk")}{alan("Dosya yükleme", "dosya")}</div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Gönderim sonrası metin</div>
    {inp("Başarı başlığı", "ok", "frOk")}{inp("Açıklama", "sub", "frSub")}</div>
  <div class="kb-fs"><div class="kb-fs-tt">Alanlar</div><p class="kb-not" data-oz="alanlar">—</p></div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-ghost btn-sm" data-kapat>Vazgeç</button>
    <button type="button" class="btn btn-acc btn-sm" data-kapat>{ico("fa-floppy-disk")}Kaydet</button>
  </div>
</template>
"""
    main = (sayfa_basi("Site Formları", f"Sitedeki {len(FORMLAR)} formun her biri · panelde düştüğü yer, alıcı birim, yanıt süresi ve kullanıcıya gösterilen metinler",
                       btn_hedef("basvuru.basvurular", "Başvurular", "fa-inbox") + "\n      " + btn_hedef("basvuru.mesajlar", "Gelen Mesajlar", "fa-envelope"))
            + bant("bilgi", "fa-link", "Kural:", "Sitedeki her form burada kayıtlıdır; kaydı olmayan form yayına çıkmaz. Kapalı form sitede “Başvurular şu an kapalı” notuyla görünür.")
            + f'<section class="pnl-card kb-ust-bosluk" aria-label="Site formları">{liste}</section>' + sablon)
    sayfa("moduller/basvuru/formlar.html", "basvuru.formlar", "Site Formları", main, js=("bilesen", "form", "alan"))


def site_ayar_ek():
    """Site Ayarları'na referansta olmayan iki sekme: Menü (sitenin üst menüsü, core.NAV) ve Bağış (banka hesapları; sitedeki bagis.html'den)."""
    from tf_ortak import KOK, e, ico
    p = KOK / "cekirdek/site-ayarlari/index.html"
    t = p.read_text(encoding="utf-8")
    satir = lambda yazi, alt: (f'<div class="km-satir" data-sira=""><button aria-label="Sırayı değiştir (sürükleyin ya da ok tuşları)" class="kb-tutamac" type="button">{ico("fa-grip-vertical")}</button>'
                               f'<span class="km-yazi">{e(yazi)}<small>{e(alt)}</small></span><button aria-label="Düzenle" class="ia-btn" data-satir-duzenle="" type="button">{ico("fa-pen")}</button>'
                               f'<button aria-label="Kaldır" class="ia-btn danger" data-satir-sil="" type="button">{ico("fa-trash")}</button></div>')
    menu = "".join(f'<div class="form-sec"><div class="form-sec-tt">{ico("fa-bars")}{e(g)}<span class="fs-ek">{len(l)} bağlantı · sürükleyerek sıralayın</span></div>'
                   f'<div class="kb-madde" data-satir-ad="Bağlantı" data-satir-alan1="Başlık" data-satir-alan2="Sayfa" data-satir-liste="" data-siralanir="">{"".join(satir(a, u) for a, u in l)}</div></div>'
                   for g, _, l in V.core.NAV)
    b = BeautifulSoup((SITE_OUT / "bagis.html").read_text(encoding="utf-8"), "html.parser")
    hes = [(c.select_one(".tag").get_text(strip=True), c.select_one("strong").get_text(strip=True), c.select("span")[-1].get_text(strip=True))
           for c in b.select(".card") if c.select_one(".tag") and c.select_one("strong") and "TR" in c.select_one("strong").get_text()]
    bagis = (f'<div class="form-sec"><div class="form-sec-tt">{ico("fa-building-columns")}Banka Hesapları<span class="fs-ek">bagis.html ve kampanya sayfalarında bu sırayla görünür</span></div>'
             f'<div class="kb-madde" data-satir-ad="Hesap" data-satir-alan1="Fon adı" data-satir-alan2="IBAN · banka" data-satir-liste="" data-siralanir="">'
             + "".join(satir(f, f"{i} · {k}") for f, i, k in hes) + '</div></div>'
             f'<div class="form-sec"><div class="form-sec-tt">{ico("fa-credit-card")}Çevrim İçi Bağış<span class="fs-ek">kampanya sayfalarındaki “bağışla” düğmesi</span></div>'
             f'<div class="frow"><label for="saBagisSaglayici">Ödeme sağlayıcısı</label><input class="finput" id="saBagisSaglayici" type="text" value="[Sanal POS sağlayıcısı]"></div>'
             f'<div class="frow"><label for="saBagisTutar">Hazır tutarlar (₺)</label><input class="finput" id="saBagisTutar" type="text" value="250, 500, 1.000, 2.500"></div>'
             f'<div class="frow"><label for="saBagisMakbuz">Makbuz e-postası gönderen</label><input class="finput" id="saBagisMakbuz" type="email" value="bagis@trabzonlularfederasyonu.org"></div></div>')
    yeni_tab = (f'<button aria-selected="false" class="sa-form-tab" data-panel="sMenu" role="tab" type="button">{ico("fa-bars")}Menü</button>'
                f'<button aria-selected="false" class="sa-form-tab" data-panel="sBagis" role="tab" type="button">{ico("fa-hand-holding-heart")}Bağış</button>')
    i = t.index('data-panel="sFooter"'); i = t.rfind("<button", 0, i)
    t = t[:i] + yeni_tab + t[i:]
    j = t.index('<div class="sa-form-panel" hidden="" id="sFooter"')
    t = t[:j] + f'<div class="sa-form-panel" hidden="" id="sMenu" role="tabpanel">{menu}</div><div class="sa-form-panel" hidden="" id="sBagis" role="tabpanel">{bagis}</div>' + t[j:]
    p.write_text(t, encoding="utf-8")
    return len(hes)
