"""TF paneli — SİSTEM grubu (çekirdek ekranlar) ve site ↔ panel eşleme tablosu."""
import re
from pathlib import Path
from tf_ortak import *
from tf_liste import *
from tf_form import *
from tf_fed import ILCE_SEC, yonlendir
import tf_veri as V

import os
SITE_OUT = Path(os.environ.get("TF_SITE_OUT", "/home/claude/tf/out"))

# --------------------------------------------------------------- site sayfası → panel ekranı
ESLEME = {
    "anasayfa": ("faaliyet.vitrin", "Ana Sayfa Vitrini + modüllerden otomatik bloklar"), "index": ("sayfalar.liste", "Paket rehberi (yayında değil)"),
    "hakkimizda": ("kurumsal.sayfa", "Kurumsal Sayfalar › Hakkımızda (vizyon, misyon, değerler, tarihçe)"), "genel-baskan": ("kurumsal.sayfa", "Kurumsal Sayfalar › Genel Başkan Mesajı + Kurullar › İsmail Turgut Öksüz"),
    "kurullar": ("kurumsal.yonetim", "Başkanlık ve Kurullar"), "komisyonlar": ("kurumsal.komisyonlar", "Komisyonlar + başvurular"), "federasyon-ailesi": ("kurumsal.aile", "Federasyon Ailesi"),
    "seffaflik": ("kurumsal.belgeler", "Şeffaflık ve Belgeler"), "kadin-kollari": ("kurumsal.kollar", "Kollar › Kadın"), "kadin-yonetim": ("kurumsal.kollar", "Kollar › Kadın › Yönetim"),
    "kadin-haberler": ("kurumsal.kollar", "Kollar › Kadın › Haber"), "kadin-haber-detay": ("faaliyet.icerik", "Haber düzenle"), "kadin-katil": ("basvuru.basvurular", "Başvurular › Gönüllü"),
    "genclik-kollari": ("kurumsal.kollar", "Kollar › Gençlik"), "genclik-yonetim": ("kurumsal.kollar", "Kollar › Gençlik › Yönetim"), "genclik-haberler": ("kurumsal.kollar", "Kollar › Gençlik › Haber"),
    "genclik-haber-detay": ("faaliyet.icerik", "Haber düzenle"), "genclik-katil": ("basvuru.basvurular", "Başvurular › Gönüllü"),
    "dernekler": ("dernekler.liste", "Dernekler"), "dernek-detay": ("dernekler.duzenle", "Dernek Düzenle"), "dernek-turleri": ("dernekler.liste", "Dernekler › Kategoriler (türler)"),
    "gurbet-dernekleri": ("dernekler.liste", "Dernekler › Tür: Gurbet + Temsilcilikler"), "ilce-haritasi": ("dernekler.ilceler", "18 İlçe + dernek ilçe eşlemesi"),
    "ilceler": ("dernekler.ilceler", "18 İlçe"), "ilce-detay": ("dernekler.ilce", "İlçe Düzenle"), "katilim": ("kurumsal.sayfa", "Kurumsal Sayfalar › Federasyona Katılım"),
    "katilim-sartlar": ("kurumsal.sayfa", "Kurumsal Sayfalar › Federasyona Katılım"), "katilim-sss": ("kurumsal.sayfa", "Kurumsal Sayfalar › Federasyona Katılım (SSS)"),
    "uyelik": ("basvuru.basvurular", "Başvurular › Dernek katılımı"), "katilim-sorgula": ("basvuru.basvurular", "Başvurular (durum sorgusu buradan okur)"),
    "etkinlikler": ("faaliyet.etkinlikler", "Etkinlikler ve Takvim"), "etkinlik-detay": ("faaliyet.etkinlik", "Etkinlik Düzenle"), "tanitim-gunleri": ("faaliyet.etkinlikler", "Etkinlikler › Kültür › Tanıtım Günleri"),
    "yayla-senlikleri": ("kultur.yaylalar", "Yaylalar › Yayla şenliği"), "anma-vefa-geceleri": ("faaliyet.etkinlikler", "Etkinlikler › Anma ve Vefa"), "projeler": ("faaliyet.projeler", "Projeler ve Kampanyalar"),
    "proje-detay": ("faaliyet.kayit", "Kayıt Düzenle"), "burs": ("kurumsal.sayfa", "Kurumsal Sayfalar › Burs + Başvurular › Burs"), "sosyal-destek": ("kurumsal.sayfa", "Kurumsal Sayfalar › Sosyal Destek"),
    "bagis": ("faaliyet.projeler", "Projeler › Bağış kampanyası"), "kampanya-detay": ("faaliyet.kayit", "Kayıt Düzenle"), "acil-dayanisma": ("faaliyet.projeler", "Projeler › Acil dayanışma fonu"),
    "taziye": ("faaliyet.dayanisma", "Taziye ve Mutlu Günler"), "vefat-detay": ("faaliyet.kayit", "Kayıt Düzenle"), "mutlu-gunler": ("faaliyet.dayanisma", "Taziye ve Mutlu Günler › Mutlu Günler"),
    "gonullu": ("basvuru.basvurular", "Başvurular › Gönüllü"), "tf-kart": ("kurumsal.sayfa", "Kurumsal Sayfalar › TF Kart"), "tf-kart-isbirlikleri": ("kariyer.tfkart", "TF Kart İşletmeleri"),
    "tf-kart-isletme": ("kariyer.kayit", "Kariyer Kaydı Düzenle"), "tf-kart-isyeri-basvuru": ("basvuru.basvurular", "Başvurular › TF Kart işyeri"),
    "ilanlar": ("kariyer.ilanlar", "İş ve Staj İlanları"), "ilan-detay": ("kariyer.kayit", "Kariyer Kaydı Düzenle"), "ilan-ver": ("basvuru.basvurular", "Başvurular › İş ilanı"),
    "profesyoneller": ("kariyer.profesyoneller", "Profesyoneller Rehberi"), "memleket-urunleri": ("kariyer.urunler", "Memleket Ürünleri"),
    "trabzon-hakkinda": ("kultur.miras", "Kültürel Miras ve Tarih › Tarih + Kurumsal Sayfalar"), "yaylalar": ("kultur.yaylalar", "Yaylalar"), "kulturel-miras": ("kultur.miras", "Kültürel Miras ve Tarih"),
    "mutfak": ("kultur.mutfak", "Trabzon Mutfağı (tarif → Dada Gastro)"), "buyuklerimiz": ("kultur.buyuklerimiz", "Büyüklerimiz"), "kisi-detay": ("kultur.kayit", "Kültür Kaydı Düzenle"),
    "sozluk": ("kultur.sozluk", "Trabzon Ağzı Sözlüğü"), "spor": ("medya.trabzonspor", "Trabzonspor Haberleri + Başvurular (TS Club)"), "ts-haberler": ("medya.trabzonspor", "Trabzonspor Haberleri"),
    "ts-haber-detay": ("faaliyet.icerik", "Haber düzenle (tür: Trabzonspor)"), "haberler": ("faaliyet.haberler", "Haberler ve Gündem"), "haber-detay": ("faaliyet.icerik", "Haber ve Duyuru Düzenle"),
    "duyurular": ("faaliyet.duyurular", "Duyurular"), "multimedya": ("medya.galeri", "Foto, Video ve Belge"), "album-detay": ("medya.duzenle", "Medya Düzenle"),
    "video-detay": ("medya.duzenle", "Medya Düzenle"), "podcast-detay": ("medya.duzenle", "Medya Düzenle"), "basin-odasi": ("medya.basin", "Basın Odası"),
    "e-bulten": ("basvuru.bulten", "E-Bülten Aboneleri"), "iletisim": ("basvuru.mesajlar", "Gelen Mesajlar + Site Ayarları › İletişim"), "yasal": ("yasal-metinler.liste", "Yasal Metinler"),
    "kvkk": ("yasal-metinler.duzenle", "Yasal Metinler › KVKK"), "404": ("sayfalar.duzenle", "Sistem sayfası"), "bakim": ("site-ayarlari.ayarlar", "Site Ayarları › Bakım"),
    "tesekkurler": ("sayfalar.duzenle", "Sistem sayfası"), "site-haritasi": ("sayfalar.liste", "Sayfalar (otomatik)"), "arama": ("sayfalar.duzenle", "Sistem sayfası · arama dizini"),
}

def site_sayfalari():
    out = []
    for p in sorted(SITE_OUT.glob("*.html")):
        t = p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>(.*?)</title>", t, re.S)
        bas = re.split(r"\s[|·—–-]\s", html.unescape(m.group(1)))[0].strip() if m else p.stem
        out.append((p.stem, bas[:70], len(t)))
    return out

def eslesme():
    c = "cekirdek/"
    # ------------------------------------------------ sayfalar (site ↔ panel eşleme dizini)
    ss = site_sayfalari()
    rows = []
    for i, (st, bas, boy) in enumerate(ss):
        hedef, nerede = ESLEME.get(st, ("sayfalar.duzenle", "Sayfa Düzenle"))
        grup = next((n[0] for n in V.core.NAV if any(u.startswith(st + ".html") for _, u in n[2])), "Sistem" if st in ("404", "bakim", "tesekkurler", "arama", "site-haritasi", "yasal", "kvkk", "index") else ("Ana Sayfa" if st == "anasayfa" else "Detay sayfası"))
        rows.append(satir(st, "yayinda" if st != "index" else "taslak", bas, f"duzenle.html?id={st}",
                          [h_ana(bas, f"{st}.html", ikon="fa-file-lines"), h_kat(grup), h_metin(f'<a class="kb-bag" data-hedef="{hedef}" href="#icerik">{e(nerede)}</a>', "kb-gizle-m kb-sar"), h_durum("yayinda" if st != "index" else "taslak"), h_say(f"{boy // 1024} KB", "kb-gizle-t")],
                          {"grup": grup, "boyut": boy, "panel": hedef.split(".")[0]}, f"{bas} {st} {grup} {nerede}", sil=st not in ("anasayfa", "404", "bakim")))
    gr = sorted({r.split('data-grup="')[1].split('"')[0] for r in rows})
    main = sayfa_basi("Site ve Panel Eşlemesi", f"Sitedeki {len(ss)} sayfanın dizini · her sayfanın panelde yönetildiği ekran · çapraz kontrol tablosu",
                      btn_hedef("site-ayarlari.ayarlar", "Site Ayarları", "fa-sliders") + "\n      " + btn_hedef("sayfalar.liste", "Sayfalar", "fa-file-lines")) + liste(
        "sy", "sayfa", "Site sayfaları", [("yayinda", "Yayında"), ("taslak", "Taslak")], [("grup", "Menü:", [(g, g) for g in gr], "Bütün Gruplar"), ("panel", "Panel modülü:", sorted({(r[0].split(".")[0], r[0].split(".")[0]) for r in ESLEME.values()}), "Bütün Modüller")],
        [("Sayfa", "kb-ana", "baslik", "metin"), ("Menü", "kb-gizle-m", "grup", "metin"), ("Panelde yönetildiği yer", "kb-gizle-m"), ("Durum", ""), ("Boyut", "kb-gizle-t", "boyut", "sayi")],
        rows, diger=diger_menu("Sayfa"), ara_yer="Sayfa adı, dosya ya da panel ekranı ara", sayfa_boy=25)
    sayfa(c + "sayfalar/eslesme.html", "sayfalar.eslesme", "Site ve Panel Eşlemesi", main)


def sistem():
    c = "cekirdek/"
    # ------------------------------------------------ kullanıcılar
    rol_ad = {r: a for r, a, _ in V.ROLLER}
    rows = []
    for i, (ad, rol, ep) in enumerate(V.KULLANICILAR):
        d = "aktif" if i not in (9, 11) else ("davet" if i == 9 else "askida")
        rows.append(satir(slug(ad), d, ad, f"uye.html?id={slug(ad)}",
                          [h_ana(ad, f"{e(rol_ad[rol])} · {ep}@{SITE}", ava=bas_harf(ad)), h_durum(d), h_kat(rol_ad[rol]), h_metin(pstat("ok", "Kurulu") if d == "aktif" else '<span class="muted">Kurulmadı</span>', "kb-gizle-t"), h_tarih(V.tarih(i, True), "kb-gizle-t", d != "aktif")],
                          {"rol": rol, "guncel": V.tarih(i)}, f"{ad} {rol_ad[rol]} {ep}", sil=i != 0, secilebilir=i != 0))
    toplu = [("aktif", "Etkinleştir", "fa-circle-check", "Aktif", "ok"), ("askida", "Askıya Al", "fa-user-lock", "Askıda", "warm")]
    dm = f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <div class="kb-dm-grup" data-durum-icin="aktif askida davet">Hesap</div>
      <button type="button" data-durum-icin="davet" data-bildir="Davet e-postası yeniden gönderildi">{ico("fa-paper-plane")}Daveti Yeniden Gönder</button>
      <button type="button" data-durum-icin="aktif" data-bildir="Şifre sıfırlama bağlantısı gönderildi">{ico("fa-key")}Şifre Sıfırlama Gönder</button>
      <button type="button" data-durum-icin="aktif" data-bildir="Bütün oturumları kapatıldı">{ico("fa-right-from-bracket")}Oturumları Kapat</button>
      <button type="button" data-durum-icin="aktif" data-bildir="Kullanıcı askıya alındı">{ico("fa-user-lock")}Askıya Al</button>
      <button type="button" data-durum-icin="askida" data-bildir="Kullanıcı yeniden etkinleştirildi">{ico("fa-user-check")}Etkinleştir</button>
      <a data-durum-icin="aktif askida davet" data-hedef="denetim-izi.liste" href="#icerik">{ico("fa-clipboard-list")}Denetim İzinde Gör</a>
      <div class="pmenu-div" data-durum-icin="cop"></div>
      <button type="button" data-durum-icin="cop" data-geri-al>{ico("fa-rotate-left")}Çöpten Geri Al</button>
      <button type="button" class="danger" data-durum-icin="cop" data-kalici-sil>{ico("fa-trash-can")}Kalıcı Olarak Sil</button>
    </div>
"""
    main = sayfa_basi("Kullanıcılar", f"{len(V.KULLANICILAR)} panel kullanıcısı · 6 rol · iki adımlı doğrulama zorunlu",
                      btn_hedef("kimlik-yetki.roller", "Roller ve Yetki", "fa-user-shield") + "\n      " + btn_hedef("kullanicilar.uye", "Kullanıcı Davet Et", "fa-user-plus", True, "?yeni=1")) + liste(
        "ku", "kullanıcı", "Kullanıcılar", [("aktif", "Aktif"), ("davet", "Davetli"), ("askida", "Askıda")], [("rol", "Rol:", [(r, a, sum(1 for k in V.KULLANICILAR if k[1] == r)) for r, a, _ in V.ROLLER], "Bütün Roller")],
        [("Kullanıcı", "kb-ana", "baslik", "metin"), ("Durum", ""), ("Rol", "kb-gizle-m", "rol", "metin"), ("2FA", "kb-gizle-t"), ("Son Giriş", "kb-gizle-t", "guncel", "tarih")],
        rows, toplu=toplu, diger=dm, ara_yer="Ad, e-posta ya da rol ara", bos_ikon="fa-users")
    sayfa(c + "kullanicilar/index.html", "kullanicilar.liste", "Kullanıcılar", main)
    detay = "\n".join([
        sec_blok("Hesap", "fa-user", izgara(girdi("fAd", "ad", "Zeynep Şahin", "40|60", buyuk=True, zorunlu="Ad soyad zorunlu.", etiket="Ad Soyad", hata="Ad soyad zorunlu."),
                                             girdi("fEposta", "eposta", "zeynep.sahin@" + SITE, etiket="E-posta", tip="email", zorunlu="E-posta zorunlu.", hata="Geçerli bir e-posta yazın."),
                                             girdi("fUnvan", "unvan", "Başvuru Sorumlusu", etiket="Unvan"), girdi("fTel", "tel", "", etiket="Telefon", tip="tel", yer="05XX XXX XX XX"), iki=True)),
        sec_blok("Rol ve Kapsam", "fa-user-shield", frow("Rol", secim(None, "Rol", [(r, a, f"seviye {s}") for r, a, s in V.ROLLER], alan="rol", deger="basvuru")) +
                 frow("Kapsam (Dernek Sorumlusu için)", secim(None, "Dernek", [(d["id"], d["ad"], d["ilce"]) for d in V.DERNEKLER], bos="Bütün dernekler", alan="kapsam"), ipucu="Dernek Sorumlusu yalnız seçilen derneğin profilini ve etkinliklerini düzenler.") +
                 bant("bilgi", "Rol değişikliği hassas işlemdir: e-posta koduyla doğrulanır ve denetim izine önceki/sonraki haliyle yazılır.")),
        sec_blok("Güvenlik", "fa-shield-halved", toggle("İki Adımlı Doğrulama", "E-posta koduyla; Süper Admin dışındaki rollerde zorunlu.", True) + toggle("Yeni Cihaz Bildirimi", "Yeni cihazdan girişte e-posta gönderilir.", True)),
    ])
    yan = yayin_karti("aktif", [("Son giriş", "02.12.2026 16.05"), ("Oturum", "2 cihaz"), ("Davet eden", "Nur Çakıroğlu")], zaman=False, durumlar=("aktif", "askida", "davet"), baslik="Hesap Durumu") + "  </aside>\n"
    duzen(c + "kullanicilar/uye.html", "kullanicilar.uye", "Kullanıcı Düzenle", "Zeynep Şahin · Başvuru Sorumlusu · aktif", "kuForm", "kullanicilar.uye",
          [("pDetay", "Hesap", "fa-user", detay)], yan, "Kullanıcı", ("kullanicilar.liste", "Kullanıcılara Dön"), yeni_metin="Kullanıcı Davet Et")

    # ------------------------------------------------ roller ve yetki
    from tf_kayit import IZIN, ROL_IZIN
    rows = [satir(r, "aktif", a, f"rol.html?id={r}", [h_ana(a, f"seviye {s}", ikon="fa-user-shield"), h_say(str(sum(1 for k in V.KULLANICILAR if k[1] == r)), "kb-gizle-m"),
                                                      h_metin(e(", ".join(dict((i, x) for i, x, _ in IZIN).get(z, "Tümü") for z in ROL_IZIN[r])), "kb-gizle-m"), h_durum("aktif")],
                  {"seviye": s, "kullanici": sum(1 for k in V.KULLANICILAR if k[1] == r)}, a, sil=r != "super", secilebilir=r != "super") for r, a, s in V.ROLLER]
    main = sayfa_basi("Roller ve Yetki", "6 rol · 8 izin grubu · modül ve ekran erişimi rol değiştiriciyle prototipte denenebilir",
                      btn_hedef("kimlik-yetki.rol", "Yeni Rol", "fa-plus", True, "?yeni=1")) + liste(
        "rl", "rol", "Roller", [("aktif", "Aktif")], [], [("Rol", "kb-ana", "baslik", "metin"), ("Kullanıcı", "kb-gizle-m", "kullanici", "sayi"), ("İzin Grupları", "kb-gizle-m"), ("Durum", "")],
        rows, toplu=[], diger=diger_menu("Rol", ("aktif",)), ara_yer="Rol ara", cop=True)
    sayfa(c + "kimlik-yetki/index.html", "kimlik-yetki.roller", "Roller ve Yetki", main)
    EYL = [("goruntule", "Görüntüle"), ("olustur", "Oluştur"), ("duzenle", "Düzenle"), ("yayinla", "Yayımla"), ("sil", "Çöpe Taşı"), ("disa", "Dışa Aktar")]
    KAY = [("Federasyon", [("kurumsal", "Kurumsal sayfalar ve kurullar"), ("belgeler", "Şeffaflık belgeleri")]), ("Dernekler", [("dernekler", "Dernek profilleri"), ("ilceler", "İlçe sayfaları")]),
           ("Gündem", [("etkinlik", "Etkinlikler"), ("haber", "Haber ve duyurular"), ("vitrin", "Ana sayfa vitrini")]), ("Kültür ve Medya", [("kultur", "Kültür kayıtları"), ("medya", "Medya arşivi")]),
           ("Başvurular", [("mesaj", "Mesajlar"), ("basvuru", "Başvurular"), ("bulten", "E-bülten aboneleri")])]
    mat = []
    for g, ks in KAY:
        mat.append(f'<tr class="km-grup"><td colspan="{len(EYL)+1}">{e(g)}</td></tr>')
        for k, a in ks:
            cells = "".join(f'<td><input type="checkbox" data-rol="{x}"{" checked" if k in ("mesaj", "basvuru", "bulten") and x in ("goruntule", "duzenle", "disa") else ""} aria-label="{e(a)} · {e(xa)}"></td>' for x, xa in EYL)
            mat.append(f'<tr data-izin-satir="{k}"><td><button type="button" data-matris-satir="{k}">{e(a)}<small>{k}:*</small></button></td>{cells}</tr>')
    th = "".join(f'<th><button type="button" data-matris-sutun="{x}">{e(xa)}<small data-matris-say="{x}"></small></button></th>' for x, xa in EYL)
    detay = "\n".join([
        sec_blok("Rol", "fa-user-shield", izgara(girdi("fAd", "ad", "Başvuru Sorumlusu", "30|40", buyuk=True, zorunlu="Rol adı zorunlu.", etiket="Rol Adı", hata="Rol adı zorunlu."),
                                                  girdi("fSeviye", "seviye", "40", etiket="Seviye", ipucu="Yüksek seviye alt seviyeleri yönetebilir"), iki=True)),
        sec_blok("İzin Matrisi", "fa-table-cells", f'<div class="kb-matris-kap"><table class="kb-matris"><thead><tr><th>Kaynak</th>{th}</tr></thead><tbody>{"".join(mat)}</tbody></table></div>', "Satır ya da sütun başlığına tıklayınca hepsi açılır/kapanır"),
        sec_blok("Menü Görünürlüğü", "fa-bars", onay_kutulari("rlMenu", [("Kontrol Paneli", "Kontrol Paneli", True), ("İletişim ve Başvurular", "İletişim ve Başvurular", True), ("Sistem", "Sistem", False)])),
    ])
    duzen(c + "kimlik-yetki/rol.html", "kimlik-yetki.rol", "Rol Düzenle", "Başvuru Sorumlusu · seviye 40 · 2 kullanıcı", "rlForm", "kimlik-yetki.rol",
          [("pDetay", "Rol ve İzinler", "fa-user-shield", detay)], yayin_karti("aktif", [("Kullanıcı", "2"), ("Son değişiklik", "18.11.2026 11.20")], zaman=False, durumlar=("aktif", "pasif"), baslik="Durum") + "  </aside>\n",
          "Rol", ("kimlik-yetki.roller", "Rollere Dön"), yeni_metin="Yeni Rol")

    # ------------------------------------------------ bildirim merkezi
    import json
    pv = json.loads((KOK / "veri" / "panel.json").read_text(encoding="utf-8"))
    B = list(pv["bildirimler"]) + [
        {"hedef": "faaliyet.dayanisma", "tur": "info", "ikon": "fa-heart", "baslik": "Mutlu günler gönderimi", "metin": "Nikâh duyurusu onay bekliyor", "saat": "Dün", "okunmadi": False},
        {"hedef": "kariyer.ilanlar", "tur": "info", "ikon": "fa-briefcase", "baslik": "Yeni iş ilanı", "metin": "Muhasebe Uzmanı · onay bekliyor", "saat": "Dün", "okunmadi": False},
        {"hedef": "basvuru.bulten", "tur": "ok", "ikon": "fa-envelope-open-text", "baslik": "12 yeni e-bülten abonesi", "metin": "Son 7 gün", "saat": "30.11", "okunmadi": False},
        {"hedef": "faaliyet.duyurular", "tur": "warm", "ikon": "fa-bullhorn", "baslik": "Duyurunun süresi doluyor", "metin": "Burs başvuru dönemi · 3 gün kaldı", "saat": "29.11", "okunmadi": False},
        {"hedef": "kurumsal.belgeler", "tur": "info", "ikon": "fa-file-shield", "baslik": "Belge güncellendi", "metin": "2025 Gelir–Gider Tablosu", "saat": "28.11", "okunmadi": False},
        {"hedef": "kullanicilar.liste", "tur": "warm", "ikon": "fa-user-lock", "baslik": "Hatalı giriş denemesi", "metin": "3 deneme · hesap 15 dk kilitlendi", "saat": "27.11", "okunmadi": False}]
    B = B * 3
    rows = []
    for i, b in enumerate(B):
        d = "yeni" if b.get("okunmadi") and i < 6 else "arsivlendi" if i > 14 else "yanitlandi"
        tur = {"warm": "uyari", "info": "bilgi", "ok": "basari"}.get(b["tur"], "bilgi")
        rows.append(satir(f"bn{i+1}", d, b["baslik"], f"#bn{i+1}", [h_ana(b["baslik"], e(b["metin"]), ikon=b["ikon"]), h_kat({"uyari": "Uyarı", "bilgi": "Bilgi", "basari": "Başarı"}[tur]),
                                                                h_metin(pstat(d, {"yeni": "Okunmadı", "yanitlandi": "Okundu", "arsivlendi": "Arşivlendi"}[d])), h_tarih(b["saat"] if ":" in b["saat"] or "." in b["saat"] else b["saat"])],
                          {"tur": tur, "modul": b["hedef"].split(".")[0]}, f'{b["baslik"]} {b["metin"]}').replace(f'href="#bn{i+1}"', 'href="../../' + {"basvuru": "moduller/basvuru/index.html"}.get(b["hedef"].split(".")[0], "moduller/kontrol-paneli/index.html") + '"'))
    toplu = [("yanitlandi", "Okundu Say", "fa-envelope-open", "Okundu", "ok"), ("arsivlendi", "Arşivle", "fa-box-archive", "Arşivlendi", "info")]
    ust = f"""    <div class="kb-bant bilgi" style="margin:14px 22px 0">{ico("fa-bell")}<span>Bildirim tercihleri: <b>Profilim › Bildirimler</b>. Üst bardaki zil son 6 bildirimi gösterir; bu ekran bütün geçmişi tutar.</span></div>
"""
    main = sayfa_basi("Bildirim Merkezi", "Mesaj, başvuru, etkinlik, dernek ve sistem uyarıları · role göre süzülür", btn_hedef("kimlik-yetki.profil", "Bildirim Tercihleri", "fa-sliders")) + liste(
        "bn", "bildirim", "Bildirimler", [("yeni", "Okunmadı"), ("yanitlandi", "Okundu"), ("arsivlendi", "Arşiv")],
        [("tur", "Tür:", [("uyari", "Uyarı"), ("bilgi", "Bilgi"), ("basari", "Başarı")], "Bütün Türler"), ("modul", "Modül:", sorted({(b["hedef"].split(".")[0], b["hedef"].split(".")[0].replace("-", " ").title()) for b in B}), "Bütün Modüller")],
        [("Bildirim", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "tur", "metin"), ("Durum", ""), ("Zaman", "kb-gizle-m")], rows, toplu=toplu, diger=talep_menu_basit(), ara_yer="Bildirim ara", bos_ikon="fa-bell", ek_ust=ust)
    sayfa(c + "kimlik-yetki/bildirimler.html", "kimlik-yetki.bildirimler", "Bildirim Merkezi", main)

    # ------------------------------------------------ profil ve oturumlar
    detay = "\n".join([
        sec_blok("Profil", "fa-user", izgara(girdi("fAd", "ad", "Selim Karaosmanoğlu", "40|60", buyuk=True, zorunlu="Ad zorunlu.", etiket="Ad Soyad", hata="Ad zorunlu."),
                                              girdi("fEposta", "eposta", "yonetici@" + SITE, etiket="E-posta", tip="email", zorunlu="E-posta zorunlu.", hata="Geçerli bir e-posta yazın."), iki=True)),
        sec_blok("Şifre", "fa-key", izgara(girdi("fS1", "sifre-eski", "", etiket="Mevcut Şifre", tip="password"), girdi("fS2", "sifre", "", etiket="Yeni Şifre", tip="password", ipucu="En az 10 karakter, harf ve rakam"), iki=True)),
        sec_blok("Bildirimler", "fa-bell", toggle("Yeni mesaj", "Gelen kutusuna yeni mesaj düşünce", True) + toggle("Yeni başvuru", "Başvuru geldiğinde", True) + toggle("Sistem uyarıları", "Entegrasyon ve yedekleme hataları", True) + toggle("Günlük özet e-postası", "Her sabah 08.00'de", False)),
    ])
    duzen(c + "kimlik-yetki/profil.html", "kimlik-yetki.profil", "Profilim", "Süper Admin · yonetici@" + SITE, "pfForm", "kimlik-yetki.profil",
          [("pDetay", "Profil", "fa-user", detay), ("pFoto", "Fotoğraf", "fa-image", gorsel_alan("kurumsal.portre", "Profil Fotoğrafı", "dusk", "web.kart", "Profil · 1:1"))],
          yan_aside(bilgi_karti("Hesap", "fa-id-card", [("Rol", "Süper Admin"), ("2FA", "Kurulu"), ("Son giriş", "02.12.2026 16.05")]), ad="Hesap"), "Profil")
    OT = [("MacBook Pro · Chrome", "İstanbul · 85.105.12.40", "Şu an", "aktif"), ("iPhone · Safari", "İstanbul · 85.105.12.41", "02.12.2026 09.12", "aktif"), ("Windows · Edge", "Ankara · 88.230.1.4", "28.11.2026 18.40", "pasif")]
    rows = [satir(f"ot{i+1}", d, a, "oturumlar.html", [h_ana(a, e(y), ikon="fa-laptop" if "Mac" in a or "Win" in a else "fa-mobile-screen"), h_durum(d, "Bu cihaz" if i == 0 else None), h_tarih(t)], {}, a, sil=i != 0) for i, (a, y, t, d) in enumerate(OT)]
    main = sayfa_basi("Aktif Oturumlar", "Hesabınızın açık olduğu cihazlar · tanımadığınız oturumu kapatın", "") + liste(
        "ot", "oturum", "Oturumlar", [("aktif", "Açık"), ("pasif", "Kapanmış")], [], [("Cihaz", "kb-ana", "baslik", "metin"), ("Durum", ""), ("Son Etkinlik", "kb-gizle-m")], rows, toplu=[], diger=diger_menu("Oturum", ("aktif", "pasif")), cop=False)
    sayfa(c + "kimlik-yetki/oturumlar.html", "kimlik-yetki.oturumlar", "Aktif Oturumlar", main)

    # ------------------------------------------------ site ayarları
    SA = [("saGenel", "Genel", "fa-gear"), ("saIletisim", "İletişim ve Sosyal", "fa-address-book"), ("saMenu", "Menü ve Footer", "fa-bars"), ("saBagis", "Bağış ve TF Kart", "fa-hand-holding-heart"),
          ("saForm", "Formlar ve KVKK", "fa-file-signature"), ("saBakim", "Bakım", "fa-screwdriver-wrench"), ("saSeo", "SEO ve Analitik", "fa-magnifying-glass-chart")]
    from tf_veri import core
    menu = [(n[0], f"{len(n[2])} alt sayfa") for n in core.NAV]
    pan = {
        "saGenel": sec_blok("Site Kimliği", "fa-id-card", izgara(girdi("saAd", "site-adi", "Trabzonlular Federasyonu", "40|60", zorunlu="Site adı zorunlu.", etiket="Site Adı", hata="Site adı zorunlu."),
                                                                   girdi("saSlogan", "slogan", "Birlikte güçlüyüz", etiket="Slogan"), girdi("saAlan", "alan", SITE, etiket="Alan Adı"),
                                                                   frow("Varsayılan Dil", secim(None, "Dil", [("tr", "Türkçe"), ("en", "English · sonraki aşama")], alan="dil", deger="tr", ara=False)), iki=True))
                   + gorsel_alan("kurumsal.kapak", "Logo (renkli)", "rock", "web.kart", "Logo") + sec_blok("Kurumsal Renkler", "fa-palette", '<div class="dagilim">' + "".join(f'<div class="dg-satir kat-{k}"><span class="dg-ad">{a}</span><progress max="1" value="1">{h}</progress><span class="dg-say">{h}</span></div>' for k, a, h in [("lacivert", "Lacivert", "#121B2E"), ("bordo", "Bordo", "#600014"), ("petrol", "Petrol", "#00779B"), ("pembe", "Pembe", "#F2B9C4"), ("altin", "Altın", "#D4B26A")]) + "</div>", "Site ve panel teması"),
        "saIletisim": sec_blok("İletişim Bilgileri", "fa-address-book", izgara(girdi("saEp", "eposta", "info@" + SITE, etiket="E-posta", tip="email", zorunlu="E-posta zorunlu.", hata="Geçerli bir e-posta yazın."),
                                                                              girdi("saTel", "tel", "0212 000 00 00", etiket="Telefon", tip="tel"), girdi("saWa", "whatsapp", "", etiket="WhatsApp", yer="05XX XXX XX XX"),
                                                                              metin_alani("saAdres", "adres", "[Adres], İstanbul", None, 2, "Genel Merkez Adresi"), girdi("saHarita", "harita", "", etiket="Harita Bağlantısı", yer="https://maps.google.com/…"),
                                                                              girdi("saSaat", "saat", "Hafta içi 09.00–18.00", etiket="Çalışma Saatleri"), iki=True), "Footer, iletişim sayfası, bakım sayfası ve formlar buradan okur")
                      + sec_blok("Sosyal Medya", "fa-share-nodes", cip_girdi(["facebook.com/trabzonfed", "instagram.com/trabzonfed", "youtube.com/@trabzonfed", "x.com/trabzonfed"]))
                      + sec_blok("Mesaj Yönlendirme", "fa-route", madde_listesi("Kural", "Konu", "Atanan birim", [("Üyelik ve katılım", "Dernekler Birimi"), ("Basın", "Basın Birimi"), ("Bağış", "Genel Sekreterlik"), ("Diğer", "Başvuru Masası")]), "İletişim formundaki konuya göre otomatik atama"),
        "saMenu": sec_blok("Ana Menü", "fa-bars", madde_listesi("Menü başlığı", "Başlık", "Alt sayfa", menu), "Sitedeki üst menü · sırayı sürükleyin") + sec_blok("Footer", "fa-table-columns", madde_listesi("Footer sütunu", "Sütun", "Bağlantı", [("Federasyon", "6 bağlantı"), ("Dernekler", "5 bağlantı"), ("Dayanışma", "6 bağlantı"), ("Yasal", "Yasal metinlerden otomatik")])),
        "saBagis": sec_blok("Bağış Hesapları", "fa-building-columns", madde_listesi("Banka hesabı", "Banka", "IBAN", [("[Banka]", "TR00 0000 0000 0000 0000 0000 00"), ("[Banka] · Döviz", "TR00 0000 0000 0000 0000 0000 00")]) + bant("uyari", "IBAN sitede kopyalama düğmesiyle gösterilir; değişiklik e-posta koduyla doğrulanır."))
                   + sec_blok("TF Kart", "fa-id-card", izgara(girdi("saKartUcret", "kart-ucret", "Ücretsiz", etiket="Kart Ücreti"), girdi("saKartSure", "kart-sure", "2 yıl", etiket="Geçerlilik"), iki=True) + toggle("Kart Başvurusu Açık", "tf-kart.html#basvur formu", True)),
        "saForm": sec_blok("Formlar", "fa-file-signature", "".join(toggle(a, b, True) for a, b in [("İletişim formu", "Gelen Mesajlar'a düşer"), ("Dernek katılım formu", "Başvurular › Dernek katılımı"), ("Burs başvurusu", "Başvurular › Burs"), ("Gönüllü formu", "Başvurular › Gönüllü"), ("İlan ver formu", "Başvurular › İş ilanı"), ("E-bülten kaydı", "E-Bülten Aboneleri · çift onay")]))
                  + sec_blok("KVKK ve Spam", "fa-user-shield", toggle("KVKK onay kutusu zorunlu", "Bütün formlarda Aydınlatma Metni bağlantısıyla", True) + toggle("reCAPTCHA", "Entegrasyonlar › reCAPTCHA", True) + izgara(girdi("saSakla", "saklama", "24", etiket="Başvuru saklama süresi (ay)"), iki=True)),
        "saBakim": sec_blok("Bakım Modu", "fa-screwdriver-wrench", bant("uyari", "Bakım modu açılınca ziyaretçiler <b>bakim.html</b> sayfasını görür; panel açık kalır.") + f'<label class="toggle-row"><span>Bakım Modu<small>Açılış e-posta koduyla doğrulanır</small></span><span class="toggle"><input type="checkbox" data-anahtar="Bakım modu" data-anahtar-etki="bütün site" aria-label="Bakım modu"><span class="toggle-track"></span><span class="toggle-thumb"></span></span></label>'
                                   + izgara(girdi("saBkMesaj", "bakim-mesaj", "Sitemiz kısa bir bakımda; birazdan buradayız.", "120|160", etiket="Bakım Mesajı"), frow("Tahmini Bitiş", tarih_sec("saBkBit", "2026-12-03 06.00", "bugun")), iki=True)),
        "saSeo": sec_blok("Varsayılan SEO", "fa-magnifying-glass-chart", izgara(girdi("saSeoB", "seo-baslik", "Trabzonlular Federasyonu", "60|70", etiket="Varsayılan Başlık"), metin_alani("saSeoA", "seo-aciklama", "Trabzon'un 18 ilçesinden gurbete uzanan derneklerin federasyonu: etkinlikler, dernekler, burs ve dayanışma.", "155|170", 3, "Varsayılan Açıklama"), iki=True))
                 + sec_blok("Analitik", "fa-chart-line", izgara(girdi("saGa", "ga", "G-XXXXXXXXXX", etiket="Google Analytics Kimliği"), girdi("saSc", "search-console", "", etiket="Search Console Doğrulama"), iki=True) + toggle("Çerez onayı olmadan analitik çalışmaz", "Çerez Politikası ile uyumlu", True)),
    }
    main = sayfa_basi("Site Ayarları", "Site kimliği, iletişim, menü, bağış, formlar, bakım ve SEO · değişiklikler sitede hemen geçerli olur ve denetim izine yazılır", "") + f"""
  <div class="form-layout">
  <section class="pnl-card" id="saForm" data-form data-sekmeli data-zorunlu-kayit="site-ayarlari.ayar" aria-label="Site ayarları">
    {sekmeler(SA)}
{"".join(f'    <div class="sa-form-panel" id="{pid}" role="tabpanel"{"" if i == 0 else " hidden"}>{chr(10)}{pan[pid]}{chr(10)}    </div>{chr(10)}' for i, (pid, _, _) in enumerate(SA))}
  </section>
{yan_aside(bilgi_karti("Durum", "fa-circle-info", [("Site", "Yayında"), ("Bakım modu", "Kapalı"), ("Son değişiklik", "30.11.2026 12.15"), ("Değiştiren", "Nur Çakıroğlu")]), ad="Durum")}
  </div>
{kaydet_cubugu("saForm", "Site ayarları")}"""
    sayfa(c + "site-ayarlari/index.html", "site-ayarlari.ayarlar", "Site Ayarları", main, editor=True)

    # ------------------------------------------------ entegrasyonlar
    EN = [("SMTP e-posta", "E-posta", "Form yanıtları, bildirim ve şifre e-postaları", "bagli"), ("SMS servisi", "Mesajlaşma", "Etkinlik hatırlatma ve doğrulama kodu", "hata"),
          ("E-bülten servisi", "E-posta", "Abone listesi eşitleme ve gönderim", "bagli"), ("Google Analytics 4", "Analitik", "Site İstatistikleri ekranı buradan okur", "bagli"),
          ("Google Search Console", "Analitik", "Arama görünürlüğü", "bagli"), ("Google Haritalar", "Harita", "Etkinlik ve dernek konumları", "bagli"),
          ("YouTube", "Medya", "Video ve canlı yayın gömme", "bagli"), ("Instagram", "Sosyal", "Ana sayfa sosyal akış", "kapali"), ("reCAPTCHA", "Güvenlik", "Form spam koruması", "bagli"),
          ("Sanal POS", "Ödeme", "Bağış kampanyalarında kartla ödeme", "kapali"), ("Dada Gastro", "Bağlantı", "Trabzon Mutfağı tarif yönlendirmesi", "bagli"), ("Yedekleme (S3)", "Altyapı", "Günlük veritabanı ve dosya yedeği", "bagli")]
    rows = [satir(f"en{i+1}", d, a, f"#en{i+1}", [h_ana(a, e(ac), ikon="fa-plug"), h_kat(k), h_durum(d), h_tarih(V.tarih(i % 4), "kb-gizle-m")], {"kategori": k}, f"{a} {k} {ac}", sil=False).replace(f'href="#en{i+1}"', 'href="index.html"')
            for i, (a, k, ac, d) in enumerate(EN)]
    toplu = [("bagli", "Etkinleştir", "fa-plug-circle-check", "Bağlı", "ok"), ("kapali", "Devre Dışı Bırak", "fa-plug-circle-xmark", "Kapalı", "off")]
    dm = f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <button type="button" data-durum-icin="bagli hata" data-bildir="Bağlantı sınandı: 182 ms, başarılı">{ico("fa-vial")}Bağlantıyı Sına</button>
      <button type="button" data-durum-icin="bagli hata kapali" data-bildir="Anahtar yenileme penceresi e-posta koduyla açılır">{ico("fa-key")}Anahtarı Yenile</button>
      <button type="button" data-durum-icin="hata" data-bildir="Bekleyen 2 gönderim yeniden sıraya alındı">{ico("fa-rotate-right")}Yeniden Dene</button>
      <button type="button" data-durum-icin="bagli hata" data-bildir="Entegrasyon devre dışı bırakıldı">{ico("fa-plug-circle-xmark")}Devre Dışı Bırak</button>
      <button type="button" data-durum-icin="kapali" data-bildir="Entegrasyon etkinleştirildi">{ico("fa-plug-circle-check")}Etkinleştir</button>
    </div>
"""
    main = sayfa_basi("Entegrasyonlar", f"{len(EN)} servis · {sum(1 for x in EN if x[3] == 'bagli')} bağlı · anahtarlar şifreli saklanır, değişiklik e-posta koduyla", "") + liste(
        "en", "entegrasyon", "Entegrasyonlar", [("bagli", "Bağlı"), ("hata", "Hata"), ("kapali", "Kapalı")], [("kategori", "Tür:", sorted({(x[1], x[1]) for x in EN}), "Bütün Türler")],
        [("Servis", "kb-ana", "baslik", "metin"), ("Tür", "kb-gizle-m", "kategori", "metin"), ("Durum", ""), ("Son Sınama", "kb-gizle-m")], rows, toplu=toplu, diger=dm, ara_yer="Servis ara", cop=False)
    sayfa(c + "entegrasyonlar/index.html", "entegrasyonlar.liste", "Entegrasyonlar", main)

    # ------------------------------------------------ yasal metinler
    from tf_veri import p_sis
    YM = [(k, a) for k, a, *_ in p_sis.LEGAL] + [("kvkk", "KVKK Başvuru Formu"), ("tuzuk-ozet", "Tüzük Özeti")]
    rows = [satir(k, "yayinda", a, f"duzenle.html?id={k}", [h_ana(a, f"{SITE}/yasal#{k}", ikon="fa-scale-balanced"), h_say(f"v{3 + i % 3}", "kb-gizle-m"), h_durum("yayinda"), h_tarih(V.tarih(10 + i * 7)), h_say(yonlendir(400 + i * 133))],
                  {"surum": 3 + i % 3, "guncel": V.tarih(10 + i * 7), "onay": 400 + i * 133}, a, sil=k not in ("aydinlatma", "cerez")) for i, (k, a) in enumerate(YM)]
    main = sayfa_basi("Yasal Metinler", "Aydınlatma metni, çerez politikası, üyelik şartları, iletişim izni, bağış-iade ve erişilebilirlik · sürümlü", btn_hedef("yasal-metinler.duzenle", "Yeni Metin", "fa-plus", True, "?yeni=1")) + liste(
        "ym", "metin", "Yasal metinler", [("yayinda", "Yayında"), ("taslak", "Taslak")], [],
        [("Metin", "kb-ana", "baslik", "metin"), ("Sürüm", "kb-gizle-m", "surum", "sayi"), ("Durum", ""), ("Güncelleme", "kb-gizle-m", "guncel", "tarih"), ("Onay", "kb-gizle-t", "onay", "sayi")], rows, diger=diger_menu("Metin"), ara_yer="Metin ara")
    sayfa(c + "yasal-metinler/index.html", "yasal-metinler.liste", "Yasal Metinler", main)
    detay = "\n".join([
        sec_blok("Metin", "fa-scale-balanced", izgara(girdi("fBaslik", "baslik", "Aydınlatma Metni", "50|70", buyuk=True, zorunlu="Başlık zorunlu.", etiket="Başlık", hata="Başlık zorunlu."),
                                                       frow("Yürürlük", tarih_sec("ymYur", "2026-12-01 00.00")), iki=True)),
        sec_blok("İçerik", "fa-align-left", editor("Metin", "<h2>Veri sorumlusu</h2><p>Trabzonlular Federasyonu, 6698 sayılı Kanun kapsamında veri sorumlusudur.</p><h2>İşlenen veriler</h2><p>Form aracılığıyla ilettiğiniz ad, iletişim ve başvuru bilgileri…</p>")),
        sec_blok("Değişiklik Notu", "fa-note-sticky", metin_alani("ymNot", "degisiklik", "E-bülten çift onay bilgisi eklendi.", "200|240", 2, "Sürüm notu", "Sürüm geçmişinde görünür") + toggle("Kullanıcılardan Yeniden Onay İste", "Yeni sürüm yayımlanınca formlarda onay yenilenir", False)),
    ])
    duzen(c + "yasal-metinler/duzenle.html", "yasal-metinler.duzenle", "Yasal Metin Düzenle", "Aydınlatma Metni · sürüm 4 · yayında", "ymForm", "yasal-metinler.metin",
          [("pDetay", "Metin", "fa-scale-balanced", detay)], yayin_karti("yayinda", [("Sürüm", "4"), ("Yürürlük", "01.12.2026")], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n",
          "Yasal metin", ("yasal-metinler.liste", "Yasal Metinlere Dön"), "yasal.html", "Yeni Yasal Metin")

    # ------------------------------------------------ sayfalar (site ↔ panel eşleme dizini)
    ss = site_sayfalari()
    rows = []
    for i, (st, bas, boy) in enumerate(ss):
        hedef, nerede = ESLEME.get(st, ("sayfalar.duzenle", "Sayfa Düzenle"))
        grup = next((n[0] for n in V.core.NAV if any(u.startswith(st + ".html") for _, u in n[2])), "Sistem" if st in ("404", "bakim", "tesekkurler", "arama", "site-haritasi", "yasal", "kvkk", "index") else ("Ana Sayfa" if st == "anasayfa" else "Detay sayfası"))
        rows.append(satir(st, "yayinda" if st != "index" else "taslak", bas, f"duzenle.html?id={st}",
                          [h_ana(bas, f"{st}.html", ikon="fa-file-lines"), h_kat(grup), h_metin(f'<a class="kb-bag" data-hedef="{hedef}" href="#icerik">{e(nerede)}</a>', "kb-gizle-m kb-sar"), h_durum("yayinda" if st != "index" else "taslak"), h_say(f"{boy // 1024} KB", "kb-gizle-t")],
                          {"grup": grup, "boyut": boy, "panel": hedef.split(".")[0]}, f"{bas} {st} {grup} {nerede}", sil=st not in ("anasayfa", "404", "bakim")))
    gr = sorted({r.split('data-grup="')[1].split('"')[0] for r in rows})
    main = sayfa_basi("Sayfalar", f"Sitedeki {len(ss)} sayfanın dizini · her sayfanın panelde yönetildiği ekran · çapraz kontrol tablosu",
                      btn_hedef("site-ayarlari.ayarlar", "Menü ve Footer", "fa-bars", ek="?sekme=saMenu") + "\n      " + btn_hedef("sayfalar.duzenle", "Yeni Sayfa", "fa-plus", True, "?yeni=1")) + liste(
        "sy", "sayfa", "Site sayfaları", [("yayinda", "Yayında"), ("taslak", "Taslak")], [("grup", "Menü:", [(g, g) for g in gr], "Bütün Gruplar"), ("panel", "Panel modülü:", sorted({(r[0].split(".")[0], r[0].split(".")[0]) for r in ESLEME.values()}), "Bütün Modüller")],
        [("Sayfa", "kb-ana", "baslik", "metin"), ("Menü", "kb-gizle-m", "grup", "metin"), ("Panelde yönetildiği yer", "kb-gizle-m"), ("Durum", ""), ("Boyut", "kb-gizle-t", "boyut", "sayi")],
        rows, diger=diger_menu("Sayfa"), ara_yer="Sayfa adı, dosya ya da panel ekranı ara", sayfa_boy=25)
    sayfa(c + "sayfalar/index.html", "sayfalar.liste", "Sayfalar", main)
    detay = "\n".join([
        sec_blok("Sayfa", "fa-file-lines", izgara(girdi("fBaslik", "baslik", "Teşekkürler", "40|60", buyuk=True, zorunlu="Başlık zorunlu.", etiket="Başlık", hata="Başlık zorunlu."),
                                                   metin_alani("fSpot", "spot", "Form gönderiminden sonra gösterilen teşekkür sayfası.", "140|180", 2, "Kısa Açıklama"))),
        sec_blok("Sayfa Metni", "fa-align-left", editor("Sayfa metni", "<h2>Teşekkür ederiz</h2><p>Mesajınız bize ulaştı. En kısa sürede dönüş yapacağız.</p>")),
        sec_blok("Menü Konumu", "fa-bars", izgara(frow("Menü Grubu", secim(None, "Menü", [(n[1], n[0]) for n in V.core.NAV] + [("yok", "Menüde değil")], alan="menu", deger="yok")), frow("Şablon", secim(None, "Şablon", [("standart", "Standart"), ("genis", "Geniş"), ("sistem", "Sistem")], alan="sablon", deger="sistem", ara=False)), iki=True)),
    ])
    duzen(c + "sayfalar/duzenle.html", "sayfalar.duzenle", "Sayfa Düzenle", "Sistem sayfası · " + SITE + "/tesekkurler · yayında", "syForm", "sayfalar.sayfa",
          [("pDetay", "Detay", "fa-file-lines", detay), ("pSeo", "SEO", "fa-magnifying-glass-chart", serp("", "tesekkurler", "Teşekkürler | Trabzonlular Federasyonu", "Form gönderiminiz alındı."))],
          yayin_karti("yayinda", [("Adres", "/tesekkurler"), ("Son güncelleme", "21.11.2026 09.15")], [("Footer'da Göster", "Footer bağlantısı", False), ("Site Haritasında Göster", "site-haritasi.html listesinde", False)], zaman=False, durumlar=("yayinda", "taslak")) + "  </aside>\n",
          "Sayfa", ("sayfalar.liste", "Sayfalara Dön"), "tesekkurler.html", "Yeni Sayfa")

    # ------------------------------------------------ sistem raporu
    tur_say = {}
    for b in V.BASVURULAR:
        tur_say[b["tur_ad"]] = tur_say.get(b["tur_ad"], 0) + 1
    mx = max(tur_say.values())
    dag = "".join(f'<div class="dg-satir kat-{["bordo","lacivert","petrol","altin","yesil","mor","turuncu","gri","pembe"][i]}"><span class="dg-ad" title="{e(k)}">{e(k)}</span><progress max="{mx}" value="{n}">{n}</progress><span class="dg-say">{n}</span></div>' for i, (k, n) in enumerate(sorted(tur_say.items(), key=lambda x: -x[1])))
    mod_say = [("Dernekler", len(V.DERNEKLER)), ("Etkinlikler", len(V.ETKINLIKLER)), ("Haberler", len(V.HABERLER)), ("Duyurular", len(V.DUYURULAR)), ("Mesajlar", len(V.MESAJLAR)), ("Başvurular", len(V.BASVURULAR)), ("Abone", len(V.ABONELER)), ("Denetim kaydı", len(V.DENETIM))]
    tablo = "".join(f'<tr><td>{e(a)}</td><td class="say">{n}</td><td class="say kb-gizle-m">{n // 3}</td><td>{pstat("ok", "Tutarlı")}</td></tr>' for a, n in mod_say)
    RP = [("Aylık faaliyet raporu", "PDF", "01.12.2026 06.00"), ("Başvuru dökümü", "CSV", "Her pazartesi 07.00"), ("Dernek dizini", "CSV / JSON", "İstendiğinde"), ("Etkinlik katılım raporu", "CSV", "Etkinlik bitince"), ("E-bülten abone listesi", "CSV", "İstendiğinde")]
    rp = "".join(f'<a class="act-row" data-hedef="raporlar.liste" href="#icerik"><span class="act-ico">{ico("fa-file-arrow-down")}</span><span class="act-info"><b>{e(a)}</b><span>{e(b)} · {e(t)}</span></span><span class="act-val">{ico("fa-download")}</span></a>' for a, b, t in RP)
    main = sayfa_basi("Sistem Raporu", "Kayıt sayıları, başvuru dağılımı, veri tutarlılığı ve zamanlanmış raporlar · 02.12.2026", btn_hedef("raporlar.site", "Site İstatistikleri", "fa-chart-line")) + f"""
  <div class="kpi-grid">
    <div class="kpi-card ok"><div class="kpi-ico">{ico("fa-database")}</div><div><div class="kpi-num">{sum(n for _, n in mod_say)}</div><div class="kpi-lbl">Toplam kayıt</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}+%6 bu ay</div></div></div>
    <div class="kpi-card info"><div class="kpi-ico">{ico("fa-file-signature")}</div><div><div class="kpi-num">{len(V.BASVURULAR)}</div><div class="kpi-lbl">Başvuru (yıl)</div><div class="kpi-delta flat">{ico("fa-clock")}ort. yanıt 1,8 gün</div></div></div>
    <div class="kpi-card"><div class="kpi-ico">{ico("fa-envelope")}</div><div><div class="kpi-num">{len(V.MESAJLAR)}</div><div class="kpi-lbl">Mesaj (30 gün)</div><div class="kpi-delta flat">{ico("fa-reply")}%72 yanıtlandı</div></div></div>
    <div class="kpi-card warm"><div class="kpi-ico">{ico("fa-triangle-exclamation")}</div><div><div class="kpi-num">2</div><div class="kpi-lbl">Açık uyarı</div><div class="kpi-delta down">{ico("fa-plug")}SMS servisi</div></div></div>
  </div>
  <div class="dash-2">
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-chart-simple")}Başvuru Türleri</h2></div><div class="pc-body"><div class="dagilim">{dag}</div></div></section>
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-file-export")}Zamanlanmış Raporlar</h2></div><div class="act-list">{rp}</div></section>
  </div>
  <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-table")}Veri Tutarlılığı</h2></div>
    <div class="ptable-wrap"><table class="ptable"><thead><tr><th>Kaynak</th><th>Kayıt</th><th class="kb-gizle-m">Bu ay</th><th>Denetim</th></tr></thead><tbody>{tablo}</tbody></table></div></section>
"""
    sayfa(c + "raporlar/index.html", "raporlar.liste", "Sistem Raporu", main, js=("bilesen", "alan"))

    # ------------------------------------------------ site istatistikleri
    PV = [4120, 4380, 3990, 4620, 5210, 6880, 7340, 6120, 5980, 6410, 7020, 8890, 9420, 8710]
    PV2 = [3900, 3950, 3880, 4010, 4220, 4600, 4710, 4500, 4440, 4620, 4800, 5120, 5300, 5210]
    ET = ",".join([f"{19 + i}" if i < 12 else str(i - 11) for i in range(14)])
    UST = [("Ana sayfa", 18420), ("Etkinlikler", 9310), ("Dernekler", 7880), ("Burs", 6120), ("İlçe haritası", 5540), ("Yaylalar", 4980), ("Haberler", 4410), ("TF Kart", 3120)]
    mxu = UST[0][1]
    ust = "".join(f'<div class="dg-satir kat-{["bordo","lacivert","petrol","altin"][i % 4]}"><span class="dg-ad">{e(a)}</span><progress max="{mxu}" value="{n}">{n}</progress><span class="dg-say">{yonlendir(n)}</span></div>' for i, (a, n) in enumerate(UST))
    KAY = [("Arama", 41), ("Doğrudan", 24), ("Sosyal medya", 19), ("E-bülten", 9), ("Yönlendirme", 7)]
    kay = "".join(f'<div class="dg-satir kat-{["petrol","lacivert","bordo","altin","gri"][i]}"><span class="dg-ad">{a}</span><progress max="100" value="{n}">{n}</progress><span class="dg-say">%{n}</span></div>' for i, (a, n) in enumerate(KAY))
    ILC = sorted(((il, 400 + (i * 397) % 2600) for i, il in enumerate(V.ILCE)), key=lambda x: -x[1])[:8]
    ilc = "".join(f'<div class="dg-satir kat-lacivert"><span class="dg-ad">{a}</span><progress max="{ILC[0][1]}" value="{n}">{n}</progress><span class="dg-say">{yonlendir(n)}</span></div>' for a, n in ILC)
    main = sayfa_basi("Site İstatistikleri", "Son 14 gün · Google Analytics 4 (Entegrasyonlar) · çerez onayı veren ziyaretçiler", btn_hedef("raporlar.liste", "Sistem Raporu", "fa-file-contract")) + f"""
  <div class="kpi-grid">
    <div class="kpi-card ok"><div class="kpi-ico">{ico("fa-eye")}</div><div><div class="kpi-num">{yonlendir(sum(PV))}</div><div class="kpi-lbl">Sayfa görüntüleme</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}+%{round((sum(PV) / sum(PV2) - 1) * 100)} önceki döneme göre</div></div></div>
    <div class="kpi-card info"><div class="kpi-ico">{ico("fa-users")}</div><div><div class="kpi-num">21.480</div><div class="kpi-lbl">Tekil ziyaretçi</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}+%18</div></div></div>
    <div class="kpi-card"><div class="kpi-ico">{ico("fa-mobile-screen")}</div><div><div class="kpi-num">%71</div><div class="kpi-lbl">Mobil oran</div><div class="kpi-delta flat">{ico("fa-desktop")}%29 masaüstü</div></div></div>
    <div class="kpi-card"><div class="kpi-ico">{ico("fa-file-signature")}</div><div><div class="kpi-num">326</div><div class="kpi-lbl">Form gönderimi</div><div class="kpi-delta up">{ico("fa-arrow-trend-up")}%3,1 dönüşüm</div></div></div>
  </div>
  <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-chart-line")}Günlük Sayfa Görüntüleme</h2></div>
    <div class="pc-body"><div class="kb-cizgi" data-ad="Bu Dönem" data-karsi-ad="Önceki Dönem" data-degerler="{",".join(map(str, PV))}" data-karsi="{",".join(map(str, PV2))}" data-etiketler="19 Kas,20,21,22,23,24,25,26,27,28,29,30,1,2 Ara" data-birim="görüntüleme"></div></div></section>
  <div class="dash-2">
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-ranking-star")}En Çok Görüntülenen Sayfalar</h2></div><div class="pc-body"><div class="dagilim">{ust}</div></div></section>
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-route")}Trafik Kaynakları</h2></div><div class="pc-body"><div class="dagilim">{kay}</div></div></section>
  </div>
  <div class="dash-2">
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-map-location-dot")}İlçe Sayfaları</h2></div><div class="pc-body"><div class="dagilim">{ilc}</div></div></section>
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-earth-europe")}Ziyaretçi Şehirleri</h2></div><div class="pc-body"><div class="dagilim">{"".join(f'<div class="dg-satir kat-petrol"><span class="dg-ad">{a}</span><progress max="100" value="{n}">{n}</progress><span class="dg-say">%{n}</span></div>' for a, n in [("İstanbul", 46), ("Trabzon", 18), ("Ankara", 11), ("Kocaeli", 6), ("İzmir", 4), ("Almanya", 4), ("Hollanda", 2)])}</div></div></section>
  </div>
"""
    sayfa(c + "raporlar/site.html", "raporlar.site", "Site İstatistikleri", main, js=("bilesen", "alan"))

    # ------------------------------------------------ denetim izi
    rows = [satir(l["id"], l["seviye"], f'{l["kim"]} · {l["islem_ad"]}', f"#{l['id']}",
                  [h_ana(f'{l["nesne"]} · {l["ad"]}', f'{e(l["kim"])} · {e(l["islem_ad"])}', ava=bas_harf(l["kim"])), h_kat(l["nesne"]), h_metin(pstat("hata" if l["seviye"] == "kritik" else "ok", "Kritik" if l["seviye"] == "kritik" else "Bilgi")), h_metin(f'<code>{l["ip"]}</code>', "kb-gizle-t"), h_tarih(l["tarih"], "")],
                  {"islem": l["islem"], "nesne": l["nesne"], "kim": l["kim"], "tarih": l["tarih"]}, f'{l["kim"]} {l["islem_ad"]} {l["nesne"]} {l["ad"]} {l["ip"]}', sil=False, secilebilir=True).replace(f'href="#{l["id"]}"', 'href="index.html"')
            for l in V.DENETIM]
    dm = f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <button type="button" data-durum-icin="bilgi kritik" data-bildir="Kaydın önceki/sonraki hali karşılaştırma penceresinde (prototip)">{ico("fa-code-compare")}Önce / Sonra</button>
      <button type="button" data-durum-icin="bilgi kritik" data-bildir="Bu kullanıcının işlemleri süzüldü">{ico("fa-user")}Bu Kullanıcının İşlemleri</button>
      <button type="button" data-durum-icin="kritik" data-bildir="İşlem geri alma talebi Süper Admin'e gönderildi">{ico("fa-rotate-left")}Geri Alma Talebi</button>
    </div>
"""
    main = sayfa_basi("Denetim İzi", f"{len(V.DENETIM)} kayıt · her ekleme, düzenleme, silme, durum, ayar ve dışa aktarım önceki/sonraki haliyle · kayıtlar silinemez", "") + liste(
        "dz", "kayıt", "Denetim izi", [("bilgi", "Bilgi"), ("kritik", "Kritik")],
        [("islem", "İşlem:", [(k, a) for k, a in [("guncelle", "Güncelledi"), ("olustur", "Oluşturdu"), ("sil", "Çöpe taşıdı"), ("durum", "Durum değiştirdi"), ("giris", "Giriş yaptı"), ("ayar", "Ayar değiştirdi"), ("disa", "Dışa aktardı")]], "Bütün İşlemler"),
         ("nesne", "Nesne:", sorted({(l["nesne"], l["nesne"]) for l in V.DENETIM}), "Bütün Nesneler"), ("kim", "Kullanıcı:", [(k[0], k[0]) for k in V.KULLANICILAR], "Herkes")],
        [("Kayıt", "kb-ana", "baslik", "metin"), ("Nesne", "kb-gizle-m", "nesne", "metin"), ("Seviye", ""), ("IP", "kb-gizle-t"), ("Zaman", "", "tarih", "tarih")],
        rows, toplu=[], diger=dm, ara_yer="Kullanıcı, kayıt ya da IP ara", cop=False, bos_ikon="fa-clipboard-list")
    sayfa(c + "denetim-izi/index.html", "denetim-izi.liste", "Denetim İzi", main)

    # ------------------------------------------------ sistem sağlığı
    CR = [("Yedekleme", "Her gün 03.00", "02.12.2026 03.00", "ok"), ("E-bülten eşitleme", "Saatte bir", "02.12.2026 16.00", "ok"), ("Duyuru süre kontrolü", "Her gün 00.05", "02.12.2026 00.05", "ok"),
          ("Etkinlik hatırlatma", "Her gün 09.00", "02.12.2026 09.00", "ok"), ("SMS kuyruğu", "5 dakikada bir", "02.12.2026 16.05", "hata"), ("Site haritası üretimi", "Her gün 02.00", "02.12.2026 02.00", "ok"),
          ("Önbellek temizliği", "Haftalık", "30.11.2026 04.00", "ok"), ("Analitik çekme", "Saatte bir", "02.12.2026 16.00", "ok")]
    rows = [satir(f"cr{i+1}", "aktif" if d == "ok" else "hata", a, f"#cr{i+1}", [h_ana(a, e(s), ikon="fa-clock-rotate-left"), h_durum("aktif" if d == "ok" else "hata", "Sağlıklı" if d == "ok" else "Uyarı"), h_tarih(t, "")], {"son": t}, a, sil=False).replace(f'href="#cr{i+1}"', 'href="index.html"') for i, (a, s, t, d) in enumerate(CR)]
    dm = f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <button type="button" data-durum-icin="aktif hata" data-bildir="Görev şimdi çalıştırıldı; sonuç birkaç saniye içinde">{ico("fa-play")}Şimdi Çalıştır</button>
      <button type="button" data-durum-icin="hata" data-bildir="Son 20 satır günlük: 2 zaman aşımı, 1 yeniden deneme">{ico("fa-terminal")}Günlüğü Gör</button>
    </div>
"""
    main = sayfa_basi("Sistem Sağlığı", "Site, formlar, entegrasyonlar, zamanlanmış görevler ve yedekleme · son kontrol 02.12.2026 16.05", btn_hedef("entegrasyonlar.liste", "Entegrasyonlar", "fa-plug")) + f"""
  <div class="kpi-grid">
    <div class="kpi-card ok"><div class="kpi-ico">{ico("fa-server")}</div><div><div class="kpi-num">%99,96</div><div class="kpi-lbl">Çalışma süresi (30 gün)</div><div class="kpi-delta flat">{ico("fa-bolt")}ort. yanıt 182 ms</div></div></div>
    <div class="kpi-card info"><div class="kpi-ico">{ico("fa-hard-drive")}</div><div><div class="kpi-num">2,4 GB</div><div class="kpi-lbl">Son yedek</div><div class="kpi-delta flat">{ico("fa-clock")}bugün 03.00</div></div></div>
    <div class="kpi-card"><div class="kpi-ico">{ico("fa-database")}</div><div><div class="kpi-num">%38</div><div class="kpi-lbl">Depolama kullanımı</div><div class="kpi-delta flat">{ico("fa-images")}medya 14,2 GB</div></div></div>
    <div class="kpi-card warm"><div class="kpi-ico">{ico("fa-triangle-exclamation")}</div><div><div class="kpi-num">1</div><div class="kpi-lbl">Uyarı</div><div class="kpi-delta down">{ico("fa-comment-sms")}SMS kuyruğu</div></div></div>
  </div>
  <div class="dash-2">
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-heart-pulse")}Bileşenler</h2></div><div>
      {"".join(f'<div class="sd-satir"><b>{a}</b><span>{b}</span>{pstat(c_, "Sağlıklı" if c_ == "ok" else "Uyarı")}</div>' for a, b, c_ in [("Web sunucusu", "nginx · 4 çekirdek · yük 0,42", "ok"), ("Veritabanı", "PostgreSQL · 112 bağlantı havuzu", "ok"), ("Önbellek", "Redis · isabet %94", "ok"), ("Dosya deposu", "S3 uyumlu · 14,2 GB", "ok"), ("E-posta", "SMTP · son 24 saatte 412 gönderim", "ok"), ("SMS", "2 yeniden deneme · zaman aşımı", "hata")])}
    </div></section>
    <section class="pnl-card"><div class="pc-head"><h2 class="pc-title">{ico("fa-shield-halved")}Güvenlik</h2></div><div>
      {"".join(f'<div class="sd-satir"><b>{a}</b><span>{b}</span>{pstat(c_, "Tamam" if c_ == "ok" else "Uyarı")}</div>' for a, b, c_ in [("SSL sertifikası", "Geçerlilik 21.08.2027", "ok"), ("İki adımlı doğrulama", f"{len(V.KULLANICILAR) - 1}/{len(V.KULLANICILAR)} kullanıcı", "ok"), ("Hatalı giriş", "Son 24 saatte 3 deneme · 1 kilit", "hata"), ("Panel sürümü", "trabzonfed-panel 1.0 · çekirdek referans", "ok")])}
    </div></section>
  </div>
""" + liste("cr", "görev", "Zamanlanmış görevler", [("aktif", "Sağlıklı"), ("hata", "Uyarı")], [], [("Görev", "kb-ana", "baslik", "metin"), ("Durum", ""), ("Son Çalışma", "", "son", "tarih")], rows, toplu=[], diger=dm, cop=False, ara_yer="Görev ara")
    sayfa(c + "sistem-sagligi/index.html", "sistem-sagligi.ana", "Sistem Sağlığı", main)

    # ------------------------------------------------ yakında, 403, 404
    def bos(yol, anahtar, h1, alt, h2, p_, ik, js=()):
        main = sayfa_basi(h1, alt, "") + f"""  <section class="pnl-card">
    <div class="pnl-empty"><div class="pe-ico">{ico(ik)}</div>
      <h2>{e(h2)}</h2>
      <p>{e(p_)}</p>
      <a class="pe-tag" data-hedef="kontrol-paneli.ana" href="#icerik">{ico("fa-gauge-high")}Kontrol Paneli'ne dön</a>
    </div>
  </section>"""
        sayfa(yol, anahtar, h1, main, js=js)
    bos(c + "yakinda.html", "kontrol-paneli.ana", "Ekran", '<span id="ykModul">Modül</span> · bu ekran sonraki aşamada', "Bu ekran sonraki aşamada", "Modül kayıtta açık; menü ve bağlantılar kayıttan geldiği için şimdiden çalışıyor.", "fa-screwdriver-wrench")
    bos(c + "kimlik-yetki/403.html", "kimlik-yetki.403", "Yetkiniz Yok", "Hata 403 · rolünüz bu ekranı açamıyor", "Bu ekran için yetkiniz yok", "Rolünüzün izin gruplarında bu ekran yok. Gerekirse Genel Sekreterlik'ten yetki isteyin.", "fa-ban")
    bos(c + "kimlik-yetki/404.html", "kimlik-yetki.404", "Sayfa Bulunamadı", "Hata 404 · adres yanlış, ekran taşınmış ya da modül kapatılmış", "Aradığınız ekran bulunamadı", "Ekranı üst bardaki aramayla (⌘K) bulabilirsiniz.", "fa-circle-question")

def talep_menu_basit():
    return f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <button type="button" data-durum-icin="yeni" data-bildir="Bildirim okundu sayıldı">{ico("fa-envelope-open")}Okundu Say</button>
      <button type="button" data-durum-icin="yanitlandi" data-bildir="Bildirim okunmadı olarak işaretlendi">{ico("fa-envelope")}Okunmadı Say</button>
      <button type="button" data-durum-icin="yeni yanitlandi" data-bildir="Bildirim arşivlendi">{ico("fa-box-archive")}Arşivle</button>
      <button type="button" data-durum-icin="arsivlendi" data-bildir="Bildirim arşivden çıkarıldı">{ico("fa-folder-open")}Arşivden Çıkar</button>
      <div class="pmenu-div" data-durum-icin="cop"></div>
      <button type="button" data-durum-icin="cop" data-geri-al>{ico("fa-rotate-left")}Çöpten Geri Al</button>
      <button type="button" class="danger" data-durum-icin="cop" data-kalici-sil>{ico("fa-trash-can")}Kalıcı Olarak Sil</button>
    </div>
"""
