"""Dernek İstatistikleri — referans Site İstatistikleri kalıbında sekmeli, ayrıntılı ekran.
Veri: tf_veri.DERNEKLER + burada üretilen yıllık bildirim alanları (ayrı tohum; diğer verileri bozmaz)."""
import random
from tf_ortak import *
from tf_liste import secim
from tf_istat_ortak import *
import tf_veri as V

R = random.Random(1923)
D = V.DERNEKLER
YIL = 2026
ETK_TUR = [("kultur", "Kültür ve folklor", "fa-masks-theater"), ("dayanisma", "Dayanışma", "fa-hand-holding-heart"), ("egitim", "Eğitim ve seminer", "fa-graduation-cap"),
           ("yayla", "Yayla ve doğa", "fa-mountain-sun"), ("spor", "Spor", "fa-futbol"), ("toplanti", "Toplantı ve genel kurul", "fa-people-roof")]
MEKAN = [("Dernek lokali", 41), ("Açık alan · yayla", 22), ("Salon kiralama", 17), ("Belediye tesisi", 12), ("Çevrim içi", 8)]
AYLIK_AGIRLIK = [6, 4, 5, 7, 8, 10, 13, 16, 9, 8, 7, 7]  # Ara…Kas (yayla dönemi zirve)


def _zengin():
    for x in D:
        if "skor" in x:
            return
        u = x["uye"]
        x["kadin"] = R.randint(22, 49)
        g = x["genc"]
        y2, y3 = R.randint(24, 34), R.randint(20, 30)
        x["yas"] = [g, y2, y3, max(4, 100 - g - y2 - y3)]  # 18–29, 30–44, 45–59, 60+
        x["aktif"] = R.randint(46, 89)
        x["aidat"] = R.randint(38, 97)
        net = round(u * x["buyume"] / (100 + x["buyume"]))
        x["ayrilan"] = R.randint(max(3, round(u * .02)), max(6, round(u * .07)))
        x["yeni"] = max(0, net + x["ayrilan"])
        x["yk"] = R.choice([7, 7, 9, 9, 11])
        x["yk_kadin"] = max(0, min(x["yk"] - 1, round(x["yk"] * x["kadin"] / 100 * R.uniform(.4, 1.1))))
        x["gk"] = f"{R.randint(1, 28):02d}.{R.randint(1, 12):02d}.{R.choice([2023, 2024, 2024, 2025, 2025, 2026])}"
        x["rapor"] = "eksik" if R.random() < .2 else "teslim"
        x["fed_aidat"] = "gecikme" if R.random() < .16 else "odendi"
        w = [R.uniform(.5, 3) for _ in ETK_TUR]
        if x["tur"] == "kultur": w[0] *= 3
        if x["tur"] == "koy": w[3] *= 3
        if x["tur"] == "meslek": w[2] *= 3
        if x["tur"] == "gurbet": w[1] *= 2
        s = sum(w); dag = [int(x["etkinlik"] * v / s) for v in w]
        dag[w.index(max(w))] += x["etkinlik"] - sum(dag)
        x["etk_tur"] = dag
        x["ort_katilimci"] = R.randint(28, 260)
        x["bagis"] = R.randrange(18_000, 520_000, 500)
        x["koli"] = R.randint(0, 420)
        x["taziye"] = R.randint(0, 34)
        x["gon_saat"] = x["gonullu"] * R.randint(6, 38)
        x["web"] = R.randint(320, 9400)
        x["takipci"] = R.randint(180, 26000)
        x["profil"] = 100 if D.index(x) % 6 == 0 else R.choice([46, 58, 64, 72, 78, 84, 88, 92, 96])
        x["guncel"] = V.tarih(R.randint(1, 140), False)
        gk_yil = int(x["gk"][-4:])
        uyum = (35 if x["rapor"] == "teslim" else 0) + (35 if x["fed_aidat"] == "odendi" else 0) + (30 if gk_yil >= 2024 else 10)
        x["uyum"] = uyum
        ham = (.18 * min(100, 50 + x["buyume"] * 2.5) + .18 * x["katilim"] + .16 * x["aktif"] + .14 * x["aidat"] + .12 * x["profil"] + .22 * uyum)
        x["skor"] = max(28, min(98, round((ham - 72) * 2.1 + 72)))  # yıllık bildirim dağılımına yayılmış ölçek


def _skor_d(s):
    return ("ok", "İyi") if s >= 80 else (("info", "Orta") if s >= 65 else (("wait", "İzlenmeli") if s >= 50 else ("hata", "Riskli")))


def _neden(x):
    n = []
    if x["buyume"] < 0: n.append("üye kaybı")
    if x["katilim"] < 50: n.append("düşük katılım")
    if x["rapor"] == "eksik": n.append("faaliyet raporu eksik")
    if x["fed_aidat"] == "gecikme": n.append("federasyon aidatı gecikmede")
    if int(x["gk"][-4:]) < 2024: n.append("genel kurul süresi doluyor")
    if x["profil"] < 65: n.append("profil eksik")
    if x["aidat"] < 50: n.append("aidat tahsilatı düşük")
    return n


def _ozet(degerler, anahtar):
    return sum(x[anahtar] for x in degerler)


def _tl(n):
    return "₺" + sayi(n)


def _karne_sablon():
    alan = lambda etk, k, ek="": f'<div class="kb-karne-s"><span>{e(etk)}</span><b data-oz="{k}">—</b>{ek}</div>'
    return f"""
<template id="diKarne" data-baslik="Dernek Karnesi" data-alt="Yıllık bildirim · {YIL} · bütün göstergeler">
  <div class="kb-karne-bas"><div><h3 data-oz="ad">—</h3><p><span data-oz="tura">—</span> · <span data-oz="ilce">—</span> · <span data-oz="sehir">—</span> · kuruluş <span data-oz="kurulus">—</span></p></div>
    <div class="kb-karne-skor"><b data-oz="skor">—</b><small>sağlık skoru</small><span data-oz="skord">—</span></div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Üyelik</div><div class="kb-karne-izgara">
    {alan("Üye", "uyes")}{alan("Yıllık büyüme", "buyumes")}{alan("Yeni üye", "yeni")}{alan("Ayrılan", "ayrilan")}{alan("Aktif üye", "aktifs")}{alan("Aidat tahsilatı", "aidats")}{alan("Kadın üye", "kadins")}{alan("18–29 yaş", "gencs")}</div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Faaliyet</div><div class="kb-karne-izgara">
    {alan("Yıllık etkinlik", "etkinlik")}{alan("Ortalama katılım", "katilims")}{alan("Etkinlik başına kişi", "ort")}{alan("Son etkinlik", "sonr")}{alan("En sık etkinlik", "etkbas")}{alan("Dernek başına sıra", "sira")}</div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Dayanışma</div><div class="kb-karne-izgara">
    {alan("Burslu öğrenci", "burs")}{alan("Toplanan yardım", "bagiss")}{alan("Gıda / ayni koli", "koli")}{alan("Taziye desteği", "taziye")}{alan("Gönüllü", "gonullu")}{alan("Gönüllü saati", "gonsaat")}</div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Yönetim ve Uyum</div><div class="kb-karne-izgara">
    {alan("Son genel kurul", "gk")}{alan("Yönetim kurulu", "yks")}{alan("Faaliyet raporu", "rapors")}{alan("Federasyon aidatı", "fedaidats")}{alan("Uyum puanı", "uyums")}{alan("Dikkat", "neden")}</div></div>
  <div class="kb-fs"><div class="kb-fs-tt">Dijital</div><div class="kb-karne-izgara">
    {alan("Federasyon sitesinde görüntülenme", "webs")}{alan("Sosyal medya takipçisi", "takipcis")}{alan("Profil doluluğu", "profils")}{alan("Profil güncelleme", "guncel")}</div></div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-ghost btn-sm" data-kapat>Kapat</button>
    <a class="btn btn-ghost btn-sm" data-oz-bag="uyehref" href="uyeler.html">{ico("fa-address-book")}Üyeleri</a>
    <a class="btn btn-acc btn-sm" data-oz-bag="href" href="duzenle.html">{ico("fa-pen")}Derneği Düzenle</a>
  </div>
</template>
"""


def sayfa_uret():
    _zengin()
    n = len(D)
    top_uye = _ozet(D, "uye"); top_etk = _ozet(D, "etkinlik")
    ort_skor = round(sum(x["skor"] for x in D) / n)
    ort_kat = round(sum(x["katilim"] for x in D) / n)
    ort_buy = sum(x["buyume"] * x["uye"] for x in D) / top_uye
    yeni = _ozet(D, "yeni"); ayr = _ozet(D, "ayrilan")
    kadin_uye = round(sum(x["kadin"] * x["uye"] for x in D) / top_uye)
    aktif_ort = round(sum(x["aktif"] * x["uye"] for x in D) / top_uye)
    il = {}
    for x in D:
        a = il.setdefault(x["ilce"], {"d": 0, "u": 0, "e": 0, "b": 0.0, "k": 0, "s": 0})
        a["d"] += 1; a["u"] += x["uye"]; a["e"] += x["etkinlik"]; a["b"] += x["buyume"] * x["uye"]; a["k"] += x["katilim"]; a["s"] += x["skor"]
    turler = list(V.DTUR)
    yurtdisi_s = {"Berlin", "Rotterdam", "Brüksel", "Viyana"}

    # aylık seriler (KPI ile tutarlı: 12 ayın toplamı = yıllık etkinlik)
    agt = sum(AYLIK_AGIRLIK)
    etk_ay = [round(top_etk * w / agt) for w in AYLIK_AGIRLIK]; etk_ay[7] += top_etk - sum(etk_ay)
    etk_once = [round(v * R.uniform(.72, .9)) for v in etk_ay]
    yeni_ay = [round(yeni * w / agt * R.uniform(.8, 1.2)) for w in [9, 8, 9, 8, 7, 7, 8, 9, 10, 9, 8, 8]]
    ayr_ay = [round(ayr / 12 * R.uniform(.7, 1.3)) for _ in range(12)]

    # ---------------------------------------------------------------- GENEL BAKIŞ
    sk_dil = [("0–49", sum(1 for x in D if x["skor"] < 50)), ("50–64", sum(1 for x in D if 50 <= x["skor"] < 65)),
              ("65–79", sum(1 for x in D if 65 <= x["skor"] < 80)), ("80–100", sum(1 for x in D if x["skor"] >= 80))]
    dikkat = sorted([x for x in D if x["skor"] < 65 or len(_neden(x)) >= 2], key=lambda x: x["skor"])[:6]
    dik_satir = [[hucre_ad(x["ad"], f'{e(x["tur_ad"])} · {e(x["ilce"])}', "fa-landmark-flag"), f'<b>{x["skor"]}</b>',
                  pstat(*_skor_d(x["skor"])), e(", ".join(_neden(x)) or "—")] for x in dikkat]
    tur_say = {t: sum(1 for x in D if x["tur"] == t) for t in turler}
    genel = (f'<div class="pc-body">'
             + kpi([("ok", "fa-landmark-flag", str(n), "Üye dernek", "up", "fa-arrow-trend-up", f"{len(il)}/18 ilçe · {len({x['sehir'] for x in D})} şehir"),
                    ("info", "fa-people-group", sayi(top_uye), "Kayıtlı hemşehri", "up", "fa-arrow-trend-up", f"+%{ond(ort_buy)} · {sayi(yeni)} yeni"),
                    ("", "fa-calendar-check", str(top_etk), "Yıllık etkinlik", "up", "fa-arrow-trend-up", f"+%{round((top_etk / sum(etk_once) - 1) * 100)} geçen yıla göre"),
                    ("warm", "fa-user-check", f"%{ort_kat}", "Ortalama katılım", "flat", "fa-people-arrows", f"etkinlik başına {round(sum(x['ort_katilimci'] for x in D) / n)} kişi"),
                    ("", "fa-heart-pulse", str(ort_skor), "Ortalama sağlık skoru", "flat", "fa-gauge", f"{sum(1 for x in D if x['skor'] < 65)} dernek izlenmeli")])
             + ikili(tt("fa-chart-line", "Toplam Üye · Son 12 Ay", f"Kasım {sayi(V.UYE_SERI[-1])} · geçen yıl {sayi(V.UYE_SERI_ONCE[-1])}")
                     + cizgi("2026", V.UYE_SERI, V.AYLAR12, V.UYE_SERI_ONCE, "2025", "üye"),
                     tt("fa-calendar-days", "Etkinlik · Aylık", f"toplam {top_etk} · zirve Ağustos {max(etk_ay)}")
                     + cizgi("2026", etk_ay, V.AYLAR12, etk_once, "2025", "etkinlik"))
             + bosluk(ikili(tt("fa-heart-pulse", "Sağlık Skoru Dağılımı", "dernek sayısı")
                            + sutun("Sağlık skoruna göre dernek sayısı", [(a, v, f"{v} dernek") for a, v in sk_dil])
                            + '<p class="kb-not">Skor: büyüme, katılım, aktif üye, aidat tahsilatı, profil doluluğu ve uyum (genel kurul, faaliyet raporu, federasyon aidatı) ağırlıklı ortalaması.</p>',
                            tt("fa-sitemap", "Türe Göre Dernek", f"{len(turler)} tür")
                            + halka("Türe göre dernek sayısı", [(V.DTUR[t], tur_say[t]) for t in turler], str(n), "dernek")))
             + "</div>"
             + tablo_bas("fa-triangle-exclamation", "Dikkat İsteyen Dernekler", f"{len(dikkat)} dernek · skora göre")
             + tablo([("Dernek", "kb-ana"), ("Skor", "say"), ("Durum", ""), ("Neden", "kb-sar kb-gizle-m")], dik_satir))

    # ---------------------------------------------------------------- COĞRAFYA
    il_s = sorted(il.items(), key=lambda kv: -kv[1]["u"])
    bos_ilce = [i for i in V.ILCE if i not in il]
    sh = {}
    for x in D:
        a = sh.setdefault(x["sehir"], [0, 0]); a[0] += 1; a[1] += x["uye"]
    yd = sum(v[1] for k, v in sh.items() if k in yurtdisi_s)
    mat = [(i_, [sum(1 for x in D if x["ilce"] == i_ and x["tur"] == t) for t in turler]) for i_ in V.ILCE]
    ilce_satir = []
    for i_ in V.ILCE:
        a = il.get(i_)
        if not a:
            ilce_satir.append(({"ilce": i_, "dernek": 0, "uye": 0, "pay": 0, "etk": 0, "buy": -999, "skor": 0}, [hucre_ad(i_, "derneği yok", "fa-map-pin"),
                               '<td class="say">0</td>', '<td class="say">—</td>', '<td class="say kb-gizle-m">—</td>', '<td class="say kb-gizle-m">—</td>',
                               '<td class="say kb-gizle-t">—</td>', '<td class="say kb-gizle-t">—</td>', '<td class="kb-gizle-m"><span class="pstat off">Derneği yok</span></td>'], i_, "bos"))
            continue
        b = a["b"] / a["u"]; sk = round(a["s"] / a["d"])
        ilce_satir.append(({"ilce": i_, "dernek": a["d"], "uye": a["u"], "pay": round(a["u"] * 1000 / top_uye), "etk": a["e"], "buy": round(b * 10), "skor": sk},
                           [hucre_ad(i_, ", ".join(sorted({V.DTUR[x['tur']] for x in D if x['ilce'] == i_})), "fa-map-pin"),
                            f'<td class="say">{a["d"]}</td>', f'<td class="say">{sayi(a["u"])}</td>', f'<td class="say kb-gizle-m">%{ond(a["u"] * 100 / top_uye)}</td>',
                            f'<td class="say kb-gizle-m">{a["e"]}</td>', f'<td class="say kb-gizle-t">{degisim(b)}</td>', f'<td class="say kb-gizle-t"><b>{sk}</b></td>',
                            f'<td class="kb-gizle-m">{pstat(*_skor_d(sk))}</td>'], i_, "var"))
    ilce_liste = istat_liste("diIl", "ilçe", "İlçe Dökümü", "fa-map-location-dot", "18 ilçe",
                             [("İlçe", "kb-ana", "ilce", "metin"), ("Dernek", "say", "dernek", "sayi"), ("Üye", "say", "uye", "sayi"), ("Pay", "say kb-gizle-m", "pay", "sayi"),
                              ("Etkinlik", "say kb-gizle-m", "etk", "sayi"), ("Büyüme", "say kb-gizle-t", "buy", "sayi"), ("Skor", "say kb-gizle-t", "skor", "sayi"), ("Durum", "kb-gizle-m")],
                             ilce_satir, ara_yer="İlçe ya da dernek türü ara", cipler=[("var", "Derneği olan"), ("bos", "Derneği olmayan")])
    cografya = (f'<div class="pc-body">'
                + (bant("uyari", "fa-map-location-dot", f"{len(bos_ilce)} ilçede üye dernek yok:", e(", ".join(bos_ilce)) + ". Bu ilçelerden hemşehriler en yakın ilçe derneklerine kayıtlı.") if bos_ilce else "")
                + bosluk(ikili(tt("fa-map-location-dot", "İlçeye Göre Üye", f"{len(il)} ilçe · {sayi(top_uye)} hemşehri")
                               + yatay("İlçeye göre üye", [(k, v["u"], f'{v["d"]} dernek · {v["e"]} etkinlik') for k, v in il_s], kisa_=False),
                               tt("fa-city", "Faaliyet Şehrine Göre Üye", f"{len(sh)} şehir")
                               + yatay("Şehre göre üye", sorted([(k, v[1], f"{v[0]} dernek") for k, v in sh.items()], key=lambda z: -z[1]), kisa_=False)
                               + bosluk(tt("fa-earth-europe", "Yurt İçi · Yurt Dışı", "üye payı")
                                        + halka("Yurt içi ve yurt dışı üye payı", [("Yurt içi", top_uye - yd), ("Yurt dışı", yd)], sayi(top_uye), "üye"))))
                + bosluk(tt("fa-table-cells", "İlçe × Dernek Türü", "dernek sayısı · koyu hücre yoğunluk")
                         + isi("İlçe", [V.DTUR[t] for t in turler], mat, lambda v: str(v) if v else "—", "İlçe ve türe göre dernek sayısı"))
                + "</div>" + ilce_liste)

    # ---------------------------------------------------------------- ÜYELİK
    yas = [round(sum(x["yas"][k] * x["uye"] for x in D) / top_uye) for k in range(4)]
    yas[1] += 100 - sum(yas)
    BOY = [("1–250", lambda u: u <= 250), ("251–500", lambda u: 250 < u <= 500), ("501–1.000", lambda u: 500 < u <= 1000), ("1.000+", lambda u: u > 1000)]
    AID = [("%90+", lambda a: a >= 90), ("%75–89", lambda a: 75 <= a < 90), ("%50–74", lambda a: 50 <= a < 75), ("%50 altı", lambda a: a < 50)]
    buy_s = sorted(D, key=lambda x: -x["buyume"])
    uyelik = (f'<div class="pc-body">'
              + kpi([("info", "fa-user-plus", sayi(yeni), "Yeni üye", "up", "fa-arrow-trend-up", "son 12 ay"),
                     ("warm", "fa-user-minus", sayi(ayr), "Ayrılan üye", "flat", "fa-arrow-right", f"%{ond(ayr * 100 / top_uye)} ayrılma"),
                     ("ok", "fa-user-check", f"%{aktif_ort}", "Aktif üye", "flat", "fa-calendar-check", "yılda en az 1 etkinlik"),
                     ("", "fa-coins", f"%{round(sum(x['aidat'] * x['uye'] for x in D) / top_uye)}", "Aidat tahsilatı", "flat", "fa-receipt", "üye ağırlıklı"),
                     ("", "fa-venus-mars", f"%{kadin_uye}", "Kadın üye", "up", "fa-arrow-trend-up", "+1,8 puan")])
              + ikili(tt("fa-arrow-right-arrow-left", "Üye Girişi ve Çıkışı · Aylık", f"net +{sayi(yeni - ayr)}")
                      + cizgi("Yeni üye", yeni_ay, V.AYLAR12, ayr_ay, "Ayrılan", "üye"),
                      tt("fa-cake-candles", "Yaş", "üye payı") + sutun("Yaşa göre üye payı", [(a, v, f"%{v}") for a, v in zip(["18–29", "30–44", "45–59", "60+"], yas)]))
              + bosluk(ikili(tt("fa-venus-mars", "Cinsiyet", "üye payı") + halka("Cinsiyete göre üye payı", [("Erkek", 100 - kadin_uye), ("Kadın", kadin_uye)], sayi(top_uye), "üye"),
                             tt("fa-layer-group", "Dernek Büyüklüğü", "üye sayısına göre")
                             + sutun("Üye sayısına göre dernek", [(a, sum(1 for x in D if f(x["uye"])), f"{sum(1 for x in D if f(x['uye']))} dernek") for a, f in BOY])))
              + bosluk(ikili(tt("fa-arrow-trend-up", "Büyüyen ve Küçülen", "yıllık üye değişimi · ilk 4 ve son 2")
                             + tablo([("Dernek", "kb-ana"), ("Üye", "say"), ("Yeni", "say kb-gizle-m"), ("Değişim", "say")],
                                     [[hucre_ad(x["ad"], f'{e(x["tur_ad"])} · {e(x["ilce"])}'), sayi(x["uye"]), "+" + sayi(x["yeni"]), degisim(x["buyume"])] for x in buy_s[:4] + buy_s[-2:]]),
                             tt("fa-coins", "Aidat Tahsilatı", "dernek sayısı")
                             + sutun("Aidat tahsilat oranına göre dernek", [(a, sum(1 for x in D if f(x["aidat"])), f"{sum(1 for x in D if f(x['aidat']))}") for a, f in AID])))
              + bosluk(tt("fa-sitemap", "Türe Göre Üyelik Göstergeleri", "üye ağırlıklı ortalama")
                       + tablo([("Tür", "kb-ana"), ("Üye", "say"), ("Büyüme", "say"), ("Aktif", "say kb-gizle-m"), ("Aidat", "say kb-gizle-m"), ("Kadın", "say kb-gizle-t"), ("18–29", "say kb-gizle-t")],
                               [[hucre_ad(V.DTUR[t], f"{tur_say[t]} dernek", "fa-sitemap")]
                                + (lambda L_, u: [sayi(u), degisim(sum(x["buyume"] * x["uye"] for x in L_) / u),
                                                  f'%{round(sum(x["aktif"] * x["uye"] for x in L_) / u)}', f'%{round(sum(x["aidat"] * x["uye"] for x in L_) / u)}',
                                                  f'%{round(sum(x["kadin"] * x["uye"] for x in L_) / u)}', f'%{round(sum(x["genc"] * x["uye"] for x in L_) / u)}'])
                                ([x for x in D if x["tur"] == t], sum(x["uye"] for x in D if x["tur"] == t)) for t in turler]))
              + "</div>")

    # ---------------------------------------------------------------- FAALİYET
    et_top = [sum(x["etk_tur"][k] for x in D) for k in range(len(ETK_TUR))]
    tur_ay = []
    for k, (_, ad, _) in enumerate(ETK_TUR):
        pay = et_top[k] / top_etk
        tur_ay.append((ad, [round(v * pay * (1.9 if (k == 3 and 5 <= i <= 8) else (.4 if (k == 3 and i in (0, 1, 2, 11)) else 1))) for i, v in enumerate(etk_ay)]))
    en_aktif = sorted(D, key=lambda x: -x["etkinlik"])[:8]
    gun = [("Pzt", 6), ("Sal", 5), ("Çar", 7), ("Per", 8), ("Cum", 12), ("Cmt", 31), ("Paz", 31)]
    faaliyet = (f'<div class="pc-body">'
                + kpi([("", "fa-calendar-check", str(top_etk), "Etkinlik", "up", "fa-arrow-trend-up", f"dernek başına {ond(top_etk / n)}"),
                       ("info", "fa-users", sayi(sum(x["ort_katilimci"] * x["etkinlik"] for x in D)), "Toplam katılımcı", "up", "fa-arrow-trend-up", "+%17"),
                       ("warm", "fa-user-check", f"%{ort_kat}", "Katılım oranı", "flat", "fa-people-arrows", "davetliye göre"),
                       ("ok", "fa-mountain-sun", str(et_top[3]), "Yayla ve doğa", "up", "fa-sun", "Haziran–Eylül yoğun")], "k4")
                + ikili(tt("fa-shapes", "Etkinlik Türü", "yıllık etkinlik")
                        + halka("Etkinlik türüne göre dağılım", [(ad, et_top[k]) for k, (_, ad, _) in enumerate(ETK_TUR)], str(top_etk), "etkinlik"),
                        tt("fa-location-dot", "Mekân", "etkinlik payı") + yatay("Mekâna göre etkinlik", [(a, round(top_etk * v / 100)) for a, v in MEKAN], kisa_=False))
                + bosluk(tt("fa-table-cells", "Etkinlik Türü × Ay", "etkinlik sayısı · son 12 ay")
                         + isi("Tür", V.AYLAR12, tur_ay, lambda v: str(v) if v else "—", "Etkinlik türü ve aya göre etkinlik sayısı"))
                + bosluk(ikili(tt("fa-trophy", "En Aktif Dernekler", "yıllık etkinlik")
                               + yatay("En çok etkinlik yapan dernekler", [(x["ad"], x["etkinlik"], f'{e(x["tur_ad"])} · {e(x["ilce"])} · katılım %{x["katilim"]}') for x in en_aktif], kisa_=False, birim="etkinlik", oran=False),
                               tt("fa-calendar-week", "Haftanın Günü", "etkinlik payı")
                               + sutun("Haftanın gününe göre etkinlik payı", [(a, v, f"%{v}") for a, v in gun])
                               + bosluk(tt("fa-people-line", "Etkinlik Başına Katılımcı", "türe göre ortalama")
                                        + sutun("Dernek türüne göre etkinlik başına katılımcı",
                                                [(V.DTUR[t].split(" ")[0], v, f"{v} kişi") for t in turler for v in [round(sum(x["ort_katilimci"] for x in D if x["tur"] == t) / max(1, tur_say[t]))]]))))
                + "</div>")

    # ---------------------------------------------------------------- DAYANIŞMA
    bagis = _ozet(D, "bagis"); koli = _ozet(D, "koli"); taziye = _ozet(D, "taziye"); burs = _ozet(D, "burs"); gsaat = _ozet(D, "gon_saat"); gon = _ozet(D, "gonullu")
    yard_ay = [round(bagis / 12 * w) for w in [1.6, 1.3, .9, 1.1, .8, .7, .7, .8, 1.2, 1.0, .9, 1.0]]
    yard_once = [round(v * .84) for v in yard_ay]
    dayanisma = (f'<div class="pc-body">'
                 + kpi([("ok", "fa-graduation-cap", str(burs), "Burslu öğrenci", "up", "fa-arrow-trend-up", "+%12 geçen yıla göre"),
                        ("info", "fa-hand-holding-dollar", "₺" + kisa(bagis).replace(" B", " B"), "Toplanan yardım", "up", "fa-arrow-trend-up", "+%19"),
                        ("", "fa-box-open", sayi(koli), "Gıda / ayni koli", "flat", "fa-truck", "Ramazan ve kış dönemi"),
                        ("warm", "fa-dove", str(taziye), "Taziye desteği", "flat", "fa-people-carry-box", "cenaze ve yol desteği"),
                        ("", "fa-hands-helping", sayi(gsaat), "Gönüllü saati", "up", "fa-arrow-trend-up", f"{sayi(gon)} gönüllü")])
                 + ikili(tt("fa-hand-holding-dollar", "Toplanan Yardım · Aylık", "₺ · 2026 ve 2025")
                         + cizgi("2026", yard_ay, V.AYLAR12, yard_once, "2025", "₺"),
                         tt("fa-sitemap", "Türe Göre Yardım", "₺")
                         + yatay("Dernek türüne göre toplanan yardım (₺)", sorted([(V.DTUR[t], sum(x["bagis"] for x in D if x["tur"] == t), f"{tur_say[t]} dernek") for t in turler], key=lambda z: -z[1])))
                 + bosluk(ikili(tt("fa-graduation-cap", "En Çok Burs Veren", "burslu öğrenci")
                                + yatay("En çok burs veren dernekler", [(x["ad"], x["burs"], f'{e(x["tur_ad"])} · {e(x["ilce"])}') for x in sorted(D, key=lambda x: -x["burs"])[:7]], kisa_=False, birim="öğrenci", oran=False),
                                tt("fa-hands-helping", "Gönüllü Saati", "en yüksek 7 dernek")
                                + yatay("Gönüllü saatine göre dernekler", [(x["ad"], x["gon_saat"], f'{x["gonullu"]} gönüllü · kişi başı {round(x["gon_saat"] / max(1, x["gonullu"]))} saat') for x in sorted(D, key=lambda x: -x["gon_saat"])[:7]], kisa_=False, birim="saat", oran=False)))
                 + "</div>")

    # ---------------------------------------------------------------- YÖNETİM VE UYUM
    gk_guncel = sum(1 for x in D if int(x["gk"][-4:]) >= 2024)
    rap = sum(1 for x in D if x["rapor"] == "teslim"); fed = sum(1 for x in D if x["fed_aidat"] == "odendi")
    yk_top = _ozet(D, "yk"); ykk = _ozet(D, "yk_kadin")
    uy_satir = []
    for x in D:
        sorun = _neden(x)
        uy = "uyumlu" if x["rapor"] == "teslim" and x["fed_aidat"] == "odendi" and int(x["gk"][-4:]) >= 2024 else "eksik"
        g, a_, y_ = x["gk"], x["gk"].split(".")[2], x["gk"].split(".")
        uy_satir.append(({"ad": x["ad"], "gk": f"{y_[2]}{y_[1]}{y_[0]}", "yk": x["yk"], "kadinyk": x["yk_kadin"], "uyum": x["uyum"], "tur": x["tur"], "ilce": x["ilce"]},
                         [hucre_ad(x["ad"], f'{e(x["tur_ad"])} · {e(x["ilce"])}', "fa-landmark-flag"),
                          f'<td class="kb-gizle-m"><span class="kb-tarih">{g}</span></td>', f'<td class="say kb-gizle-t">{x["yk"]}</td>', f'<td class="say kb-gizle-t">{x["yk_kadin"]}</td>',
                          f'<td>{pstat("ok", "Teslim") if x["rapor"] == "teslim" else pstat("hata", "Eksik")}</td>',
                          f'<td class="kb-gizle-m">{pstat("ok", "Ödendi") if x["fed_aidat"] == "odendi" else pstat("wait", "Gecikmede")}</td>',
                          f'<td class="say"><b>{x["uyum"]}</b></td>'], f'{x["ad"]} {x["ilce"]} {x["tur_ad"]}', uy))
    uyum_liste = istat_liste("diUy", "dernek", "Uyum Tablosu", "fa-scale-balanced", f"{n} dernek",
                             [("Dernek", "kb-ana", "ad", "metin"), ("Son Genel Kurul", "kb-gizle-m", "gk", "sayi"), ("YK", "say kb-gizle-t", "yk", "sayi"),
                              ("Kadın YK", "say kb-gizle-t", "kadinyk", "sayi"), ("Faaliyet Raporu", ""), ("Fed. Aidatı", "kb-gizle-m"), ("Uyum", "say", "uyum", "sayi")],
                             uy_satir, [("tur", "Tür:", [(k, a, tur_say[k]) for k, a in V.DTUR.items()], "Bütün Türler")],
                             ara_yer="Dernek ya da ilçe ara", cipler=[("uyumlu", "Uyumlu"), ("eksik", "Eksiği Var")])
    yonetim = (f'<div class="pc-body">'
               + kpi([("ok", "fa-people-roof", f"{gk_guncel}/{n}", "Genel kurulu güncel", "flat", "fa-calendar", "2024 ve sonrası"),
                      ("info" if rap == n else "warm", "fa-file-contract", f"{rap}/{n}", "Faaliyet raporu teslim", "flat", "fa-file-circle-exclamation", f"{n - rap} eksik"),
                      ("ok" if fed == n else "warm", "fa-receipt", f"{fed}/{n}", "Federasyon aidatı ödendi", "flat", "fa-clock", f"{n - fed} gecikmede"),
                      ("", "fa-user-tie", sayi(yk_top), "Yönetim kurulu üyesi", "flat", "fa-venus", f"%{round(ykk * 100 / yk_top)} kadın")], "k4")
               + ikili(tt("fa-circle-check", "Uyum Puanı", "dernek sayısı")
                       + sutun("Uyum puanına göre dernek", [(a, c, f"{c} dernek") for a, c in
                                                          [("100", sum(1 for x in D if x["uyum"] == 100)), ("80–99", sum(1 for x in D if 80 <= x["uyum"] < 100)),
                                                           ("50–79", sum(1 for x in D if 50 <= x["uyum"] < 80)), ("50 altı", sum(1 for x in D if x["uyum"] < 50))]]),
                       tt("fa-calendar", "Son Genel Kurul Yılı", "dernek sayısı")
                       + sutun("Son genel kurul yılına göre dernek", [(str(y), sum(1 for x in D if x["gk"].endswith(str(y))), str(sum(1 for x in D if x["gk"].endswith(str(y))))) for y in range(2023, 2027)]))
               + "</div>" + uyum_liste)

    # ---------------------------------------------------------------- DİJİTAL
    dijital = (f'<div class="pc-body">'
               + kpi([("info", "fa-eye", sayi(_ozet(D, "web")), "Dernek sayfası görüntüleme", "up", "fa-arrow-trend-up", "federasyon sitesi · 12 ay"),
                      ("", "fa-share-nodes", kisa(_ozet(D, "takipci")), "Sosyal medya takipçisi", "up", "fa-arrow-trend-up", "+%22"),
                      ("ok", "fa-id-card", f"%{round(sum(x['profil'] for x in D) / n)}", "Ortalama profil doluluğu", "flat", "fa-list-check", f"{sum(1 for x in D if x['profil'] == 100)} tam profil"),
                      ("warm", "fa-clock-rotate-left", str(sum(1 for x in D if x["profil"] < 65)), "Eksik profil", "flat", "fa-pen", "logo, iletişim ya da yönetim eksik")], "k4")
               + ikili(tt("fa-eye", "En Çok Görüntülenen Dernek Sayfaları", "federasyon sitesi")
                       + yatay("Görüntülenmeye göre dernek sayfaları", [(x["ad"], x["web"], f'{e(x["tur_ad"])} · {e(x["ilce"])} · profil %{x["profil"]}') for x in sorted(D, key=lambda x: -x["web"])[:8]], kisa_=False, oran=False),
                       tt("fa-id-card", "Profil Doluluğu", "dernek sayısı")
                       + sutun("Profil doluluğuna göre dernek", [(a, c, f"{c}") for a, c in [("%100", sum(1 for x in D if x["profil"] == 100)), ("%80–99", sum(1 for x in D if 80 <= x["profil"] < 100)),
                                                                                          ("%65–79", sum(1 for x in D if 65 <= x["profil"] < 80)), ("%65 altı", sum(1 for x in D if x["profil"] < 65))]])
                       + bosluk(tt("fa-share-nodes", "Sosyal Medya Takipçisi", "en yüksek 6")
                                + yatay("Sosyal medya takipçisine göre dernekler", [(x["ad"], x["takipci"], f'{e(x["tur_ad"])} · {e(x["sehir"])}') for x in sorted(D, key=lambda x: -x["takipci"])[:6]], oran=False)))
               + "</div>")

    # ---------------------------------------------------------------- KARŞILAŞTIRMA (sayfalı, karneli)
    sira = {x["id"]: i + 1 for i, x in enumerate(sorted(D, key=lambda x: -x["skor"]))}
    rows = []
    for x in D:
        sd = _skor_d(x["skor"])
        ek = max(range(len(ETK_TUR)), key=lambda k: x["etk_tur"][k])
        veri = {"ad": x["ad"], "tur": x["tur"], "ilce": x["ilce"], "sehir": x["sehir"], "skor": x["skor"], "uye": x["uye"], "buyume": x["buyume"], "aktif": x["aktif"],
                "etkinlik": x["etkinlik"], "katilim": x["katilim"], "burs": x["burs"], "bagis": x["bagis"], "profil": x["profil"], "kurulus": x["kurulus"],
                "son": x["son_etkinlik"][6:] + x["son_etkinlik"][3:5] + x["son_etkinlik"][:2],
                # karne alanları (yalnız gösterim)
                "tura": x["tur_ad"], "uyes": sayi(x["uye"]), "buyumes": ("+" if x["buyume"] >= 0 else "−") + f"%{abs(x['buyume'])}", "yeni": sayi(x["yeni"]),
                "ayrilan": sayi(x["ayrilan"]), "aktifs": f"%{x['aktif']}", "aidats": f"%{x['aidat']}", "kadins": f"%{x['kadin']}", "gencs": f"%{x['genc']}",
                "katilims": f"%{x['katilim']}", "ort": f"{x['ort_katilimci']} kişi", "sonr": x["son_etkinlik"], "etkbas": ETK_TUR[ek][1], "sira": f"{sira[x['id']]} / {n}",
                "bagiss": _tl(x["bagis"]), "koli": sayi(x["koli"]), "taziye": str(x["taziye"]), "gonullu": str(x["gonullu"]), "gonsaat": sayi(x["gon_saat"]),
                "gk": x["gk"], "yks": f"{x['yk']} üye · {x['yk_kadin']} kadın", "rapors": "Teslim edildi" if x["rapor"] == "teslim" else "Eksik",
                "fedaidats": "Ödendi" if x["fed_aidat"] == "odendi" else "Gecikmede", "uyums": f"{x['uyum']} / 100", "neden": ", ".join(_neden(x)) or "Yok",
                "webs": sayi(x["web"]), "takipcis": sayi(x["takipci"]), "profils": f"%{x['profil']}", "guncel": x["guncel"], "skord": sd[1],
                "href": f"duzenle.html?id={x['id']}", "uyehref": f"uyeler.html?dernek={x['id']}"}
        hs = [f'<td class="kb-ana"><div class="rcp-cell"><span class="kb-ava">{e(bas_harf(x["ad"]))}</span><div class="rcp-id"><div class="rcp-name" title="{e(x["ad"])}">{e(x["ad"])}</div>'
              f'<div class="rcp-by">{e(x["tur_ad"])} · {e(x["ilce"])} · {e(x["sehir"])}</div></div></div></td>',
              f'<td class="say">{pstat(sd[0], str(x["skor"]))}</td>', f'<td class="say">{sayi(x["uye"])}</td>', f'<td class="say">{degisim(x["buyume"])}</td>',
              f'<td class="say kb-gizle-m">%{x["aktif"]}</td>', f'<td class="say kb-gizle-m">{x["etkinlik"]}</td>', f'<td class="say kb-gizle-m">%{x["katilim"]}</td>',
              f'<td class="say kb-gizle-t">{_tl(x["bagis"])}</td>', f'<td class="say kb-gizle-t">%{x["profil"]}</td>',
              f'<td class="kb-gizle-t"><span class="kb-tarih">{x["son_etkinlik"]}</span></td>']
        rows.append((veri, hs, f'{x["ad"]} {x["ilce"]} {x["sehir"]} {x["tur_ad"]}', x["durum"]))
    karsilastir = istat_liste("di", "dernek", "Dernek Karşılaştırma", "fa-scale-balanced", f"{n} dernek · satırdaki karneyle bütün göstergeler",
                              [("Dernek", "kb-ana", "ad", "metin"), ("Skor", "say", "skor", "sayi"), ("Üye", "say", "uye", "sayi"), ("Büyüme", "say", "buyume", "sayi"),
                               ("Aktif", "say kb-gizle-m", "aktif", "sayi"), ("Etkinlik", "say kb-gizle-m", "etkinlik", "sayi"), ("Katılım", "say kb-gizle-m", "katilim", "sayi"),
                               ("Yardım", "say kb-gizle-t", "bagis", "sayi"), ("Profil", "say kb-gizle-t", "profil", "sayi"),
                               ("Son Etkinlik", "kb-gizle-t", "son", "sayi")],
                              rows, [("tur", "Tür:", [(k, a, tur_say[k]) for k, a in V.DTUR.items()], "Bütün Türler"),
                                     ("ilce", "İlçe:", [(i_, i_, il[i_]["d"]) for i_ in V.ILCE if i_ in il], "Bütün İlçeler"),
                                     ("sehir", "Şehir:", sorted({(x["sehir"], x["sehir"], sum(1 for y in D if y["sehir"] == x["sehir"])) for x in D}), "Bütün Şehirler")],
                              ara_yer="Dernek, ilçe ya da şehir ara", sayfa_boy=10, karne="diKarne",
                              cipler=[("aktif", "Aktif"), ("onay-bekliyor", "Onay Bekliyor"), ("pasif", "Pasif")])

    filtre = ('<div class="filter-bar">'
              + secici("diDonem", "Dönem:", [("2026", "2026 · son 12 ay", "Ara 2025 – Kas 2026"), ("2025", "2025", "yıllık bildirim"), ("2024", "2024", "yıllık bildirim")], "2026 · son 12 ay")
              + secici("diKars", "Karşılaştır:", [("onceki", "Önceki Yıl", "2025"), ("", "Karşılaştırma Yok", "")], "Önceki Yıl")
              + secici("diKap", "Kapsam:", [("", "Bütün Dernekler", ""), ("aktif", "Yalnız Aktif", ""), ("yurtdisi", "Yurt Dışı", "")], "Bütün Dernekler")
              + "</div>")
    sek = [("diGenel", "Genel Bakış", "fa-gauge-high"), ("diCog", "Coğrafya", "fa-map-location-dot"), ("diUye", "Üyelik", "fa-people-group"),
           ("diFaal", "Faaliyet", "fa-calendar-check"), ("diDay", "Dayanışma", "fa-hand-holding-heart"), ("diYon", "Uyum", "fa-scale-balanced"),
           ("diDij", "Dijital", "fa-globe"), ("diKar", "Karşılaştırma", "fa-scale-balanced")]
    govde = sekmeli("Dernek istatistikleri", sek, filtre,
                    {"diGenel": genel, "diCog": cografya, "diUye": uyelik, "diFaal": faaliyet, "diDay": dayanisma, "diYon": yonetim, "diDij": dijital, "diKar": karsilastir})
    main = (sayfa_basi("Dernek İstatistikleri", f"{n} üye dernek · son 12 ay · dernek sorumlularının yıllık bildirimi ve panel kayıtları · son güncelleme 02.12.2026 16.05",
                       btn_hedef("dernekler.liste", "Dernekler", "fa-landmark-flag") + "\n      "
                       + btn_hedef("raporlar.liste", "Sistem Raporu", "fa-file-contract", roller="super gyy analist"))
            + govde

            + _karne_sablon())
    sayfa("moduller/dernekler/istatistik.html", "dernekler.istatistik", "Dernek İstatistikleri", main, js=("bilesen", "form", "alan"))
