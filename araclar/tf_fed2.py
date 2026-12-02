"""TF paneli — etkinlik/gündem, kültür, medya, başvuru ve kariyer modülleri."""
from tf_ortak import *
from tf_liste import *
from tf_form import *
from tf_fed import ilce_suz, ILCE_SEC, yonlendir, genel_kayit
import tf_veri as V

ORG = sorted({x["org"] for x in V.ETKINLIKLER})

# =====================================================================  ETKİNLİK, GÜNDEM, DUYURU
def faaliyet():
    d = "moduller/faaliyet/"
    rows = []
    for x in V.ETKINLIKLER:
        ton = {"kultur": "marka", "egitim": "bilgi", "dayanisma": "ok", "spor": "uyari", "yayla": "notr"}[x["kat"]]
        rows.append(satir(x["id"], x["durum"], x["baslik"], f"etkinlik.html?id={x['id']}",
                          [h_ana(x["baslik"], f'{e(x["yer"])}', gorsel=x["gorsel"]), h_kat(x["kat_ad"]), h_metin(e(x["org"]), "kb-gizle-t"),
                           h_durum(x["durum"]), h_tarih(x["tarih"], ""), h_say(yonlendir(x["katilim"]))],
                          {"kategori": x["kat"], "org": x["org"], "ilce": x["ilce"], "tip": x["tip"], "tarih": x["tarih"], "ton": ton, "katilim": x["katilim"]},
                          f'{x["baslik"]} {x["yer"]} {x["org"]} {x["kat_ad"]} {x["ilce"]}'))
    tid = "fEtkKat"
    kat = kategori_sablonlari(tid, "etkinlik", "Etkinlik Kategorileri", "Takvim renkleri ve sitedeki süzgeç çipleri",
                              [(V.EV_KAT[k], V.EV_RENK[k], sum(1 for x in V.ETKINLIKLER if x["kat"] == k), True,
                                {"kultur": [("Konser", 2, True), ("Tanıtım Günleri", 1, True), ("Anma ve Vefa", 1, True)], "egitim": [("Burs", 1, True), ("Kurs", 1, True), ("Kariyer", 1, True)],
                                 "dayanisma": [("Hemşehri buluşması", 3, True), ("Sağlık", 1, True)], "spor": [("Turnuva", 1, True)], "yayla": [("Yayla şenliği", 1, True), ("Doğa yürüyüşü", 2, True)]}[k]) for k in V.EV_KAT], "etkinlikler#", "faaliyet.kategori")
    main = sayfa_basi("Etkinlikler ve Takvim", f"Federasyon ve dernek etkinlikleri · {len(V.ETKINLIKLER)} kayıt · sitede takvim, liste, ana sayfa ve dernek detayı",
                      kategori_btn(tid) + "\n      " + btn_hedef("faaliyet.etkinlik", "Yeni Etkinlik", "fa-plus", True, "?yeni=1")) + liste(
        "ev", "etkinlik", "Etkinlikler", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("zamanli", "Zamanlanmış"), ("arsiv", "Geçmiş / Arşiv")],
        [("kategori", "Kategori:", [(k, a, sum(1 for x in V.ETKINLIKLER if x["kat"] == k)) for k, a in V.EV_KAT.items()], "Bütün Kategoriler"),
         ("tip", "Düzenleyen:", [("fed", "Federasyon"), ("der", "Üye dernek")], "Hepsi"),
         ("org", "Dernek:", [(o, o) for o in ORG], "Bütün Düzenleyenler"), ilce_suz("İlçe:", V.ETKINLIKLER)],
        [("Etkinlik", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("Düzenleyen", "kb-gizle-t", "org", "metin"), ("Durum", ""), ("Tarih", "", "tarih", "tarih"), ("Katılım", "kb-gizle-t", "katilim", "sayi")],
        rows, diger=diger_menu("Etkinlik", ekler=f'<button type="button" data-durum-icin="yayinda" data-bildir="Etkinlik ana sayfa vitrinine eklendi">{ico("fa-star")}Vitrine Ekle</button>'),
        takvim="02.12.2026", ara_yer="Etkinlik, yer ya da dernek ara")
    sayfa(d + "index.html", "faaliyet.etkinlikler", "Etkinlikler ve Takvim", main, sonra=kat)

    x = V.ETKINLIKLER[9]
    detay = "\n".join([
        sec_blok("Etkinlik", "fa-calendar-days", izgara(
            girdi("fBaslik", "baslik", x["baslik"], "60|80", buyuk=True, zorunlu="Etkinlik adı zorunlu.", etiket="Etkinlik Adı", hata="Etkinlik adı zorunlu."),
            metin_alani("fSpot", "spot", x["aciklama"], "160|200", 2, "Kısa Açıklama", "Takvim kartında ve paylaşımda"))),
        sec_blok("Zaman ve Yer", "fa-location-dot", izgara(
            frow("Başlangıç", tarih_sec("evBas", "2027-01-17 19.00", "bugun") + '<span class="fhint">Takvimde bu güne düşer</span>', ipucu=None),
            frow("Bitiş", tarih_sec("evBit", "2027-01-17 23.00", "bugun")),
            girdi("fYer", "yer", x["yer"], etiket="Mekân", zorunlu="Mekân zorunlu.", hata="Mekân zorunlu."),
            girdi("fHarita", "harita", "https://maps.google.com/?q=Kadıköy+Etkinlik+Salonu", etiket="Harita Bağlantısı"),
            frow("İlçe Eşlemesi", secim(None, "İlçe", ILCE_SEC, bos="İlçe seçin", alan="ilce", deger="Ortahisar")),
            frow("Kategori", secim(None, "Kategori", list(V.EV_KAT.items()), bos="Kategori seçin", alan="kategori", deger=x["kat"])), iki=True)),
        sec_blok("Düzenleyen", "fa-people-group", secenek_kart("evOrg", [("fed", "Federasyon", "Takvimde federasyon renginde"), ("der", "Üye dernek", "Takvimde dernek renginde; dernek sayfasında da görünür")], "fed") +
                 frow("Düzenleyen Dernek", secim(None, "Dernek", [(dd["id"], dd["ad"], dd["ilce"]) for dd in V.DERNEKLER], bos="Dernek seçin", alan="dernek"))),
        sec_blok("Program", "fa-list-ol", madde_listesi("Program satırı", "Saat", "Etkinlik", [("19.00", "Karşılama ve hamsi tava"), ("20.00", "Kemençe dinletisi"), ("21.00", "18 ilçe dernek standları"), ("22.00", "Horon")]), "Etkinlik detayındaki akış"),
        sec_blok("Katılım ve Kayıt", "fa-ticket", izgara(
            girdi("fKont", "kontenjan", "800", etiket="Kontenjan"), girdi("fUcret", "ucret", "Ücretsiz", etiket="Ücret / Bilet"),
            girdi("fKayit", "kayit-link", "", etiket="Kayıt Bağlantısı", yer="https://…"),
            frow("Kayıt Son Tarihi", tarih_sec("evSon", "2027-01-15 18.00", "bugun")), iki=True) + toggle("Sitede Kayıt Formu", "Etkinlik detayında katılım formu açılır; kayıtlar Başvurular listesine düşer.", True)),
        sec_blok("Açıklama", "fa-align-left", editor("Etkinlik metni", f"<p>{e(x['aciklama'])}</p><p>Kış ortasında 18 ilçe derneğinin standlarıyla hemşehrilerimizi buluşturuyoruz.</p>")),
    ])
    gor = gorsel_alan("faaliyet.kapak", "Etkinlik Görseli", x["gorsel"])
    seo = serp("etkinlikler/", slug(x["baslik"]), x["baslik"] + " | Trabzonlular Federasyonu", x["aciklama"])
    yan = yayin_karti("zamanli", [("Takvim", "17 Ocak 2027 · Pazar"), ("Son güncelleme", "28.11.2026 14.20"), ("Güncelleyen", "Nur Çakıroğlu")],
                      [("Ana Sayfada Öne Çıkar", "Ana sayfa “Yaklaşan etkinlikler” bandında", True), ("E-Bültende Paylaş", "Sonraki e-bülten sayısına eklenir", True), ("Hatırlatma Gönder", "Kayıtlılara 1 gün önce e-posta", True)],
                      durumlar=("yayinda", "zamanli", "taslak", "arsiv")) + "  </aside>\n"
    duzen(d + "etkinlik.html", "faaliyet.etkinlik", "Etkinlik Düzenle", f"Federasyon etkinliği · 17.01.2027 19.00 · zamanlanmış · {e(x['yer'])}", "evForm", "faaliyet.etkinlik",
          [("pDetay", "Detay", "fa-calendar-days", detay), ("pGorsel", "Görsel", "fa-image", gor), ("pSeo", "SEO", "fa-magnifying-glass-chart", seo)],
          yan, "Etkinlik", ("faaliyet.etkinlikler", "Etkinliklere Dön"), "etkinlik-detay.html", "Yeni Etkinlik")

    # --- duyurular
    rows = [satir(u["id"], u["durum"], u["baslik"], f"icerik.html?tur=duyuru&id={u['id']}",
                  [h_ana(u["baslik"], f'Bitiş {u["bitis"]}' + (" · öncelikli" if u["oncelik"] == "yuksek" else ""), ikon="fa-bullhorn" if u["oncelik"] != "yuksek" else "fa-circle-exclamation"),
                   h_kat(u["kat_ad"]), h_durum(u["durum"]), h_tarih(u["tarih"]), h_metin(pstat("hata", "Öncelikli") if u["oncelik"] == "yuksek" else '<span class="muted">Normal</span>', "kb-gizle-t")],
                  {"kategori": u["kat"], "oncelik": u["oncelik"], "guncel": u["tarih"]}, f'{u["baslik"]} {u["kat_ad"]}') for u in V.DUYURULAR]
    tid = "fDuyKat"
    kat = kategori_sablonlari(tid, "duyuru", "Duyuru Kategorileri", "Duyurular sayfasındaki süzgeç", [(a, ["bordo", "petrol", "altin", "lacivert", "yesil"][i], sum(1 for u in V.DUYURULAR if u["kat"] == k), True, []) for i, (k, a) in enumerate(V.DUY_KAT)], "duyurular#", "faaliyet.kategori")
    main = sayfa_basi("Duyurular", "Genel kurul, burs, etkinlik ve kurumsal duyurular · sitede duyurular sayfası, ana sayfa bandı ve e-bülten",
                      kategori_btn(tid) + "\n      " + btn_hedef("faaliyet.icerik", "Yeni Duyuru", "fa-plus", True, "?yeni=1&tur=duyuru")) + liste(
        "du", "duyuru", "Duyurular", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("zamanli", "Zamanlanmış"), ("arsiv", "Arşiv")],
        [("kategori", "Kategori:", [(k, a, sum(1 for u in V.DUYURULAR if u["kat"] == k)) for k, a in V.DUY_KAT], "Bütün Kategoriler"), ("oncelik", "Öncelik:", [("yuksek", "Öncelikli"), ("normal", "Normal")], "Hepsi")],
        [("Duyuru", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("Durum", ""), ("Yayın", "kb-gizle-m", "guncel", "tarih"), ("Öncelik", "kb-gizle-t", "oncelik", "metin")],
        rows, diger=diger_menu("Duyuru"), ara_yer="Duyuru ara")
    sayfa(d + "duyurular.html", "faaliyet.duyurular", "Duyurular", main, sonra=kat)

    # --- haberler
    rows = [satir(h["id"], h["durum"], h["baslik"], f"icerik.html?tur=haber&id={h['id']}",
                  [h_ana(h["baslik"], f'{e(h["kaynak"])} · {e(h["yazar"])}', gorsel=h["gorsel"]), h_kat(h["kat_ad"], h["dernek"] and h["ilce"]), h_durum(h["durum"]), h_tarih(h["tarih"]), h_say(yonlendir(h["okunma"]))],
                  {"kategori": h["kat"], "kaynak": "dernek" if h["dernek"] else "federasyon", "ilce": h["ilce"], "guncel": h["tarih"], "okunma": h["okunma"]},
                  f'{h["baslik"]} {h["kat_ad"]} {h["kaynak"]} {h["yazar"]}') for h in V.HABERLER]
    tid = "fHabKat"
    kat = kategori_sablonlari(tid, "haber", "Haber Kategorileri", "Haberler sayfasındaki süzgeç ve kart etiketi",
                              [(a, ["bordo", "lacivert", "yesil", "petrol", "altin", "pembe", "mor", "gri", "turuncu"][i], sum(1 for h in V.HABERLER if h["kat"] == k), k != "kurumsal", []) for i, (k, a) in enumerate(V.HKAT.items())], "haberler#", "faaliyet.kategori")
    main = sayfa_basi("Haberler ve Gündem", f"Federasyondan ve dernekten haberler · {len(V.HABERLER)} kayıt · Trabzonspor haberleri ayrı (Medya › Trabzonspor)",
                      kategori_btn(tid) + "\n      " + btn_hedef("faaliyet.icerik", "Yeni Haber", "fa-plus", True, "?yeni=1&tur=haber")) + liste(
        "hb", "haber", "Haberler", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("zamanli", "Zamanlanmış"), ("arsiv", "Arşiv")],
        [("kategori", "Kategori:", [(k, a, sum(1 for h in V.HABERLER if h["kat"] == k)) for k, a in V.HKAT.items()], "Bütün Kategoriler"),
         ("kaynak", "Kaynak:", [("federasyon", "Federasyondan"), ("dernek", "Dernekten")], "Hepsi"), ilce_suz("İlçe:", V.HABERLER)],
        [("Haber", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("Durum", ""), ("Yayın", "kb-gizle-m", "guncel", "tarih"), ("Okunma", "kb-gizle-t", "okunma", "sayi")],
        rows, diger=diger_menu("Haber", ekler=f'<button type="button" data-durum-icin="yayinda" data-bildir="Haber ana sayfa vitrinine eklendi">{ico("fa-star")}Vitrine Ekle</button>'), ara_yer="Başlık, yazar ya da dernek ara")
    sayfa(d + "haberler.html", "faaliyet.haberler", "Haberler ve Gündem", main, sonra=kat)

    genel_kayit(d + "icerik.html", "faaliyet.icerik", "faaliyet", "Haber ve Duyuru Düzenle", "Haber", ("faaliyet.haberler", "Haberlere Dön"),
                list(V.HKAT.items()) + [(k, "Duyuru · " + a) for k, a in V.DUY_KAT], "Kategori", gorsel="bokeh1", baslik=V.HABERLER[0]["baslik"].replace("Trabzon Tanıtım Günleri", "Tanıtım Günleri"),
                spot="Mayıs'taki Tanıtım Günleri için 18 ilçe derneğiyle stant ve sahne planlaması başladı.",
                metin="<p>Trabzon Tanıtım Günleri için hazırlıklar başladı. 18 ilçe derneği aynı meydanda stant açacak.</p><h2>Program</h2><p>Kemençe, horon ve yöresel lezzetler üç gün boyunca…</p>",
                ek_detay=sec_blok("İçerik Türü", "fa-shapes", secenek_kart("icTur", [("haber", "Haber", "Haberler sayfasında"), ("duyuru", "Duyuru", "Duyurular sayfasında; bitiş tarihi sonrası arşive geçer")], "haber") +
                                  izgara(frow("Duyuru Bitiş", tarih_sec("icBitis", "2026-12-31 23.59", "bugun")), frow("Öncelik", secim(None, "Öncelik", [("normal", "Normal"), ("yuksek", "Öncelikli")], alan="oncelik", deger="normal", ara=False)), iki=True)),
                site="haber-detay.html", durumlar=("yayinda", "zamanli", "taslak", "arsiv"), slug_on="haberler/")

    # --- projeler ve kampanyalar
    PT = [("kampanya", "Bağış kampanyası"), ("proje", "Proje"), ("burs", "Burs fonu")]
    proj = [(c[0], "kampanya" if "Burs" not in c[0] else "burs", c[1], c[2], c[6]) for c in V.KAMPANYALAR] + [
        (t, "proje", k, p, g) for t, k, p, g in [("Köy okulları protokolü", "egitim", 70, "valley"), ("Ağız arşivi", "kultur", 35, "dusk"), ("Gurbet dernekleri ağı", "kurumsal", 55, "night"),
                                                 ("Yayla yolları dayanışması", "sosyal", 20, "peaks"), ("Kemençe atölyeleri", "kultur", 80, "bokeh2"), ("Hemşehri sağlık taramaları", "sosyal", 60, "mist")]]
    rows = [satir(f"pr{i+1}", "yayinda" if i % 5 else "taslak", t, f"kayit.html?id=pr{i+1}",
                  [h_ana(t, dict(PT)[tur], gorsel=g), h_kat({"egitim": "Eğitim", "sosyal": "Sosyal", "kultur": "Kültür", "acil": "Acil", "kurumsal": "Kurumsal"}[k]), h_durum("yayinda" if i % 5 else "taslak"),
                   h_metin(f'<progress max="100" value="{p}">%{p}</progress> <span class="muted">%{p}</span>', "kb-gizle-m"), h_tarih(V.tarih(i * 6))],
                  {"tur": tur, "alan": k, "ilerleme": p, "guncel": V.tarih(i * 6)}, f"{t} {dict(PT)[tur]}") for i, (t, tur, k, p, g) in enumerate(proj)]
    main = sayfa_basi("Projeler ve Kampanyalar", "Projeler, bağış kampanyaları, burs fonu ve acil dayanışma · ilerleme çubukları sitede",
                      btn_hedef("faaliyet.kayit", "Yeni Kayıt", "fa-plus", True, "?yeni=1")) + liste(
        "pr", "kayıt", "Projeler", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Tamamlandı")],
        [("tur", "Tür:", PT, "Bütün Türler"), ("alan", "Alan:", [("egitim", "Eğitim"), ("sosyal", "Sosyal"), ("kultur", "Kültür"), ("acil", "Acil"), ("kurumsal", "Kurumsal")], "Bütün Alanlar")],
        [("Kayıt", "kb-ana", "baslik", "metin"), ("Alan", "kb-gizle-m", "alan", "metin"), ("Durum", ""), ("İlerleme", "kb-gizle-m", "ilerleme", "sayi"), ("Güncelleme", "kb-gizle-m", "guncel", "tarih")],
        rows, diger=diger_menu("Kayıt"), ara_yer="Proje ya da kampanya ara")
    sayfa(d + "projeler.html", "faaliyet.projeler", "Projeler ve Kampanyalar", main)

    # --- taziye ve mutlu günler
    rows = []
    for i, (g, ay, ilce, koy, yer) in enumerate(V.VEFAT):
        ad = V.KISILER[(i * 4 + 3) % 28]
        rows.append(satir(f"vf{i+1}", "yayinda", f"{ad} vefat etti", f"kayit.html?id=vf{i+1}", [h_ana(f"{ad} vefat etti", f"{koy} · {ilce} · defin {yer}", ikon="fa-dove"), h_kat("Taziye"), h_metin(e(ilce)), h_durum("yayinda"), h_tarih(f"{g}.11.2026")],
                          {"tur": "taziye", "ilce": ilce, "guncel": f"{g}.11.2026 10.00"}, f"{ad} {ilce} {koy}"))
    for j, (t, ilce) in enumerate([("Nikâh: [Ad] & [Ad]", "Of"), ("Doğum: [Bebek adı]", "Maçka"), ("Mezuniyet: [Ad Soyad]", "Akçaabat"), ("Nişan: [Ad] & [Ad]", "Sürmene"), ("50. evlilik yıl dönümü", "Tonya"), ("Sünnet düğünü", "Araklı")]):
        rows.append(satir(f"mg{j+1}", "yayinda" if j % 4 else "onay-bekliyor", t, f"kayit.html?id=mg{j+1}", [h_ana(t, "Ziyaretçi gönderimi", ikon="fa-heart"), h_kat("Mutlu Günler"), h_metin(e(ilce)), h_durum("yayinda" if j % 4 else "onay-bekliyor"), h_tarih(V.tarih(j * 3))],
                          {"tur": "mutlu", "ilce": ilce, "guncel": V.tarih(j * 3)}, f"{t} {ilce}"))
    toplu = [("yayinda", "Yayımla", "fa-paper-plane", "Yayında", "ok"), ("onay-bekliyor", "Onaya Al", "fa-hourglass-half", "Onay Bekliyor", "wait"), ("arsiv", "Arşivle", "fa-box-archive", "Arşiv", "info")]
    main = sayfa_basi("Taziye ve Mutlu Günler", "Vefat ilanları ve ziyaretçilerin gönderdiği mutlu günler · gönderimler onaydan sonra yayımlanır",
                      btn_hedef("faaliyet.kayit", "Yeni İlan", "fa-plus", True, "?yeni=1")) + liste(
        "vf", "ilan", "Taziye ve mutlu günler", [("yayinda", "Yayında"), ("onay-bekliyor", "Onay Bekliyor"), ("arsiv", "Arşiv")],
        [("tur", "Tür:", [("taziye", "Taziye"), ("mutlu", "Mutlu Günler")], "Bütün Türler"), ilce_suz("İlçe:", [{"ilce": v[2]} for v in V.VEFAT])],
        [("İlan", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Tarih", "kb-gizle-m", "guncel", "tarih")],
        rows, toplu=toplu, diger=diger_menu("İlan", ("yayinda", "onay-bekliyor", "arsiv")), ara_yer="Ad, ilçe ya da köy ara")
    sayfa(d + "dayanisma.html", "faaliyet.dayanisma", "Taziye ve Mutlu Günler", main)

    # --- ana sayfa vitrini
    sly = [("Karadeniz'in dalgası gibi; birlikte güçlüyüz", "Genel Başkan mesajı"), ("Trabzon Tanıtım Günleri · Mayıs 2027", "Etkinlik"), ("Burs fonu 2026–2027", "Kampanya"), ("18 ilçe, tek çatı", "Dernekler")]
    blok = [("Ana slaytlar", "4 slayt · otomatik geçiş 6 sn"), ("Hızlı erişim kartları", "Etkinlik, dernek, burs, TF Kart"), ("Yaklaşan etkinlikler", "Etkinliklerden otomatik · 6 kart"),
            ("Haberler ve duyurular", "Son 6 haber · 3 duyuru"), ("Genel Başkan mesajı", "Kurumsal Sayfalar › Genel Başkan Mesajı"), ("18 ilçe haritası", "İlçeler ve dernekler"),
            ("Multimedya", "Son 6 albüm ve video"), ("TF Kart bandı", "Kariyer › TF Kart"), ("E-bülten kaydı", "E-bülten aboneleri listesine yazar")]
    main = sayfa_basi("Ana Sayfa Vitrini", "Ana sayfadaki slaytlar, öne çıkanlar ve blok sırası · değişiklik kaydedilince sitede hemen görünür",
                      f'<a class="btn btn-ghost btn-sm" href="{SITE_URL}anasayfa.html" target="_blank" rel="noopener">{ico("fa-arrow-up-right-from-square")}Ana Sayfayı Aç</a>') + f"""
  <div class="form-layout">
  <section class="pnl-card" id="vtForm" data-form data-sekmeli data-zorunlu-kayit="faaliyet.kayit" aria-label="Vitrin formu">
    {sekmeler([("vtSlayt", "Ana Slaytlar", "fa-images"), ("vtBlok", "Blok Sırası", "fa-layer-group"), ("vtOne", "Öne Çıkanlar", "fa-star")])}
    <div class="sa-form-panel" id="vtSlayt" role="tabpanel">
{sec_blok("Slaytlar", "fa-images", bant("bilgi", "Sırayı tutamaçtan sürükleyerek değiştirin. Her slaytın görseli, başlığı ve düğmesi kalemle düzenlenir; en fazla 6 slayt.") + madde_listesi("Slayt", "Başlık", "Bağlantı türü", sly), "Ana sayfanın en üstünde")}
{sec_blok("Geçiş", "fa-clock", izgara(girdi("vtSure", "sure", "6", etiket="Geçiş Süresi (sn)"), frow("Geçiş Efekti", secim(None, "Efekt", [("kay", "Kaydır"), ("solma", "Solarak")], alan="efekt", deger="kay", ara=False)), iki=True) + toggle("Otomatik Geçiş", "Ziyaretçi dokunduğunda durur.", True))}
    </div>
    <div class="sa-form-panel" id="vtBlok" role="tabpanel" hidden>
{sec_blok("Ana Sayfa Blokları", "fa-layer-group", madde_listesi("Blok", "Blok", "Kaynak", blok), "Sitedeki sıra · kalemle başlık ve kart sayısı")}
    </div>
    <div class="sa-form-panel" id="vtOne" role="tabpanel" hidden>
{sec_blok("Öne Çıkan Etkinlikler", "fa-calendar-days", madde_listesi("Etkinlik", "Etkinlik", "Tarih", [(x["baslik"], x["tarih"][:10]) for x in V.ETKINLIKLER[:3]]))}
{sec_blok("Öne Çıkan Haberler", "fa-newspaper", madde_listesi("Haber", "Haber", "Kategori", [(h["baslik"], h["kat_ad"]) for h in V.HABERLER[:3]]))}
    </div>
  </section>
  <aside class="side-card" aria-label="Yayın">
    <section class="pnl-card">
      <div class="pc-head"><h2 class="pc-title">{ico("fa-paper-plane")}Yayın</h2><span class="status-dot" data-state="yayinda" title="Yayında"></span></div>
      <div class="pc-body sc-stack"><div class="sa-durum"><div><span>Son yayın</span><b>01.12.2026 18.40</b></div><div><span>Güncelleyen</span><b>Ayşe Karadeniz</b></div></div>
        {toggle("Bakım Bandı", "Ana sayfanın üstünde duyuru şeridi", False)}
        <div class="kb-surum"><span><b>Sürüm 12</b> · 01.12.2026 18.40</span><button type="button" class="kb-bag" data-bildir-surum>Sürüm Geçmişi</button></div></div>
    </section>
  </aside>
  </div>
{kaydet_cubugu("vtForm", "Vitrin")}"""
    sayfa(d + "vitrin.html", "faaliyet.vitrin", "Ana Sayfa Vitrini", main)

    genel_kayit(d + "kayit.html", "faaliyet.kayit", "faaliyet", "Kayıt Düzenle", "Proje", ("faaliyet.projeler", "Projelere Dön"),
                [("kampanya", "Bağış kampanyası"), ("proje", "Proje"), ("burs", "Burs fonu"), ("taziye", "Taziye"), ("mutlu", "Mutlu Günler")], "Kayıt türü",
                gorsel="hills", baslik="Köy okullarımıza kışlık destek", spot="Kış öncesi köy okullarımıza mont, bot ve kırtasiye desteği.",
                ek_detay=sec_blok("Hedef ve İlerleme", "fa-bullseye", izgara(girdi("fHedef", "hedef", "[Tutar]", etiket="Hedef Tutar"), girdi("fToplanan", "toplanan", "[Toplanan]", etiket="Toplanan"),
                                                                             girdi("fIlerleme", "ilerleme", "62", etiket="İlerleme (%)"), frow("Bitiş", tarih_sec("prBit", "2026-12-31 23.59", "bugun")), iki=True)
                                  + izgara(girdi("fYuruten", "yuruten", "Eğitim Komisyonu", etiket="Yürüten", ipucu="Proje künyesinde"), girdi("fOrtak", "ortaklar", "Maçkalılar Derneği · Of Belediyesi", etiket="Ortaklar"),
                                           girdi("fBolge", "bolge", "Maçka · Çaykara köy okulları", etiket="Bölge"), girdi("fProjeSure", "proje-sure", "Ekim 2026 – Mart 2027", etiket="Süre"),
                                           girdi("fButce", "butce", "[Tutar] ₺", etiket="Bütçe"), iki=True)
                                  + bant("uyari", "Bağış ödemeleri <b>Entegrasyonlar › Sanal POS</b> bağlantısıyla alınır; IBAN bilgisi Site Ayarları › Bağış sekmesindedir.")),
                site="kampanya-detay.html", slug_on="kampanyalar/")

# =====================================================================  KÜLTÜR
def kultur():
    d = "moduller/kultur/"
    def kliste(yol, anahtar, h1, alt, on, ad, rows, suz, sut, tid=None, kat=None, yeni="Yeni Kayıt"):
        ey = (kategori_btn(tid) + "\n      " if tid else "") + btn_hedef("kultur.kayit", yeni, "fa-plus", True, "?yeni=1")
        main = sayfa_basi(h1, alt, ey) + liste(on, ad, h1, [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")], suz, sut, rows, diger=diger_menu(ad.capitalize()), ara_yer=f"{h1} içinde ara")
        sayfa(d + yol, anahtar, h1, main, sonra=kat or "")
    S4 = [("Kayıt", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")]
    # yaylalar
    rows = [satir(f"yy{i+1}", "yayinda", ad, f"kayit.html?id=yy{i+1}", [h_ana(ad, e(ac), gorsel=g), h_kat("Yayla"), h_metin(e(il)), h_durum("yayinda"), h_tarih(V.tarih(i * 7), "kb-gizle-t")],
                  {"kategori": "yayla", "ilce": il, "guncel": V.tarih(i * 7)}, f"{ad} {il} {ac}") for i, (ad, il, ac, g) in enumerate(V.YAYLALAR)]
    rows += [satir(f"ys{j+1}", "yayinda" if j else "taslak", f"{ad} Şenliği", f"kayit.html?id=ys{j+1}", [h_ana(f"{ad} Şenliği", "Yayla şenliği · Temmuz", gorsel=g), h_kat("Yayla şenliği"), h_metin(e(il)), h_durum("yayinda" if j else "taslak"), h_tarih(V.tarih(j * 9 + 2), "kb-gizle-t")],
                     {"kategori": "senlik", "ilce": il, "guncel": V.tarih(j * 9 + 2)}, f"{ad} şenlik {il}") for j, (ad, il, ac, g) in enumerate(V.YAYLALAR[:4])]
    kliste("index.html", "kultur.yaylalar", "Yaylalar", "Yaylalar ve yayla şenlikleri · ulaşım, konaklama ve şenlik takvimi bilgisiyle", "yy", "yayla", rows,
           [("kategori", "Tür:", [("yayla", "Yayla"), ("senlik", "Yayla şenliği")], "Bütün Türler"), ilce_suz("İlçe:", [{"ilce": y[1]} for y in V.YAYLALAR])], S4)
    # miras
    rows = [satir(f"mr{i+1}", "yayinda", ad, f"kayit.html?id=mr{i+1}", [h_ana(ad, "Somut miras" if k == "somut" else "Yaşayan kültür", gorsel=V.GORSEL[i % 14]), h_kat("Somut miras" if k == "somut" else "Yaşayan kültür"), h_metin(e(il)), h_durum("yayinda"), h_tarih(V.tarih(i * 5), "kb-gizle-t")],
                  {"kategori": k, "ilce": il, "guncel": V.tarih(i * 5)}, f"{ad} {il}") for i, (ad, k, il) in enumerate(V.MIRAS)]
    tl = [("MÖ 8.–7. yy", "Trapezus"), ("1204", "Trabzon İmparatorluğu"), ("13. yy", "Ayasofya"), ("1461", "Osmanlı dönemi"), ("1494", "Kanuni'nin doğumu"), ("1916–1918", "İşgal ve kurtuluş")]
    rows += [satir(f"tr{j+1}", "yayinda", f"{y} · {b}", f"kayit.html?id=tr{j+1}", [h_ana(f"{y} · {b}", "Trabzon Hakkında zaman çizelgesi", ikon="fa-timeline"), h_kat("Tarih"), h_metin("Ortahisar"), h_durum("yayinda"), h_tarih(V.tarih(j * 4 + 1), "kb-gizle-t")],
                     {"kategori": "tarih", "ilce": "Ortahisar", "guncel": V.tarih(j * 4 + 1)}, f"{y} {b}") for j, (y, b) in enumerate(tl)]
    tid = "kuMiras"
    kat = kategori_sablonlari(tid, "kayıt", "Miras ve Tarih Kategorileri", "Kültürel miras sekmeleri ve Trabzon Hakkında zaman çizelgesi",
                              [("Somut miras", "lacivert", 5, True, [("Yapılar", 4, True), ("Mimari gelenek", 1, True)]), ("Yaşayan kültür", "bordo", 6, True, [("Müzik ve oyun", 3, True), ("El sanatları", 2, True), ("Gelenek", 1, True)]), ("Tarih", "petrol", 6, True, [])], "kulturel-miras#", "kultur.kategori")
    kliste("miras.html", "kultur.miras", "Kültürel Miras ve Tarih", "Somut miras, yaşayan kültür ve Trabzon tarihi zaman çizelgesi", "mr", "kayıt", rows,
           [("kategori", "Kategori:", [("somut", "Somut miras"), ("yasayan", "Yaşayan kültür"), ("tarih", "Tarih")], "Bütün Kategoriler")], S4, tid, kat)
    # mutfak
    rows = [satir(f"mt{i+1}", "yayinda", ad, f"kayit.html?id=mt{i+1}", [h_ana(ad, "Tarif bağlantısı → dadagastro.com", gorsel=V.GORSEL[(i + 5) % 14]), h_kat(ka), h_metin("Tüm ilçeler" if i != 3 else "Akçaabat"), h_durum("yayinda"), h_tarih(V.tarih(i * 6), "kb-gizle-t")],
                  {"kategori": k, "ilce": "Akçaabat" if i == 3 else "", "guncel": V.tarih(i * 6)}, f"{ad} {ka}") for i, (ad, k, ka) in enumerate(V.TARIFLER)]
    tid = "kuMutfak"
    kat = kategori_sablonlari(tid, "tarif", "Mutfak Kategorileri", "Trabzon Mutfağı süzgeci", [(a, c, sum(1 for t in V.TARIFLER if t[1] == k), True, []) for (k, a), c in zip([("kahvalti", "Kahvaltı"), ("corba", "Çorba"), ("ana", "Ana yemek"), ("tatli", "Tatlı")], ["altin", "yesil", "bordo", "pembe"])], "mutfak#", "kultur.kategori")
    kliste("mutfak.html", "kultur.mutfak", "Trabzon Mutfağı", "Yöresel lezzetler · tarif ayrıntısı Dada Gastro'ya yönlendirilir (sitedeki karar)", "mt", "tarif", rows,
           [("kategori", "Kategori:", [("kahvalti", "Kahvaltı"), ("corba", "Çorba"), ("ana", "Ana yemek"), ("tatli", "Tatlı")], "Bütün Kategoriler")], S4, tid, kat, "Yeni Lezzet")
    # büyüklerimiz
    rows = [satir(f"bk{i+1}", "yayinda", ad, f"kayit.html?id=bk{i+1}", [h_ana(ad, f"{yil} · {e(ac)}", ava=bas_harf(ad)), h_kat(V.KC[k]), h_metin("—"), h_durum("yayinda"), h_tarih(V.tarih(i * 8), "kb-gizle-t")],
                  {"kategori": k, "guncel": V.tarih(i * 8)}, f"{ad} {V.KC[k]} {ac}") for i, (ad, k, yil, ac, _) in enumerate(V.BUYUKLER)]
    tid = "kuBuyuk"
    kat = kategori_sablonlari(tid, "kişi", "Büyüklerimiz Kategorileri", "Büyüklerimiz sayfası süzgeci", [(a, c, sum(1 for b in V.BUYUKLER if b[1] == k), True, []) for (k, a), c in zip(V.KC.items(), ["lacivert", "bordo", "petrol", "altin", "yesil"])], "buyuklerimiz#", "kultur.kategori")
    kliste("buyuklerimiz.html", "kultur.buyuklerimiz", "Büyüklerimiz", "Trabzon'un tarihe iz bırakan isimleri · kişi detay sayfaları", "bk", "kişi", rows,
           [("kategori", "Kategori:", list(V.KC.items()), "Bütün Kategoriler")], S4, tid, kat, "Yeni Kişi")
    # sözlük
    rows = [satir(f"sz{i+1}", "yayinda", ke, f"kayit.html?id=sz{i+1}", [h_ana(ke, f"{e(he)} · {e(an)}", ikon="fa-quote-left"), h_kat(tu), h_metin(e(ornek), "kb-gizle-t"), h_durum("yayinda"), h_tarih(V.tarih(i * 2), "kb-gizle-t")],
                  {"kategori": tu, "harf": ke[0].upper(), "guncel": V.tarih(i * 2)}, f"{ke} {an} {ornek}") for i, (ke, he, tu, an, ornek) in enumerate(V.SOZLUK)]
    harfler = sorted({s[0][0].upper() for s in V.SOZLUK})
    main = sayfa_basi("Trabzon Ağzı Sözlüğü", f"{len(V.SOZLUK)} sözcük · hece, tür, anlam ve örnek cümle · ziyaretçi önerileri Başvurular'a düşer",
                      btn_hedef("kultur.kayit", "Yeni Sözcük", "fa-plus", True, "?yeni=1")) + liste(
        "sz", "sözcük", "Sözlük", [("yayinda", "Yayında"), ("taslak", "Taslak")],
        [("kategori", "Tür:", sorted({(s[2], s[2]) for s in V.SOZLUK}), "Bütün Türler"), ("harf", "Harf:", [(h, h) for h in harfler], "Bütün Harfler")],
        [("Sözcük", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "kategori", "metin"), ("Örnek", "kb-gizle-t"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, diger=diger_menu("Sözcük"), ara_yer="Sözcük ya da anlam ara")
    sayfa(d + "sozluk.html", "kultur.sozluk", "Trabzon Ağzı Sözlüğü", main)

    genel_kayit(d + "kayit.html", "kultur.kayit", "kultur", "Kültür Kaydı Düzenle", "Kültür kaydı", ("kultur.yaylalar", "Yaylalara Dön"),
                [("yayla", "Yayla"), ("senlik", "Yayla şenliği"), ("somut", "Somut miras"), ("yasayan", "Yaşayan kültür"), ("tarih", "Tarih"), ("mutfak", "Mutfak"), ("buyuk", "Büyüklerimiz"), ("sozluk", "Sözlük")], "Kayıt türü",
                gorsel="lake", baslik="Uzungöl", spot="Göl kıyısında yayla yerleşimi; dört mevsim ziyaretçi alır.", dernek=False,
                ek_detay=sec_blok("Ulaşım ve Bilgi", "fa-route", izgara(girdi("fRakim", "rakim", "1.090 m", etiket="Rakım"), girdi("fUzak", "uzaklik", "99 km", etiket="Trabzon'a Uzaklık"),
                                                                       girdi("fEnIyi", "en-iyi", "Mayıs – Ekim", etiket="En İyi Dönem"), girdi("fDis", "dis-link", "https://dadagastro.com/", etiket="Dış Bağlantı", ipucu="Mutfak kayıtlarında Dada Gastro tarif adresi"),
                                                                       girdi("fUlasimKisa", "ulasim", "Çaykara merkezden kara yolu", etiket="Ulaşım (künye)", ipucu="Yayla kartındaki kısa ulaşım bilgisi"), iki=True)
                                  + izgara(girdi("fDogum", "dogum", "1923 · Of", etiket="Doğum", ipucu="Büyüklerimiz kişi künyesi"), girdi("fOlum", "olum", "2001 · İstanbul", etiket="Ölüm"),
                                           girdi("fGorevler", "gorevler", "Milletvekili · Dernek kurucusu", etiket="Görevler"), iki=True)
                                  + madde_listesi("Ulaşım bilgisi", "Başlık", "Açıklama", [("Otobüs", "Trabzon otogarından günde 6 sefer"), ("Özel araç", "Of üzerinden Solaklı vadisi yolu")])),
                site="yaylalar.html", slug_on="trabzon/")

# =====================================================================  MEDYA
def medya():
    d = "moduller/medya/"
    MT = {"foto": ("Fotoğraf albümü", "fa-images"), "video": ("Video", "fa-video"), "podcast": ("Podcast", "fa-microphone"), "belge": ("Belge", "fa-file-lines")}
    rows = [satir(f"md{i+1}", "yayinda" if i % 7 else "taslak", t, f"duzenle.html?id=md{i+1}",
                  [h_ana(t, f'{MT[tur][0]} · {n} {"fotoğraf" if tur == "foto" else "parça"}', gorsel=img), h_kat(MT[tur][0], ["Kültür", "Etkinlik", "Doğa", "Dayanışma"][i % 4]),
                   h_durum("yayinda" if i % 7 else "taslak"), h_tarih(V.tarih(i * 3)), h_say(yonlendir(300 + i * 117))],
                  {"tur": tur, "kategori": ["kultur", "etkinlik", "doga", "dayanisma"][i % 4], "guncel": V.tarih(i * 3), "izlenme": 300 + i * 117}, f"{t} {MT[tur][0]}") for i, (t, tur, img, n) in enumerate(V.MEDYA)]
    tid = "mdKat"
    kat = kategori_sablonlari(tid, "medya", "Medya Kategorileri", "Multimedya sayfasındaki tek süzgeç satırı",
                              [("Kültür", "bordo", 5, True, [("Kemençe ve horon", 3, True)]), ("Etkinlik", "lacivert", 4, True, [("Tanıtım Günleri", 2, True), ("Gece ve buluşma", 2, True)]), ("Doğa", "yesil", 4, True, [("Yaylalar", 3, True)]), ("Dayanışma", "petrol", 3, True, [])], "multimedya#", "medya.kategori")
    main = sayfa_basi("Foto, Video ve Belge", "Fotoğraf albümleri, videolar, podcast bölümleri ve indirilebilir belgeler · multimedya arşivi",
                      kategori_btn(tid) + "\n      " + btn_hedef("medya.duzenle", "Yeni Medya", "fa-plus", True, "?yeni=1")) + liste(
        "md", "medya", "Medya", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")],
        [("tur", "Tür:", [(k, v[0], sum(1 for m in V.MEDYA if m[1] == k)) for k, v in MT.items()], "Bütün Türler"), ("kategori", "Kategori:", [("kultur", "Kültür"), ("etkinlik", "Etkinlik"), ("doga", "Doğa"), ("dayanisma", "Dayanışma")], "Bütün Kategoriler")],
        [("Medya", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Durum", ""), ("Yayın", "kb-gizle-m", "guncel", "tarih"), ("İzlenme", "kb-gizle-t", "izlenme", "sayi")],
        rows, diger=diger_menu("Medya"), ara_yer="Albüm, video ya da belge ara")
    sayfa(d + "index.html", "medya.galeri", "Foto, Video ve Belge", main, sonra=kat)

    detay = "\n".join([
        sec_blok("Medya", "fa-photo-film", izgara(
            girdi("fBaslik", "baslik", "Uzungöl kampından kareler", "60|80", buyuk=True, zorunlu="Başlık zorunlu.", etiket="Başlık", hata="Başlık zorunlu."),
            metin_alani("fSpot", "spot", "Gençlik Kolları'nın Uzungöl kampından 24 kare.", "160|200", 2, "Açıklama"))),
        sec_blok("Tür", "fa-shapes", secenek_kart("mdTur", [("foto", "Fotoğraf albümü", "Albüm görüntüleyici"), ("video", "Video", "YouTube ya da dosya"), ("podcast", "Podcast", "Ses bölümü"), ("belge", "Belge", "PDF / ZIP indirme")], "foto")),
        sec_blok("Eşleme", "fa-diagram-project", izgara(frow("Kategori", secim(None, "Kategori", [("kultur", "Kültür"), ("etkinlik", "Etkinlik"), ("doga", "Doğa"), ("dayanisma", "Dayanışma")], alan="kategori", deger="doga")),
                                                         frow("Bağlı Etkinlik", secim(None, "Etkinlik", [(x["id"], x["baslik"], x["tarih"][:10]) for x in V.ETKINLIKLER], bos="Etkinlik seçin", alan="etkinlik")),
                                                         frow("Bağlı Dernek", secim(None, "Dernek", [(x["id"], x["ad"]) for x in V.DERNEKLER], bos="Federasyon", alan="dernek")),
                                                         frow("İlçe", secim(None, "İlçe", ILCE_SEC, bos="İlçe seçin", alan="ilce", deger="Çaykara")), iki=True)),
        sec_blok("Fotoğraflar", "fa-images", f'<div class="kb-yukle">{ico("fa-cloud-arrow-up")}<b>Fotoğrafları sürükleyin ya da seçin</b><span>24 fotoğraf yüklü · sırayı albüm görüntüleyicide sürükleyerek değiştirin</span><span class="kg-acts"><button type="button" class="btn btn-acc btn-sm" data-gorsel-yukle>{ico("fa-upload")}Yükle</button><button type="button" class="btn btn-ghost btn-sm" data-medya-sec>{ico("fa-photo-film")}Havuzdan Seç</button></span></div>'),
        sec_blok("Künye", "fa-circle-info", izgara(girdi("fTarih", "tarih", "14.08.2026", etiket="Tarih", ipucu="Albüm ve video künyesinde"), girdi("fYer", "yer", "Uzungöl · Çaykara", etiket="Yer / Çekim Yeri", ipucu="Albümde “Yer”, videoda “Çekim yeri”"),
                                                  girdi("fYapim", "yapim", "Trabzonlular Federasyonu Medya Birimi", etiket="Yapım", ipucu="Video ve podcast künyesinde"),
                                                  girdi("fIzlenme", "izlenme", "Otomatik · YouTube'dan", etiket="İzlenme", ipucu="Video künyesinde; YouTube bağlantısından otomatik okunur"), iki=True), "Detay sayfasındaki künye"),
        sec_blok("Video / Ses", "fa-circle-play", izgara(girdi("fVideo", "video", "", etiket="Video ya da Ses Bağlantısı", yer="https://youtube.com/…"), girdi("fSure", "sure", "", etiket="Süre", yer="04:32"), iki=True)),
    ])
    duzen(d + "duzenle.html", "medya.duzenle", "Medya Düzenle", "Fotoğraf albümü · 24 fotoğraf · yayında", "mdForm", "medya.medya",
          [("pDetay", "Detay", "fa-photo-film", detay), ("pGorsel", "Kapak", "fa-image", gorsel_alan("medya.kapak", "Kapak Görseli", "lake")),
           ("pSeo", "SEO", "fa-magnifying-glass-chart", serp("multimedya/", "uzungol-kampindan-kareler", "Uzungöl kampından kareler | Trabzonlular Federasyonu", "Gençlik Kolları'nın Uzungöl kampından fotoğraflar."))],
          yayin_karti("yayinda", [("Tür", "Fotoğraf albümü"), ("İzlenme", "1.284")], [("Ana Sayfada Göster", "Multimedya bandında", True)], durumlar=("yayinda", "taslak", "arsiv")) + "  </aside>\n",
          "Medya", ("medya.galeri", "Medyaya Dön"), "album-detay.html", "Yeni Medya")

    # basın odası
    BT = [("bulten", "Basın bülteni"), ("kit", "Basın kiti"), ("haber", "Basında biz"), ("akreditasyon", "Akreditasyon")]
    items = [("Tanıtım Günleri basın bülteni", "bulten"), ("Burs fonu açıklaması", "bulten"), ("Genel kurul basın bülteni", "bulten"), ("Logo paketi (SVG, PNG)", "kit"), ("Kurumsal renkler ve yazı", "kit"),
             ("Genel Başkan portreleri", "kit"), ("[Gazete] · Federasyondan Tanıtım Günleri hazırlığı", "haber"), ("[TV] · Hamsi Şenliği haberi", "haber"), ("[Dergi] · Gurbetteki Trabzon", "haber"),
             ("[Muhabir adı] · [Kurum]", "akreditasyon"), ("[Muhabir adı] · [Kurum]", "akreditasyon")]
    rows = [satir(f"bs{i+1}", "yayinda" if bt != "akreditasyon" else ("yeni" if i % 2 else "onaylandi"), t, f"../faaliyet/kayit.html?id=bs{i+1}",
                  [h_ana(t, dict(BT)[bt], ikon={"bulten": "fa-newspaper", "kit": "fa-file-zipper", "haber": "fa-tv", "akreditasyon": "fa-id-badge"}[bt]), h_kat(dict(BT)[bt]),
                   h_durum("yayinda" if bt != "akreditasyon" else ("yeni" if i % 2 else "onaylandi")), h_tarih(V.tarih(i * 4))],
                  {"tur": bt, "guncel": V.tarih(i * 4)}, f"{t} {dict(BT)[bt]}") for i, (t, bt) in enumerate(items)]
    main = sayfa_basi("Basın Odası", "Basın bültenleri, basın kiti dosyaları, basında biz ve akreditasyon talepleri · sitede basin-odasi",
                      btn_hedef("faaliyet.kayit", "Yeni Bülten", "fa-plus", True, "?yeni=1")) + liste(
        "bs", "kayıt", "Basın odası", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("yeni", "Yeni Talep"), ("onaylandi", "Onaylanan")],
        [("tur", "Tür:", BT, "Bütün Türler")], [("Kayıt", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Durum", ""), ("Tarih", "kb-gizle-m", "guncel", "tarih")],
        rows, diger=diger_menu("Kayıt", ("yayinda", "taslak", "yeni", "onaylandi")), ara_yer="Bülten, dosya ya da kurum ara")
    sayfa(d + "basin.html", "medya.basin", "Basın Odası", main)

    # trabzonspor
    rows = [satir(f"ts{i+1}", "yayinda" if i % 5 else "taslak", t, f"../faaliyet/icerik.html?tur=trabzonspor&id=ts{i+1}",
                  [h_ana(t, "Bağımsız Trabzonspor haber akışı", gorsel=g), h_kat(dict(V.TS_KAT)[k]), h_durum("yayinda" if i % 5 else "taslak"), h_tarih(V.tarih(i * 2)), h_say(yonlendir(900 + i * 211))],
                  {"kategori": k, "guncel": V.tarih(i * 2), "okunma": 900 + i * 211}, f"{t} {dict(V.TS_KAT)[k]}") for i, (t, k, g) in enumerate(V.TS_HABER)]
    tid = "tsKat"
    kat = kategori_sablonlari(tid, "haber", "Trabzonspor Kategorileri", "Maç, transfer, kulüp ve altyapı", [(a, c, 3, True, []) for (k, a), c in zip(V.TS_KAT, ["bordo", "petrol", "lacivert", "altin"])], "trabzonspor/", "medya.kategori")
    main = sayfa_basi("Trabzonspor Haberleri", "Federasyon ve dernek haberlerinden bağımsız akış · TS Club ve taraftar formu başvuruları Başvurular'a düşer",
                      kategori_btn(tid) + "\n      " + btn_hedef("faaliyet.icerik", "Yeni Haber", "fa-plus", True, "?yeni=1&tur=trabzonspor")) + liste(
        "ts", "haber", "Trabzonspor haberleri", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")],
        [("kategori", "Kategori:", V.TS_KAT, "Bütün Kategoriler")],
        [("Haber", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("Durum", ""), ("Yayın", "kb-gizle-m", "guncel", "tarih"), ("Okunma", "kb-gizle-t", "okunma", "sayi")],
        rows, diger=diger_menu("Haber"), ara_yer="Haber ara")
    sayfa(d + "trabzonspor.html", "medya.trabzonspor", "Trabzonspor Haberleri", main, sonra=kat)

# =====================================================================  İLETİŞİM, BAŞVURU, ÜYELİK
MESAJ_TOPLU = [("inceleniyor", "İncelemeye Al", "fa-magnifying-glass", "İnceleniyor", "wait"), ("yanitlandi", "Yanıtlandı Say", "fa-reply", "Yanıtlandı", "ok"), ("arsivlendi", "Arşivle", "fa-box-archive", "Arşivlendi", "info")]

def talep_diger(ad):
    return f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <div class="kb-dm-grup" data-durum-icin="yeni inceleniyor yanitlandi arsivlendi">Durum</div>
      <button type="button" data-durum-icin="yeni" data-bildir="{ad} incelemeye alındı; size atandı">{ico("fa-magnifying-glass")}İncelemeye Al</button>
      <button type="button" data-durum-icin="yeni inceleniyor" data-bildir="{ad} yanıtlandı olarak işaretlendi">{ico("fa-reply")}Yanıtlandı Say</button>
      <button type="button" data-durum-icin="yeni inceleniyor yanitlandi" data-bildir="{ad} arşivlendi">{ico("fa-box-archive")}Arşivle</button>
      <button type="button" data-durum-icin="arsivlendi" data-bildir="{ad} yeniden açıldı (İnceleniyor)">{ico("fa-folder-open")}Yeniden Aç</button>
      <div class="pmenu-div" data-durum-icin="yeni inceleniyor yanitlandi arsivlendi"></div>
      <div class="kb-dm-grup" data-durum-icin="yeni inceleniyor yanitlandi arsivlendi">Atama</div>
      <button type="button" data-durum-icin="yeni inceleniyor" data-bildir="Genel Sekreterliğe atandı">{ico("fa-user-tie")}Genel Sekreterliğe Ata</button>
      <button type="button" data-durum-icin="yeni inceleniyor" data-bildir="Dernekler Birimine atandı">{ico("fa-landmark-flag")}Dernekler Birimine Ata</button>
      <button type="button" data-durum-icin="yeni inceleniyor yanitlandi arsivlendi" data-bildir="Not ayrıntı sayfasında eklenir">{ico("fa-note-sticky")}Not Ekle</button>
      <div class="pmenu-div" data-durum-icin="cop"></div>
      <button type="button" data-durum-icin="cop" data-geri-al>{ico("fa-rotate-left")}Çöpten Geri Al</button>
      <button type="button" class="danger" data-durum-icin="cop" data-kalici-sil>{ico("fa-trash-can")}Kalıcı Olarak Sil</button>
    </div>
"""

def notlar_akisi(notlar):
    s = "".join(f'<div class="km-satir"><span class="kb-ava">{e(bas_harf(k))}</span><span class="km-yazi">{e(m)}<small>{e(k)} · {e(t)}</small></span></div>' for k, t, m in notlar)
    return (f'<div class="kb-madde kb-notlar">{s}</div>'
            f'<div class="frow"><label for="ntYeni">Yeni Not</label><textarea class="ftext" id="ntYeni" data-alan-id="not" data-alan="not" data-sayac="500|600" rows="3" placeholder="Yalnız panel kullanıcıları görür; başvurana gönderilmez"></textarea><div class="char-meter"><span>İç not · denetim izine yazılır</span><b>0 / 500</b></div></div>'
            f'<button type="button" class="btn btn-ghost btn-sm" data-not-ekle>{ico("fa-note-sticky")}Notu Ekle</button>')

def basvuru():
    d = "moduller/basvuru/"
    rows = [satir(m["id"], m["durum"], m["konu"], f"mesaj.html?id={m['id']}",
                  [h_ana(m["konu"], f'{e(m["ad"])} · {e(m["kanal"])}', ava=bas_harf(m["ad"])), h_kat(m["tur_ad"]), h_durum(m["durum"]), h_metin(e(m["atanan"]), "kb-gizle-t"), h_tarih(m["tarih"])],
                  {"tur": m["tur"], "atanan": m["atanan"], "ilce": m["ilce"], "guncel": m["tarih"]}, f'{m["konu"]} {m["ad"]} {m["tur_ad"]} {m["ilce"]}') for m in V.MESAJLAR]
    main = sayfa_basi("Gelen Mesajlar", f"İletişim formu, e-posta ve telefon kayıtları · {sum(1 for m in V.MESAJLAR if m['durum'] == 'yeni')} yeni · durum akışı Yeni → İnceleniyor → Yanıtlandı → Arşivlendi",
                      btn_hedef("site-ayarlari.ayarlar", "Form Ayarları", "fa-sliders", ek="?sekme=saIletisim")) + liste(
        "ms", "mesaj", "Gelen mesajlar", [("yeni", "Yeni"), ("inceleniyor", "İnceleniyor"), ("yanitlandi", "Yanıtlandı"), ("arsivlendi", "Arşivlendi")],
        [("tur", "Konu:", V.MESAJ_KONU, "Bütün Konular"), ("atanan", "Atanan:", [(a, a) for a in ["Genel Sekreterlik", "Basın Birimi", "Başvuru Masası", "Dernekler Birimi"]], "Herkes"), ilce_suz("İlçe:", V.MESAJLAR)],
        [("Mesaj", "kb-ana", "baslik", "metin"), ("Konu", "kb-gizle-m", "tur", "metin"), ("Durum", ""), ("Atanan", "kb-gizle-t", "atanan", "metin"), ("Tarih", "kb-gizle-m", "guncel", "tarih")],
        rows, toplu=MESAJ_TOPLU, diger=talep_diger("Mesaj"), ara_yer="Konu, ad ya da ilçe ara", bos_ikon="fa-envelope-open", cop_not="Mesaj gelen kutusundan kalkar ve Çöp sekmesine taşınır")
    sayfa(d + "index.html", "basvuru.mesajlar", "Gelen Mesajlar", main)

    def talep_sayfa(yol, anahtar, h1, alt, kim, eposta, konu, govde, notlar, durum, geri, tur_ad, ekbilgi):
        sol = f"""  <section class="pnl-card" id="tlForm" data-form data-sekmeli data-zorunlu-kayit="basvuru.yanit" aria-label="{e(h1)}">
    {sekmeler([("tlMesaj", "Mesaj", "fa-envelope"), ("tlYanit", "Yanıtla", "fa-reply"), ("tlNot", "Notlar", "fa-note-sticky")])}
    <div class="sa-form-panel" id="tlMesaj" role="tabpanel">
{sec_blok(konu, "fa-envelope-open-text", f'<div class="act-list"><div class="act-row"><span class="kb-ava">{e(bas_harf(kim))}</span><span class="act-info"><b>{e(kim)}</b><span>{e(eposta)} · {e(tur_ad)}</span></span><span class="act-time">{e(V.MESAJLAR[0]["tarih"])}</span></div></div><div class="ftext kb-okuma">{govde}</div>', "Başvurana ait metin; değiştirilemez")}
{sec_blok("Ek Bilgiler", "fa-circle-info", ekbilgi)}
    </div>
    <div class="sa-form-panel" id="tlYanit" role="tabpanel" hidden>
{sec_blok("E-posta Yanıtı", "fa-reply", frow("Hazır Yanıt", secim(None, "Şablon", [("tesekkur", "Teşekkür ve bilgilendirme"), ("belge", "Eksik belge isteği"), ("olumlu", "Olumlu sonuç"), ("olumsuz", "Olumsuz sonuç")], bos="Şablon seçin", alan="sablon")) + editor("Yanıt", "<p>Sayın " + e(kim) + ",</p><p>Mesajınız için teşekkür ederiz. Talebiniz ilgili birimimize iletilmiştir; en geç 5 iş günü içinde size dönüş yapılacaktır.</p><p>Saygılarımızla,<br>Trabzonlular Federasyonu</p>", "yanit", "Yanıt metni boş olamaz.") + toggle("Yanıtlandı Olarak İşaretle", "Gönderince durum “Yanıtlandı” olur.", True), "Başvurana e-posta ile gider; kopyası notlara eklenir")}
      <div class="kk-sag"><button type="button" class="btn btn-acc btn-sm" data-dogrula="#tlForm" data-bildir="Yanıt gönderildi; durum “Yanıtlandı” oldu ve denetim izine yazıldı">{ico("fa-paper-plane")}Yanıtı Gönder</button></div>
    </div>
    <div class="sa-form-panel" id="tlNot" role="tabpanel" hidden>
{sec_blok("Not Akışı", "fa-note-sticky", notlar_akisi(notlar), "En yeni altta · yalnız panel kullanıcıları görür")}
    </div>
  </section>"""
        dur = secim(None, "Durum", [("yeni", "Yeni"), ("inceleniyor", "İnceleniyor"), ("yanitlandi", "Yanıtlandı"), ("arsivlendi", "Arşivlendi")], ara=False, deger=durum, alan="durum")
        ata = secim(None, "Atanan", [(a, a) for a in ["Genel Sekreterlik", "Basın Birimi", "Başvuru Masası", "Dernekler Birimi"]], deger="Başvuru Masası", alan="atanan")
        yan = f"""  <aside class="side-card" aria-label="Durum">
    <section class="pnl-card">
      <div class="pc-head"><h2 class="pc-title">{ico("fa-list-check")}Durum</h2><span class="status-dot" data-state="{durum}" title="{DURUM[durum][0]}"></span></div>
      <div class="pc-body sc-stack">
        <div class="sc-field"><span class="flabel">Durum</span>{dur}</div>
        <div class="sc-field"><span class="flabel">Atanan Birim</span>{ata}</div>
        <div class="sc-field"><span class="flabel">Etiketler</span>{cip_girdi(["öncelikli"])}</div>
        <div class="sa-durum"><div><span>Kayıt no</span><b>{e(V.BASVURULAR[0]["id"].upper())}</b></div><div><span>Geliş</span><b>{e(V.MESAJLAR[0]["tarih"])}</b></div><div><span>Kanal</span><b>Site formu</b></div><div><span>KVKK onayı</span><b>Var · 02.12.2026</b></div></div>
      </div>
    </section>
    <section class="pnl-card">
      <div class="pc-head"><h2 class="pc-title">{ico("fa-clock-rotate-left")}Geçmiş</h2></div>
      <div class="act-list">{"".join(f'<div class="act-row"><span class="act-saat">{t}</span><span class="act-info"><b>{b}</b><span>{k}</span></span></div>' for t, b, k in [("15.58", "Kayıt oluştu", "Site formu"), ("16.02", "Başvuru Masası'na atandı", "Otomatik kural"), ("16.05", "İncelemeye alındı", "Zeynep Şahin")])}</div>
    </section>
  </aside>"""
        main = sayfa_basi(h1, alt, btn_hedef(geri[0], geri[1], "fa-arrow-left")) + f'\n  <div class="form-layout">\n{sol}\n{yan}\n  </div>\n' + f"""  <div class="kb-kaydet" data-form-icin="tlForm">
    <div class="kk-durum">{ico("fa-circle-check")}<span>Denetim izine yazılır</span></div>
    <div class="kk-sag">
      <button type="button" class="btn btn-ghost btn-sm" data-kaydet data-kaydet-tur="taslak" data-kaydet-metin="Arşivlendi" data-bildir="Kayıt arşivlendi">{ico("fa-box-archive")}Arşivle</button>
      <button type="button" class="btn btn-acc btn-sm" data-kaydet data-kaydet-metin="Kaydedildi" data-bildir="Durum ve atama kaydedildi">{ico("fa-check")}Kaydet</button>
    </div>
  </div>"""
        sayfa(yol, anahtar, h1, main, editor=True)

    m = V.MESAJLAR[1]
    talep_sayfa(d + "mesaj.html", "basvuru.mesaj", "Mesaj Ayrıntısı", f"{e(m['konu'])} · {e(m['ad'])} · {e(m['tur_ad'])} · yeni", m["ad"], "hemsehri@ornek.com", m["konu"],
                "<p>Merhaba, Mayıs'taki Trabzon Tanıtım Günleri'nde derneğimiz adına stant açmak istiyoruz. Stant ölçüleri, ücret ve son başvuru tarihi hakkında bilgi verebilir misiniz?</p><p>Teşekkürler.</p>",
                [("Zeynep Şahin", "02.12.2026 16.05", "Stant listesi Kültür ve Sanat Komisyonu'ndan istendi."), ("Genel Sekreterlik", "02.12.2026 16.20", "Ücretsiz stant; son başvuru 15 Nisan.")],
                "yeni", ("basvuru.mesajlar", "Gelen Kutusuna Dön"), m["tur_ad"],
                izgara(frow("İlçe", f'<b>{e(m["ilce"])}</b>'), frow("Telefon", "<b>05XX XXX XX XX</b>"), frow("Dernek", "<b>Ofluların Dayanışma Derneği</b>"), frow("İzin", "<b>E-bülten: evet</b>"), iki=True))

    rows = [satir(b["id"], b["durum"], f'{b["tur_ad"]} · {b["kim"]}', f"basvuru.html?id={b['id']}",
                  [h_ana(f'{b["kim"]}', f'{b["id"].upper()} · {e(b["tur_ad"])}' + (f' · {e(b["sonuc"])}' if b["sonuc"] else ""), ava=bas_harf(b["kim"])), h_kat(b["tur_ad"]), h_metin(e(b["ilce"])), h_durum(b["durum"]), h_tarih(b["tarih"])],
                  {"tur": b["tur"], "ilce": b["ilce"], "guncel": b["tarih"]}, f'{b["id"]} {b["kim"]} {b["tur_ad"]} {b["ilce"]} {b["sonuc"]}') for b in V.BASVURULAR]
    main = sayfa_basi("Başvurular ve Talepler", f"Dernek katılımı, burs, gönüllü, TF Kart, işyeri, ilan, federasyon ailesi, komisyon ve sosyal destek · {len(V.BASVURULAR)} kayıt",
                      btn_hedef("raporlar.liste", "Başvuru Raporu", "fa-chart-pie", roller="super gyy analist")) + liste(
        "bv", "başvuru", "Başvurular", [("yeni", "Yeni"), ("inceleniyor", "İnceleniyor"), ("yanitlandi", "Yanıtlandı"), ("arsivlendi", "Arşivlendi")],
        [("tur", "Tür:", [(k, a, sum(1 for b in V.BASVURULAR if b["tur"] == k)) for k, a in V.BASVURU_TUR], "Bütün Türler"), ilce_suz("İlçe:", V.BASVURULAR)],
        [("Başvuran", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Tarih", "kb-gizle-m", "guncel", "tarih")],
        rows, toplu=MESAJ_TOPLU, diger=talep_diger("Başvuru"), ara_yer="Başvuru no, ad ya da tür ara", bos_ikon="fa-file-signature", cop_not="Başvuru listeden kalkar ve Çöp sekmesine taşınır; başvurana bildirim gitmez")
    sayfa(d + "basvurular.html", "basvuru.basvurular", "Başvurular ve Talepler", main)
    b = V.BASVURULAR[1]
    talep_sayfa(d + "basvuru.html", "basvuru.basvuru", "Başvuru Ayrıntısı", f"{b['id'].upper()} · {e(b['tur_ad'])} · {e(b['kim'])} · inceleniyor", b["kim"], "basvuru@ornek.com", f"{b['tur_ad']} başvurusu",
                "<p>2026–2027 eğitim dönemi için burs başvurusunda bulunuyorum. Karadeniz Teknik Üniversitesi İnşaat Mühendisliği 2. sınıf öğrencisiyim. Belgelerim ektedir.</p>",
                [("Zeynep Şahin", "01.12.2026 10.10", "Öğrenci belgesi ve transkript tam."), ("Eğitim ve Burs Komisyonu", "02.12.2026 11.00", "Gelir belgesi eksik; e-posta ile istendi.")],
                "inceleniyor", ("basvuru.basvurular", "Başvurulara Dön"), b["tur_ad"],
                izgara(frow("Okul / Bölüm", "<b>KTÜ · İnşaat Mühendisliği</b>"), frow("Memleket", f'<b>{e(b["ilce"])}</b>'), frow("Belgeler", "<b>Öğrenci belgesi, transkript</b>"), frow("Eksik", '<span class="pstat warm">Gelir belgesi</span>'), iki=True))

    rows = [satir(a["id"], a["durum"], a["eposta"], f"#{a['id']}",
                  [h_ana(a["eposta"], e(a["kaynak"]), ikon="fa-at"), h_metin(e(a["ilce"])), h_durum(a["durum"]), h_tarih(a["tarih"]), h_metin(e(a["kaynak"]), "kb-gizle-t")],
                  {"ilce": a["ilce"], "kaynak": a["kaynak"], "guncel": a["tarih"]}, f'{a["eposta"]} {a["ilce"]}').replace(f'href="#{a["id"]}"', 'href="bulten.html"') for a in V.ABONELER]
    toplu = [("abone", "Aboneliği Onayla", "fa-circle-check", "Abone", "ok"), ("ayrildi", "Listeden Çıkar", "fa-user-minus", "Ayrıldı", "off")]
    main = sayfa_basi("E-Bülten Aboneleri", f"{sum(1 for a in V.ABONELER if a['durum'] == 'abone')} onaylı abone · çift onaylı kayıt · gönderim Entegrasyonlar › E-bülten servisi",
                      btn_hedef("faaliyet.duyurular", "Bülten İçeriği", "fa-envelope-open-text")) + liste(
        "eb", "abone", "E-bülten aboneleri", [("abone", "Abone"), ("onay-bekliyor", "Onay Bekliyor"), ("ayrildi", "Ayrıldı")],
        [ilce_suz("İlçe:", V.ABONELER), ("kaynak", "Kaynak:", [(k, k) for k in ["Ana sayfa", "E-bülten sayfası", "Etkinlik formu", "Dernek detayı"]], "Bütün Kaynaklar")],
        [("E-posta", "kb-ana", "baslik", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Kayıt", "kb-gizle-m", "guncel", "tarih"), ("Kaynak", "kb-gizle-t", "kaynak", "metin")],
        rows, toplu=toplu, diger=talep_diger("Abone"), ara_yer="E-posta ara", bos_ikon="fa-envelope-open-text")
    sayfa(d + "bulten.html", "basvuru.bulten", "E-Bülten Aboneleri", main)

# =====================================================================  KARİYER, ÜRÜN, TF KART
def kariyer():
    d = "moduller/kariyer/"
    ALAN = {"muhasebe": "Muhasebe", "bilisim": "Bilişim", "satis": "Satış", "egitim": "Eğitim", "saglik": "Sağlık", "lojistik": "Lojistik", "turizm": "Turizm", "hukuk": "Hukuk", "muhendislik": "Mühendislik"}
    rows = [satir(f"il{i+1}", "yayinda" if i % 4 else "onay-bekliyor", t, f"kayit.html?id=il{i+1}",
                  [h_ana(t, f"{e(f)} · {e(s)}", ikon="fa-briefcase"), h_kat(V.ILAN_TUR.get(tu, tu), ALAN.get(a, a)), h_durum("yayinda" if i % 4 else "onay-bekliyor"), h_tarih(V.tarih(i * 2)), h_say(str(5 + i * 3))],
                  {"tur": tu, "alan": a, "sehir": s, "guncel": V.tarih(i * 2), "basvuru": 5 + i * 3}, f"{t} {f} {s}") for i, (t, f, s, tu, a, _) in enumerate(V.ILANLAR)]
    tid = "krAlan"
    kat = kategori_sablonlari(tid, "ilan", "İlan Alanları", "İlanlar sayfasındaki alan süzgeci", [(v, ["lacivert", "petrol", "bordo", "altin", "yesil", "turuncu", "mor", "gri", "pembe"][i], sum(1 for j in V.ILANLAR if j[4] == k), True, []) for i, (k, v) in enumerate(ALAN.items())], "ilanlar#", "kariyer.kategori")
    toplu = [("yayinda", "Onayla ve Yayımla", "fa-circle-check", "Yayında", "ok"), ("onay-bekliyor", "Onaya Al", "fa-hourglass-half", "Onay Bekliyor", "wait"), ("arsiv", "Süresi Doldu", "fa-box-archive", "Arşiv", "info")]
    main = sayfa_basi("İş ve Staj İlanları", "Hemşehri işverenlerin ilanları · “İlan Ver” formundan gelenler onaydan sonra yayımlanır",
                      kategori_btn(tid) + "\n      " + btn_hedef("kariyer.kayit", "Yeni İlan", "fa-plus", True, "?yeni=1")) + liste(
        "ia", "ilan", "İlanlar", [("yayinda", "Yayında"), ("onay-bekliyor", "Onay Bekliyor"), ("arsiv", "Süresi Doldu")],
        [("tur", "Çalışma:", list(V.ILAN_TUR.items()), "Bütün Türler"), ("alan", "Alan:", list(ALAN.items()), "Bütün Alanlar"), ("sehir", "Şehir:", sorted({(j[2], j[2]) for j in V.ILANLAR}), "Bütün Şehirler")],
        [("İlan", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Durum", ""), ("Yayın", "kb-gizle-m", "guncel", "tarih"), ("Başvuru", "kb-gizle-t", "basvuru", "sayi")],
        rows, toplu=toplu, diger=diger_menu("İlan", ("yayinda", "onay-bekliyor", "arsiv")), ara_yer="Pozisyon, firma ya da şehir ara")
    sayfa(d + "index.html", "kariyer.ilanlar", "İş ve Staj İlanları", main, sonra=kat)

    rows = [satir(f"pf{i+1}", "yayinda" if i % 5 else "onay-bekliyor", ad, f"kayit.html?id=pf{i+1}", [h_ana(ad, f"{e(uz)} · {e(s)}", ava=bas_harf(ad)), h_kat(al), h_metin(e(il)), h_durum("yayinda" if i % 5 else "onay-bekliyor"), h_tarih(V.tarih(i * 3), "kb-gizle-t")],
                  {"alan": al, "ilce": il, "sehir": s, "guncel": V.tarih(i * 3)}, f"{ad} {al} {uz} {s} {il}") for i, (ad, al, uz, s, il) in enumerate(V.PROF)]
    main = sayfa_basi("Profesyoneller Rehberi", "Hemşehri hekim, avukat, mühendis ve diğer profesyoneller · kayıtlar onaylı olarak yayımlanır",
                      btn_hedef("kariyer.kayit", "Yeni Kayıt", "fa-plus", True, "?yeni=1")) + liste(
        "pf", "kayıt", "Profesyoneller", [("yayinda", "Yayında"), ("onay-bekliyor", "Onay Bekliyor")],
        [("alan", "Alan:", sorted({(p[1], p[1]) for p in V.PROF}), "Bütün Alanlar"), ilce_suz("Memleket:", [{"ilce": p[4]} for p in V.PROF])],
        [("Ad", "kb-ana", "baslik", "metin"), ("Alan", "kb-gizle-m", "alan", "metin"), ("Memleket", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, toplu=toplu[:2], diger=diger_menu("Kayıt", ("yayinda", "onay-bekliyor")), ara_yer="Ad, uzmanlık ya da şehir ara")
    sayfa(d + "profesyoneller.html", "kariyer.profesyoneller", "Profesyoneller Rehberi", main)

    UK = {"sut": "Süt ürünleri", "firin": "Fırın", "et": "Et ürünleri", "bal": "Bal", "findik": "Fındık", "cay": "Çay", "el": "El sanatları"}
    rows = [satir(f"ur{i+1}", "yayinda", ad, f"kayit.html?id=ur{i+1}", [h_ana(ad, e(ac), gorsel=g), h_kat(UK.get(k, k)), h_metin(e(il)), h_durum("yayinda"), h_tarih(V.tarih(i * 4), "kb-gizle-t")],
                  {"kategori": k, "ilce": il, "guncel": V.tarih(i * 4)}, f"{ad} {il} {ac}") for i, (ad, il, k, ac, g) in enumerate(V.URUNLER)]
    tid = "krUrun"
    kat = kategori_sablonlari(tid, "ürün", "Ürün Kategorileri", "Memleket ürünleri süzgeci", [(v, ["altin", "turuncu", "bordo", "altin", "yesil", "petrol", "mor"][i], sum(1 for u in V.URUNLER if u[2] == k), True, []) for i, (k, v) in enumerate(UK.items())], "memleket-urunleri#", "kariyer.kategori")
    main = sayfa_basi("Memleket Ürünleri", "İlçelerin yöresel ürünleri ve üreticileri · sitede ilçe ve kategori süzgeciyle",
                      kategori_btn(tid) + "\n      " + btn_hedef("kariyer.kayit", "Yeni Ürün", "fa-plus", True, "?yeni=1")) + liste(
        "ur", "ürün", "Memleket ürünleri", [("yayinda", "Yayında"), ("taslak", "Taslak")],
        [("kategori", "Kategori:", list(UK.items()), "Bütün Kategoriler"), ilce_suz("İlçe:", [{"ilce": u[1]} for u in V.URUNLER])],
        [("Ürün", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, diger=diger_menu("Ürün"), ara_yer="Ürün ya da ilçe ara")
    sayfa(d + "urunler.html", "kariyer.urunler", "Memleket Ürünleri", main, sonra=kat)

    rows = [satir(f"tf{i+1}", "yayinda" if i % 6 else "onay-bekliyor", ad, f"kayit.html?id=tf{i+1}", [h_ana(ad, f"{e(il)} · {e(s)} · {e(av)}", ikon="fa-store"), h_kat(V.TFCAT.get(k, k)), h_say(ind, "kb-gizle-m"), h_durum("yayinda" if i % 6 else "onay-bekliyor"), h_tarih(V.tarih(i * 5), "kb-gizle-t")],
                  {"kategori": k, "sehir": s, "indirim": ind.strip("%"), "guncel": V.tarih(i * 5)}, f"{ad} {V.TFCAT.get(k, k)} {s} {il}") for i, (ad, k, s, il, ind, av) in enumerate(V.FIRMALAR)]
    tid = "krTf"
    kat = kategori_sablonlari(tid, "işletme", "TF Kart Kategorileri", "İş birlikleri sayfasındaki sekmeler", [(v, ["bordo", "petrol", "lacivert", "altin", "yesil", "mor"][i], sum(1 for f in V.FIRMALAR if f[1] == k), True, []) for i, (k, v) in enumerate(V.TFCAT.items())], "tf-kart-isbirlikleri#", "kariyer.kategori")
    main = sayfa_basi("TF Kart İşletmeleri", "TF Kart iş birlikleri · işyeri başvuruları Başvurular'dan onaylanınca buraya eklenir",
                      kategori_btn(tid) + "\n      " + btn_hedef("basvuru.basvurular", "İşyeri Başvuruları", "fa-file-signature", ek="?suz-tur=isyeri") + "\n      " + btn_hedef("kariyer.kayit", "Yeni İşletme", "fa-plus", True, "?yeni=1")) + liste(
        "tf", "işletme", "TF Kart işletmeleri", [("yayinda", "Yayında"), ("onay-bekliyor", "Onay Bekliyor"), ("arsiv", "Sözleşme Bitti")],
        [("kategori", "Kategori:", list(V.TFCAT.items()), "Bütün Kategoriler"), ("sehir", "Şehir:", sorted({(f[2], f[2]) for f in V.FIRMALAR}), "Bütün Şehirler")],
        [("İşletme", "kb-ana", "baslik", "metin"), ("Kategori", "kb-gizle-m", "kategori", "metin"), ("İndirim", "kb-gizle-m", "indirim", "sayi"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, toplu=toplu, diger=diger_menu("İşletme", ("yayinda", "onay-bekliyor", "arsiv")), ara_yer="İşletme, şehir ya da semt ara")
    sayfa(d + "tfkart.html", "kariyer.tfkart", "TF Kart İşletmeleri", main, sonra=kat)

    genel_kayit(d + "kayit.html", "kariyer.kayit", "kariyer", "Kariyer Kaydı Düzenle", "Kariyer kaydı", ("kariyer.ilanlar", "İlanlara Dön"),
                [("ilan", "İş / staj ilanı"), ("profesyonel", "Profesyonel"), ("urun", "Memleket ürünü"), ("tfkart", "TF Kart işletmesi")], "Kayıt türü",
                gorsel="haze", baslik="Muhasebe Uzmanı", spot="[Firma adı] Lojistik bünyesinde İstanbul'da tam zamanlı muhasebe uzmanı.", dernek=False,
                ek_detay=sec_blok("Ayrıntılar", "fa-list", izgara(girdi("fFirma", "firma", "[Firma adı] Lojistik", etiket="Firma / Üretici"), girdi("fSehir", "sehir", "İstanbul", etiket="Konum (Şehir)"),
                                                               frow("Çalışma Türü", secim(None, "Tür", list(V.ILAN_TUR.items()), alan="calisma", deger="tam", ara=False)),
                                                               frow("Son Başvuru", tarih_sec("krSon", "2026-12-31 23.59", "bugun")), girdi("fIndirim", "indirim", "", etiket="TF Kart İndirimi", yer="%15"),
                                                               girdi("fIletisim", "iletisim", "ik@firma.com", etiket="Başvuru / İletişim"),
                                                               girdi("fDeneyim", "deneyim", "3+ yıl", etiket="Deneyim", ipucu="İlan: künyedeki “Deneyim”"),
                                                               girdi("fEgitim", "egitim", "Lisans · İktisat, İşletme", etiket="Eğitim", ipucu="İlan: künyedeki “Eğitim”"),
                                                               girdi("fTel", "telefon", "0212 000 00 00", etiket="Telefon", ipucu="TF Kart işletmesi ve profesyonel: künyede"),
                                                               girdi("fWeb", "web", "https://", etiket="Web Sitesi"),
                                                               girdi("fGecerlilik", "gecerlilik", "31.12.2027", etiket="Geçerlilik", ipucu="TF Kart işletmesi: indirimin geçerlilik tarihi"),
                                                               frow("TF Kart Kategorisi", secim(None, "Kategori", list(V.TFCAT.items()), bos="Kategori seçin", alan="tf-kategori")),
                                                               girdi("fSube", "subeler", "Kadıköy · Ataşehir", etiket="Şubeler", ipucu="TF Kart işletmesi: “Adresler ve yol tarifi” listesi"), iki=True)),
                site="ilan-detay.html", durumlar=("yayinda", "taslak", "arsiv"), slug_on="ilanlar/")
