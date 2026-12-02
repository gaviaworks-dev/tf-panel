"""Dernek Üyeleri — üye derneklerin kendi üyeleri: dernek profili (seçilen derneğin bütün üyeleri üzerinden dağılımlar)
+ üye rehberi (sayfalı liste, üye karnesi). Kişisel veri: telefon ve e-posta maskeli; prototipte her dernekten örnek kayıtlar listelenir.
Toplamlar Dernek İstatistikleri ile aynı kaynaktan (tf_istat_dernek._zengin) gelir: üye, kadın, yaş, aktif, aidat, yeni, ayrılan, YK."""
import random
from tf_ortak import *
from tf_istat_ortak import *
import tf_veri as V
import tf_istat_dernek as TD

R = random.Random(1461)
ORNEK = 16  # dernek başına listelenen örnek üye

ERKEK = "Mehmet Mustafa Ahmet Ali Hasan Hüseyin İbrahim Osman Yusuf Murat Emre Burak Kemal Recep Şaban Yakup Ömer Halil Selim Kadir Cemal Eyüp Rıza Temel Fikri Erkan Serkan Oğuz Berk Arda Hakan Volkan".split()
KADIN = "Ayşe Fatma Emine Hatice Zeynep Elif Merve Esra Hacer Nuray Sevgi Gülsüm Şerife Büşra Derya Hülya Songül Tuğba Kübra Seda Nermin Dilek Ebru Yasemin Gamze Sibel".split()
SOYAD = ("Karadeniz Haliloğlu Karaosmanoğlu Hacısalihoğlu Kalyoncu Yazıcı Uzun Topal Kuloğlu Bayraktar Çakıroğlu Demirci Şahin Köse Ayvaz Bostan Sarı Ustaoğlu "
         "Mollaoğlu Kara Ural Türkmen Saral Ahıskalıoğlu Gültekin Aydın Çolak Tekin Yılmaz Kaya Kurt Erdem Şen Bıçakçı Ocak Kutlu Arslan Akbulut Taşkın Gürsoy "
         "Cebeci Hamzaoğlu Kasapoğlu Özdemir Sağlam Fidan Yavuz Keleş").split()
KOY = {"Maçka": ["Hamsiköy", "Coşandere", "Ormanüstü", "Altındere", "Ocaklı", "Yazlık"], "Akçaabat": ["Hıdırnebi", "Akçakale", "Darıca", "Mersin", "Yıldızlı", "Söğütlü"],
       "Of": ["Sugeldi", "Uğurlu", "Ballıca", "Kıyıcık", "Gürpınar", "Eskipazar"], "Sürmene": ["Çamburnu", "Ağaçbaşı", "Petekli", "Yeşilköy", "Kutlular"],
       "Tonya": ["Kalecik", "Kızılağaç", "Sayvan", "Çayıriçi", "İskenderli"], "Vakfıkebir": ["Büyükliman", "Kemaliye", "Çarşı", "Bozalan", "Mahmutlu"],
       "Çaykara": ["Uzungöl", "Şahinkaya", "Ataköy", "Taşkıran", "Kabataş", "Maraşlı"], "Yomra": ["Kaşüstü", "Kayabaşı", "Özdil", "Sancak", "Tütüncüler"],
       "Dernekpazarı": ["Kondu", "Ormanseven", "Taşçılar", "Gürgenli", "Akıncı"], "Şalpazarı": ["Ağasar", "Simenli", "Kayabaşı", "Sayvançatak", "Geyikli"],
       "Ortahisar": ["Boztepe", "Kaymaklı", "Çukurçayır", "Gülbaharhatun", "Bahçecik", "Pelitli"], "Arsin": ["Yeşilyalı", "Kalecik", "Atayurt", "Fındıklı"],
       "Araklı": ["Yeşilyurt", "Pervane", "Taşönü", "Kayalar", "Bereketli"]}
YER = {"İstanbul": ["Ümraniye", "Ataşehir", "Pendik", "Kartal", "Sultanbeyli", "Esenyurt", "Kadıköy", "Üsküdar", "Sancaktepe", "Beylikdüzü"],
       "Ankara": ["Çankaya", "Keçiören", "Yenimahalle", "Etimesgut", "Mamak"], "Kocaeli": ["İzmit", "Gebze", "Darıca", "Körfez"],
       "Bursa": ["Nilüfer", "Osmangazi", "Yıldırım"], "İzmir": ["Karşıyaka", "Bornova", "Buca"], "Berlin": ["Kreuzberg", "Neukölln", "Wedding", "Spandau"],
       "Rotterdam": ["Feijenoord", "Delfshaven", "Charlois"], "Brüksel": ["Schaerbeek", "Saint-Josse", "Anderlecht"], "Viyana": ["Favoriten", "Ottakring", "Brigittenau"]}
MESLEK_GENEL = [("Esnaf", 16), ("Emekli", 15), ("Özel sektör çalışanı", 14), ("Memur", 9), ("Öğretmen", 7), ("Mühendis", 6), ("Sağlık çalışanı", 5),
                ("Serbest meslek", 6), ("Öğrenci", 8), ("Nakliye ve lojistik", 6), ("İnşaat ve müteahhitlik", 5), ("Akademisyen", 2), ("Avukat", 1)]
MESLEK_OZEL = {"Hekim": [("Hekim", 62), ("Diş hekimi", 14), ("Eczacı", 10), ("Sağlık yöneticisi", 6), ("Emekli", 8)],
               "Mühendis": [("İnşaat mühendisi", 26), ("Makine mühendisi", 18), ("Mimar", 17), ("Elektrik-elektronik müh.", 15), ("Bilgisayar mühendisi", 14), ("Emekli", 10)],
               "Esnaf": [("Esnaf", 48), ("Lokanta ve fırın", 18), ("Toptancı", 12), ("Nakliye ve lojistik", 12), ("Emekli", 10)],
               "İş İnsan": [("Şirket sahibi", 52), ("Yönetici", 24), ("İnşaat ve müteahhitlik", 14), ("Mali müşavir", 10)],
               "Hasır": [("Hasır ustası", 44), ("Kuyumcu", 26), ("Esnaf", 18), ("Emekli", 12)], "Bıçak": [("Bıçak ustası", 46), ("Esnaf", 28), ("Emekli", 16), ("Öğrenci", 10)]}
EGITIM = [("İlkokul", 14), ("Ortaokul", 11), ("Lise", 31), ("Ön lisans", 12), ("Lisans", 26), ("Yüksek lisans · doktora", 6)]
GOREV_YK = ["Başkan", "Başkan Yardımcısı", "Genel Sekreter", "Sayman", "YK Üyesi", "YK Üyesi", "YK Üyesi", "YK Üyesi", "YK Üyesi", "YK Üyesi", "YK Üyesi"]


def _sec(agirlik):
    return R.choices([a for a, _ in agirlik], [w for _, w in agirlik])[0]


def _dagit(top, agirlik):
    """top'u ağırlıklara göre tam sayılara böl (toplam korunur)."""
    s = sum(w for _, w in agirlik) or 1
    v = [int(top * w / s) for _, w in agirlik]
    for i in sorted(range(len(v)), key=lambda i: -(top * agirlik[i][1] / s - v[i]))[: top - sum(v)]:
        v[i] += 1
    return [(a, n) for (a, _), n in zip(agirlik, v)]


def _maske_tel(r):
    return f"05{r.randint(30, 59)} *** ** {r.randint(10, 99)}"


def _maske_ep(ad, soyad):
    return f"{ad[0].lower()}***{soyad[-1].lower()}@{R.choice(['gmail.com', 'hotmail.com', 'outlook.com', 'yandex.com'])}".translate(str.maketrans("çğıöşüİ", "cgiosui"))


def _meslek_agirlik(d):
    for k, v in MESLEK_OZEL.items():
        if k in d["ad"]:
            return v
    return MESLEK_GENEL


MEDENI = [("Evli", 64), ("Bekâr", 27), ("Dul · boşanmış", 9)]
CALISMA = [("Çalışıyor", 52), ("Emekli", 22), ("Kendi işi", 13), ("Öğrenci", 7), ("Çalışmıyor", 6)]
KUSAK = [("Trabzon doğumlu", 46), ("İkinci kuşak", 39), ("Üçüncü kuşak", 15)]
GIDIS = [("Her yaz", 38), ("Yılda birkaç kez", 27), ("Bayramlarda", 17), ("Nadiren", 13), ("Hiç", 5)]
ODEME = [("Havale · EFT", 41), ("Kredi kartı", 24), ("Elden · makbuz", 22), ("Otomatik ödeme", 13)]
UTUR = [("Asil üye", 91), ("Fahri üye", 7), ("Onursal üye", 2)]
KANAL = [("Dernek lokali", 34), ("Tavsiye · üye referansı", 27), ("Etkinlik standı", 18), ("Federasyon sitesi", 14), ("Toplu kayıt (köy)", 7)]
ETK_AD = [a for _, a, _ in TD.ETK_TUR]
GON_ALAN = [("Etkinlik organizasyonu", 31), ("Cenaze ve taziye", 19), ("Burs ve eğitim", 16), ("Gıda ve ayni yardım", 14), ("Gençlik ve spor", 11), ("Halkla ilişkiler", 9)]
IZIN = [("E-bülten ve SMS", 46), ("Yalnız SMS", 21), ("Yalnız e-bülten", 15), ("İzin yok", 18)]
TERCIH = [("WhatsApp", 44), ("SMS", 22), ("Telefon", 16), ("E-posta", 14), ("Posta", 4)]
KVKK = [("Açık rıza güncel", 78), ("Yenilenmeli", 15), ("Rıza yok", 7)]
DURUM_AG = lambda d: [("Aktif", d["aktif"]), ("Pasif", round((100 - d["aktif"]) * .82)), ("Askıda", 100 - d["aktif"] - round((100 - d["aktif"]) * .82))]
AIDAT_TL = {"gurbet": 50, "meslek": 1200, "kultur": 600, "koy": 300, "ilce": 600}  # gurbet: € / ay değil, yıllık €; diğerleri ₺/yıl


def _oyna(ag, j=.35):
    """ağırlıkları dernek başına hafifçe oynat."""
    return [(a, max(1, round(w * R.uniform(1 - j, 1 + j)))) for a, w in ag]


def _profil(d):
    """Derneğin bütün üyeleri üzerinden dağılımlar (yıllık bildirim). Her dağılımın toplamı = üye sayısı."""
    u = d["uye"]
    koy = KOY.get(d["ilce"], ["Merkez", "Sahil", "Yayla", "Köyler"])
    koy_ag = [(k, R.randint(6, 30)) for k in koy] + [("Diğer köy ve mahalleler", R.randint(8, 18))]
    if "Köy" in d["ad"] or "Mahalle" in d["ad"] or "Hamsiköy" in d["ad"]:
        ana = next((k for k in koy if k.split()[0] in d["ad"]), koy[0])
        koy_ag = [(ana, 70)] + [(k, R.randint(2, 6)) for k in koy if k != ana][:4] + [("Diğer köy ve mahalleler", 6)]
    yerler = YER.get(d["sehir"], ["Merkez"])
    yd = d["sehir"] in ("Berlin", "Rotterdam", "Brüksel", "Viyana")
    yer_ag = [(y, R.randint(5, 28)) for y in yerler] + [("Trabzon", R.randint(4, 12)), ("Diğer şehirler", R.randint(4, 10))]
    ilk = max(0, 2026 - d["kurulus"])
    sure_ag = [("1–3 yıl", R.randint(14, 24)), ("3–5 yıl", R.randint(12, 20)), ("5–10 yıl", R.randint(14, 26) if ilk >= 5 else 0), ("10+ yıl", R.randint(16, 34) if ilk >= 10 else 0)]
    pasif = 100 - d["aktif"]
    katil_ag = [("Hiç", pasif), ("1–2", round(d["aktif"] * .44)), ("3–5", round(d["aktif"] * .34)), ("6+", d["aktif"] - round(d["aktif"] * .44) - round(d["aktif"] * .34))]
    yas5 = [("18–29", d["yas"][0]), ("30–44", d["yas"][1]), ("45–59", d["yas"][2]), ("60–69", round(d["yas"][3] * .62)), ("70+", d["yas"][3] - round(d["yas"][3] * .62))]
    kad = round(u * d["kadin"] / 100)
    gon = round(u * R.uniform(.08, .2)); bag = round(u * R.uniform(.18, .42))
    tutar = AIDAT_TL[d["tur"]]
    odeyen = round(u * (d["aidat"] - 3) / 100)
    aidat_ay = [round(odeyen * tutar * w / 100) for w in [24, 9, 6, 5, 5, 4, 5, 6, 8, 10, 9, 9]]
    giris = [max(0, round(d["yeni"] * w / 100)) for w in [8, 7, 9, 8, 7, 8, 9, 10, 9, 9, 8, 8]]; giris[-1] += d["yeni"] - sum(giris)
    cikis = [max(0, round(d["ayrilan"] * w / 100)) for w in [9, 8, 8, 9, 8, 8, 8, 8, 9, 8, 8, 9]]; cikis[-1] += d["ayrilan"] - sum(cikis)
    etk_ag = [(a, max(1, n)) for a, n in zip(ETK_AD, d["etk_tur"])]
    return {"u": u, "yas": _dagit(u, yas5), "cins": [("Erkek", u - kad), ("Kadın", kad)], "egitim": _dagit(u, _oyna(EGITIM)), "medeni": _dagit(u, _oyna(MEDENI, .15)),
            "calisma": _dagit(u, _oyna(CALISMA)), "meslek": _dagit(u, _meslek_agirlik(d)), "koy": _dagit(u, koy_ag), "yer": _dagit(u, yer_ag),
            "yurt": _dagit(u, [("Yurt dışı", 86), ("Türkiye", 14)] if yd else [("Türkiye", 97), ("Yurt dışı", 3)]),
            "kusak": _dagit(u, _oyna([("Almanya doğumlu", 44), ("Trabzon doğumlu", 41), ("Üçüncü kuşak", 15)] if yd else KUSAK, .2)),
            "gidis": _dagit(u, _oyna(GIDIS, .25)), "sure": [("0–1 yıl", min(d["yeni"], u))] + _dagit(max(0, u - d["yeni"]), [x for x in sure_ag if x[1] > 0]),
            "durum": _dagit(u, DURUM_AG(d)), "aidat": _dagit(u, [("Ödendi", d["aidat"] - 3), ("Gecikmede", 100 - d["aidat"]), ("Muaf", 3)]),
            "odeme": _dagit(odeyen, _oyna(ODEME, .3)), "utur": _dagit(u, UTUR), "kanal": _dagit(u, _oyna(KANAL, .4)), "katil": _dagit(u, katil_ag),
            "etk": _dagit(round(u * d["aktif"] / 100), etk_ag), "gon": [("Gönüllü", gon), ("Gönüllü değil", u - gon)], "gon_alan": _dagit(gon, _oyna(GON_ALAN, .4)),
            "bagis": [("Bağış yaptı", bag), ("Bağış yok", u - bag)], "izin": _dagit(u, _oyna(IZIN, .25)), "tercih": _dagit(u, _oyna(TERCIH, .3)),
            "kvkk": _dagit(u, _oyna(KVKK, .15)), "dolu": [("Telefon", R.randint(94, 100)), ("E-posta", R.randint(58, 86)), ("Adres · ilçe", R.randint(72, 95)),
                                                          ("Doğum yılı", R.randint(80, 99)), ("Memleket köyü", R.randint(70, 97)), ("Meslek", R.randint(55, 88))],
            "giris": giris, "cikis": cikis, "aidat_ay": aidat_ay, "katil_ay": [round(d["katilim"] * w) for w in [.7, .6, .7, .8, .9, 1, 1.2, 1.3, 1, .9, .8, .9]],
            "tutar": tutar, "para": "€" if yd else "₺", "odeyen": odeyen, "kadin": d["kadin"], "aktif": d["aktif"], "aidat_y": d["aidat"], "yeni": d["yeni"], "ayrilan": d["ayrilan"],
            "buy": d["buyume"], "gon_saat": d["gon_saat"]}


def _yas_ort(p):
    orta = {"18–29": 24, "30–44": 37, "45–59": 52, "60–69": 64.5, "70+": 74}
    return round(sum(orta[a] * n for a, n in p["yas"]) / max(1, p["u"]))


def _topla(proflar):
    t = {}
    for k, v in proflar[0].items():
        if isinstance(v, list) and v and isinstance(v[0], tuple):
            acc = {}
            for p in proflar:
                for a, n in p[k]:
                    acc[a] = acc.get(a, 0) + n
            t[k] = list(acc.items())
        elif isinstance(v, list):
            t[k] = [sum(p[k][i] for p in proflar) for i in range(len(v))]
    u = sum(p["u"] for p in proflar)
    t["u"] = u
    for k in ("kadin", "aktif", "aidat_y", "buy"):
        t[k] = round(sum(p[k] * p["u"] for p in proflar) / u, 1)
    for k in ("yeni", "ayrilan", "odeyen", "gon_saat"):
        t[k] = sum(p[k] for p in proflar)
    t["tutar"] = round(sum(p["tutar"] * p["u"] for p in proflar if p["para"] == "₺") / sum(p["u"] for p in proflar if p["para"] == "₺"))
    t["para"] = "₺"
    t["aidat_ay"] = [sum(p["aidat_ay"][i] for p in proflar if p["para"] == "₺") for i in range(12)]
    t["katil_ay"] = [round(sum(p["katil_ay"][i] * p["u"] for p in proflar) / u) for i in range(12)]
    return t


KARNE_ALAN = ("ad", "no", "dogum", "yas", "cins", "medeni", "egitim", "meslek", "calisma", "koy", "ilce", "kusak", "gidis", "yer", "dernekad", "gorev", "utur", "kayit",
              "sure", "kanal", "referans", "durumad", "tutar", "aidatad", "sonodeme", "borcs", "odeme", "gecmis", "etk", "etks", "sonetk", "etktur", "gon", "gonalan",
              "bagiss", "tel", "ep", "tercih", "izin", "kvkkd", "kvkk", "dernekhref")
GOREV_SIRA = {g: i for i, g in enumerate(["Başkan", "Başkan Yardımcısı", "Genel Sekreter", "Sayman", "YK Üyesi", "Denetim Kurulu"])}


def _uyeler(d, prof):
    """Örnek üye kayıtları: önce yönetim ve denetim kurulu, sonra üyeler (dağılımlardan örneklenir)."""
    rows = []
    gorevler = GOREV_YK[:d["yk"]] + ["Denetim Kurulu"] * 3
    w = lambda k: [(a, n) for a, n in prof[k] if not a.startswith("Diğer")] or prof[k]
    for i in range(ORNEK):
        gorev = gorevler[i] if i < len(gorevler) else "Üye"
        kadin = (i >= d["yk"] - d["yk_kadin"]) if gorev in GOREV_YK[:d["yk"]] else (R.random() * 100 < d["kadin"])
        ad = R.choice(KADIN if kadin else ERKEK); soyad = R.choice(SOYAD)
        lo, hi = {"18–29": (18, 29), "30–44": (30, 44), "45–59": (45, 59), "60–69": (60, 69), "70+": (70, 84)}[_sec(prof["yas"])]
        if gorev != "Üye": lo, hi = max(lo, 32), max(hi, 34)
        yas = R.randint(lo, max(lo, hi))
        yil_min = max(d["kurulus"], 2026 - yas + 18)
        kayit_yil = R.randint(min(yil_min, 2026), 2026) if gorev == "Üye" else R.randint(min(yil_min, 2023), 2023)
        durum = "aktif" if R.random() * 100 < d["aktif"] + (25 if gorev != "Üye" else 0) else R.choice(["pasif", "pasif", "askida"])
        aidat = "muaf" if gorev == "Üye" and yas >= 75 else ("odendi" if R.random() * 100 < d["aidat"] + (20 if gorev != "Üye" else 0) else "gecikme")
        etk = 0 if durum != "aktif" else R.choice([1, 2, 2, 3, 3, 4, 5, 6, 8, 11])
        if gorev != "Üye": etk = max(etk, R.randint(6, 14))
        meslek = "Emekli" if yas >= 66 else ("Öğrenci" if yas <= 22 else _sec([m for m in prof["meslek"] if not (m[0] == "Öğrenci" and yas > 26) and not (m[0] == "Emekli" and yas < 50)] or prof["meslek"]))
        calisma = "Emekli" if meslek == "Emekli" else ("Öğrenci" if meslek == "Öğrenci" else R.choice(["Çalışıyor", "Çalışıyor", "Kendi işi"]))
        gecmis = " · ".join(f"{y} {'✓' if (aidat == 'odendi' or y < 2026) and R.random() < .9 else '—'}" for y in (2024, 2025, 2026) if y >= kayit_yil) or "—"
        gon = R.random() < .18 or gorev != "Üye"
        rows.append({"ad": f"{ad} {soyad}", "kadin": kadin, "yas": yas, "dogum": 2026 - yas, "gorev": gorev,
                     "koy": _sec(w("koy")) + (" Mah." if d["ilce"] == "Ortahisar" else " Köyü"),
                     "yer": (_sec(w("yer")) + f", {d['sehir']}") if R.random() < .82 else R.choice(["Trabzon", "Rize", "Samsun", "Sakarya"]),
                     "meslek": meslek, "calisma": calisma, "egitim": _sec(prof["egitim"]), "medeni": "Bekâr" if yas < 25 else _sec(prof["medeni"]),
                     "kusak": _sec(prof["kusak"]), "gidis": _sec(prof["gidis"]), "kayit": f"{R.randint(1, 28):02d}.{R.randint(1, 12):02d}.{kayit_yil}", "kayit_yil": kayit_yil,
                     "utur": "Asil üye" if gorev != "Üye" else _sec(prof["utur"]), "kanal": _sec(prof["kanal"]),
                     "referans": f"{R.choice(ERKEK + KADIN)} {R.choice(SOYAD)}" if R.random() < .4 else "—",
                     "durum": durum, "aidat": aidat, "odeme": _sec(prof["odeme"]) if aidat != "muaf" else "—", "gecmis": gecmis,
                     "son_odeme": f"{R.randint(1, 28):02d}.{R.randint(1, 11):02d}.2026" if aidat == "odendi" else ("—" if aidat == "muaf" else f"{R.randint(1, 28):02d}.{R.randint(1, 12):02d}.2025"),
                     "borc": 0 if aidat != "gecikme" else prof["tutar"] * R.choice([1, 1, 2]), "etk": etk, "son_etk": V.tarih(R.randint(2, 70), False) if etk else "—",
                     "etk_tur": _sec(prof["etk"]) if etk else "—", "gonullu": gon, "gon_alan": _sec(prof["gon_alan"]) if gon else "—",
                     "bagis": R.choice([0, 0, 250, 500, 1000, 2500]) if gorev == "Üye" else R.choice([1000, 2500, 5000]),
                     "izin": _sec(prof["izin"]), "tercih": _sec(prof["tercih"]), "kvkk": f"{R.randint(1, 28):02d}.{R.randint(1, 12):02d}.{max(kayit_yil, 2023)}",
                     "kvkk_d": _sec(prof["kvkk"]), "tel": _maske_tel(R), "ep": _maske_ep(ad, soyad), "no": f"{d['id'][:3].upper()}-{kayit_yil % 100:02d}{R.randint(100, 999)}"})
    return rows


def _karne():
    alan = lambda etk, k: f'<div class="kb-karne-s"><span>{e(etk)}</span><b data-oz="{k}">—</b></div>'
    bolum = [("ukKim", "Kimlik", "fa-id-card", [("Ad soyad", "ad"), ("Üye no", "no"), ("Doğum yılı", "dogum"), ("Yaş", "yas"), ("Cinsiyet", "cins"), ("Medeni durum", "medeni"),
                                                ("Eğitim", "egitim"), ("Meslek", "meslek"), ("Çalışma durumu", "calisma")]),
             ("ukMem", "Memleket", "fa-house-chimney", [("Memleket köyü", "koy"), ("Derneğin ilçesi", "ilce"), ("Kuşak", "kusak"), ("Memlekete gidiş", "gidis"), ("Yaşadığı yer", "yer")]),
             ("ukUye", "Üyelik", "fa-address-card", [("Dernek", "dernekad"), ("Görev", "gorev"), ("Üyelik türü", "utur"), ("Kayıt tarihi", "kayit"), ("Üyelik süresi", "sure"),
                                                     ("Kayıt kanalı", "kanal"), ("Referans üye", "referans"), ("Durum", "durumad")]),
             ("ukAid", "Aidat", "fa-coins", [("Yıllık aidat", "tutar"), ("Durum", "aidatad"), ("Son ödeme", "sonodeme"), ("Borç", "borcs"), ("Ödeme yöntemi", "odeme"), ("Son 3 yıl", "gecmis")]),
             ("ukKat", "Katılım", "fa-calendar-check", [("Etkinlik · 12 ay", "etks"), ("Son etkinlik", "sonetk"), ("En sık katıldığı", "etktur"), ("Gönüllü", "gon"),
                                                         ("Gönüllülük alanı", "gonalan"), ("Bağış · 12 ay", "bagiss")]),
             ("ukIlt", "İletişim", "fa-address-book", [("Telefon", "tel"), ("E-posta", "ep"), ("Tercih ettiği kanal", "tercih"), ("İletişim izni", "izin"), ("KVKK açık rıza", "kvkkd"),
                                                        ("Rıza tarihi", "kvkk")])]
    tabs = "".join(f'<button aria-selected="{"true" if i == 0 else "false"}" class="sa-form-tab{" is-on" if i == 0 else ""}" data-panel="{pid}" role="tab" type="button">{e(ad)}</button>'
                   for i, (pid, ad, ik, _) in enumerate(bolum))
    pan = "".join(f'<div class="sa-form-panel"{"" if i == 0 else " hidden"} id="{pid}" role="tabpanel"><div class="kb-karne-izgara">{"".join(alan(a, k) for a, k in al)}</div></div>'
                  for i, (pid, _, _, al) in enumerate(bolum))
    return f"""
<template id="uyKarne" data-baslik="Üye Karnesi" data-alt="Dernek üye kaydı · kişisel veriler maskeli">
  <div class="kb-karne-bas"><div><h3 data-oz="ad">—</h3><p><span data-oz="no">—</span> · <span data-oz="gorev">—</span> · <span data-oz="dernekad">—</span></p></div>
    <div class="kb-karne-skor"><b data-oz="etk">—</b><small>etkinlik · 12 ay</small><span data-oz="durumad">—</span></div></div>
  <div class="kb-bant bilgi">{ico("fa-user-shield")}<span><b>Kişisel veri.</b> Telefon ve e-posta maskelidir; açık hali yalnız derneğin sorumlusu ve Süper Admin görür, her görüntüleme denetim izine yazılır.</span></div>
  <div class="tf-karne-sekme" data-sekmeli><div class="sa-form-tabs" role="tablist" aria-label="Üye karnesi bölümleri">{tabs}</div>{pan}</div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-ghost btn-sm" data-kapat>Kapat</button>
    <a class="btn btn-acc btn-sm" data-oz-bag="dernekhref" href="duzenle.html">{ico("fa-landmark-flag")}Dernek Kaydına Git</a>
  </div>
</template>
"""


def _yuva(k, sinif=""):
    return f'<div data-uy="{k}"{f" class={chr(34)}{sinif}{chr(34)}" if sinif else ""}></div>'


def _paneller():
    """Sekme iskeleti: başlıklar sunucuda, grafikler [data-uy] yuvalarına seçilen derneğin verisinden çizilir (tf-uye-profil.js mantığı bilesen.js'te)."""
    Y = _yuva
    return [
        ("uyGenel", "Genel Bakış", "fa-gauge-high",
         Y("kpi") + ikili(tt("fa-arrow-right-arrow-left", "Üye Girişi ve Çıkışı · Aylık", "son 12 ay") + Y("giris"),
                          tt("fa-toggle-on", "Üyelik Durumu", "üye") + Y("durum"))
         + bosluk(ikili(tt("fa-cake-candles", "Yaş", "üye sayısı") + Y("yas"), tt("fa-venus-mars", "Cinsiyet", "üye") + Y("cins")))),
        ("uyDemo", "Demografi", "fa-people-group",
         ikili(tt("fa-graduation-cap", "Eğitim", "üye") + Y("egitim"), tt("fa-ring", "Medeni Durum", "üye") + Y("medeni"))
         + bosluk(ikili(tt("fa-briefcase", "Meslek", "üye") + Y("meslek"), tt("fa-user-clock", "Çalışma Durumu", "üye") + Y("calisma")))),
        ("uyMem", "Memleket", "fa-house-chimney",
         ikili(tt("fa-house-chimney", "Memleket · Köy ve Mahalle", "üyenin köken yeri") + Y("koy"), tt("fa-location-dot", "Yaşadığı Yer", "ilçe · şehir") + Y("yer"))
         + bosluk(ikili(tt("fa-earth-europe", "Türkiye · Yurt Dışı", "üye") + Y("yurt") + bosluk(tt("fa-people-arrows", "Kuşak", "üye") + Y("kusak")),
                        tt("fa-route", "Memlekete Gidiş", "üyenin beyanı · üye") + Y("gidis")))),
        ("uyAid", "Aidat", "fa-coins",
         Y("aidkpi") + ikili(tt("fa-chart-line", "Aidat Tahsilatı · Aylık", "son 12 ay") + Y("aidatay"), tt("fa-coins", "Aidat Durumu", "üye") + Y("aidat"))
         + bosluk(ikili(tt("fa-hourglass-half", "Üyelik Süresi", "üye sayısı") + Y("sure"), tt("fa-credit-card", "Ödeme Yöntemi", "ödeyen üye") + Y("odeme")))
         + bosluk(ikili(tt("fa-id-badge", "Üyelik Türü", "üye") + Y("utur"), tt("fa-door-open", "Kayıt Kanalı", "üyenin derneğe geldiği yol") + Y("kanal")))),
        ("uyKat", "Katılım", "fa-hands-holding-circle",
         ikili(tt("fa-calendar-check", "Etkinliğe Katılım", "son 12 ayda katıldığı etkinlik · üye") + Y("katil"),
               tt("fa-chart-line", "Katılım Oranı · Aylık", "davetliye göre %") + Y("katilay"))
         + bosluk(ikili(tt("fa-shapes", "En Çok Katılınan Etkinlik Türü", "aktif üye") + Y("etk") + bosluk(tt("fa-hand-holding-heart", "Bağış", "son 12 ay · üye") + Y("bagis")),
                        tt("fa-hands-helping", "Gönüllülük", "üye") + Y("gon") + bosluk(tt("fa-list-check", "Gönüllülük Alanı", "gönüllü üye") + Y("gonalan"))))),
        ("uyIlt", "İletişim", "fa-address-book",
         ikili(tt("fa-bell", "İletişim İzni", "üye") + Y("izin"), tt("fa-comments", "Tercih Edilen Kanal", "üye") + Y("tercih"))
         + bosluk(ikili(tt("fa-user-shield", "KVKK Açık Rıza", "üye") + Y("kvkk"), tt("fa-list-check", "Kayıt Doluluğu", "alanı dolu üye yüzdesi") + Y("dolu")))),
        ("uyYon", "Yönetim", "fa-people-roof", Y("yon")),
    ]


def uret():
    TD._zengin()
    D = TD.D
    proflar = {d["id"]: _profil(d) for d in D}
    top_uye = sum(d["uye"] for d in D)
    tum = _topla(list(proflar.values()))
    veri = {"aylar": V.AYLAR12, "p": {}}
    satirlar = []
    DUR = {"aktif": "Aktif", "pasif": "Pasif", "askida": "Askıda"}
    AID = {"odendi": ("ok", "Ödendi"), "gecikme": ("wait", "Gecikmede"), "muaf": ("off", "Muaf")}
    yk_hepsi = []
    karne_veri = {}
    for d in D:
        p = proflar[d["id"]]
        uy = _uyeler(d, p)
        yk = sorted([x for x in uy if x["gorev"] != "Üye"], key=lambda x: GOREV_SIRA.get(x["gorev"], 9))
        veri["p"][d["id"]] = {"ad": d["ad"], "alt": f'{d["tur_ad"]} · {d["ilce"]} · {d["sehir"]} · kuruluş {d["kurulus"]} · son genel kurul {d["gk"]}',
                              "skor": d["skor"], "skord": TD._skor_d(d["skor"]), "href": f"duzenle.html?id={d['id']}", "yasort": _yas_ort(p),
                              "yk": [[x["ad"], x["gorev"], f'{x["meslek"]} · {x["yas"]} yaş · {x["kayit_yil"]}’den beri üye', x["etk"], AID[x["aidat"]][1]] for x in yk],
                              **{k: v for k, v in p.items()}}
        yk_hepsi.append([d["ad"], next((x["ad"] for x in yk if x["gorev"] == "Başkan"), "—"), f'{d["yk"]} YK · {d["yk_kadin"]} kadın', d["gk"]])
        for x in uy:
            sure = 2026 - x["kayit_yil"]
            r = {"ad": x["ad"], "dernek": d["id"], "dernekad": d["ad"], "ilce": d["ilce"], "gorev": x["gorev"],
                 "rol": "yonetim" if x["gorev"] not in ("Üye", "Denetim Kurulu") else ("denetim" if x["gorev"] == "Denetim Kurulu" else "uye"),
                 "yas": x["yas"], "dogum": x["dogum"], "cins": "Kadın" if x["kadin"] else "Erkek", "cinsiyet": "k" if x["kadin"] else "e", "medeni": x["medeni"],
                 "egitim": x["egitim"], "meslek": x["meslek"], "calisma": x["calisma"], "koy": f'{x["koy"]} · {d["ilce"]}', "kusak": x["kusak"], "gidis": x["gidis"], "yer": x["yer"],
                 "utur": x["utur"], "kayit": x["kayit"], "kayityil": x["kayit_yil"], "sure": "1 yıldan az" if sure == 0 else f"{sure} yıl", "kanal": x["kanal"], "referans": x["referans"],
                 "durumad": DUR[x["durum"]], "tutar": "—" if x["aidat"] == "muaf" else f'{p["para"]}{sayi(p["tutar"])}', "aidat": x["aidat"], "aidatad": AID[x["aidat"]][1],
                 "sonodeme": x["son_odeme"], "borcs": "—" if not x["borc"] else f'{p["para"]}{sayi(x["borc"])}', "odeme": x["odeme"], "gecmis": x["gecmis"],
                 "etk": x["etk"], "etks": f'{x["etk"]} etkinlik', "sonetk": x["son_etk"], "etktur": x["etk_tur"], "gon": "Evet" if x["gonullu"] else "Hayır", "gonalan": x["gon_alan"],
                 "bagiss": "—" if not x["bagis"] else f'{p["para"]}{sayi(x["bagis"])}', "tel": x["tel"], "ep": x["ep"], "tercih": x["tercih"], "izin": x["izin"],
                 "kvkkd": x["kvkk_d"], "kvkk": x["kvkk"], "no": x["no"], "dernekhref": f"duzenle.html?id={d['id']}"}
            hs = [f'<td class="kb-ana"><div class="rcp-cell"><span class="kb-ava">{e(bas_harf(x["ad"]))}</span><div class="rcp-id"><div class="rcp-name" title="{e(x["ad"])}">{e(x["ad"])}</div>'
                  f'<div class="rcp-by">{e(x["no"])}{" · <b>" + e(x["gorev"]) + "</b>" if x["gorev"] != "Üye" else ""}</div></div></div></td>',
                  f'<td class="kb-gizle-m"><div class="tf-hucre-2"><span>{e(d["ad"])}</span><small>{e(d["ilce"])} · {e(d["sehir"])}</small></div></td>',
                  f'<td class="kb-gizle-t"><div class="tf-hucre-2"><span>{e(x["koy"])}</span><small>{e(x["yer"])}</small></div></td>',
                  f'<td class="say">{x["yas"]}</td>', f'<td class="kb-gizle-t"><div class="tf-hucre-2"><span>{e(x["meslek"])}</span><small>{e(x["egitim"])}</small></div></td>',
                  f'<td class="say kb-gizle-m">{x["kayit_yil"]}</td>', f'<td>{pstat(*AID[x["aidat"]])}</td>', f'<td class="say kb-gizle-m">{x["etk"]}</td>']
            uid = f"u{len(satirlar)}"
            LISTE_ALAN = ("ad", "dernek", "dernekad", "rol", "yas", "cinsiyet", "meslek", "kayityil", "aidat", "etk")
            karne_veri[uid] = [r[k] for k in KARNE_ALAN]
            satirlar.append(({**{k: r[k] for k in LISTE_ALAN}, "uid": uid}, hs, f'{x["ad"]} {x["no"]} {d["ad"]} {x["koy"]} {x["yer"]} {x["meslek"]}', x["durum"]))
    veri["p"]["hepsi"] = {"ad": "Bütün Dernekler", "alt": f"{len(D)} üye dernek · {sayi(top_uye)} kayıtlı üye · dernek sorumlularının yıllık bildirimi",
                          "skor": None, "href": None, "yasort": round(sum(_yas_ort(proflar[d["id"]]) * d["uye"] for d in D) / top_uye),
                          "dernekler": [[d["ad"], d["uye"], f'{d["tur_ad"]} · {d["ilce"]} · {d["sehir"]}'] for d in sorted(D, key=lambda x: -x["uye"])],
                          "ykt": yk_hepsi, **tum}
    liste = istat_liste("uy", "üye", "Üye Rehberi", "fa-address-book", f"{len(satirlar)} örnek kayıt · {len(D)} dernek",
                        [("Üye", "kb-ana", "ad", "metin"), ("Dernek", "kb-gizle-m", "dernekad", "metin"), ("Memleket · Yaşadığı Yer", "kb-gizle-t"), ("Yaş", "say", "yas", "sayi"),
                         ("Meslek · Eğitim", "kb-gizle-t", "meslek", "metin"), ("Üyelik", "say kb-gizle-m", "kayityil", "sayi"), ("Aidat", ""), ("Etkinlik", "say kb-gizle-m", "etk", "sayi")],
                        satirlar,
                        [("dernek", "Dernek:", [(d["id"], d["ad"], f'{d["ilce"]} · {sayi(d["uye"])} üye') for d in sorted(D, key=lambda x: x["ad"])], "Bütün Dernekler"),
                         ("aidat", "Aidat:", [("odendi", "Ödendi", ""), ("gecikme", "Gecikmede", ""), ("muaf", "Muaf", "")], "Bütün Aidatlar"),
                         ("rol", "Görev:", [("yonetim", "Yönetim Kurulu", ""), ("denetim", "Denetim Kurulu", ""), ("uye", "Üye", "")], "Bütün Görevler"),
                         ("cinsiyet", "Cinsiyet:", [("e", "Erkek", ""), ("k", "Kadın", "")], "Tümü")],
                        ara_yer="Ad, üye no, köy, meslek ya da dernek ara", sayfa_boy=25, karne="uyKarne", karne_veri="uyKarneVeri",
                        cipler=[("aktif", "Aktif"), ("pasif", "Pasif"), ("askida", "Askıda")])
    secenek = [("hepsi", "Bütün Dernekler", f"{sayi(top_uye)} üye")] + [(d["id"], d["ad"], f'{d["ilce"]} · {sayi(d["uye"])} üye') for d in sorted(D, key=lambda x: x["ad"])]
    sec = secici("uyProfilSec", "Dernek:", secenek, "Bütün Dernekler").replace('<div class="kb-secim"', '<div class="kb-secim" data-profil-secici', 1)
    filtre = (f'<div class="filter-bar">{sec}'
              + secici("uyDonem", "Dönem:", [("2026", "2026 · son 12 ay", ""), ("2025", "2025", "yıllık bildirim")], "2026 · son 12 ay") + '</div>'
              + f'<div class="pc-body tf-profil-ust" data-uy="bas"></div>')
    pan = _paneller() + [("uyRehber", "Üye Rehberi", "fa-list-ul", liste)]
    govde = sekmeli("Dernek üyeleri", [(a, b, c) for a, b, c, _ in pan], filtre,
                    {a: (h if a == "uyRehber" else f'<div class="pc-body">{h}</div>') for a, _, _, h in pan})
    import json as _j
    main = (sayfa_basi("Dernek Üyeleri", f"{len(D)} üye dernek · {sayi(top_uye)} kayıtlı üye · üye kayıtlarını dernek sorumluları tutar; federasyon toplu ve maskeli görür",
                       btn_hedef("dernekler.istatistik", "Dernek İstatistikleri", "fa-chart-column", roller="super gyy kat-ed analist") + "\n      "
                       + btn_hedef("dernekler.liste", "Dernekler", "fa-landmark-flag", roller="super gyy kat-ed"))
            + bant("bilgi", "fa-user-shield", "KVKK:", "Üye bilgileri derneklerin aydınlatma metni ve açık rızasıyla paylaşılır. Telefon ve e-posta maskelidir; bu prototipte her dernekten "
                   f"{ORNEK} örnek üye listelenir, dağılımlar derneğin bütün üyeleri üzerindendir.")
            + f'<div class="kb-ust-bosluk">{govde}</div>' + _karne()
            + '<script type="application/json" id="uyKarneVeri">' + _j.dumps({"k": KARNE_ALAN, "v": karne_veri}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"
            + '<script type="application/json" id="uyProfilVeri">' + _j.dumps(veri, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")
    sayfa("moduller/dernekler/uyeler.html", "dernekler.uyeler", "Dernek Üyeleri", main, js=("bilesen", "form", "alan"))
