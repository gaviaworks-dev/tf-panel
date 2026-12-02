"""Kalıcı denetim: sayaçlı alanlarda (data-sayac="ideal|üst") hazır değer ideal sınırı aşmasın; aşan örnek veri kırmızı sayaçla açılır."""
import re, html, glob, sys
from bs4 import BeautifulSoup
hata = 0
for f in sorted(glob.glob("moduller/**/*.html", recursive=True) + glob.glob("cekirdek/**/*.html", recursive=True)):
    s = BeautifulSoup(open(f, encoding="utf-8").read(), "html.parser")
    for el in s.select("[data-sayac]"):
        ideal = int(el["data-sayac"].split("|")[0])
        v = el.get("value", "") if el.name == "input" else el.get_text()
        if len(v) > ideal:
            hata += 1; print(f"{f}: #{el.get('id')} {len(v)}/{ideal} · {v[:60]}")
print("SAYAÇ TEMİZ" if not hata else f"SAYAÇ HATASI: {hata}"); sys.exit(1 if hata else 0)
