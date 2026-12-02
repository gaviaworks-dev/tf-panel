"""Kalıcı denetim · grafik verisi: her grafik kendi içinde tutarlı olmalı.
- kb-halka: değer ve etiket sayısı eşit, en çok 6 dilim (renk paleti 6; fazlası aynı renge düşer)
- kb-cizgi: değer = etiket sayısı; karşılaştırma serisi varsa aynı uzunlukta
- kb-yatay-cubuk: değer = etiket (= ikon) sayısı
- kb-sutun-grafik: en az 2 sütun
- tf-sutun: sütun = etiket sayısı, yükseklik eksen üstünü aşmaz · tf-sira: boş değil"""
import glob, sys
from bs4 import BeautifulSoup
hata = 0
def S(m):
    global hata; hata += 1; print(m)
n = 0
for f in sorted(glob.glob("moduller/**/*.html", recursive=True) + glob.glob("cekirdek/**/*.html", recursive=True)):
    s = BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser")
    for el in s.select(".kb-halka[data-degerler]"):
        n += 1; d, et = el["data-degerler"].split(","), el.get("data-etiketler", "").split(",")
        if len(d) != len(et): S(f"{f}: halka '{el.get('data-ad')}' {len(d)} değer / {len(et)} etiket")
        if len(d) > 6: S(f"{f}: halka '{el.get('data-ad')}' {len(d)} dilim (en çok 6)")
    for el in s.select(".kb-cizgi[data-degerler]"):
        n += 1; d, et = el["data-degerler"].split(","), el.get("data-etiketler", "").split(",")
        if len(d) != len(et): S(f"{f}: çizgi '{el.get('data-ad')}' {len(d)} değer / {len(et)} etiket")
        if el.get("data-karsi") and len(el["data-karsi"].split(",")) != len(d): S(f"{f}: çizgi '{el.get('data-ad')}' karşılaştırma uzunluğu farklı")
    for el in s.select(".kb-yatay-cubuk[data-degerler]"):
        n += 1; d, et = el["data-degerler"].split(","), el.get("data-etiketler", "").split(",")
        if len(d) != len(et): S(f"{f}: yatay '{el.get('aria-label')}' {len(d)} değer / {len(et)} etiket")
        if el.get("data-ikonlar") and len(el["data-ikonlar"].split(",")) != len(d): S(f"{f}: yatay '{el.get('aria-label')}' ikon sayısı farklı")
    for el in s.select(".kb-sutun-grafik"):
        n += 1
        if len(el.find_all("div", recursive=False)) < 2: S(f"{f}: sütun grafiği '{el.get('aria-label')}' tek sütun")
    for el in s.select(".tf-sutun"):
        n += 1; k = el.select(".tf-sutun-k"); et = el.select(".tf-sutun-etiket span")
        if len(k) < 2: S(f"{f}: sütun '{el.get('aria-label')}' tek sütun")
        if len(k) != len(et): S(f"{f}: sütun '{el.get('aria-label')}' {len(k)} sütun / {len(et)} etiket")
        for x in k:
            h = float(x["style"].split("--h:")[1].rstrip("%;"))
            if h > 100.01: S(f"{f}: sütun '{el.get('aria-label')}' yükseklik %{h} (eksen üstünü aşıyor)")
    for el in s.select(".tf-sira"):
        n += 1
        if not el.find_all("li"): S(f"{f}: sıralı liste '{el.get('aria-label')}' boş")
print(f"{n} grafik · " + ("GRAFİK TEMİZ" if not hata else f"GRAFİK HATASI: {hata}")); sys.exit(1 if hata else 0)
