"""Kalıcı denetim: SİSTEM ekranlarının iskeleti referansla aynı mı? (sınıf dizisi; metin ve satır sayısı yok sayılır)"""
import os, sys, re, difflib
from pathlib import Path
from bs4 import BeautifulSoup
KOK = Path(__file__).resolve().parent.parent
REF = Path(os.environ.get("TF_REF", "/home/claude/ref-panel"))
YAPI = re.compile(r'^(pnl-page-head|ph-actions|kb-bant|pnl-card|sa-form-tabs|sa-form-tab|sa-form-panel|chips|chip|filter-bar|kb-secim|kb-toplu|ptable-wrap|ptable|kpi-grid|kpi-card|dash-2|form-layout|side-card|kb-kaydet|act-list|dagilim|kb-cizgi|kb-takvim|kb-liste-ust|pc-head|kb-matris-kap|form-sec|form-grid|frow|toggle-row|kb-agac|pager|sd-satir|kb-madde|kb-diger-menu|serp|kb-editor|kb-gorsel)$')
def iskelet(p):
    s = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser"); m = s.find("main")
    for tb in m.select("tbody[data-satirlar]"): tb.clear()  # veri satırları sayılmaz
    for el in m.select("[data-modul-kapali], [hidden][data-modul]"): el.decompose()
    out = []
    for el in m.find_all(True):
        c = [x for x in (el.get("class") or []) if YAPI.match(x)]
        if c: out.append(".".join(c))
    return out
sorun = 0
# bilerek ayrıntılandırılan ekranlar (Site İstatistikleri): referans sınıflarının tamamı kalmalı, ekler serbest
GENISLETILEN = {"cekirdek/raporlar/site.html", "cekirdek/site-ayarlari/index.html"}
for p in sorted((REF / "cekirdek").glob("*/*.html")):
    rel = p.relative_to(REF); t = KOK / rel
    if not t.exists(): print("EKSİK", rel); sorun += 1; continue
    a, b = iskelet(p), iskelet(t)
    if a != b:
        fark = [d for d in difflib.unified_diff(a, b, lineterm="", n=0) if d[:1] in "+-" and not d.startswith(("+++", "---"))]
        # TF'de olmayan modül kutuları (data-modul) kaldırıldı: yalnız silinmiş satırlar kabul edilir
        eklenen = [d for d in fark if d.startswith("+")]
        silinen = [d for d in fark if d.startswith("-")]
        if str(rel) in GENISLETILEN:
            # bilerek genişletilen ekran: referansın hiçbir parçası eksilmez, yalnız eklenir
            gerekli = sorted(set(x[1:] for x in silinen) - set(x[1:] for x in eklenen))
            if gerekli: print("FARK (genişletilen ekranda referans parçası eksik)", rel, gerekli[:6]); sorun += 1
            else: print("TAMAM (referans iskeleti korunarak genişletildi)", rel, f"+{len(eklenen)}")
        elif eklenen:
            print("FARK", rel, fark[:6]); sorun += 1
        else:
            print("TAMAM (yalnız TF'de olmayan modül kutuları çıkarıldı)", rel, len(fark))
    else:
        print("BİREBİR", rel)
# modül ekranları: referans kalıbıyla aynı yerleşim
def duzen(p):
    m = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser").find("main")
    return [len(d.find_all("section", recursive=False)) for d in m.select(".dash-2")], bool(m.select_one(".kpi-grid"))
a, b = duzen(REF / "moduller/kontrol-paneli/index.html"), duzen(KOK / "moduller/kontrol-paneli/index.html")
if a != b: print("FARK kontrol paneli yerleşimi", a, b); sorun += 1
else: print("BİREBİR kontrol paneli yerleşimi", b)
LISTE = ["pnl-page-head", "ph-actions", "filter-bar", "kb-toplu", "ptable", "kb-sec-hucre", "row-acts", "pager", "kb-diger-menu"]
for p in sorted((KOK / "moduller").glob("*/*.html")):
    m = BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser").find("main")
    if not m.select_one("[data-liste] .ptable"): continue
    # istatistik tabloları (kb-istat-liste) seçimsizdir: başlık, arama, tablo, sayfalama ve dışa aktarım şablonu yeter
    for L in m.select(".kb-istat-liste[data-liste]"):
        eksL = [c for c in ("pc-head", "filter-bar", "ptable", "pager") if not L.select_one("." + c)]
        if not m.select_one(f'template#{L.get("id", "")[:-5]}Disa'): eksL.append("dışa aktarım şablonu")
        if eksL: print("FARK istatistik tablosu", p.relative_to(KOK), L.get("id"), eksL); sorun += 1
        L.decompose()
    if not m.select_one("[data-liste] .ptable"): continue
    eks = [c for c in LISTE if not m.select_one("." + c)]
    # durumu birden çok olan listede durum sekmeleri (Tümü/Yayında/Taslak/Arşiv) olmalı
    if len({r.get("data-durum") for r in m.select("tr[data-satir][data-durum]")}) > 1 and not m.select_one(".chip[data-sekme]"): eks.append("durum sekmeleri")
    if eks: print("FARK liste kalıbı", p.relative_to(KOK), eks); sorun += 1
# istatistik ekranları: bütün içerik tek sekmeli kartta (sekme dışında uzun bölüm yok)
for rel in ["moduller/dernekler/istatistik.html", "moduller/dernekler/uyeler.html", "cekirdek/raporlar/site.html"]:
    m = BeautifulSoup((KOK / rel).read_text(encoding="utf-8"), "html.parser").find("main")
    sek = m.select("section[data-sekmeli]")
    disari = [x for x in m.select("section.pnl-card") if not x.has_attr("data-sekmeli") and not x.has_attr("hidden") and not x.find_parent(attrs={"data-sekmeli": True})]  # gizli boş durum kartı sayılmaz
    if len(sek) != 1 or disari: print("FARK istatistik ekranı sekmeli değil", rel, len(sek), len(disari)); sorun += 1
    else: print("SEKMELİ", rel, len(sek[0].select(":scope > .sa-form-tabs .sa-form-tab")), "sekme")
print("İSKELET TEMİZ" if not sorun else f"{sorun} sorun")
