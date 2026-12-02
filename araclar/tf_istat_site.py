"""Site İstatistikleri — referans cekirdek/raporlar/site.html iskeleti korunur (başlık, durum bantları, sekmeli kart,
dışa aktarım şablonu, boş durum); sekmeler ve içerik federasyon sitesine göre, tutarlı sayılarla yeniden yazılır.
Dönem: son 30 gün (03.11–02.12.2026). Bütün toplamlar birbirini tutar (kanal = oturum, il = kullanıcı, grup = görüntüleme)."""
import random, re
from bs4 import BeautifulSoup
from tf_ortak import *
from tf_istat_ortak import *
import tf_veri as V
import tf_istat_dernek as TD

R = random.Random(612)
YOL = "cekirdek/raporlar/site.html"
GUN = ["03 Kas"] + [f"{d:02d}" for d in range(4, 31)] + ["01 Ara", "02 Ara"]
KUL, OTU, GOR = 48_620, 79_340, 214_860


def _gunluk(top, tepe):
    """30 günlük seri: hafta sonu düşük, duyuru günlerinde tepe; toplamı top."""
    w = []
    for i in range(30):
        g = (i + 1) % 7  # 03.11.2026 Salı
        x = .78 if g in (5, 6) else 1.0
        x *= 1 + tepe.get(i, 0)
        w.append(x * R.uniform(.92, 1.08))
    s = sum(w)
    v = [round(top * a / s) for a in w]
    v[-1] += top - sum(v)
    return v


def _sayfalar():
    """Sayfa listesi (sayfalı tablo): başlık, yol, grup, görüntüleme…"""
    s = [("Ana sayfa", "/", "anasayfa", 38_200, 49, 41, 22, 58)]
    for h in sorted([h for h in V.HABERLER if h["durum"] == "yayinda"], key=lambda h: -h["okunma"])[:12]:
        s.append((h["baslik"], f"/haberler/{slug(h['baslik'])[:38]}", "haber", round(h["okunma"] * .62), R.randint(95, 250), R.randint(38, 76), R.randint(40, 70), R.randint(48, 80)))
    for x in V.ETKINLIKLER[:8]:
        s.append((x["baslik"], f"/etkinlikler/{slug(x['baslik'])[:38]}", "etkinlik", R.randint(1400, 6200), R.randint(60, 170), R.randint(30, 66), R.randint(35, 62), R.randint(52, 84)))
    s += [("Etkinlik takvimi", "/etkinlikler", "etkinlik", 9_840, 71, 18, 24, 46), ("Dernekler", "/dernekler", "dernek", 9_800, 88, 16, 21, 63),
          ("18 İlçe", "/ilceler", "dernek", 4_310, 64, 12, 19, 55), ("Burs başvurusu", "/burs", "basvuru", 6_840, 212, 44, 31, 71),
          ("TF Kart", "/tf-kart", "kariyer", 5_910, 136, 39, 28, 62), ("İş ve staj ilanları", "/kariyer/ilanlar", "kariyer", 4_620, 118, 27, 33, 58),
          ("Federasyona katılım", "/katilim", "basvuru", 1_260, 154, 21, 36, 69), ("Gönüllü ol", "/gonullu", "basvuru", 2_140, 96, 18, 41, 57),
          ("İletişim", "/iletisim", "kurumsal", 3_480, 58, 14, 52, 49), ("Hakkımızda", "/hakkimizda", "kurumsal", 3_920, 104, 22, 46, 61),
          ("Yönetim Kurulu", "/yonetim", "kurumsal", 2_740, 77, 11, 38, 66), ("Yaylalar", "/kultur/yaylalar", "kultur", 6_480, 168, 47, 39, 74),
          ("Kültürel miras", "/kultur/miras", "kultur", 3_910, 151, 33, 37, 70), ("Trabzon mutfağı", "/kultur/mutfak", "kultur", 5_260, 143, 51, 42, 77),
          ("Trabzon ağzı sözlüğü", "/kultur/sozluk", "kultur", 4_180, 189, 46, 35, 81), ("Büyüklerimiz", "/kultur/buyuklerimiz", "kultur", 2_870, 132, 29, 40, 68),
          ("Taziye ve mutlu günler", "/taziye", "haber", 3_260, 54, 24, 47, 52), ("Memleket ürünleri", "/kariyer/urunler", "kariyer", 2_140, 92, 19, 44, 55)]
    return s


def _paneller():
    D = TD.D
    TD._zengin()
    gunluk = _gunluk(KUL, {13: .55, 14: .35, 24: .4, 25: .25})
    gunluk_once = [round(v * R.uniform(.74, .9)) for v in gunluk]
    yeni = round(KUL * .62)
    ay_kul = [31_200, 29_800, 30_400, 33_900, 35_100, 37_800, 44_600, 47_900, 39_200, 41_300, 40_100, KUL]
    ay_once = [round(v * R.uniform(.78, .9)) for v in ay_kul]

    # ---- Genel Bakış
    simdi = [R.randint(38, 66) for _ in range(29)] + [64]
    isi_gun = [("Pzt", [12, 4, 38, 61, 66, 72, 84, 49]), ("Sal", [11, 4, 41, 63, 64, 70, 86, 51]), ("Çar", [12, 5, 40, 60, 62, 74, 88, 50]),
               ("Per", [13, 4, 39, 62, 66, 76, 91, 55]), ("Cum", [15, 6, 36, 58, 61, 69, 80, 62]), ("Cmt", [21, 9, 22, 47, 63, 68, 74, 66]),
               ("Paz", [19, 8, 18, 44, 66, 71, 96, 58])]
    canli = [(h["baslik"], h["kat_ad"], c, k) for h, c, k in zip(sorted([h for h in V.HABERLER if h["durum"] == "yayinda"], key=lambda h: -h["okunma"])[:4], [14, 9, 7, 5], ["Facebook", "Arama", "Doğrudan", "WhatsApp"])]
    canli.insert(0, ("Ana sayfa", "trabzonlularfederasyonu.org", 17, "Doğrudan"))
    canli_s = [[hucre_ad(b, f"{e(a)} · 16.05", "fa-house" if b == "Ana sayfa" else "fa-newspaper"), str(c), k, f"%{ond(c * 100 / 64)}"] for b, a, c, k in canli]
    genel = ('<div class="pc-body">'
             + kpi([("info", "fa-users", sayi(KUL), "Kullanıcı", "up", "fa-arrow-trend-up", f"+%21 · %62’si yeni"),
                    ("", "fa-arrow-right-to-bracket", sayi(OTU), "Oturum", "up", "fa-arrow-trend-up", "+%18 önceki 30 gün"),
                    ("ok", "fa-eye", sayi(GOR), "Sayfa Görüntüleme", "up", "fa-arrow-trend-up", f"+%24 · oturumda {ond(GOR / OTU)}"),
                    ("", "fa-stopwatch", "3 dk 06 sn", "Ortalama Oturum Süresi", "up", "fa-arrow-trend-up", "+14 sn"),
                    ("", "fa-person-walking-arrow-right", "%38,4", "Hemen Çıkma", "up", "fa-arrow-trend-down", "−3,1 puan (iyi)")])
             + ikili(tt("fa-chart-line", "Günlük Kullanıcı", f"bu dönem {sayi(KUL)} · önceki {sayi(sum(gunluk_once))}") + cizgi("Bu Dönem", gunluk, GUN, gunluk_once, "Önceki Dönem", "kullanıcı"),
                     tt("fa-signal", "Şu An Sitede", "son 30 dakika · 16.05")
                     + kpi([("ok", "fa-signal", "64", "Ziyaretçi", "up", "fa-arrow-trend-up", "+%9 son 1 saat")], "k1")[len('<div class="kpi-grid k1">'):-len("</div>")]
                     + bosluk(sutun("Son 30 dakikada dakika dakika sitedeki ziyaretçi", [("", v, str(v)) for v in simdi], mini=True))
                     + bosluk(tt("fa-user-plus", "Yeni ve Geri Dönen", "kullanıcı")
                              + halka("Yeni ve geri dönen kullanıcı", [("Yeni", yeni), ("Geri dönen", KUL - yeni)], sayi(KUL), "kullanıcı")))
             + bosluk(tt("fa-table-cells", "Gün × Saat", "oturum yoğunluğu · 100 en yoğun saat")
                      + isi("Gün", ["00–03", "03–06", "06–09", "09–12", "12–15", "15–18", "18–21", "21–24"], isi_gun, str, "Gün ve saate göre oturum yoğunluğu"))
             + bosluk(tt("fa-calendar", "Aylık Kullanıcı · Son 12 Ay", "2026 ve 2025") + cizgi("2026", ay_kul, V.AYLAR12, ay_once, "2025", "kullanıcı"))
             + '</div>'
             + tablo_bas("fa-bolt", "Şu An En Çok Bakılan", "son 30 dakika · 16.05")
             + tablo([("Sayfa", "kb-ana"), ("Şu An", "say"), ("Ana Kaynak", "kb-gizle-m"), ("Ziyaretçilerin Payı", "say kb-gizle-t")], canli_s))

    # ---- Kaynaklar
    KANAL = [("Organik arama", 31_120, "fa-magnifying-glass", "Google, Yandex, Bing", 64, 176, 36.2, 1.6, 22),
             ("Doğrudan", 19_840, "fa-arrow-right-to-bracket", "Adres yazarak, yer imi, QR", 41, 214, 31.8, 1.9, 9),
             ("Sosyal", 15_260, "fa-share-nodes", "Facebook, Instagram, WhatsApp ve diğerleri", 71, 124, 47.6, 1.1, 34),
             ("Yönlendiren", 6_410, "fa-link", "Belediye, üniversite, dernek ve haber siteleri", 58, 168, 39.4, 1.7, 15),
             ("E-bülten", 4_380, "fa-envelope-open-text", "Aylık bülten ve duyurular", 12, 232, 28.1, 3.4, 26),
             ("SMS ve QR", 2_330, "fa-qrcode", "Etkinlik hatırlatması, afiş", 33, 141, 35.0, 2.2, 41)]
    kanal_s = [[hucre_ad(a, alt, ik), sayi(o), sayi(round(o * .61)), f"%{y}", sure(sr), f"%{ond(hc)}", f"%{ond(dn)}", degisim(dg)] for a, o, ik, alt, y, sr, hc, dn, dg in KANAL]
    SOSYAL = [("Facebook", 5_420), ("Instagram", 4_180), ("WhatsApp", 3_260), ("YouTube", 1_040), ("X", 820), ("TikTok", 380), ("LinkedIn", 160)]
    YON = [("trabzon.bel.tr", 1_420, "Belediye · etkinlik duyuruları"), ("Dernek siteleri", 1_310, "24 üye dernekten bağlantı"), ("61saat.com", 980, "Yerel haber"),
           ("ktu.edu.tr", 860, "Burs ve kariyer duyurusu"), ("tr.wikipedia.org", 640, "Federasyon maddesi"), ("karadenizgazete.com.tr", 520, "Yerel haber"),
           ("trabzon.gov.tr", 380, "Valilik · tanıtım günleri"), ("Diğer", 300, "41 site")]
    KAMP = [("Kasım bülteni", "e-bülten", 2_910, 4.1, 78), ("Tanıtım Günleri duyurusu", "e-bülten", 1_470, 3.2, 31), ("Hamsi Şenliği hatırlatması", "sms", 1_240, 2.6, 0),
            ("Tanıtım Günleri afişi", "qr", 1_090, 1.9, 0), ("Burs dönemi paylaşımı", "sosyal", 2_380, 5.8, 96), ("TF Kart tanıtımı", "sosyal", 1_620, 4.4, 61)]
    kamp_s = [({"ad": a, "otu": o, "don": round(d * 10), "gon": g, "kanal": k},
               [hucre_ad(a, f"utm_campaign={slug(a)[:28]}", "fa-bullhorn"), f'<td class="kb-gizle-m">{ {"e-bülten": "E-bülten", "sms": "SMS", "qr": "QR afiş", "sosyal": "Sosyal"}[k]}</td>',
                f'<td class="say">{sayi(o)}</td>', f'<td class="say kb-gizle-t">%{ond(d)}</td>', f'<td class="say kb-gizle-t">{g or "—"}</td>'], a, "hepsi") for a, k, o, d, g in KAMP]
    kaynak = ('<div class="pc-body">'
              + ikili(tt("fa-chart-pie", "Kanal Payı", "oturum") + halka("Kanala göre oturum payı", [(a, o) for a, o, *_ in KANAL], sayi(OTU), "oturum"),
                      tt("fa-share-nodes", "Sosyal Mecralar", f"oturum · {len(SOSYAL)} mecra · {sayi(15_260)}")
                      + yatay("Sosyal mecraya göre oturum", SOSYAL, ["fa-brands fa-facebook", "fa-brands fa-instagram", "fa-brands fa-whatsapp", "fa-brands fa-youtube", "fa-brands fa-x-twitter", "fa-brands fa-tiktok", "fa-brands fa-linkedin"], kisa_=False))
              + bosluk(ikili(tt("fa-magnifying-glass", "Arama Motoru", f"oturum · {sayi(31_120)}")
                             + yatay("Arama motoruna göre oturum", [("Google", 29_480), ("Yandex", 1_140), ("Bing", 410), ("DuckDuckGo", 90)],
                                     ["fa-brands fa-google", "fa-brands fa-yandex", "fa-brands fa-microsoft", "fa-solid fa-magnifying-glass"], kisa_=False),
                             tt("fa-link", "Yönlendiren Siteler", f"oturum · {sayi(6_410)}") + yatay("Yönlendiren siteye göre oturum", [(a, o) for a, o, _ in YON], kisa_=False)))
              + '</div>'
              + tablo_bas("fa-route", "Kanal Dökümü", f"{len(KANAL)} kanal · {sayi(OTU)} oturum")
              + tablo([("Kanal", "kb-ana"), ("Oturum", "say"), ("Kullanıcı", "say kb-gizle-m"), ("Yeni", "say kb-gizle-t"), ("Ort. Süre", "say kb-gizle-t"),
                       ("Hemen Çıkma", "say kb-gizle-t"), ("Dönüşüm", "say kb-gizle-m"), ("Değişim", "say")], kanal_s)
              + istat_liste("spKmp", "kampanya", "Kampanyalar", "fa-bullhorn", "UTM etiketli bağlantılar",
                            [("Kampanya", "kb-ana", "ad", "metin"), ("Kanal", "kb-gizle-m"), ("Oturum", "say", "otu", "sayi"), ("Dönüşüm", "say kb-gizle-t", "don", "sayi"), ("Form", "say kb-gizle-t", "gon", "sayi")],
                            kamp_s, [("kanal", "Kanal:", [("e-bülten", "E-bülten", 2), ("sms", "SMS", 1), ("qr", "QR afiş", 1), ("sosyal", "Sosyal", 2)], "Bütün Kanallar")],
                            ara_yer="Kampanya ara"))

    # ---- Sayfalar (sayfalı)
    GRUP = {"anasayfa": "Ana sayfa", "haber": "Haberler", "etkinlik": "Etkinlikler", "dernek": "Dernekler", "kultur": "Kültür", "basvuru": "Başvuru ve formlar",
            "kariyer": "Kariyer ve TF Kart", "kurumsal": "Kurumsal"}
    GRUP_TOP = [("Haberler", 44_600), ("Ana sayfa", 38_200), ("Etkinlikler", 31_900), ("Dernekler", 26_400), ("Kültür", 22_700),
                ("Başvuru · kariyer · kurumsal", 18_300 + 15_100 + 12_300 + 5_360)]  # halka en çok 6 dilim (renk paleti)
    sy = _sayfalar()
    sy_s = []
    for b, yol, g, gor, sr, gir, cik, kay in sy:
        sy_s.append(({"ad": b, "grup": g, "gor": gor, "kul": round(gor * .74), "sure": sr, "giris": gir, "cikis": cik, "kaydirma": kay},
                     [hucre_ad(b, e(yol), "fa-house" if g == "anasayfa" else "fa-file-lines"), f'<td class="kb-gizle-m">{GRUP[g]}</td>', f'<td class="say">{sayi(gor)}</td>',
                      f'<td class="say kb-gizle-m">{sayi(round(gor * .74))}</td>', f'<td class="say kb-gizle-t">{sure(sr)}</td>', f'<td class="say kb-gizle-t">%{gir}</td>',
                      f'<td class="say kb-gizle-t">%{cik}</td>', f'<td class="say kb-gizle-t">%{kay}</td>'], f"{b} {yol} {GRUP[g]}", "hepsi"))
    sayfa_ = ('<div class="pc-body">'
              + ikili(tt("fa-layer-group", "Sayfa Grubu", "görüntüleme payı") + halka("Sayfa grubuna göre görüntüleme payı", GRUP_TOP, sayi(GOR), "görüntüleme"),
                      tt("fa-shoe-prints", "Ana Sayfadan Sonra", "sonraki adım · ana sayfa oturumları")
                      + yatay("Ana sayfadan sonraki adım", [("Etkinlik takvimi", 4_120), ("Haberler", 3_860), ("Dernekler", 2_940), ("Burs başvurusu", 1_780), ("TF Kart", 1_410), ("Siteden çıktı", 5_270)], kisa_=False))
              + bosluk(ikili(tt("fa-right-to-bracket", "Giriş Sayfaları", "oturumun başladığı sayfa")
                             + yatay("En çok giriş yapılan sayfalar", [(b, round(gor * gir / 100), f"giriş oranı %{gir}") for b, _, _, gor, _, gir, _, _ in sorted(sy, key=lambda z: -z[3] * z[5])[:7]], kisa_=False, oran=False),
                             tt("fa-right-from-bracket", "Çıkış Sayfaları", "oturumun bittiği sayfa")
                             + yatay("En çok çıkış yapılan sayfalar", [(b, round(gor * cik / 100), f"çıkış oranı %{cik}") for b, _, _, gor, _, _, cik, _ in sorted(sy, key=lambda z: -z[3] * z[6])[:7]], kisa_=False, oran=False)))
              + '</div>'
              + istat_liste("spSy", "sayfa", "Bütün Sayfalar", "fa-file-lines", f"{len(sy)} sayfa · sayfa görüntüleme",
                            [("Sayfa", "kb-ana", "ad", "metin"), ("Grup", "kb-gizle-m"), ("Görüntüleme", "say", "gor", "sayi"), ("Kullanıcı", "say kb-gizle-m", "kul", "sayi"),
                             ("Ort. Süre", "say kb-gizle-t", "sure", "sayi"), ("Giriş", "say kb-gizle-t", "giris", "sayi"), ("Çıkış", "say kb-gizle-t", "cikis", "sayi"),
                             ("Kaydırma", "say kb-gizle-t", "kaydirma", "sayi")],
                            sorted(sy_s, key=lambda z: -z[0]["gor"]), [("grup", "Grup:", [(k, a, sum(1 for z in sy if z[2] == k)) for k, a in GRUP.items()], "Bütün Gruplar")],
                            ara_yer="Sayfa adı ya da adres ara"))

    # ---- İçerik (modüllere göre)
    web30 = [(x, max(40, round(x["web"] / 12))) for x in D]
    MOD = [("Haberler ve Gündem", "fa-newspaper", len(V.HABERLER), 44_600, 128, 1_840, 26), ("Etkinlikler", "fa-calendar-days", len(V.ETKINLIKLER), 31_900, 96, 1_310, 31),
           ("Dernek profilleri", "fa-landmark-flag", len(D), sum(v for _, v in web30), 88, 214, 12), ("İlçe sayfaları", "fa-map", 18, 9_560, 72, 96, 8),
           ("Yaylalar", "fa-mountain-sun", len(V.YAYLALAR), 6_480, 168, 402, 19), ("Kültürel miras", "fa-landmark", len(V.MIRAS), 3_910, 151, 118, 6),
           ("Trabzon mutfağı", "fa-utensils", len(V.TARIFLER), 5_260, 143, 386, 22), ("Trabzon ağzı sözlüğü", "fa-book", len(V.SOZLUK), 4_180, 189, 271, 14),
           ("Büyüklerimiz", "fa-user-graduate", len(V.BUYUKLER), 2_870, 132, 88, 4), ("Medya ve galeri", "fa-photo-film", len(V.MEDYA), 7_320, 61, 512, 17),
           ("İş ve staj ilanları", "fa-briefcase", len(V.ILANLAR), 4_620, 118, 133, 11), ("Memleket ürünleri", "fa-basket-shopping", len(V.URUNLER), 2_140, 92, 64, -3),
           ("Taziye ve mutlu günler", "fa-dove", len(V.VEFAT), 3_260, 54, 410, 2)]
    mod_s = [({"ad": a, "icerik": n, "gor": g, "sure": s, "pay": p, "dg": d},
              [hucre_ad(a, f"{n} içerik", ik), f'<td class="say kb-gizle-m">{n}</td>', f'<td class="say">{sayi(g)}</td>', f'<td class="say kb-gizle-m">{sayi(round(g / max(n, 1)))}</td>',
               f'<td class="say kb-gizle-t">{sure(s)}</td>', f'<td class="say kb-gizle-t">{sayi(p)}</td>', f'<td class="say">{degisim(d)}</td>'], a, "hepsi") for a, ik, n, g, s, p, d in MOD]
    ilce_gor = {}
    for x, v in web30:
        ilce_gor[x["ilce"]] = ilce_gor.get(x["ilce"], 0) + v
    icerik = ('<div class="pc-body">'
              + ikili(tt("fa-landmark-flag", "En Çok Bakılan Dernek Profilleri", "görüntüleme · 30 gün")
                      + yatay("Görüntülemeye göre dernek profilleri", [(x["ad"], v, f'{e(x["tur_ad"])} · {e(x["ilce"])} · {e(x["sehir"])}') for x, v in sorted(web30, key=lambda z: -z[1])[:8]], kisa_=False, oran=False),
                      tt("fa-map", "İlçe Sayfaları", "görüntüleme · 30 gün")
                      + yatay("Görüntülemeye göre ilçe sayfaları", [("Ortahisar", 1_840), ("Çaykara", 1_120), ("Akçaabat", 980), ("Of", 760), ("Maçka", 690), ("Sürmene", 610), ("Araklı", 540), ("Diğer 11 ilçe", 3_020)], kisa_=False))
              + bosluk(ikili(tt("fa-calendar-check", "Etkinlik Sayfası Dönüşümü", "görüntülemeden ‘Takvime ekle’ ve ‘Katılacağım’a")
                             + tablo([("Etkinlik", "kb-ana"), ("Görüntüleme", "say"), ("Takvime Ekle", "say kb-gizle-m"), ("Dönüşüm", "say")],
                                     [[hucre_ad(x["baslik"], f'{e(x["tarih"][:10])} · {e(x["yer"])}', "fa-calendar-days"), sayi(g), sayi(t), f"%{ond(t * 100 / g)}"]
                                      for x, g, t in zip(V.ETKINLIKLER[:5], [6_180, 4_920, 3_760, 2_840, 1_960], [412, 288, 241, 138, 96])]),
                             tt("fa-share-from-square", "Paylaşım", "içerik türüne göre paylaşım")
                             + yatay("İçerik türüne göre paylaşım", [(a, p, f"{n} içerik") for a, _, n, _, _, p, _ in sorted(MOD, key=lambda z: -z[5])[:7]], kisa_=False)))
              + '</div>'
              + istat_liste("spMod", "bölüm", "Site Bölümleri", "fa-sitemap", f"{len(MOD)} bölüm · 30 gün",
                            [("Bölüm", "kb-ana", "ad", "metin"), ("İçerik", "say kb-gizle-m", "icerik", "sayi"), ("Görüntüleme", "say", "gor", "sayi"), ("İçerik Başına", "say kb-gizle-m"),
                             ("Ort. Süre", "say kb-gizle-t", "sure", "sayi"), ("Paylaşım", "say kb-gizle-t", "pay", "sayi"), ("Değişim", "say", "dg", "sayi")],
                            sorted(mod_s, key=lambda z: -z[0]["gor"]), ara_yer="Bölüm ara"))

    # ---- Kitle
    IL = [("İstanbul", 18_420), ("Trabzon", 9_870), ("Ankara", 4_310), ("Kocaeli", 2_640), ("Bursa", 1_720), ("İzmir", 1_380), ("Sakarya", 1_060), ("Diğer 72 il", 6_130), ("Yurt dışı", 3_090)]
    YD = [("Almanya", 1_380), ("Hollanda", 520), ("Belçika", 340), ("Avusturya", 290), ("ABD", 210), ("Fransa", 140), ("İngiltere", 110), ("Diğer 19 ülke", 100)]
    IST = [("Ümraniye", 2_140), ("Ataşehir", 1_580), ("Pendik", 1_460), ("Kartal", 1_210), ("Sultanbeyli", 1_080), ("Esenyurt", 980), ("Kadıköy", 920), ("Diğer 32 ilçe", 9_050)]
    TRB = [("Ortahisar", 4_920), ("Akçaabat", 1_240), ("Of", 690), ("Araklı", 520), ("Sürmene", 480), ("Yomra", 410), ("Çaykara", 380), ("Diğer 11 ilçe", 1_230)]
    kitle = ('<div class="pc-body">'
             + bant("bilgi", "fa-user-shield", "Yaş ve cinsiyet tahminidir", "(Google sinyalleri, kullanıcıların %34’ü). Bütün veriler toplu ve anonimdir; 50 kullanıcıdan küçük gruplar gösterilmez.")
             + bosluk(ikili(tt("fa-cake-candles", "Yaş", "kullanıcı payı")
                            + sutun("Yaşa göre kullanıcı payı", [(a, v, f"%{v}") for a, v in [("18–24", 11), ("25–34", 22), ("35–44", 26), ("45–54", 21), ("55–64", 13), ("65+", 7)]]),
                            tt("fa-venus-mars", "Cinsiyet", "kullanıcı payı") + halka("Cinsiyete göre kullanıcı payı", [("Erkek", 61), ("Kadın", 39)], kisa(round(KUL * .34)), "tahmini")))
             + bosluk(ikili(tt("fa-map-location-dot", "İl", f"kullanıcı · {sayi(KUL)}") + yatay("İle göre kullanıcı", IL, kisa_=False),
                            tt("fa-earth-europe", "Yurt Dışı", f"kullanıcı · 26 ülke · {sayi(3_090)}") + yatay("Ülkeye göre yurt dışı kullanıcı", YD, kisa_=False)))
             + bosluk(ikili(tt("fa-city", "İstanbul · İlçe", f"kullanıcı · {sayi(18_420)}") + yatay("İstanbul ilçelerine göre kullanıcı", IST, kisa_=False),
                            tt("fa-mountain-city", "Trabzon · İlçe", f"kullanıcı · {sayi(9_870)}") + yatay("Trabzon ilçelerine göre kullanıcı", TRB, kisa_=False)))
             + bosluk(ikili(tt("fa-language", "Tarayıcı Dili", "kullanıcı payı")
                            + halka("Tarayıcı diline göre kullanıcı", [("Türkçe", 91.4), ("Almanca", 4.8), ("İngilizce", 2.1), ("Felemenkçe", 1.2), ("Diğer", .5)], "5", "dil"),
                            tt("fa-repeat", "Ziyaret Sıklığı", "30 günde oturum sayısı · kullanıcı payı")
                            + sutun("Ziyaret sıklığına göre kullanıcı payı", [(a, v, f"%{v}") for a, v in [("1", 58), ("2", 17), ("3–5", 14), ("6–10", 7), ("11+", 4)]])))
             + '</div>')

    # ---- Cihaz
    TAR = [("Chrome", 47_220, "fa-brands fa-chrome", "Android %68 · masaüstü %32", 188, 38.1), ("Safari", 21_830, "fa-brands fa-safari", "iOS %91 · macOS %9", 194, 36.4),
           ("Samsung Internet", 4_120, "fa-solid fa-globe", "Android", 162, 42.7), ("Edge", 3_380, "fa-brands fa-edge", "Windows %96", 236, 33.9),
           ("Firefox", 1_270, "fa-brands fa-firefox-browser", "Windows %74", 201, 37.2), ("Opera", 860, "fa-brands fa-opera", "Android %58 · masaüstü %42", 158, 44.1),
           ("Diğer", 660, "fa-solid fa-globe", "Yandex, DuckDuckGo, uygulama içi", 121, 51.6)]
    cihaz = ('<div class="pc-body">'
             + ikili(tt("fa-mobile-screen", "Cihaz Türü", "oturum payı") + halka("Cihaz türüne göre oturum payı", [("Telefon", 74.2), ("Masaüstü", 22.9), ("Tablet", 2.9)], sayi(OTU), "oturum"),
                     tt("fa-desktop", "İşletim Sistemi", "oturum")
                     + yatay("İşletim sistemine göre oturum", [("Android", 34_260), ("iOS", 24_580), ("Windows", 15_330), ("macOS", 2_840), ("Diğer", 2_330)],
                             ["fa-brands fa-android", "fa-brands fa-apple", "fa-brands fa-windows", "fa-brands fa-apple", "fa-solid fa-laptop"], kisa_=False))
             + bosluk(ikili(tt("fa-mobile-retro", "Cihaz Markası", "telefon ve tablet oturumu")
                            + yatay("Markaya göre mobil oturum", [("Samsung", 17_840), ("Apple", 22_910), ("Xiaomi", 8_320), ("Huawei", 2_640), ("Oppo", 2_180), ("Diğer", 7_280)], kisa_=False),
                            tt("fa-expand", "Ekran Boyutu", "oturum")
                            + yatay("Ekran boyutuna göre oturum", [("390 × 844", 11_420), ("412 × 915", 9_860), ("1920 × 1080", 7_340), ("360 × 800", 6_910), ("1536 × 864", 4_120), ("393 × 873", 3_980), ("Diğer", 35_710)], kisa_=False)))
             + '</div>'
             + tablo_bas("fa-window-maximize", "Tarayıcı", f"{sayi(OTU)} oturum")
             + tablo([("Tarayıcı", "kb-ana"), ("Oturum", "say"), ("Pay", "say kb-gizle-m"), ("Ort. Süre", "say kb-gizle-t"), ("Hemen Çıkma", "say kb-gizle-t")],
                     [[hucre_ad(a, alt, ik), sayi(o), f"%{ond(o * 100 / OTU)}", sure(s), f"%{ond(h)}"] for a, o, ik, alt, s, h in TAR]))

    # ---- Etkileşim (dönüşüm)
    FORM = [("Burs başvurusu", "fa-graduation-cap", 6_840, 1_120, 197, 742, "Gelir belgesi yükleme"), ("TF Kart başvurusu", "fa-id-card", 5_910, 820, 286, 318, "Fotoğraf yükleme"),
            ("İletişim formu", "fa-envelope", 3_480, 520, 268, 96, "Konu seçimi"), ("İş ilanı başvurusu", "fa-briefcase", 2_920, 410, 151, 284, "Özgeçmiş yükleme"),
            ("Gönüllü kaydı", "fa-hands-helping", 2_140, 310, 132, 188, "İlgi alanları"), ("TF Kart işyeri başvurusu", "fa-store", 640, 62, 38, 402, "Vergi levhası"),
            ("Federasyona katılım", "fa-landmark-flag", 1_260, 96, 24, 1_140, "Tüzük ve karar defteri"), ("E-bülten aboneliği", "fa-envelope-open-text", 9_400, 690, 412, 21, "KVKK onayı")]
    gon = sum(f[4] for f in FORM if f[0] != "E-bülten aboneliği")
    form_s = [({"ad": a, "gor": g, "bas": b, "gon": s, "don": round(s * 1000 / g), "sure": sr},
               [hucre_ad(a, f"en çok bırakılan adım: {e(t)}", ik), f'<td class="say">{sayi(g)}</td>', f'<td class="say kb-gizle-m">{sayi(b)}</td>', f'<td class="say">{sayi(s)}</td>',
                f'<td class="say">%{ond(s * 100 / g)}</td>', f'<td class="say kb-gizle-t">%{ond(s * 100 / b)}</td>', f'<td class="say kb-gizle-t">{sure(sr)}</td>'], a, "hepsi")
              for a, ik, g, b, s, sr, t in FORM]
    OLAY = [("Video oynatma", "fa-circle-play", 2_280, "Tanıtım filmi, horon gösterisi"), ("Paylaş düğmesi", "fa-share-from-square", 1_740, "WhatsApp %62"),
            ("Takvime ekle", "fa-calendar-plus", 1_320, "Google %58 · Apple %42"), ("Dış bağlantı · dernek sitesi", "fa-arrow-up-right-from-square", 1_110, "24 dernek"),
            ("Yol tarifi / harita", "fa-map-location-dot", 960, "Etkinlik ve lokal adresleri"), ("Burs yönetmeliği PDF", "fa-file-pdf", 880, "Belge indirme"),
            ("Tüzük PDF", "fa-file-pdf", 640, "Belge indirme"), ("2025 Faaliyet raporu PDF", "fa-file-pdf", 410, "Belge indirme"),
            ("Telefon tıklama", "fa-phone", 312, "İletişim ve dernek profilleri"), ("WhatsApp tıklama", "fa-brands fa-whatsapp", 226, "Gönüllü ve burs sayfaları")]
    form_gun = _gunluk(gon, {13: .3, 24: 1.1, 25: .8, 26: .4})
    etk = ('<div class="pc-body">'
           + kpi([("ok", "fa-paper-plane", sayi(gon), "Form gönderimi", "up", "fa-arrow-trend-up", f"%{ond(gon * 100 / OTU, 2)} oturum dönüşümü"),
                  ("info", "fa-envelope-open-text", "412", "Bülten aboneliği", "up", "fa-arrow-trend-up", "+%27"),
                  ("", "fa-id-card", "286", "TF Kart başvurusu", "up", "fa-arrow-trend-up", "+%41"),
                  ("", "fa-graduation-cap", "197", "Burs başvurusu", "flat", "fa-calendar", "dönem 15.12’de kapanır"),
                  ("warm", "fa-phone", "538", "Telefon ve WhatsApp", "flat", "fa-hand-pointer", "tıklama")])
           + ikili(tt("fa-chart-line", "Günlük Form Gönderimi", f"toplam {sayi(gon)} · bülten hariç") + cizgi("Gönderim", form_gun, GUN, birim="form"),
                   tt("fa-arrows-down-to-line", "Kaydırma Derinliği", "sayfaların ne kadarı okunuyor · görüntüleme payı")
                   + sutun("Kaydırma derinliğine göre görüntüleme payı", [(a, v, f"%{v}") for a, v in [("%25", 86), ("%50", 64), ("%75", 41), ("%90", 23)]]))
           + '</div>'
           + istat_liste("spFrm", "form", "Form Hunisi", "fa-filter", "görüntüleme → başlayan → gönderen",
                         [("Form", "kb-ana", "ad", "metin"), ("Görüntüleme", "say", "gor", "sayi"), ("Başlayan", "say kb-gizle-m", "bas", "sayi"), ("Gönderen", "say", "gon", "sayi"),
                          ("Dönüşüm", "say", "don", "sayi"), ("Tamamlama", "say kb-gizle-t"), ("Ort. Süre", "say kb-gizle-t", "sure", "sayi")],
                         form_s, ara_yer="Form ara")
           + tablo_bas("fa-hand-pointer", "Olaylar", f"{len(OLAY)} olay · tıklama ve indirme")
           + tablo([("Olay", "kb-ana"), ("Sayı", "say"), ("Kullanıcı", "say kb-gizle-m"), ("Oturum Payı", "say kb-gizle-t")],
                   [[hucre_ad(a, alt, ik), sayi(n), sayi(round(n * .71)), f"%{ond(n * 100 / OTU)}"] for a, ik, n, alt in OLAY]))

    # ---- Arama (site içi + Google)
    TERIM = [("burs", 820, 74), ("tf kart", 610, 81), ("hamsi şenliği", 430, 77), ("dernek listesi", 380, 69), ("kemençe", 260, 58), ("uzungöl", 240, 52), ("yayla şenlikleri", 230, 66),
             ("iş ilanı", 220, 71), ("genel kurul", 180, 63), ("taziye", 170, 72), ("çaykara derneği", 160, 84), ("üyelik", 130, 61), ("of derneği", 150, 79), ("akçaabat köftesi", 140, 64),
             ("gönüllü", 120, 70), ("tüzük", 110, 88), ("iletişim", 100, 90), ("sürmene bıçağı", 90, 56), ("horon kursu", 90, 41), ("hamsiköy sütlacı", 80, 67), ("vefat", 80, 75),
             ("faaliyet raporu", 70, 83), ("kariyer", 70, 62), ("berlin derneği", 60, 80), ("trabzonspor", 60, 48), ("yayla evi kiralık", 40, 0), ("otobüs seferleri", 35, 0),
             ("hamsi fiyatı", 30, 0), ("kurban bağışı", 28, 0), ("düğün salonu", 22, 0)]
    ara_top = sum(n for _, n, _ in TERIM)
    HEDEF = {"burs": "Burs başvurusu", "tf kart": "TF Kart", "hamsi şenliği": "Hamsi Şenliği etkinliği", "dernek listesi": "Dernekler", "kemençe": "Kemençe ve Horon Akşamı",
             "uzungöl": "Yaylalar · Uzungöl", "yayla şenlikleri": "Yaylalar", "iş ilanı": "İş ve staj ilanları", "genel kurul": "Olağan Genel Kurul duyurusu",
             "taziye": "Taziye ve mutlu günler", "çaykara derneği": "Çaykara Uzungöl Mahallesi Derneği", "üyelik": "Federasyona katılım", "of derneği": "Ofluların Dayanışma Derneği",
             "akçaabat köftesi": "Trabzon mutfağı · Akçaabat köftesi", "gönüllü": "Gönüllü ol", "tüzük": "Tüzük PDF", "iletişim": "İletişim", "sürmene bıçağı": "Kültürel miras · Sürmene bıçağı",
             "horon kursu": "Etkinlik takvimi", "hamsiköy sütlacı": "Trabzon mutfağı · Hamsiköy sütlacı", "vefat": "Taziye ve mutlu günler", "faaliyet raporu": "Şeffaflık ve belgeler",
             "kariyer": "Profesyoneller rehberi", "berlin derneği": "Berlin Trabzonlular Kültür Derneği", "trabzonspor": "Trabzonspor haberleri"}
    terim_s = [({"ad": t, "ara": n, "tik": k, "durum": "sonucsuz" if k == 0 else "sonuclu"},
                [hucre_ad(t, "sonuç bulunamadı · içerik fırsatı" if k == 0 else "en çok tıklanan: " + HEDEF.get(t, t.title()), "fa-magnifying-glass"),
                 f'<td class="say">{sayi(n)}</td>', f'<td class="say kb-gizle-m">%{ond(n * 100 / ara_top)}</td>', f'<td class="say">{"—" if k == 0 else "%" + str(k)}</td>',
                 f'<td>{pstat("wait", "Sonuçsuz") if k == 0 else pstat("ok", "Sonuçlu")}</td>'], t, "sonucsuz" if k == 0 else "sonuclu") for t, n, k in TERIM]
    GSC = [("trabzonlular federasyonu", 9_840, 3_120, 1.2), ("trabzon dernekleri istanbul", 14_210, 1_480, 2.8), ("trabzon burs başvurusu 2026", 11_620, 1_310, 3.1),
           ("hamsi şenliği istanbul", 8_930, 940, 4.6), ("trabzon tanıtım günleri", 12_480, 1_160, 3.4), ("tf kart", 3_260, 870, 1.6), ("trabzon yaylaları", 38_400, 760, 9.8),
           ("kemençe kursu istanbul", 4_120, 410, 5.2), ("trabzon ağzı sözlüğü", 6_340, 680, 4.1), ("hamsiköy sütlacı tarifi", 21_900, 540, 11.4), ("çaykara derneği", 2_180, 390, 2.2),
           ("trabzonlu iş ilanları", 5_760, 320, 7.9), ("trabzon mutfağı", 17_300, 290, 13.6), ("trabzon federasyon genel kurul", 1_140, 260, 1.9), ("of derneği istanbul", 1_620, 240, 2.5),
           ("uzungöl yayla şenliği 2026", 7_480, 220, 8.3)]
    gsc_s = [({"ad": q, "gos": g, "tik": t, "to": round(t * 1000 / g), "sira": round(s * 10)},
              [hucre_ad(q, "Google arama sorgusu", "fa-brands fa-google"), f'<td class="say">{sayi(g)}</td>', f'<td class="say">{sayi(t)}</td>',
               f'<td class="say kb-gizle-m">%{ond(t * 100 / g)}</td>', f'<td class="say kb-gizle-t">{ond(s)}</td>'], q, "hepsi") for q, g, t, s in GSC]
    arama = ('<div class="pc-body">'
             + kpi([("info", "fa-magnifying-glass", sayi(6_940), "Site içi arama", "up", "fa-arrow-trend-up", "+%16"),
                    ("", "fa-percent", "%5,8", "Aramalı oturum", "flat", "fa-arrow-right", "oturumların"),
                    ("warm", "fa-circle-question", f"%{ond(sum(n for _, n, k in TERIM if k == 0) * 100 / ara_top)}", "Sonuçsuz arama", "down", "fa-arrow-trend-down", "−1,4 puan"),
                    ("ok", "fa-brands fa-google", sayi(sum(t for _, _, t, _ in GSC)), "Google tıklaması", "up", "fa-arrow-trend-up", f"ortalama sıra {ond(sum(s for *_, s in GSC) / len(GSC))}")], "k4")
             + '</div>'
             + istat_liste("spAr", "terim", "Site İçi Arama Terimleri", "fa-magnifying-glass", f"{len(TERIM)} terim · {sayi(ara_top)} arama",
                           [("Terim", "kb-ana", "ad", "metin"), ("Arama", "say", "ara", "sayi"), ("Pay", "say kb-gizle-m"), ("Sonuca Tıklama", "say", "tik", "sayi"), ("Durum", "")],
                           terim_s, ara_yer="Terim ara", cipler=[("sonuclu", "Sonuçlu"), ("sonucsuz", "Sonuçsuz")])
             + istat_liste("spGsc", "sorgu", "Google Arama Sorguları", "fa-brands fa-google", "Search Console · 30 gün",
                           [("Sorgu", "kb-ana", "ad", "metin"), ("Gösterim", "say", "gos", "sayi"), ("Tıklama", "say", "tik", "sayi"), ("Tıklama Oranı", "say kb-gizle-m", "to", "sayi"),
                            ("Ort. Sıra", "say kb-gizle-t", "sira", "sayi")],
                           sorted(gsc_s, key=lambda z: -z[0]["tik"]), ara_yer="Sorgu ara"))

    # ---- Teknik
    yuk = [round(R.uniform(1.7, 2.4), 2) for _ in range(30)]; yuk[17] = 3.1
    E404 = [("/etkinlik/hamsi-senligi-2025", 312, "facebook.com", "Hamsi Şenliği 2026 sayfasına yönlendir"), ("/dernekler/caykara", 140, "Google", "/dernekler/caykara-uzungol-mahallesi-dernegi"),
            ("/burs-basvuru-2025", 118, "ktu.edu.tr", "/burs"), ("/wp-admin", 96, "bot", "Yok say"), ("/galeri", 74, "dernek siteleri", "/medya"), ("/tfkart/basvur", 61, "QR afiş (eski)", "/tf-kart")]
    teknik = ('<div class="pc-body">'
              + '<div class="kb-saglik-izgara">'
              + "".join(f'<div class="kb-saglik{" " + c if c else ""}"><span class="kb-saglik-bas"><span class="status-nokta"></span>{e(a)}</span><span class="kb-saglik-deger">{e(d)}</span><span class="kb-saglik-meta">{e(m)}</span></div>'
                        for a, d, m, c in [("LCP · en büyük içerik", "2,1 sn", "iyi · hedef 2,5 sn altı · mobil", ""), ("INP · etkileşim", "168 ms", "iyi · hedef 200 ms altı", ""),
                                           ("CLS · kayma", "0,04", "iyi · hedef 0,1 altı", ""), ("TTFB · ilk bayt", "620 ms", "iyileştirilmeli · hedef 600 ms altı", "uyari"),
                                           ("Mobil hız skoru", "86", "PageSpeed · ana sayfa", ""), ("Masaüstü hız skoru", "97", "PageSpeed · ana sayfa", ""),
                                           ("Önbellek isabeti", "%94", "CDN · görsel ve stil dosyaları", ""), ("404 isabeti", sayi(sum(n for _, n, _, _ in E404)), f"{len(E404)} adres · 30 gün", "uyari")])
              + '</div>'
              + bosluk(ikili(tt("fa-gauge-high", "Sayfa Yükleme Süresi", "saniye · günlük ortalama · 20.11 görsel optimizasyonu öncesi tepe") + cizgi("Yükleme", yuk, GUN, birim="sn"),
                             tt("fa-mobile-screen", "Cihaza Göre Yükleme", "saniye · ortalama")
                             + sutun("Cihaz türüne göre yükleme süresi", [("Telefon · 4G", 23, "2,3 sn"), ("Telefon · Wi-Fi", 17, "1,7 sn"), ("Masaüstü", 12, "1,2 sn"), ("Tablet", 19, "1,9 sn")])))
              + '</div>'
              + tablo_bas("fa-link-slash", "Bulunamayan Sayfalar (404)", "en çok isabet alan · önerilen yönlendirme")
              + tablo([("Adres", "kb-ana"), ("İsabet", "say"), ("Kaynak", "kb-gizle-m"), ("Öneri", "kb-sar kb-gizle-t")],
                      [[hucre_ad(a, "404", "fa-link-slash"), sayi(n), e(k), e(o)] for a, n, k, o in E404]))

    return [("spGenel", "Genel Bakış", "fa-gauge-high", genel), ("spKaynak", "Kaynaklar", "fa-route", kaynak), ("spSayfa", "Sayfalar", "fa-file-lines", sayfa_),
            ("spIcerik", "İçerik", "fa-layer-group", icerik), ("spKitle", "Kitle", "fa-users", kitle), ("spCihaz", "Cihaz", "fa-mobile-screen", cihaz),
            ("spEtk", "Etkileşim", "fa-hand-pointer", etk), ("spArama", "Arama", "fa-magnifying-glass", arama), ("spTeknik", "Teknik", "fa-gauge-simple-high", teknik)]


def uret():
    p = KOK / YOL
    t = p.read_text(encoding="utf-8")
    pan = _paneller()
    s = BeautifulSoup(t, "html.parser")
    sec = s.select_one("main section[data-sekmeli]")
    filtre = str(sec.select_one(":scope > .filter-bar"))
    # süzgeç çubuğu: referans kalıbı; dönem 30 gün, karşılaştırma tarihleri ve cihaz seçimi federasyon sitesine göre
    filtre = filtre.replace('<button class="is-on" data-aralik="7" type="button">', '<button data-aralik="7" type="button">').replace('<button data-aralik="30" type="button">', '<button class="is-on" data-aralik="30" type="button">')
    filtre = re.sub(r'(data-deger="onceki" type="button">Önceki Dönem<span class="ks-alt">)[^<]*', r'\g<1>04.10–02.11.2026', filtre)
    filtre = re.sub(r'(data-deger="gecen-yil" type="button">Geçen Yılın Aynı Dönemi<span class="ks-alt">)[^<]*', r'\g<1>03.11–02.12.2025', filtre)
    filtre = re.sub(r'<div class="kb-secim" data-bos="Web">.*?</div></div></div>', secici("spAkis", "Cihaz:", [("", "Bütün Cihazlar", ""), ("telefon", "Telefon", ""), ("masaustu", "Masaüstü", ""), ("tablet", "Tablet", "")], "Bütün Cihazlar"), filtre, flags=re.S)
    yeni = sekmeli("Site istatistikleri", [(a, b, c) for a, b, c, _ in pan], filtre, {a: h for a, _, _, h in pan})
    yeni = yeni.replace('<section aria-label="Site istatistikleri" class="pnl-card" data-sekmeli>', '<section aria-label="Site istatistikleri" class="pnl-card" data-durum-gizle="yok" data-sekmeli>')
    a, b = t.index('<section aria-label="Site istatistikleri"'), None
    b = t.index("</section>", t.index('id="spCihaz"')) + len("</section>")
    t = t[:a] + yeni + t[b:]
    t = t.replace("son eşitleme 23.11.2026 16.05", "son eşitleme 02.12.2026 16.05").replace("son eşitleme 23.11.2026 15.40", "son eşitleme 02.12.2026 15.40")
    p.write_text(t, encoding="utf-8")
