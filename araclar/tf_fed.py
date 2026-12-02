"""TF paneli — kontrol paneli ve federasyon modülleri."""
from tf_ortak import *
from tf_liste import *
from tf_form import *
import tf_veri as V

ILCE_SEC = [(i, i) for i in V.ILCE]
def ilce_suz(etk="İlçe:", kayitlar=None):
    if kayitlar is None:
        kayitlar = V.DERNEKLER
    return ("ilce", etk, [(i, i, sum(1 for d in kayitlar if d.get("ilce") == i) or "") for i in V.ILCE], "Bütün İlçeler")

def yonlendir(sayi):
    return f"{sayi:,}".replace(",", ".")

# =====================================================================  KONTROL PANELİ
def kontrol_paneli():
    yol = "moduller/kontrol-paneli/index.html"
    aktif = sum(1 for d in V.DERNEKLER if d["durum"] == "aktif")
    yak = [x for x in V.ETKINLIKLER if x["durum"] != "arsiv"]
    yak.sort(key=lambda x: (x["tarih"][6:10], x["tarih"][3:5], x["tarih"][:2]))
    yeni_m = [m for m in V.MESAJLAR if m["durum"] == "yeni"]
    yeni_b = [b for b in V.BASVURULAR if b["durum"] in ("yeni", "inceleniyor")]
    uye = sum(d["uye"] for d in V.DERNEKLER)
    kpi = f"""  <div class="kpi-grid">
    <a class="kpi-card ok" data-hedef="dernekler.liste" href="#icerik">
      <div class="kpi-ico">{ico("fa-landmark-flag")}</div>
      <div><div class="kpi-num">{len(V.DERNEKLER)}</div><div class="kpi-lbl">Üye dernek</div>
      <div class="kpi-delta up">{ico("fa-arrow-trend-up")}{aktif} aktif · 18 ilçe · {yonlendir(uye)} hemşehri</div></div>
    </a>
    <a class="kpi-card" data-hedef="faaliyet.etkinlikler" href="#icerik">
      <div class="kpi-ico">{ico("fa-calendar-days")}</div>
      <div><div class="kpi-num">{len(yak)}</div><div class="kpi-lbl">Yaklaşan etkinlik</div>
      <div class="kpi-delta flat">{ico("fa-clock")}ilki {e(yak[0]["tarih"][:5])} · {e(yak[0]["baslik"][:26])}…</div></div>
    </a>
    <a class="kpi-card warm" data-hedef="basvuru.mesajlar" href="#icerik">
      <div class="kpi-ico">{ico("fa-envelope")}</div>
      <div><div class="kpi-num">{len(yeni_m)}</div><div class="kpi-lbl">Yanıt bekleyen mesaj</div>
      <div class="kpi-delta down">{ico("fa-hourglass-half")}en eskisi 2 gün önce</div></div>
    </a>
    <a class="kpi-card warm" data-hedef="basvuru.basvurular" href="#icerik">
      <div class="kpi-ico">{ico("fa-file-signature")}</div>
      <div><div class="kpi-num">{len(yeni_b)}</div><div class="kpi-lbl">Açık başvuru</div>
      <div class="kpi-delta flat">{ico("fa-filter")}burs, katılım, TF Kart</div></div>
    </a>
  </div>
"""
    def ar(hedef, sol, b, alt, sag=""):
        return f'<a class="act-row" data-hedef="{hedef}" href="#icerik">{sol}<span class="act-info"><b>{e(b)}</b><span>{e(alt)}</span></span>{sag}</a>'
    # referans iskeleti: 3 satır × 2 kart (En Çok Okunanlar | Dağılım · Havuz | Son Dakika · Zamanlanmış | Sistem)
    def bin_(n):
        return f"{n/1000:.1f}".replace(".", ",") + " B" if n >= 1000 else str(n)
    enc = sorted([h for h in V.HABERLER if h["durum"] == "yayinda"], key=lambda h: -h["okunma"])[:5]
    encok = "".join(ar("faaliyet.haberler", f'<span class="act-ico sira">{i+1}</span>', h["baslik"], f'{h["kat_ad"]} · {h["ilce"]} · {h["yazar"]} · {h["tarih"][11:]}', f'<span class="act-val">{bin_(h["okunma"])}</span>') for i, h in enumerate(enc))
    eksik = {"burs": "Belge eksik", "tfkart": "Fotoğraf eksik"}
    basv = "".join(ar("basvuru.basvuru", (lambda g: f'<span class="skor{" orta" if g else ""}" title="Bekleme süresi">{"Bugün" if not g else f"{g} gün"}</span>')(2 - int(b["tarih"][:2]) if b["tarih"][3:5] == "12" else 2 + 30 - int(b["tarih"][:2])), f'{b["tur_ad"]} · {b["kim"]}', f'{b["ilce"]} · {b["tarih"][:10]} · {"Yeni" if b["durum"] == "yeni" else "İnceleniyor"}',
                   (f'<span class="etk warm act-tag">{ico("fa-paperclip")}{eksik[b["tur"]]}</span>' if b["tur"] in eksik else "") + f'<span class="act-time">{e(b["tarih"][11:])}</span>') for b in yeni_b[:5])
    etk = "".join(ar("faaliyet.etkinlik", f'<span class="act-saat">{e(x["tarih"][:5])}</span>', x["baslik"], x["org"]) for x in yak[:5])
    tur_say = {}
    for d in V.DERNEKLER:
        tur_say[d["tur"]] = tur_say.get(d["tur"], 0) + 1
    mx = max(tur_say.values())
    dag = "".join(f'<div class="dg-satir kat-{V.DTUR_RENK[k]}"><span class="dg-ad">{e(V.DTUR[k])}</span><progress max="{mx}" value="{n}">{n}</progress><span class="dg-say">{n}</span></div>' for k, n in sorted(tur_say.items(), key=lambda x: -x[1]))
    plan = [("16.30", "fa-bullhorn", "Olağan Genel Kurul çağrısı", "Duyuru · site ve e-bülten", "faaliyet.duyurular"),
            ("17.00", "fa-comment-sms", "Kemençe ve Horon Akşamı hatırlatması", "SMS · 1.240 hemşehri", "basvuru.bulten"),
            ("18.00", "fa-envelope-open-text", "Federasyon Bülteni · Aralık", "E-bülten", "basvuru.bulten"),
            ("19.00", "fa-table-cells-large", "Ana sayfa vitrini · Tanıtım Günleri", "Site · slayt", "faaliyet.vitrin")]
    zaman = "".join(f'<a class="act-row" data-hedef="{h}" href="#icerik"><span class="act-saat">{s}</span><span class="act-ico">{ico(i)}</span><span class="act-info"><b>{e(b)}</b><span>{e(a)}</span></span></a>' for s, i, b, a, h in plan)
    main = sayfa_basi("Kontrol Paneli", f"Çarşamba, 2 Aralık 2026 · {SAAT} — {len(V.DERNEKLER)} üye dernek, {len(yak)} yaklaşan etkinlik; {len(yeni_b)} başvuru ve {len(yeni_m)} mesaj yanıt bekliyor.",
                      btn_hedef("raporlar.liste", "Rapor İndir", "fa-file-arrow-down", roller="super gyy analist") + "\n      " +
                      btn_hedef("faaliyet.etkinlik", "Yeni Etkinlik", "fa-plus", True, "?yeni=1", "super gyy editor kat-ed")) + kpi + f"""
  <div class="dash-2">
    <section class="pnl-card" aria-labelledby="kpEnCok">
      <div class="pc-head"><h2 class="pc-title" id="kpEnCok">{ico("fa-fire")}Bu Hafta En Çok Okunanlar</h2>
        <a class="pc-link" data-hedef="raporlar.liste" data-roller="super gyy analist editor" href="#icerik">Rapor{ico("fa-arrow-right")}</a></div>
      <div class="act-list">{encok}</div>
    </section>
    <section class="pnl-card" aria-labelledby="kpKat">
      <div class="pc-head"><h2 class="pc-title" id="kpKat">{ico("fa-chart-simple")}Dernek Türüne Göre</h2>
        <a class="pc-link" data-hedef="dernekler.istatistik" data-roller="super gyy kat-ed analist" href="#icerik">İstatistik{ico("fa-arrow-right")}</a></div>
      <div class="pc-body"><div class="dagilim">{dag}</div>
        <div class="dg-not"><span>Toplam <b>{len(V.DERNEKLER)}</b> dernek</span><span>18 ilçe · {yonlendir(uye)} hemşehri</span></div></div>
    </section>
  </div>

  <div class="dash-2">
    <section class="pnl-card" aria-labelledby="kpBasv" data-roller="super gyy sosyal analist">
      <div class="pc-head"><h2 class="pc-title" id="kpBasv">{ico("fa-file-signature")}Bekleyen Başvurular</h2>
        <a class="pc-link" data-hedef="basvuru.basvurular" href="#icerik">Tümü{ico("fa-arrow-right")}</a></div>
      <div class="act-list">{basv}</div>
    </section>
    <section class="pnl-card" aria-labelledby="kpEtk">
      <div class="pc-head"><h2 class="pc-title" id="kpEtk">{ico("fa-calendar-days")}Yaklaşan Etkinlikler</h2>
        <a class="pc-link" data-hedef="faaliyet.etkinlikler" data-roller="super gyy editor kat-ed" href="#icerik">Takvim{ico("fa-arrow-right")}</a></div>
      <div class="act-list">{etk}</div>
    </section>
  </div>

  <div class="dash-2">
    <section class="pnl-card" aria-labelledby="kpZaman">
      <div class="pc-head"><h2 class="pc-title" id="kpZaman">{ico("fa-calendar-check")}Bugün Zamanlanmış</h2></div>
      <div class="act-list">{zaman}</div>
    </section>
    <section class="pnl-card" aria-labelledby="kpSistem" data-roller="super gyy">
      <div class="pc-head"><h2 class="pc-title" id="kpSistem">{ico("fa-heart-pulse")}Sistem Durumu</h2>
        <a class="pc-link" data-hedef="sistem-sagligi.ana" href="#icerik">Ayrıntı{ico("fa-arrow-right")}</a></div>
      <div>
        <div class="sd-satir"><b>Site</b><span>Yayında · yanıt süresi 182 ms</span>{pstat("ok", "Sağlıklı")}</div>
        <div class="sd-satir"><b>Formlar</b><span>Son 24 saatte 41 gönderim · 0 hata</span>{pstat("ok", "Sağlıklı")}</div>
        <div class="sd-satir"><b>E-posta / SMS</b><span>SMS servisinde 2 yeniden deneme</span><span class="pstat warm">Uyarı</span></div>
        <div class="sd-satir"><b>Yedekleme</b><span>Son yedek bugün 03.00 · 2,4 GB</span>{pstat("ok", "Sağlıklı")}</div>
      </div>
    </section>
  </div>
"""
    sayfa(yol, "kontrol-paneli.ana", "Kontrol Paneli", main, js=("bilesen",), govde_ek=' data-denetim-istisna="cift-blok uzun-sayfa"')

# =====================================================================  GENEL KAYIT DÜZENLEME
def genel_kayit(yol, anahtar, modul, h1, nesne, geri, kat_secenek, kat_etiket="Kategori", gorsel="valley", baslik="", spot="", metin="",
                ek_detay="", site=None, ilce=True, dernek=True, alanlar_ek="", durumlar=("yayinda", "taslak", "arsiv"), slug_on=""):
    ilk_kat = kat_secenek[0][0] if kat_secenek else None
    kat = frow(kat_etiket, secim(None, kat_etiket, kat_secenek, bos=f"{kat_etiket} seçin", alan="kategori", deger=ilk_kat)) if kat_secenek else ""
    ilc = frow("İlçe", secim(None, "İlçe", ILCE_SEC, bos="İlçe seçin", alan="ilce", deger="Ortahisar"), ipucu="İlçe sayfasında da listelenir.") if ilce else ""
    der = frow("Bağlı Dernek", secim(None, "Dernek", [(d["id"], d["ad"], d["ilce"]) for d in V.DERNEKLER], bos="Federasyon (dernek yok)", alan="dernek"), ipucu="Seçilirse dernek detay sayfasında da görünür.") if dernek else ""
    detay = "\n".join([
        sec_blok("Temel Bilgiler", "fa-circle-info", izgara(
            girdi("fBaslik", "baslik", baslik, "70|90", "Başlık", buyuk=True, zorunlu="Başlık zorunlu.", etiket="Başlık", ipucu="Sitede kart ve sayfa başlığı", hata="Başlık zorunlu."),
            metin_alani("fSpot", "spot", spot, "160|200", 2, "Kısa Açıklama", "Kartta ve paylaşım önizlemesinde"))),
        sec_blok("Eşleme", "fa-diagram-project", izgara(kat, ilc, der, alanlar_ek, iki=True), "Sitedeki süzgeç, ilçe ve dernek sayfalarına bağlanır"),
        ek_detay,
        sec_blok("Metin", "fa-align-left", editor("Metin", metin or "<p>Metni buraya yazın. Ara başlık, liste, bağlantı ve görsel ekleyebilirsiniz.</p>"), "Ara başlık, liste, bağlantı ve görsel"),
    ])
    gor = gorsel_alan(f"{modul}.kapak", "Kapak Görseli", gorsel)
    seo = serp(slug_on, slug(baslik or nesne), (baslik or nesne) + " | Trabzonlular Federasyonu", spot or f"{nesne} · Trabzonlular Federasyonu")
    yan = yayin_karti(durumlar[0], [("Adres", "/" + slug_on + slug(baslik or nesne)), ("Son güncelleme", "28.11.2026 14.20"), ("Güncelleyen", "Nur Çakıroğlu")],
                      [("Ana Sayfada Öne Çıkar", "Ana sayfa vitrin bloğunda gösterilir", False), ("E-Bültende Paylaş", "Sonraki e-bülten sayısına eklenir", False)], durumlar=durumlar) + "  </aside>\n"
    duzen(yol, anahtar, h1, f"{e(nesne)} · {SITE}/{slug_on}{slug(baslik or nesne)} · yayında · son güncelleme 28.11.2026 14.20", f"{modul}Form", f"{modul}.kayit",
          [("pDetay", "Detay", "fa-file-lines", detay), ("pGorsel", "Görsel", "fa-image", gor), ("pSeo", "SEO", "fa-magnifying-glass-chart", seo)],
          yan, nesne, geri, site, yeni_metin="Yeni " + nesne)

# =====================================================================  KURUMSAL
def kurumsal():
    d = "moduller/kurumsal/"
    # --- kurumsal sayfalar
    rows = []
    for i, (k, ad, url, ac) in enumerate(V.KURUMSAL_SAYFA):
        rows.append(satir(k, "yayinda" if i != 4 else "taslak", ad, f"sayfa.html?id={k}",
                          [h_ana(ad, f"{SITE}/{url}", ikon="fa-link"), h_metin(e(ac), "kb-gizle-m"), h_durum("yayinda" if i != 4 else "taslak"),
                           h_tarih(V.tarih(i * 3 + 1)), h_say(f"{6 - i % 4}", "kb-gizle-t")],
                          {"tur": "sayfa", "guncel": V.tarih(i * 3 + 1), "surum": 6 - i % 4}, f"{ad} {url} {ac}", sil=k not in ("hakkimizda", "tuzuk")))
    main = sayfa_basi("Kurumsal Sayfalar", "Hakkımızda, vizyon ve misyon, tüzük, Genel Başkan mesajı, tarihçe ve kol tanıtımları · sitedeki kurumsal blokların tamamı",
                      btn_hedef("kurumsal.sayfa", "Yeni Sayfa", "fa-plus", True, "?yeni=1")) + liste(
        "kuS", "sayfa", "Kurumsal sayfa listesi", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")], [],
        [("Sayfa", "kb-ana", "baslik", "metin"), ("İçerik", "kb-gizle-m"), ("Durum", ""), ("Güncelleme", "kb-gizle-m", "guncel", "tarih"), ("Sürüm", "kb-gizle-t", "surum", "sayi")],
        rows, diger=diger_menu("Sayfa"), ara_yer="Sayfa adı ya da adres ara")
    sayfa(d + "index.html", "kurumsal.sayfalar", "Kurumsal Sayfalar", main)

    # --- kurumsal sayfa düzenle (vizyon/misyon/tüzük blokları dahil)
    detay = "\n".join([
        sec_blok("Temel Bilgiler", "fa-circle-info", izgara(
            girdi("fBaslik", "baslik", "Hakkımızda", "40|60", buyuk=True, zorunlu="Başlık zorunlu.", etiket="Başlık", ipucu="Sitede sayfa başlığı ve menü bağlantısı", hata="Başlık zorunlu."),
            metin_alani("fSpot", "spot", "Trabzon'dan gurbete uzanan dernekleri tek çatı altında buluşturan federasyon.", "140|180", 2, "Kısa Açıklama", "Sayfa başlığının altında; SEO açıklaması buradan üretilir"))),
        sec_blok("Sayfa Metni", "fa-align-left", editor("Sayfa metni", "<h2>Biz kimiz?</h2><p>Trabzonlular Federasyonu, Trabzon'un 18 ilçesinden gurbete uzanan dernekleri tek çatı altında buluşturur. Kültürümüzü yaşatmak, dayanışmayı büyütmek ve memleketimizi tanıtmak için çalışırız.</p><h2>Neler yapıyoruz?</h2><ul><li>Burs ve eğitim destekleri</li><li>Tanıtım Günleri ve yayla şenlikleri</li><li>Acil dayanışma ve sosyal destek</li></ul>"), "Ara başlık, liste, bağlantı ve görsel"),
        sec_blok("Vizyon, Misyon ve Değerler", "fa-bullseye", izgara(
            metin_alani("fVizyon", "vizyon", "Trabzonluların dünyanın her yerinde birbirine ve memleketine bağlı kaldığı güçlü bir dayanışma ağı olmak.", "220|260", 3, "Vizyon"),
            metin_alani("fMisyon", "misyon", "Üye dernekleri ortak hedeflerde buluşturmak; kültürü yaşatmak, gençleri desteklemek ve memleketin tanıtımına katkı sunmak.", "220|260", 3, "Misyon")),
            "Hakkımızda sayfasındaki üç kartlık blok"),
        sec_blok("Değerler", "fa-gem", madde_listesi("Değer", "Başlık", "Açıklama", [("Dayanışma", "Gurbette de memlekette de yan yana"), ("Şeffaflık", "Bütün belgeler herkese açık"), ("Kültür", "Kemençeden ağıza, kuşaktan kuşağa"), ("Gençlik", "Burs ve kariyer desteği")]), "Sırayı sürükleyerek değiştirin; en fazla 6"),
        sec_blok("Sayılarla Federasyon", "fa-hashtag", madde_listesi("Sayı kutusu", "Sayı", "Açıklama", [("18", "ilçe"), (str(len(V.DERNEKLER)) + "+", "üye dernek"), ("[00]", "burslu öğrenci"), ("[00]", "gönüllü")]), "Sitede “Rakamlarla” bandında; en fazla 4"),
        sec_blok("Tarihçe", "fa-timeline", madde_listesi("Tarihçe adımı", "Yıl", "Olay", [("[Yıl]", "Federasyonun kuruluşu"), ("[Yıl]", "İlk Tanıtım Günleri"), ("[Yıl]", "Burs programının başlaması"), ("2026", "Dijital federasyon portalı")]), "Zaman çizelgesi"),
        sec_blok("Tüzük", "fa-file-contract", bant("bilgi", "Tüzük PDF'i <b>Şeffaflık ve Belgeler</b> listesinde tutulur; bu sayfa güncel sürümü gösterir. Değişiklik genel kurul kararıyla yayımlanır.") +
                 frow("Tüzük Belgesi", secim(None, "Belge", [(b[2], b[2], b[3]) for b in V.BELGELER if b[1] == "tuzuk"], bos="Belge seçin", alan="tuzuk", deger="Federasyon Tüzüğü (güncel)"))),
    ])
    gor = gorsel_alan("kurumsal.kapak", "Sayfa Başı Görseli", "mist")
    seo = serp("", "hakkimizda", "Hakkımızda | Trabzonlular Federasyonu", "Trabzonlular Federasyonu kimdir, ne yapar? Vizyon, misyon, değerler, tarihçe ve sayılarla federasyon.")
    yan = yayin_karti("yayinda", [("Adres", "/hakkimizda"), ("Son güncelleme", "20.11.2026 10.40"), ("Güncelleyen", "Nur Çakıroğlu")],
                      [("Menüde Göster", "Federasyon menüsünde bağlantı", True), ("Footer'da Göster", "Footer Kurumsal sütununda", True)], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n"
    duzen(d + "sayfa.html", "kurumsal.sayfa", "Kurumsal Sayfa Düzenle", "Kurumsal sayfa · " + SITE + "/hakkimizda · yayında · son güncelleme 20.11.2026 10.40",
          "kuSayfaForm", "kurumsal.sayfa", [("pDetay", "Detay", "fa-file-lines", detay), ("pGorsel", "Görsel", "fa-image", gor), ("pSeo", "SEO", "fa-magnifying-glass-chart", seo)],
          yan, "Sayfa", ("kurumsal.sayfalar", "Kurumsal Sayfalara Dön"), "hakkimizda.html", "Yeni Kurumsal Sayfa")

    # --- başkanlık ve kurullar
    rows = []
    for i, (ad, gorev, kurul) in enumerate(V.YK):
        kad = dict((k, a) for k, a, _ in V.KURUL)[kurul]
        rows.append(satir(f"k{i+1}", "yayinda", ad, f"kisi.html?id=k{i+1}",
                          [h_ana(ad, e(gorev), ava=bas_harf(ad)), h_kat(kad), h_durum("yayinda"), h_say(str(i + 1), "kb-gizle-t"), h_tarih("2025–2028", "kb-gizle-t")],
                          {"kurul": kurul, "sira": i + 1}, f"{ad} {gorev} {kad}", sil=i != 0))
    tid = "kuKurullar"
    kat = kategori_sablonlari(tid, "üye", "Kurullar", f"{len(V.KURUL)} kurul · sıralama sitedeki sekme sırasıdır",
                              [(a, r, sum(1 for x in V.YK if x[2] == k), True, []) for k, a, r in V.KURUL], "kurullar#", "kurumsal.kategori")
    gk = (f'<section class="pnl-card" aria-label="Sıradaki olağan genel kurul"><div class="pc-head"><h2 class="pc-title">{ico("fa-people-roof")}Sıradaki Olağan Genel Kurul</h2>'
          f'<span class="pstat off">kurullar.html · “Sıradaki olağan genel kurul”</span></div><div class="pc-body">'
          + izgara(frow("Tarih", tarih_sec("kuGkTarih", "2027-05-15 10.00", "bugun")), girdi("fGkYer", "gk-yer", "Genel Merkez · İstanbul", etiket="Yer"), iki=True) + '</div></section>\n')
    main = sayfa_basi("Başkanlık ve Kurullar", "Genel Başkan İsmail Turgut Öksüz · Yönetim, Denetim, Disiplin ve Danışma kurulları · görev dönemi 2025–2028",
                      kategori_btn(tid) + "\n      " + btn_hedef("kurumsal.kisi", "Yeni Üye", "fa-plus", True, "?yeni=1")) + gk + liste(
        "kuY", "üye", "Kurul üyeleri", [("yayinda", "Yayında"), ("taslak", "Taslak")], [("kurul", "Kurul:", [(k, a, sum(1 for x in V.YK if x[2] == k)) for k, a, _ in V.KURUL], "Bütün Kurullar")],
        [("Üye", "kb-ana", "baslik", "metin"), ("Kurul", "kb-gizle-m", "kurul", "metin"), ("Durum", ""), ("Sıra", "kb-gizle-t", "sira", "sayi"), ("Dönem", "kb-gizle-t")],
        rows, diger=diger_menu("Üye"), ara_yer="Ad ya da görev ara", toplu=STANDART_TOPLU[:2])
    sayfa(d + "yonetim.html", "kurumsal.yonetim", "Başkanlık ve Kurullar", main, sonra=kat)

    detay = "\n".join([
        sec_blok("Kişi", "fa-user", izgara(
            girdi("fAd", "ad", "İsmail Turgut Öksüz", "40|60", buyuk=True, zorunlu="Ad soyad zorunlu.", etiket="Ad Soyad", hata="Ad soyad zorunlu."),
            girdi("fGorev", "gorev", "Genel Başkan", "40|60", etiket="Görev", ipucu="Kartta adın altında"),
            frow("Kurul", secim(None, "Kurul", [(k, a) for k, a, _ in V.KURUL], bos="Kurul seçin", alan="kurul", deger="baskanlik")),
            frow("Memleket İlçesi", secim(None, "İlçe", ILCE_SEC, bos="İlçe seçin", alan="ilce", deger="Of")),
            girdi("fDonem", "donem", "2025–2028", etiket="Görev Dönemi"),
            girdi("fBaslangic", "gorev-baslangici", "Mayıs 2025", etiket="Görev Başlangıcı", ipucu="Genel Başkan sayfasındaki künyede"),
            girdi("fMeslek", "meslek", "[Meslek]", etiket="Meslek"),
            girdi("fSira", "sira", "1", etiket="Sıra", ipucu="Kurul içindeki gösterim sırası"), iki=True)),
        sec_blok("Özgeçmiş ve Mesaj", "fa-align-left", editor("Özgeçmiş", "<p>Trabzonlular Federasyonu Genel Başkanı. Genel Başkan Mesajı sayfasındaki metin <b>Kurumsal Sayfalar › Genel Başkan Mesajı</b> kaydından gelir.</p>"), "Kişi detay sayfasında"),
        sec_blok("İletişim ve Sosyal", "fa-share-nodes", izgara(girdi("fEposta", "eposta", "baskanlik@" + SITE, etiket="E-posta", tip="email"), girdi("fTel", "tel", "", etiket="Telefon", yer="05XX XXX XX XX", tip="tel"), iki=True)),
    ])
    gor = gorsel_alan("kurumsal.portre", "Portre", "dusk", "web.kart", "Portre · 4:5")
    yan = yayin_karti("yayinda", [("Kurul", "Başkanlık"), ("Son güncelleme", "12.11.2026 09.30")], [("Ana Sayfada Göster", "Ana sayfadaki başkan mesajı bandında", True)], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n"
    duzen(d + "kisi.html", "kurumsal.kisi", "Kurul Üyesi Düzenle", "Başkanlık · Genel Başkan · görev dönemi 2025–2028", "kuKisiForm", "kurumsal.kisi",
          [("pDetay", "Detay", "fa-user", detay), ("pGorsel", "Portre", "fa-image", gor)], yan, "Kurul üyesi", ("kurumsal.yonetim", "Kurullara Dön"), "kurullar.html", "Yeni Kurul Üyesi")

    # --- komisyonlar
    rows = [satir(f"km{i+1}", "yayinda", ad, f"komisyon.html?id=km{i+1}",
                  [h_ana(ad, e(cal), ikon="fa-people-roof"), h_metin(e(V.KISILER[(i * 2) % len(V.KISILER)])), h_say(str(4 + i % 5), "kb-gizle-t"), h_durum("yayinda"), h_say(str(i + 1), "kb-gizle-t")],
                  {"uye": 4 + i % 5, "sira": i + 1}, f"{ad} {cal}") for i, (ad, cal) in enumerate(V.KOMISYON)]
    main = sayfa_basi("Komisyonlar", f"{len(V.KOMISYON)} komisyon · sitede açılır liste · başvuru formundaki seçenekler buradan gelir",
                      btn_hedef("kurumsal.komisyon", "Yeni Komisyon", "fa-plus", True, "?yeni=1")) + liste(
        "kuK", "komisyon", "Komisyonlar", [("yayinda", "Yayında"), ("taslak", "Taslak")], [],
        [("Komisyon", "kb-ana", "baslik", "metin"), ("Başkan", "kb-gizle-m"), ("Üye", "kb-gizle-t", "uye", "sayi"), ("Durum", ""), ("Sıra", "kb-gizle-t", "sira", "sayi")],
        rows, diger=diger_menu("Komisyon"), ara_yer="Komisyon ya da çalışma ara")
    sayfa(d + "komisyonlar.html", "kurumsal.komisyonlar", "Komisyonlar", main)
    detay = "\n".join([
        sec_blok("Komisyon", "fa-people-roof", izgara(
            girdi("fBaslik", "baslik", "Kültür ve Sanat", "40|60", buyuk=True, zorunlu="Komisyon adı zorunlu.", etiket="Komisyon Adı", hata="Komisyon adı zorunlu."),
            frow("Komisyon Başkanı", secim(None, "Kişi", [(k, k) for k in V.KISILER], bos="Kişi seçin", alan="baskan", deger=V.KISILER[0])),
            girdi("fToplanti", "toplanti", "Ayda bir · Genel merkez", etiket="Toplantı"),
            frow("İkon", secim(None, "İkon", IKONLAR, bos="İkon seçin", alan="ikon", deger="fa-masks-theater")), iki=True)),
        sec_blok("Görev Tanımı", "fa-align-left", editor("Görev tanımı", "<p>Kemençe, horon, ağız ve el sanatlarını yaşatan etkinlik ve atölyeleri planlar.</p>")),
        sec_blok("Güncel Çalışmalar", "fa-list-check", madde_listesi("Çalışma", "Başlık", "Durum", [("Tanıtım Günleri sahne programı", "devam ediyor"), ("Kemençe atölyesi", "planlandı")])),
        sec_blok("Üyeler", "fa-users", madde_listesi("Üye", "Ad Soyad", "Temsil ettiği dernek", [(V.KISILER[i], V.DERNEKLER[i]["ad"]) for i in range(1, 5)])),
        sec_blok("Başvuru Formu", "fa-file-signature", toggle("Başvuruya Açık", "Sitedeki “Komisyonda görev alın” formunda seçenek olarak görünür.", True) + bant("bilgi", "Gelen başvurular <b>İletişim ve Başvurular › Başvurular</b> listesinde “Komisyon görevi” türüyle düşer.")),
    ])
    duzen(d + "komisyon.html", "kurumsal.komisyon", "Komisyon Düzenle", "Kültür ve Sanat · komisyonlar sayfasında 1. sırada", "kuKomForm", "kurumsal.komisyon",
          [("pDetay", "Detay", "fa-people-roof", detay)], yayin_karti("yayinda", [("Sıra", "1"), ("Üye", "4")], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n",
          "Komisyon", ("kurumsal.komisyonlar", "Komisyonlara Dön"), "komisyonlar.html", "Yeni Komisyon")

    # --- kadın ve gençlik kolları
    rows = []
    n = 0
    for kol, kad in (("kadin", "Kadın Kolları"), ("genclik", "Gençlik Kolları")):
        for j, r in enumerate(["Kol Başkanı", "Başkan Yardımcısı", "Sekreter", "Sayman", "Etkinlik Sorumlusu", "Sosyal Medya Sorumlusu"]):
            n += 1
            ad = V.KISILER[(n * 3) % len(V.KISILER)]
            rows.append(satir(f"kl{n}", "yayinda", ad, f"kayit.html?id=kl{n}", [h_ana(ad, e(r), ava=bas_harf(ad)), h_kat(kad, "Yönetim"), h_durum("yayinda"), h_tarih(V.tarih(n * 4)), h_say("—")],
                              {"kol": kol, "tur": "yonetim", "guncel": V.tarih(n * 4)}, f"{ad} {r} {kad}"))
        for j, h in enumerate([x for x in V.HABERLER if x["kat"] == kol] + [dict(baslik=f"{kad} {t}", tarih=V.tarih(9 + j * 5), okunma=300 + j * 41, durum="yayinda") for j, t in enumerate(["aylık buluşması yapıldı", "çalıştay duyurusu", "gönüllü çağrısı"])]):
            n += 1
            rows.append(satir(f"kl{n}", h["durum"], h["baslik"], f"../faaliyet/icerik.html?id=kl{n}", [h_ana(h["baslik"], "Kol haberi", gorsel=V.GORSEL[n % 14]), h_kat(kad, "Haber"), h_durum(h["durum"]), h_tarih(h["tarih"]), h_say(yonlendir(h["okunma"]))],
                              {"kol": kol, "tur": "haber", "guncel": h["tarih"], "okunma": h["okunma"]}, h["baslik"]))
    main = sayfa_basi("Kadın ve Gençlik Kolları", "Kol yönetimleri ve kol haberleri · sitede kadin-kollari, genclik-kollari ve alt sayfaları",
                      btn_hedef("kurumsal.sayfa", "Kol Tanıtım Sayfası", "fa-file-lines", ek="?id=kadin-kollari") + "\n      " + btn_hedef("kurumsal.kayit", "Yeni Kayıt", "fa-plus", True, "?yeni=1")) + liste(
        "kuKol", "kayıt", "Kol kayıtları", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")],
        [("kol", "Kol:", [("kadin", "Kadın Kolları"), ("genclik", "Gençlik Kolları")], "Bütün Kollar"), ("tur", "Tür:", [("yonetim", "Yönetim"), ("haber", "Haber")], "Bütün Türler")],
        [("Kayıt", "kb-ana", "baslik", "metin"), ("Kol", "kb-gizle-m", "kol", "metin"), ("Durum", ""), ("Güncelleme", "kb-gizle-m", "guncel", "tarih"), ("Okunma", "kb-gizle-t", "okunma", "sayi")],
        rows, diger=diger_menu("Kayıt"), ara_yer="Ad, görev ya da haber ara")
    sayfa(d + "kollar.html", "kurumsal.kollar", "Kadın ve Gençlik Kolları", main)

    # --- federasyon ailesi
    rows = [satir(f"fa{i+1}", "yayinda" if i % 9 else "taslak", ad, f"kayit.html?id=fa{i+1}", [h_ana(ad, e(f"{ilce} kökenli"), ava=bas_harf(ad.split("·")[-1])), h_kat(tad), h_metin(e(ilce)), h_durum("yayinda" if i % 9 else "taslak"), h_tarih(V.tarih(i * 2))],
                  {"tur": tur, "ilce": ilce, "guncel": V.tarih(i * 2)}, f"{ad} {tad} {ilce}") for i, (ad, tur, tad, ilce) in enumerate(V.AILE)]
    tid = "kuAile"
    kat = kategori_sablonlari(tid, "kayıt", "Federasyon Ailesi Kategorileri", "Sitedeki üç sekme ve alt alanlar",
                              [("Sanatçılar", "bordo", 8, True, [("Kemençe", 1, True), ("Horon", 1, True), ("Ses sanatçısı", 1, True), ("Görsel sanatlar", 3, True), ("Sinema", 1, True), ("Edebiyat", 1, True)]),
                               ("Şirketler", "lacivert", 8, True, [("Lojistik", 1, True), ("Gıda", 1, True), ("İnşaat", 1, True), ("Bilişim", 1, True), ("Turizm", 1, True), ("Sağlık", 1, True), ("Tekstil", 1, True), ("Enerji", 1, True)]),
                               ("Kurumlar", "petrol", 6, True, [("Vakıf", 1, True), ("Okul", 1, True), ("Kooperatif", 1, True), ("Sağlık kuruluşu", 1, True), ("Üniversite topluluğu", 1, True), ("Medya", 1, False)])],
                              "federasyon-ailesi#", "kurumsal.kategori")
    main = sayfa_basi("Federasyon Ailesi", "Sanatçılar, şirketler ve kurumlar · sitedeki federasyon-ailesi sayfası; başvurular Başvurular listesine düşer",
                      kategori_btn(tid) + "\n      " + btn_hedef("kurumsal.kayit", "Yeni Kayıt", "fa-plus", True, "?yeni=1")) + liste(
        "kuAi", "kayıt", "Federasyon ailesi", [("yayinda", "Yayında"), ("taslak", "Taslak")], [("tur", "Tür:", [("sanatci", "Sanatçı"), ("sirket", "Şirket"), ("kurum", "Kurum")], "Bütün Türler"), ilce_suz("İlçe:", [{"ilce": a[3]} for a in V.AILE])],
        [("Ad", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Güncelleme", "kb-gizle-m", "guncel", "tarih")],
        rows, diger=diger_menu("Kayıt"), ara_yer="Ad, alan ya da ilçe ara")
    sayfa(d + "aile.html", "kurumsal.aile", "Federasyon Ailesi", main, sonra=kat)

    # --- şeffaflık ve belgeler
    rows = [satir(f"bl{i+1}", "yayinda", t, f"kayit.html?id=bl{i+1}", [h_ana(t, e(dos), ikon="fa-file-pdf"), h_kat(k), h_say(y, "kb-gizle-m"), h_durum("yayinda"), h_say(yonlendir(120 + i * 37))],
                  {"tur": c, "yil": y, "indirme": 120 + i * 37}, f"{t} {k} {y}") for i, (k, c, t, y, dos) in enumerate(V.BELGELER)]
    tid = "kuBelge"
    kat = kategori_sablonlari(tid, "belge", "Belge Türleri", "Sitedeki süzgeç çipleri", [(a, ["lacivert", "bordo", "petrol", "altin", "yesil", "gri"][i], sum(1 for b in V.BELGELER if b[1] == k), True, []) for i, (k, a) in enumerate(V.BELGE_TUR)], "seffaflik#", "kurumsal.kategori")
    main = sayfa_basi("Şeffaflık ve Belgeler", "Tüzük, faaliyet raporları, mali tablolar, denetim raporları ve genel kurul tutanakları · kaynak kullanım grafiği",
                      kategori_btn(tid) + "\n      " + btn_hedef("kurumsal.kayit", "Belge Yükle", "fa-upload", True, "?yeni=1")) + liste(
        "kuB", "belge", "Belgeler", [("yayinda", "Yayında"), ("taslak", "Taslak"), ("arsiv", "Arşiv")],
        [("tur", "Tür:", [(k, a) for k, a in V.BELGE_TUR], "Bütün Türler"), ("yil", "Yıl:", [("2026", "2026"), ("2025", "2025"), ("2024", "2024")], "Bütün Yıllar")],
        [("Belge", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Yıl", "kb-gizle-m", "yil", "sayi"), ("Durum", ""), ("İndirme", "kb-gizle-t", "indirme", "sayi")],
        rows, diger=diger_menu("Belge"), ara_yer="Belge adı ara")
    sayfa(d + "belgeler.html", "kurumsal.belgeler", "Şeffaflık ve Belgeler", main, sonra=kat)

    # --- temsilcilikler
    rows = [satir(f"tm{i+1}", "yayinda" if i != 10 else "taslak", ad, f"kayit.html?id=tm{i+1}", [h_ana(ad, e(V.KISILER[(i * 5) % 28] + " · temsilci"), ikon="fa-location-dot"), h_kat("Yurt içi" if tur == "yurtici" else "Yurt dışı", yer), h_say(str(sum(1 for d in V.DERNEKLER if d["sehir"] in ad or d["sehir"] == yer)), "kb-gizle-m"), h_durum("yayinda" if i != 10 else "taslak"), h_tarih(V.tarih(i * 5))],
                  {"tur": tur, "dernek": sum(1 for d in V.DERNEKLER if d["sehir"] in ad or d["sehir"] == yer), "guncel": V.tarih(i * 5)}, f"{ad} {yer}") for i, (ad, yer, tur) in enumerate(V.TEMSILCILIK)]
    main = sayfa_basi("Temsilcilikler", "İl ve yurt dışı temsilcilikleri · sitede iletişim sayfası ve gurbet dernekleri bölümünde",
                      btn_hedef("kurumsal.kayit", "Yeni Temsilcilik", "fa-plus", True, "?yeni=1")) + liste(
        "kuT", "temsilcilik", "Temsilcilikler", [("yayinda", "Yayında"), ("taslak", "Taslak")], [("tur", "Bölge:", [("yurtici", "Yurt içi"), ("yurtdisi", "Yurt dışı")], "Bütün Bölgeler")],
        [("Temsilcilik", "kb-ana", "baslik", "metin"), ("Bölge", "kb-gizle-m", "tur", "metin"), ("Dernek", "kb-gizle-m", "dernek", "sayi"), ("Durum", ""), ("Güncelleme", "kb-gizle-m", "guncel", "tarih")],
        rows, diger=diger_menu("Temsilcilik"), ara_yer="Şehir ya da temsilci ara")
    sayfa(d + "temsilcilikler.html", "kurumsal.temsilcilikler", "Temsilcilikler", main)

    genel_kayit(d + "kayit.html", "kurumsal.kayit", "kurumsal", "Kayıt Düzenle", "Kurumsal kayıt", ("kurumsal.sayfalar", "Kurumsal Sayfalara Dön"),
                [("belge", "Belge"), ("aile", "Federasyon ailesi"), ("kol", "Kol kaydı"), ("temsilcilik", "Temsilcilik")], "Kayıt türü",
                baslik="2025 Yılı Faaliyet Raporu", spot="Federasyonun 2025 yılı faaliyetleri, burs ve dayanışma sonuçları.",
                ek_detay=sec_blok("Dosya", "fa-file-arrow-up", f'<div class="kb-yukle">{ico("fa-cloud-arrow-up")}<b>PDF ya da ZIP dosyasını sürükleyin ya da seçin</b><span>En fazla 25 MB · sitede indirme bağlantısı olarak görünür</span><span class="kg-acts"><button type="button" class="btn btn-acc btn-sm" data-gorsel-yukle>{ico("fa-upload")}Bilgisayardan Yükle</button></span></div>'),
                site="seffaflik.html", slug_on="belgeler/")

# =====================================================================  DERNEKLER VE İLÇELER
def dernekler():
    d = "moduller/dernekler/"
    rows = []
    for x in V.DERNEKLER:
        rows.append(satir(x["id"], x["durum"], x["ad"], f"duzenle.html?id={x['id']}",
                          [h_ana(x["ad"], f'{e(x["sehir"])} · Başkan {e(x["baskan"])}', gorsel=x["gorsel"]), h_kat(x["tur_ad"]), h_metin(e(x["ilce"])),
                           h_durum(x["durum"]), h_say(yonlendir(x["uye"]), "kb-gizle-m"), h_say(str(x["etkinlik"])), h_tarih(x["guncel"], "kb-gizle-t")],
                          {"tur": x["tur"], "ilce": x["ilce"], "sehir": x["sehir"], "uye": x["uye"], "etkinlik": x["etkinlik"], "guncel": x["guncel"]},
                          f'{x["ad"]} {x["ilce"]} {x["sehir"]} {x["tur_ad"]} {x["baskan"]}'))
    tid = "drTurler"
    kat = kategori_sablonlari(tid, "dernek", "Dernek Türleri", "Sitedeki dernek türleri sayfası ve dizin süzgeci",
                              [(V.DTUR[k], V.DTUR_RENK[k], sum(1 for x in V.DERNEKLER if x["tur"] == k), True,
                                {"ilce": [("İlçe merkezi", 4, True), ("Belde", 2, True)], "koy": [("Köy", 4, True), ("Mahalle", 2, True)], "kultur": [("Müzik ve horon", 2, True), ("El sanatları", 2, True)],
                                 "meslek": [("Sağlık", 1, True), ("İş dünyası", 2, True), ("Mühendislik", 1, False)], "gurbet": [("Avrupa", 4, True), ("Diğer ülkeler", 0, False)]}[k]) for k in V.DTUR], "dernek-turleri#", "dernekler.kategori")
    toplu = STANDART_TOPLU[:0] + [("aktif", "Aktifleştir", "fa-circle-check", "Aktif", "ok"), ("pasif", "Pasife Al", "fa-circle-pause", "Pasif", "off"), ("onay-bekliyor", "Onaya Gönder", "fa-hourglass-half", "Onay Bekliyor", "wait")]
    ekler = f'<button type="button" data-durum-icin="aktif pasif onay-bekliyor" data-bildir="Dernek yetkilisine profil güncelleme bağlantısı gönderildi">{ico("fa-paper-plane")}Yetkiliye Güncelleme İste</button>'
    dm = diger_menu("Dernek", ("aktif", "pasif", "onay-bekliyor"), ekler).replace('data-durum-icin="taslak arsiv zamanli"', 'data-durum-icin="pasif onay-bekliyor"').replace('data-durum-icin="yayinda" data-bildir="Dernek taslağa', 'data-durum-icin="aktif" data-bildir="Dernek taslağa').replace('data-durum-icin="yayinda taslak" data-bildir="Dernek arşive', 'data-durum-icin="aktif" data-bildir="Dernek arşive').replace('data-durum-icin="yayinda" data-kopyala', 'data-durum-icin="aktif" data-kopyala')
    main = sayfa_basi("Dernekler", f"{len(V.DERNEKLER)} üye dernek · 18 ilçe · 5 tür · dizin, harita, ilçe sayfası ve dernek detayı buradan beslenir",
                      kategori_btn(tid) + "\n      " + btn_hedef("dernekler.istatistik", "İstatistikler", "fa-chart-column") + "\n      " + btn_hedef("dernekler.ilceler", "18 İlçe", "fa-map") + "\n      " + btn_hedef("dernekler.duzenle", "Yeni Dernek", "fa-plus", True, "?yeni=1", "super gyy")) + liste(
        "dr", "dernek", "Dernek listesi", [("aktif", "Aktif"), ("onay-bekliyor", "Onay Bekliyor"), ("pasif", "Pasif")],
        [("tur", "Tür:", [(k, a, sum(1 for x in V.DERNEKLER if x["tur"] == k)) for k, a in V.DTUR.items()], "Bütün Türler"), ilce_suz(),
         ("sehir", "Şehir:", sorted({(x["sehir"], x["sehir"]) for x in V.DERNEKLER}), "Bütün Şehirler")],
        [("Dernek", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("İlçe", "kb-gizle-m", "ilce", "metin"), ("Durum", ""), ("Üye", "kb-gizle-m", "uye", "sayi"), ("Etkinlik", "kb-gizle-t", "etkinlik", "sayi"), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, toplu=toplu, diger=dm, ara_yer="Dernek, ilçe, şehir ya da başkan ara", cop_not="Dernek dizinden ve haritadan kalkar, Çöp sekmesine taşınır")
    sayfa(d + "index.html", "dernekler.liste", "Dernekler", main, sonra=kat)

    x = V.DERNEKLER[0]
    detay = "\n".join([
        sec_blok("Dernek Kimliği", "fa-landmark-flag", izgara(
            girdi("fBaslik", "baslik", x["ad"], "60|80", buyuk=True, zorunlu="Dernek adı zorunlu.", etiket="Dernek Adı", hata="Dernek adı zorunlu."),
            metin_alani("fSpot", "spot", "Maçka'nın gurbetteki hemşehrilerini 1990'lardan bu yana buluşturan ilçe derneği.", "160|200", 2, "Kısa Tanıtım", "Dizin kartında ve harita listesinde"))),
        sec_blok("Eşleme", "fa-diagram-project", izgara(
            frow("Dernek Türü", secim(None, "Tür", [(k, a) for k, a in V.DTUR.items()], bos="Tür seçin", alan="tur", deger=x["tur"])),
            frow("Memleket (Bağlı Olduğu İlçe)", secim(None, "İlçe", ILCE_SEC, bos="İlçe seçin", alan="ilce", deger=x["ilce"]), ipucu="İlçe haritasında ve ilçe detay sayfasında listelenir."),
            frow("Faaliyet Şehri", secim(None, "Şehir", sorted({(y["sehir"], y["sehir"]) for y in V.DERNEKLER}), bos="Şehir seçin", alan="sehir", deger=x["sehir"])),
            girdi("fKurulus", "kurulus", "[Yıl]", etiket="Kuruluş Yılı"),
            girdi("fKutuk", "kutuk", "", etiket="Dernek Kütük No", yer="34-000-000"),
            girdi("fDelege", "delege", "3", etiket="Genel Kurul Delege Sayısı"),
            girdi("fFedUye", "federasyon-uyelik", "2009", etiket="Federasyon Üyeliği (yıl)", ipucu="Dernek detayındaki künyede “Federasyon üyeliği”"),
            girdi("fAlan", "faaliyet-alanlari", "Burs · Yayla şenliği · Cenaze dayanışması", etiket="Faaliyet Alanları", ipucu="Dernek detayındaki “Faaliyet alanları” etiketleri; nokta ile ayırın"), iki=True), "Dizin süzgeci, harita ve ilçe sayfasına bağlanır"),
        sec_blok("Tanıtım Metni", "fa-align-left", editor("Tanıtım", "<p>Maçkalılar Derneği, Maçka'nın köy ve mahallelerinden gurbete göç eden aileleri bir araya getirir. Yayla şenlikleri, burs ve cenaze-düğün dayanışması başlıca çalışmalarıdır.</p>")),
        sec_blok("Yetkililer", "fa-user-tie", madde_listesi("Yetkili", "Ad Soyad", "Görev", [(x["baskan"], "Başkan"), (V.KISILER[5], "Başkan Yardımcısı"), (V.KISILER[6], "Sekreter"), (V.KISILER[7], "Sayman")]), "Dernek detayındaki kısa yönetim listesi"),
        sec_blok("Üye ve Faaliyet Verisi", "fa-chart-simple", izgara(
            girdi("fUye", "uye", str(x["uye"]), etiket="Kayıtlı Üye", ipucu="Dernek sorumlusu yılda bir günceller"),
            girdi("fEtk", "etkinlik-sayi", str(x["etkinlik"]), etiket="Yıllık Etkinlik"),
            girdi("fBurs", "burs", "12", etiket="Burslu Öğrenci"),
            girdi("fGonullu", "gonullu", "38", etiket="Gönüllü"), iki=True)),
        sec_blok("İletişim ve Sosyal", "fa-address-book", izgara(
            girdi("fEposta", "eposta", "iletisim@mackalilar.org", etiket="E-posta", tip="email", zorunlu="E-posta zorunlu.", hata="Geçerli bir e-posta yazın."),
            girdi("fTel", "tel", "0212 000 00 00", etiket="Telefon", tip="tel"),
            girdi("fWeb", "web", "https://mackalilar.org", etiket="Web Sitesi", ipucu="Detayda tıklanabilir çip"),
            metin_alani("fAdres", "adres", "[Adres], Bakırköy / İstanbul", None, 2, "Adres"),
            frow("Sosyal Bağlantılar", cip_girdi(["facebook.com/mackalilar", "instagram.com/mackalilar"])), iki=True)),
    ])
    gor = gorsel_alan("dernekler.kapak", "Kapak Görseli", x["gorsel"]) + gorsel_alan("dernekler.logo", "Logo", "rock", "web.kart", "Logo · 1:1") + sec_blok(
        "Galeri", "fa-images", f'<div class="kb-yukle">{ico("fa-cloud-arrow-up")}<b>Fotoğrafları sürükleyin ya da seçin</b><span>Dernek detayındaki galeri · en fazla 24 fotoğraf</span><span class="kg-acts"><button type="button" class="btn btn-acc btn-sm" data-gorsel-yukle>{ico("fa-upload")}Yükle</button><button type="button" class="btn btn-ghost btn-sm" data-medya-sec>{ico("fa-photo-film")}Havuzdan Seç</button></span></div>')
    bag = sec_blok("Bu Derneğe Bağlı İçerikler", "fa-link", f'<div class="act-list">' + "".join(
        f'<a class="act-row" data-hedef="{h}" href="#icerik"><span class="act-ico">{ico(i)}</span><span class="act-info"><b>{e(b)}</b><span>{e(a)}</span></span><span class="act-val">{n}</span></a>'
        for h, i, b, a, n in [("faaliyet.etkinlikler", "fa-calendar-days", "Etkinlikler", "Takvimde dernek rengiyle", 3), ("faaliyet.haberler", "fa-newspaper", "Haberler", "Dernekten haberler", 2),
                              ("medya.galeri", "fa-photo-film", "Albüm ve videolar", "Multimedya", 4), ("basvuru.basvurular", "fa-file-signature", "Katılım başvurusu", "Onaylandı · 2019", 1)]) + "</div>",
        "Kayıt açıkken diğer modüllerden seçilir")
    seo = serp("dernekler/", slug(x["ad"]), x["ad"] + " | Trabzonlular Federasyonu", "Maçkalılar Derneği: yönetim, etkinlikler, iletişim bilgileri ve galeri.")
    yan = yayin_karti("aktif", [("Dizin adresi", "/dernekler/" + slug(x["ad"])), ("Son güncelleme", x["guncel"]), ("Dernek sorumlusu", "Fatma Uzun")],
                      [("Haritada Göster", "İlçe haritasındaki otomatik listede", True), ("Katılım Onaylı", "Genel kurulda delege hakkı", True)], zaman=False, durumlar=("aktif", "onay-bekliyor", "pasif"), baslik="Durum") + "  </aside>\n"
    duzen(d + "duzenle.html", "dernekler.duzenle", "Dernek Düzenle", f"{e(x['tur_ad'])} · {e(x['ilce'])} · {e(x['sehir'])} · aktif · son güncelleme {x['guncel']}", "drForm", "dernekler.dernek",
          [("pDetay", "Profil", "fa-landmark-flag", detay), ("pGorsel", "Görsel ve Galeri", "fa-images", gor), ("pBag", "Bağlı İçerik", "fa-link", bag), ("pSeo", "SEO", "fa-magnifying-glass-chart", seo)],
          yan, "Dernek", ("dernekler.liste", "Derneklere Dön"), "dernek-detay.html", "Yeni Dernek")

    # --- ilçeler
    rows = []
    for i, il in enumerate(V.ILCE):
        dn = sum(1 for x in V.DERNEKLER if x["ilce"] == il)
        yy = sum(1 for y in V.YAYLALAR if y[1] == il)
        et = sum(1 for y in V.ETKINLIKLER if y["ilce"] == il)
        rows.append(satir(f"il{i+1}", "yayinda", il, f"ilce.html?id={slug(il)}",
                          [h_ana(il, f"{SITE}/ilceler/{slug(il)}", gorsel=V.GORSEL[i % 14]), h_say(str(dn), "kb-gizle-m"), h_say(str(yy), "kb-gizle-m"), h_say(str(et), "kb-gizle-t"), h_durum("yayinda"), h_tarih(V.tarih(i * 2), "kb-gizle-t")],
                          {"dernek": dn, "yayla": yy, "etkinlik": et, "guncel": V.tarih(i * 2)}, il, sil=False))
    main = sayfa_basi("18 İlçe", "İlçe sayfaları · ilçe haritası, ilçelerimiz ve ilçe detayı · dernek, yayla ve etkinlik eşlemesi otomatik",
                      btn_hedef("dernekler.liste", "Dernekler", "fa-landmark-flag")) + liste(
        "il", "ilçe", "İlçeler", [("yayinda", "Yayında"), ("taslak", "Taslak")], [],
        [("İlçe", "kb-ana", "baslik", "metin"), ("Dernek", "kb-gizle-m", "dernek", "sayi"), ("Yayla", "kb-gizle-m", "yayla", "sayi"), ("Etkinlik", "kb-gizle-t", "etkinlik", "sayi"), ("Durum", ""), ("Güncelleme", "kb-gizle-t", "guncel", "tarih")],
        rows, toplu=STANDART_TOPLU[:2], diger=diger_menu("İlçe"), ara_yer="İlçe ara", cop=False, sayfa_boy=25)
    sayfa(d + "ilceler.html", "dernekler.ilceler", "18 İlçe", main)
    detay = "\n".join([
        sec_blok("İlçe", "fa-map", izgara(
            girdi("fBaslik", "baslik", "Çaykara", "30|40", buyuk=True, zorunlu="İlçe adı zorunlu.", etiket="İlçe Adı", hata="İlçe adı zorunlu."),
            metin_alani("fSpot", "spot", "Uzungöl'ün ve Sultan Murat Yaylası'nın ilçesi; gurbette en kalabalık hemşehri topluluklarından biri.", "160|200", 2, "Kısa Tanıtım", "İlçe kartında ve harita panelinde"))),
        sec_blok("Sayılarla İlçe", "fa-hashtag", izgara(girdi("fNufus", "nufus", "[00.000]", etiket="Nüfus"), girdi("fKoy", "koy", "[00]", etiket="Köy / Mahalle"), girdi("fRakim", "rakim", "[000] m", etiket="Merkez Rakımı"), girdi("fUzaklik", "uzaklik", "[00] km", etiket="Trabzon'a Uzaklık"), iki=True)),
        sec_blok("Tanıtım Metni", "fa-align-left", editor("İlçe metni", "<p>Çaykara, Solaklı vadisi boyunca uzanan köyleri, Uzungöl ve yaylalarıyla bilinir.</p>")),
        sec_blok("Öne Çıkanlar", "fa-star", madde_listesi("Öne çıkan", "Başlık", "Kısa not", [("Uzungöl", "Göl kıyısında yayla yerleşimi"), ("Sultan Murat Yaylası", "Geniş otlaklar ve şenlik"), ("Solaklı Vadisi", "Doğa yürüyüşü")])),
        sec_blok("Otomatik Eşleme", "fa-diagram-project", bant("bilgi", "Bu ilçeye bağlı <b>dernekler</b>, <b>yaylalar</b>, <b>etkinlikler</b> ve <b>haberler</b> kendi kayıtlarındaki “İlçe” alanından otomatik listelenir; buradan ayrıca seçilmez.") +
                 '<div class="act-list">' + "".join(f'<a class="act-row" data-hedef="{h}" data-hedef-ek="?suz-ilce=Çaykara" href="#icerik"><span class="act-ico">{ico(i)}</span><span class="act-info"><b>{b}</b><span>Çaykara süzgeciyle aç</span></span><span class="act-val">{n}</span></a>' for h, i, b, n in [("dernekler.liste", "fa-landmark-flag", "Dernekler", sum(1 for x in V.DERNEKLER if x["ilce"] == "Çaykara")), ("kultur.yaylalar", "fa-mountain-sun", "Yaylalar", 2), ("faaliyet.etkinlikler", "fa-calendar-days", "Etkinlikler", sum(1 for x in V.ETKINLIKLER if x["ilce"] == "Çaykara"))]) + "</div>"),
    ])
    duzen(d + "ilce.html", "dernekler.ilce", "İlçe Düzenle", "Çaykara · " + SITE + "/ilceler/caykara · yayında", "ilForm", "dernekler.ilce",
          [("pDetay", "Detay", "fa-map", detay), ("pGorsel", "Görsel", "fa-image", gorsel_alan("dernekler.kapak", "İlçe Görseli", "lake")), ("pSeo", "SEO", "fa-magnifying-glass-chart", serp("ilceler/", "caykara", "Çaykara | Trabzonlular Federasyonu", "Çaykara ilçesi: dernekler, yaylalar, etkinlikler ve sayılarla ilçe."))],
          yayin_karti("yayinda", [("Adres", "/ilceler/caykara"), ("Haritadaki bölge", "Çaykara (sabit)")], [("Haritada Etkin", "İlçe haritasında tıklanabilir", True)], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n",
          "İlçe", ("dernekler.ilceler", "İlçelere Dön"), "ilce-detay.html")

# =====================================================================  DERNEK İSTATİSTİKLERİ (üye dernekler)
def dernek_istatistik():
    d = "moduller/dernekler/"
    D = [x for x in V.DERNEKLER]
    top_uye = sum(x["uye"] for x in D)
    top_etk = sum(x["etkinlik"] for x in D)
    ort_kat = round(sum(x["katilim"] for x in D) / len(D))
    ort_buy = round(sum(x["buyume"] * x["uye"] for x in D) / top_uye, 1)
    RENK = ["bordo", "lacivert", "petrol", "altin", "yesil", "mor", "turuncu", "gri", "pembe"]

    def dag(satirlar, mx=None, birim=""):
        mx = mx or max(n for _, n, *_ in satirlar) or 1
        h = []
        for i, s in enumerate(satirlar):
            ad, n = s[0], s[1]
            ek = s[2] if len(s) > 2 else ""
            h.append(f'<div class="dg-satir kat-{RENK[i % len(RENK)]}"><span class="dg-ad" title="{e(ad)}">{e(ad)}</span><progress max="{mx}" value="{n}">{n}</progress><span class="dg-say">{e(ek or yonlendir(n) + birim)}</span></div>')
        return '<div class="dagilim">' + "".join(h) + "</div>"

    def kart(baslik, ikon, govde, not_="", link=None):
        lk = f'<a class="pc-link" data-hedef="{link[0]}" href="#icerik">{e(link[1])}{ico("fa-arrow-right")}</a>' if link else ""
        nt = f'<div class="dg-not">{not_}</div>' if not_ else ""
        return f'<section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico(ikon)}{e(baslik)}</h2>{lk}</div><div class="pc-body">{govde}{nt}</div></section>'

    # ilçe
    il = {}
    for x in D:
        a = il.setdefault(x["ilce"], [0, 0])
        a[0] += 1; a[1] += x["uye"]
    il_s = sorted(il.items(), key=lambda kv: (-kv[1][1]))
    ilce_dag = dag([(k, v[1], f"{yonlendir(v[1])} · {v[0]} dernek") for k, v in il_s])
    bos_ilce = [i for i in V.ILCE if i not in il]
    # şehir
    sh = {}
    for x in D:
        a = sh.setdefault(x["sehir"], [0, 0]); a[0] += 1; a[1] += x["uye"]
    sh_s = sorted(sh.items(), key=lambda kv: -kv[1][0])
    sehir_dag = dag([(k, v[0], f"{v[0]} dernek · {yonlendir(v[1])} üye") for k, v in sh_s])
    yurtdisi = sum(v[0] for k, v in sh.items() if k in ("Berlin", "Rotterdam", "Brüksel", "Viyana"))
    # tür
    tu = {}
    for x in D:
        a = tu.setdefault(x["tur"], [0, 0, 0]); a[0] += 1; a[1] += x["uye"]; a[2] += x["etkinlik"]
    tur_dag = dag([(V.DTUR[k], v[1], f"{v[0]} dernek · {yonlendir(v[1])} üye") for k, v in sorted(tu.items(), key=lambda kv: -kv[1][1])])
    tur_etk = dag([(V.DTUR[k], round(v[2] / v[0], 1), f"{round(v[2] / v[0], 1):.1f}".replace(".", ",") + " / dernek") for k, v in sorted(tu.items(), key=lambda kv: -kv[1][2] / kv[1][0])])
    # kuruluş yılı (on yıllar)
    oy = {}
    for x in D:
        k = f"{x['kurulus'] // 10 * 10}'ler"
        oy[k] = oy.get(k, 0) + 1
    oy_s = sorted(oy.items())
    yil_dag = dag([(k, n, f"{n} dernek") for k, n in oy_s])
    ort_yas = round(sum(2026 - x["kurulus"] for x in D) / len(D))
    en_eski = min(D, key=lambda x: x["kurulus"])
    # büyüme / üye büyüklüğü
    BOY = [("1–250 üye", lambda u: u <= 250), ("251–500", lambda u: 250 < u <= 500), ("501–1.000", lambda u: 500 < u <= 1000), ("1.000+", lambda u: u > 1000)]
    boy_dag = dag([(a, sum(1 for x in D if f(x["uye"])), f"{sum(1 for x in D if f(x['uye']))} dernek") for a, f in BOY])
    buy_s = sorted(D, key=lambda x: -x["buyume"])
    buy_dag = dag([(x["ad"], max(x["buyume"], 0), ("+" if x["buyume"] >= 0 else "") + f"%{x['buyume']}") for x in buy_s[:6]], mx=max(buy_s[0]["buyume"], 1))
    # huni
    h0 = V.HUNI[0][1]
    huni = dag([(a, n, f"{n} · %{round(n * 100 / h0)}") for a, n in V.HUNI], mx=h0)
    # ilçe × tür matrisi
    turler = list(V.DTUR.keys())
    mat_th = "".join(f'<th class="say">{e(V.DTUR[t_])}</th>' for t_ in turler)
    mat_tr = []
    for i_ in V.ILCE:
        hs = [sum(1 for x in D if x["ilce"] == i_ and x["tur"] == t_) for t_ in turler]
        top = sum(hs)
        mat_tr.append(f'<tr><td><b>{e(i_)}</b></td>' + "".join(f'<td class="say{" muted" if n == 0 else ""}">{n if n else "—"}</td>' for n in hs) + f'<td class="say"><b>{top}</b></td></tr>')
    mat_tr.append('<tr><td><b>Toplam</b></td>' + "".join(f'<td class="say"><b>{sum(1 for x in D if x["tur"] == t_)}</b></td>' for t_ in turler) + f'<td class="say"><b>{len(D)}</b></td></tr>')
    matris = f'<div class="ptable-wrap"><table class="ptable kb-istat-tablo"><thead><tr><th>İlçe</th>{mat_th}<th class="say">Toplam</th></tr></thead><tbody>{"".join(mat_tr)}</tbody></table></div>'

    # karşılaştırma listesi
    rows = []
    for x in D:
        oran = f"{x['etkinlik'] * 1000 / x['uye']:.1f}".replace(".", ",")
        rows.append(satir(x["id"], x["durum"], x["ad"], f"duzenle.html?id={x['id']}",
                          [h_ana(x["ad"], f'{e(x["ilce"])} · {e(x["sehir"])} · {x["kurulus"]}', ava=bas_harf(x["ad"])), h_kat(x["tur_ad"]),
                           h_say(yonlendir(x["uye"]), ""), h_metin(pstat("ok" if x["buyume"] >= 10 else ("wait" if x["buyume"] >= 0 else "hata"), (f"+%{x['buyume']}" if x["buyume"] >= 0 else f"−%{-x['buyume']}")), ""),
                           h_say(str(x["etkinlik"]), "kb-gizle-m"), h_say(f"%{x['katilim']}", "kb-gizle-m"), h_say(str(x["gonullu"]), "kb-gizle-t"),
                           h_say(f"%{x['genc']}", "kb-gizle-t"), h_tarih(x["son_etkinlik"], "kb-gizle-t")],
                          {"tur": x["tur"], "ilce": x["ilce"], "sehir": x["sehir"], "uye": x["uye"], "buyume": x["buyume"], "etkinlik": x["etkinlik"], "katilim": x["katilim"],
                           "gonullu": x["gonullu"], "burs": x["burs"], "genc": x["genc"], "kurulus": x["kurulus"], "son": x["son_etkinlik"]},
                          f'{x["ad"]} {x["ilce"]} {x["sehir"]} {x["tur_ad"]}', sil=False))
    karsilastir = liste(
        "di", "dernek", "Dernek karşılaştırma tablosu", [("aktif", "Aktif"), ("onay-bekliyor", "Onay Bekliyor"), ("pasif", "Pasif")],
        [("tur", "Tür:", [(k, a, sum(1 for x in D if x["tur"] == k)) for k, a in V.DTUR.items()], "Bütün Türler"), ilce_suz(),
         ("sehir", "Şehir:", sorted({(x["sehir"], x["sehir"]) for x in D}), "Bütün Şehirler")],
        [("Dernek", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Üye", "", "uye", "sayi"), ("Büyüme", "", "buyume", "sayi"),
         ("Etkinlik", "kb-gizle-m", "etkinlik", "sayi"), ("Katılım", "kb-gizle-m", "katilim", "sayi"), ("Gönüllü", "kb-gizle-t", "gonullu", "sayi"),
         ("Genç (%)", "kb-gizle-t", "genc", "sayi"), ("Son Etkinlik", "kb-gizle-t", "son", "tarih")],
        rows, toplu=[], diger=diger_menu("Dernek", ("aktif", "pasif", "onay-bekliyor")), ara_yer="Dernek, ilçe ya da şehir ara", cop=False)

    U, U0 = V.UYE_SERI, V.UYE_SERI_ONCE
    main = sayfa_basi("Dernek İstatistikleri", f"{len(D)} üye dernek · son 12 ay · veriler dernek sorumlularının yıllık bildirimi ve panel kayıtlarından",
                      btn_hedef("dernekler.liste", "Dernekler", "fa-landmark-flag") + "\n      " + btn_hedef("raporlar.liste", "Sistem Raporu", "fa-file-contract", roller="super gyy analist")) + f"""
  <div class="kpi-grid">
    <div class="kpi-card ok"><div class="kpi-ico">{ico("fa-landmark-flag")}</div><div><div class="kpi-num">{len(D)}</div><div class="kpi-lbl">Üye dernek</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}{len(il)}/18 ilçede · {len(sh)} şehirde</div></div></div>
    <div class="kpi-card info"><div class="kpi-ico">{ico("fa-people-group")}</div><div><div class="kpi-num">{yonlendir(top_uye)}</div><div class="kpi-lbl">Kayıtlı hemşehri</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}+%{str(ort_buy).replace(".", ",")} yıllık büyüme</div></div></div>
    <div class="kpi-card"><div class="kpi-ico">{ico("fa-calendar-check")}</div><div><div class="kpi-num">{top_etk}</div><div class="kpi-lbl">Yıllık dernek etkinliği</div><div class="kpi-delta flat">{ico("fa-chart-simple")}dernek başına {str(round(top_etk / len(D), 1)).replace(".", ",")}</div></div></div>
    <div class="kpi-card warm"><div class="kpi-ico">{ico("fa-user-check")}</div><div><div class="kpi-num">%{ort_kat}</div><div class="kpi-lbl">Ortalama etkinlik katılımı</div><div class="kpi-delta flat">{ico("fa-hand-holding-heart")}{sum(x["gonullu"] for x in D)} gönüllü · {sum(x["burs"] for x in D)} burslu</div></div></div>
  </div>

  <div class="dash-2">
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-chart-line")}Toplam Üye · Son 12 Ay</h2></div>
      <div class="pc-body"><div class="kb-cizgi" data-ad="2026" data-karsi-ad="2025" data-degerler="{",".join(map(str, U))}" data-karsi="{",".join(map(str, U0))}" data-etiketler="{",".join(V.AYLAR12)}" data-birim="üye"></div>
      <div class="dg-not"><span>Kasım: <b>{yonlendir(U[-1])}</b></span><span>Geçen yıl aynı ay: <b>{yonlendir(U0[-1])}</b></span></div></div></section>
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-calendar-days")}Dernek Etkinlikleri · Aylık</h2><a class="pc-link" data-hedef="faaliyet.etkinlikler" href="#icerik">Takvim{ico("fa-arrow-right")}</a></div>
      <div class="pc-body"><div class="kb-cizgi" data-ad="2026" data-karsi-ad="2025" data-degerler="{",".join(map(str, V.ETK_SERI))}" data-karsi="{",".join(map(str, V.ETK_SERI_ONCE))}" data-etiketler="{",".join(V.AYLAR12)}" data-birim="etkinlik"></div>
      <div class="dg-not"><span>Zirve: <b>Temmuz · {max(V.ETK_SERI)}</b></span><span>Yayla şenlikleri dönemi</span></div></div></section>
  </div>

  <div class="dash-2">
    {kart("İlçeye Göre Üye", "fa-map-location-dot", ilce_dag, f"<span>Derneği olan ilçe: <b>{len(il)}/18</b></span><span>Derneği olmayan: <b>{e(', '.join(bos_ilce[:5]))}{'…' if len(bos_ilce) > 5 else ''}</b></span>", ("dernekler.ilceler", "18 İlçe"))}
    {kart("Faaliyet Şehrine Göre", "fa-city", sehir_dag, f"<span>Yurt içi: <b>{len(D) - yurtdisi}</b></span><span>Yurt dışı: <b>{yurtdisi}</b></span>")}
  </div>

  <div class="dash-2">
    {kart("Türe Göre Üye", "fa-sitemap", tur_dag, f"<span>En kalabalık tür: <b>{e(V.DTUR[max(tu, key=lambda k: tu[k][1])])}</b></span><span>{len(tu)} tür</span>")}
    {kart("Türe Göre Etkinlik Yoğunluğu", "fa-bolt", tur_etk, "<span>Dernek başına yıllık etkinlik</span><span>Son 12 ay</span>")}
  </div>

  <div class="dash-2">
    {kart("Kuruluş Yılına Göre", "fa-clock-rotate-left", yil_dag, f"<span>Ortalama yaş: <b>{ort_yas} yıl</b></span><span>En eski: <b>{e(en_eski['ad'])} · {en_eski['kurulus']}</b></span>")}
    {kart("Üye Sayısı Büyüklüğü", "fa-layer-group", boy_dag, f"<span>Ortalama: <b>{yonlendir(round(top_uye / len(D)))} üye</b></span><span>En büyük: <b>{e(max(D, key=lambda x: x['uye'])['ad'])}</b></span>")}
  </div>

  <div class="dash-2">
    {kart("En Hızlı Büyüyen Dernekler", "fa-arrow-trend-up", buy_dag, f"<span>Küçülen dernek: <b>{sum(1 for x in D if x['buyume'] < 0)}</b></span><span>Yıllık üye değişimi</span>")}
    {kart("Federasyona Katılım Hunisi", "fa-filter", huni, f"<span>Başvurudan üyeliğe: <b>%{round(V.HUNI[-1][1] * 100 / h0)}</b></span><span>Ortalama süre: <b>38 gün</b></span>", ("basvuru.basvurular", "Başvurular"))}
  </div>

  <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-table-cells")}İlçe × Dernek Türü</h2><span class="pc-link muted">18 ilçe · {len(turler)} tür</span></div>{matris}</section>

  <div class="pnl-page-head kb-ara-bas"><div><h2 class="pc-title">{ico("fa-scale-balanced")}Dernek Karşılaştırma</h2><div class="ph-sub">Bütün sütunlar sıralanır; süzgeç, arama ve dışa aktarım tabloya uygulanır</div></div></div>
{karsilastir}
"""
    sayfa(d + "istatistik.html", "dernekler.istatistik", "Dernek İstatistikleri", main, js=("bilesen", "form", "alan"))
