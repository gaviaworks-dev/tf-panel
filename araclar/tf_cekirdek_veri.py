"""Referans çekirdek ekranlarındaki veri satırlarını TF verisiyle yeniden üretir; satır işaretlemesi referansla aynıdır."""
import datetime as dt, html
from bs4 import BeautifulSoup
import tf_veri as V

def e(s): return html.escape(str(s), quote=True)
def ikon(n): return f'<i aria-hidden="true" class="fa-solid {n}"></i>'

def zaman(dk):
    d = dt.datetime(2026, 11, 23, 16, 5) - dt.timedelta(minutes=dk)
    return d.strftime("%d.%m.%Y %H.%M")

def secim_yenile(s, suz, degerler, hepsi_ad=None):
    """kb-secim[data-suz] seçeneklerini satırlardaki değerlerle yeniden kurar (ilk 'Bütün …' düğmesi korunur)."""
    sec = s.select_one(f'.kb-secim[data-suz="{suz}"]')
    if not sec: return
    liste = sec.select_one('.kb-secim-liste')
    ilk = liste.select_one('button[data-deger=""]')
    ilk_h = str(ilk) if ilk else f'<button data-ad="{e(hepsi_ad or "Tümü")}" data-deger="" type="button">{e(hepsi_ad or "Tümü")}</button>'
    yeni = ilk_h + "".join(f'<button data-ad="{e(v)}" data-deger="{e(v)}" type="button">{e(v)}</button>' for v in degerler)
    liste.clear(); liste.append(BeautifulSoup(yeni, "html.parser"))

# ------------------------------------------------------------------ denetim izi
PSTAT = {"Yayımladı": "ok", "Oluşturdu": "ok", "Giriş yaptı": "off", "Güncelledi": "info", "Reddetti": "warm", "Ayar değiştirdi": "info", "Çöpe taşıdı": "warm",
         "Bildirim gönderdi": "ok", "Zamanladı": "wait", "Rol değiştirdi": "info", "Davet etti": "ok", "Taşıyarak sildi": "warm", "Dışa aktardı": "off",
         "Sıralamayı değiştirdi": "info", "Vitrine ekledi": "ok", "Vitrinden çıkardı": "warm", "Anahtarı kapattı": "warm", "Anahtar oluşturdu": "ok", "İzinleri değiştirdi": "info",
         "Düzeltme notu ekledi": "info", "Giriş reddedildi": "warm", "Yayına aldı": "ok", "Kalıcı sildi": "warm", "Anahtarı iptal etti": "warm", "Geri aldı": "ok",
         "Anahtarı açtı": "ok", "Onayladı": "ok", "Yanıtladı": "ok", "Durum değiştirdi": "info", "Not ekledi": "info", "Arşivledi": "info", "Toplu onayladı": "ok"}
TUR_IKON = {"Etkinlik": "fa-calendar-days", "Haber": "fa-newspaper", "Duyuru": "fa-bullhorn", "Dernek": "fa-landmark-flag", "Kurumsal sayfa": "fa-building-columns",
            "Kurul üyesi": "fa-user-tie", "Medya": "fa-photo-film", "Kategori": "fa-sitemap", "Vitrin": "fa-table-cells-large", "Başvuru": "fa-file-signature",
            "Mesaj": "fa-envelope", "Kullanıcı": "fa-user", "İzin grubu": "fa-layer-group", "Site ayarı": "fa-sliders", "Özellik anahtarı": "fa-toggle-on",
            "API anahtarı": "fa-key", "Entegrasyon": "fa-plug", "Yasal metin": "fa-scale-balanced", "Oturum": "fa-right-to-bracket", "Dışa aktarım": "fa-file-export",
            "E-bülten": "fa-envelope-open-text", "Belge": "fa-file-shield"}

def denetim_olaylari():
    H, ET, DE, DU = V.HABERLER, V.ETKINLIKLER, V.DERNEKLER, V.DUYURULAR
    o = []  # (sekme, işlem, tür, başlık, ayrıntı, kişi)
    p = ["Mehmet Koçak", "Ayşe Yıldız", "Sibel Arslan", "Elif Aras", "Burak Tan", "Ece Demirel", "Selin Aydemir", "Kerem Aksoy", "Can Demir", "Deniz Kara", "Mert Yalın", "Zeynep Ak", "Ozan Er", "Kaan Yücel", "Murat Tekin", "Hakan Uysal"]
    o += [("icerik", "Yayımladı", "Haber", H[i]["baslik"], "Durum: taslak → yayında · vitrin önerildi", p[i % 4]) for i in range(5)]
    o += [("icerik", "Yayımladı", "Etkinlik", ET[i]["baslik"], f"Takvim: {ET[i]['tarih'][:10]} · {ET[i]['yer'][:34]}", p[(i + 1) % 4]) for i in range(4)]
    o += [("icerik", "Oluşturdu", "Duyuru", DU[i]["baslik"], f"Kategori: {DU[i]['kat_ad']} · bitiş {DU[i]['bitis']}", p[i % 3]) for i in range(4)]
    o += [("icerik", "Güncelledi", "Dernek", DE[i]["ad"], "Yetkililer, iletişim bilgileri · önceki hal sürüm geçmişinde", "Burak Tan") for i in range(4)]
    o += [("icerik", "Zamanladı", "Etkinlik", ET[5]["baslik"], "Yayın: 01.12.2026 09.00 · hatırlatma e-postası açık", "Ayşe Yıldız"),
          ("icerik", "Zamanladı", "Duyuru", "Olağan Genel Kurul çağrısı ve gündem", "Yayın: 14.02.2027 10.00 · ana sayfa bandı", "Selin Aydemir"),
          ("icerik", "Bildirim gönderdi", "E-bülten", "Haftalık E-Bülten · 20 Kasım", "4.212 abone · açılma %41", "Ece Demirel"),
          ("icerik", "Bildirim gönderdi", "Etkinlik", "Hamsi Şenliği ve Hemşehri Buluşması", "Kayıtlılara hatırlatma · 612 kişi", "Ece Demirel"),
          ("icerik", "Bildirim gönderdi", "E-bülten", "Burs başvuru dönemi başladı", "Gençlik listesi · 1.380 abone", "Ece Demirel"),
          ("icerik", "Taşıyarak sildi", "Kategori", "Etkinlik › Gece ve buluşma", "· 6 etkinlik “Hemşehri buluşması” kategorisine taşındı · çöpe", "Ayşe Yıldız"),
          ("icerik", "Taşıyarak sildi", "Kategori", "Dernek türü › Belde", "· 2 dernek “İlçe merkezi” alt kategorisine taşındı · çöpe", "Selin Aydemir"),
          ("icerik", "Sıralamayı değiştirdi", "Vitrin", "Ana sayfa slaytları · 4 slayt", "Sıra: Tanıtım Günleri 2 → 1", "Ayşe Yıldız"),
          ("icerik", "Vitrine ekledi", "Vitrin", ET[9]["baslik"], "Ana sayfa · yaklaşan etkinlikler bandı", "Mehmet Koçak"),
          ("icerik", "Vitrinden çıkardı", "Vitrin", "Burs fonu 2026–2027", "Kampanya hedefe ulaştı · slayt kaldırıldı", "Ayşe Yıldız"),
          ("icerik", "Düzeltme notu ekledi", "Haber", H[2]["baslik"], "Teslim tarihi 28 → 30 Kasım olarak düzeltildi", "Sibel Arslan"),
          ("icerik", "Çöpe taşıdı", "Medya", "Tanıtım Günleri · tekrar yüklenen albüm", "Görsel, galeri (14 görsel) · geri alınabilir", "Can Demir"),
          ("icerik", "Kalıcı sildi", "Medya", "Test videosu", "Çöpte 30 gün · e-posta kodu", "Selin Aydemir"),
          ("icerik", "Geri aldı", "Haber", H[7]["baslik"], "Çöpten geri alındı · durum: taslak", "Mehmet Koçak"),
          ("icerik", "Güncelledi", "Kurumsal sayfa", "Genel Başkan Mesajı", "Metin ve portre · İsmail Turgut Öksüz", "Ayşe Yıldız"),
          ("icerik", "Oluşturdu", "Kurul üyesi", "Danışma Kurulu Üyesi", "Kurul: Danışma · sıra 4", "Selin Aydemir"),
          ("icerik", "Güncelledi", "Belge", "2025 Gelir–Gider Tablosu", "PDF yenilendi · 240 KB", "Ayşe Yıldız"),
          ("icerik", "Oluşturdu", "Medya", "Uzungöl kampından kareler", "Albüm · 24 fotoğraf · kapak web ve mobil", "Can Demir")]
    B = V.BASVURULAR
    o += [("ai", "Onayladı", "Başvuru", f"{B[i]['id'].upper()} · {B[i]['tur_ad']} · {B[i]['kim']}", "Durum: inceleniyor → yanıtlandı · başvurana e-posta", "Ece Demirel") for i in range(0, 15, 3)]
    o += [("ai", "Reddetti", "Başvuru", f"{B[i]['id'].upper()} · {B[i]['tur_ad']} · {B[i]['kim']}", "Gerekçe: belge eksik, süre doldu", "Ece Demirel") for i in range(1, 13, 4)]
    o += [("ai", "Yanıtladı", "Mesaj", V.MESAJLAR[i]["konu"], f"{V.MESAJLAR[i]['ad']} · hazır yanıt: teşekkür ve bilgilendirme", "Ece Demirel") for i in range(4)]
    o += [("ai", "Not ekledi", "Başvuru", f"{B[4]['id'].upper()} · {B[4]['tur_ad']}", "İç not: gelir belgesi istendi", "Kerem Aksoy"),
          ("ai", "Toplu onayladı", "Başvuru", "TF Kart başvuruları · 12 kayıt", "Durum: inceleniyor → yanıtlandı", "Ayşe Yıldız"),
          ("ai", "Arşivledi", "Mesaj", "Fotoğraf kullanım izni", "Durum: yanıtlandı → arşivlendi", "Ece Demirel")]
    o += [("yetki", "Rol değiştirdi", "Kullanıcı", "Burak Tan", "Rol: Editör → Dernek Sorumlusu · kapsam Maçkalılar Derneği · e-posta kodu", "Selin Aydemir"),
          ("yetki", "Rol değiştirdi", "Kullanıcı", "Can Demir", "Rol: Analist → Editör · e-posta kodu", "Selin Aydemir"),
          ("yetki", "Davet etti", "Kullanıcı", "Arda Kılınç", "Rol: Dernek Sorumlusu · kapsam Ofluların Dayanışma Derneği", "Ayşe Yıldız"),
          ("yetki", "Davet etti", "Kullanıcı", "Nilay Ersoy", "Rol: Başvuru Sorumlusu", "Selin Aydemir"),
          ("yetki", "İzinleri değiştirdi", "İzin grubu", "Mesaj ve başvuru", "+ Dışa aktar · e-posta kodu", "Selin Aydemir"),
          ("yetki", "Anahtar oluşturdu", "API anahtarı", "Dernek sitesi entegrasyon denemesi", "Kapsam: icerik:oku · tf_live_••••3f9a · e-posta kodu", "Selin Aydemir"),
          ("yetki", "Anahtarı iptal etti", "API anahtarı", "Dernek sitesi eklentisi 3.2 (eski)", "Son kullanım 12.10.2026 · e-posta kodu", "Selin Aydemir")]
    o += [("ayar", "Ayar değiştirdi", "Site ayarı", "İletişim · çalışma saatleri", "Hafta içi 09.00–18.00 → 09.00–17.30", "Ayşe Yıldız"),
          ("ayar", "Ayar değiştirdi", "Site ayarı", "Bağış · IBAN", "Yeni hesap eklendi · e-posta kodu", "Selin Aydemir"),
          ("ayar", "Ayar değiştirdi", "Site ayarı", "Formlar · KVKK onayı", "Bütün formlarda zorunlu", "Selin Aydemir"),
          ("ayar", "Anahtarı kapattı", "Özellik anahtarı", "TF Kart dijital başvuru", "açık → kapalı · önbellek yenilendi", "Selin Aydemir"),
          ("ayar", "Anahtarı açtı", "Özellik anahtarı", "Etkinlik kayıt formu", "kapalı → açık", "Ayşe Yıldız"),
          ("ayar", "Yayına aldı", "Yasal metin", "Aydınlatma Metni v1.3", "Esaslı değişiklik · üyelerden yeniden onay", "Selin Aydemir"),
          ("ayar", "Ayar değiştirdi", "Entegrasyon", "SMS servisi", "Yeniden deneme: 3 → 5", "Selin Aydemir")]
    o += [("oturum", "Giriş yaptı", "Oturum", n, "Web · İstanbul · iki adımlı doğrulama", n) for n in ["Selin Aydemir", "Ayşe Yıldız", "Mehmet Koçak", "Burak Tan", "Ece Demirel", "Kerem Aksoy"]]
    o += [("oturum", "Giriş reddedildi", "Oturum", "Tolga Bayram", "Hesap askıda · 3 deneme", "Tolga Bayram"),
          ("oturum", "Dışa aktardı", "Dışa aktarım", "Başvurular · CSV · 87 kayıt", "Süzgeç: son 30 gün", "Kerem Aksoy"),
          ("oturum", "Dışa aktardı", "Dışa aktarım", "Dernek dizini · JSON · 24 kayıt", "Bütün sütunlar", "Kerem Aksoy")]
    return o

def denetim_index(s):
    ol = denetim_olaylari()
    sira = sorted(range(len(ol)), key=lambda i: (i * 37) % len(ol))
    rows = []
    for n, i in enumerate(sira):
        sek, isl, tur, bas, ay, kisi = ol[i]
        sid = f"dn-{n + 1:02d}"; ip = f"203.0.113.{40 + (n * 7) % 60}"; req = f"req_{(n * 2654435761) % 0xffffffff:08x}"
        mask = " ".join(x[0] + "***" for x in kisi.split())
        rows.append(
            f'<tr data-ara="{e(bas)} {e(isl)} {e(tur)} {e(ay)} {req} " data-durum="{sek}" data-href="kayit.html?id={sid}" data-islem="{e(isl)}" data-kisi="{e(kisi)}" data-satir="{sid}" data-tur="{e(tur)}">'
            f'<td class="kb-ana"><div class="rcp-cell"><div class="rcp-id"><div class="rcp-name" title="{e(bas)}">{e(bas)}</div>'
            f'<div class="rcp-by" title="{e(ay)}">{ikon(TUR_IKON.get(tur, "fa-circle"))}{e(tur)} · <span data-roller="super gyy">{e(kisi)}</span><span data-roller="analist">{e(mask)}</span> · {e(ay)}</div></div></div></td>'
            f'<td><span class="pstat {PSTAT.get(isl, "info")}">{e(isl)}</span></td><td><span class="kb-tarih">{zaman(n * 23 + 4)}</span></td>'
            f'<td class="kb-gizle-t"><span data-roller="super gyy">{ip}</span><span data-roller="analist">203.0.113.•••</span></td>'
            f'<td class="kb-gizle-t"><span class="kb-tarih muted">{req}</span></td>'
            f'<td><div class="row-acts"><a aria-label="Görüntüle: {e(bas)}" class="ia-btn" data-hedef="denetim-izi.kayit" data-hedef-ek="?id={sid}" href="kayit.html?id={sid}" title="Görüntüle">{ikon("fa-eye")}</a>'
            f'<button aria-expanded="false" aria-haspopup="true" aria-label="Diğer işlemler" class="ia-btn" data-diger="" title="Diğer" type="button">{ikon("fa-ellipsis")}</button></div></td></tr>')
    tb = s.select_one("tbody[data-satirlar]"); tb.clear(); tb.append(BeautifulSoup("".join(rows), "html.parser"))
    for c in s.select('.chip[data-sekme="ai"]'):
        for t in c.find_all(string=True):
            if "AI" in t: t.replace_with(t.replace("AI ve Otomatik Yayın", "Başvuru ve Mesaj"))
    secim_yenile(s, "kisi", sorted({x[5] for x in ol}))
    secim_yenile(s, "islem", sorted({x[1] for x in ol}))
    secim_yenile(s, "tur", sorted({x[2] for x in ol}))

ISLEYICI = {"cekirdek/denetim-izi/index.html": denetim_index}
