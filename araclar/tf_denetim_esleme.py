"""Kalıcı denetim · site ↔ panel çelişkisi yok:
1) sitedeki her sayfanın panelde açıkça yönetildiği bir ekran var (ESLEME'de; varsayılana düşmüyor) ve o ekran kayıtta mevcut
2) sitedeki her formun kaydı var (Site Formları); başvuruya düşen her form türü Başvurular'ın tür süzgecinde
3) panel metinlerindeki "Site Ayarları › X" atıfları gerçekten var olan bir sekmeye gidiyor
4) sitenin üst menüsündeki her bağlantı Site Ayarları › Menü'de; sitedeki her banka hesabı Site Ayarları › Bağış'ta"""
import sys, re, json, glob
sys.path.insert(0, "araclar")
from bs4 import BeautifulSoup
import tf_veri as V, tf_formlar as F
from tf_sis import ESLEME, SITE_OUT
hata = 0
def S(m):
    global hata; hata += 1; print(m)
kay = json.load(open("moduller.json", encoding="utf-8"))
anahtar = {f'{m["id"]}.{s["id"]}' for m in kay["moduller"] for s in m["sayfalar"]}
site = sorted(p.stem for p in SITE_OUT.glob("*.html"))
for s in site:
    if s not in ESLEME: S(f"site sayfası panelde eşlenmemiş: {s}.html")
    elif ESLEME[s][0] not in anahtar: S(f"{s}.html → panel ekranı kayıtta yok: {ESLEME[s][0]}")
for k in ESLEME:
    if k not in site: S(f"eşlemede olup sitede olmayan sayfa: {k}.html")
for f in F.FORMLAR:
    if not f["kod"]: S(f"kaydı olmayan form: {f['sayfa']}.html #{f['sira'] + 1} · alanlar: {', '.join(f['alanlar'][:4])}")
bas = BeautifulSoup(open("moduller/basvuru/basvurular.html", encoding="utf-8").read(), "html.parser")
turler = {b["data-deger"] for b in bas.select('.kb-secim[data-suz="tur"] button[data-deger]') if b["data-deger"]}
for f in F.FORMLAR:
    if f["hedef"] == "basvuru" and f["kod"] and f["kod"] not in turler: S(f"başvuru türü süzgeçte yok: {f['kod']} ({f['sayfa']}.html)")
ayar = BeautifulSoup(open("cekirdek/site-ayarlari/index.html", encoding="utf-8").read(), "html.parser")
sekme = {b.get_text(strip=True) for b in ayar.select(".sa-form-tab")}
for p in glob.glob("moduller/**/*.html", recursive=True) + glob.glob("cekirdek/**/*.html", recursive=True):
    for x in set(re.findall(r"Site Ayarları › ([A-ZÇĞİÖŞÜ][a-zçğıöşü]+)", open(p, encoding="utf-8").read())):
        if not any(t.startswith(x) for t in sekme): S(f"{p}: 'Site Ayarları › {x}' atfı var ama böyle sekme yok")
menu = ayar.select_one("#sMenu").get_text(" ")
for g, _, l in V.core.NAV:
    for a, u in l:
        if u.split("#")[0] not in menu: S(f"menü bağlantısı Site Ayarları › Menü'de yok: {g} › {a}")
iban = len(re.findall(r'data-copy="TR', (SITE_OUT / "bagis.html").read_text(encoding="utf-8")))
if len(ayar.select("#sBagis .km-satir")) != iban: S(f"sitedeki {iban} banka hesabı ↔ panelde {len(ayar.select('#sBagis .km-satir'))}")
# 5) detay sayfalarının künyesindeki (dt) her bilgi, o sayfayı yöneten panel ekranında ya da aynı modülün düzenleme formunda bir alan olarak var
modsay = {f'{m["id"]}.{s["id"]}': (m, s) for m in kay["moduller"] for s in m["sayfalar"]}
norm = lambda x: re.sub(r"[^a-zçğıöşü]", "", x.lower().replace("İ", "i"))
kunye, gorulen = 0, set()
for s in site:
    dts = [d.get_text(" ", strip=True) for d in BeautifulSoup((SITE_OUT / f"{s}.html").read_text(encoding="utf-8"), "html.parser").select("main dt")]
    if not dts or s not in ESLEME or ESLEME[s][0] not in modsay: continue
    m, sy = modsay[ESLEME[s][0]]
    dosyalar = [sy["dosya"]] + [x["dosya"] for x in m["sayfalar"] if not x.get("menude", True)]
    etk = set()
    for pf in dosyalar:
        try: pm = BeautifulSoup(open(pf, encoding="utf-8").read(), "html.parser").find("main")
        except FileNotFoundError: continue
        etk |= {norm(l.get_text(" ", strip=True)) for l in pm.select("label, .flabel, .kb-karne-s span, th, .form-sec-tt, .pc-title")}
        etk |= {norm(x.get("data-satir-ad", "")) for x in pm.select("[data-satir-ad]")}
    for d in dict.fromkeys(dts):
        kunye += 1
        if not any(norm(d) and norm(d) in x for x in etk) and (s, d) not in gorulen:
            gorulen.add((s, d)); S(f"{s}.html künyesindeki “{d}” panelde alan değil ({' · '.join(dosyalar)})")
print(f"{kunye} künye bilgisi denetlendi")
print(f"{len(site)} site sayfası · {len(F.FORMLAR)} form · {len(turler)} başvuru türü · " + ("EŞLEME TEMİZ" if not hata else f"EŞLEME HATASI: {hata}")); sys.exit(1 if hata else 0)
