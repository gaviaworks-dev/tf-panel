"""Kalıcı denetim · üye verisi tutarlılığı: her derneğin profil dağılımları (yaş, cinsiyet, köken, yer, meslek, eğitim, süre, katılım, aidat)
toplamı derneğin üye sayısına eşit; 0–1 yıllık üye = yeni üye; örnek üyelerde yaş–meslek mantığı (57 yaşında öğrenci, 42 yaşında emekli olmaz)."""
import sys, re, glob
sys.path.insert(0, "araclar")
import tf_istat_dernek as TD, tf_uyeler as U
from bs4 import BeautifulSoup
TD._zengin(); hata = 0
for d in TD.D:
    p = U._profil(d)
    for k in ("yas", "cins", "koy", "yer", "yurt", "kusak", "gidis", "meslek", "egitim", "medeni", "calisma", "sure", "durum", "katil", "aidat", "utur", "kanal", "gon", "bagis", "izin", "tercih", "kvkk"):
        s = sum(n for _, n in p[k])
        if s != d["uye"]: hata += 1; print(f"{d['ad']}: {k} toplamı {s} ≠ üye {d['uye']}")
    if sum(n for _, n in p["odeme"]) != p["odeyen"]: hata += 1; print(f"{d['ad']}: ödeme yöntemi toplamı ≠ ödeyen üye")
    if sum(n for _, n in p["gon_alan"]) != p["gon"][0][1]: hata += 1; print(f"{d['ad']}: gönüllülük alanı toplamı ≠ gönüllü")
    if sum(p["giris"]) != d["yeni"] or sum(p["cikis"]) != d["ayrilan"]: hata += 1; print(f"{d['ad']}: aylık giriş/çıkış toplamı tutmuyor")
    if dict(p["sure"]).get("0–1 yıl") != d["yeni"]: hata += 1; print(f"{d['ad']}: 0–1 yıllık üye ≠ yeni üye")
s = BeautifulSoup(open("moduller/dernekler/uyeler.html", encoding="utf-8").read(), "html.parser")
for r in s.select("#uyListe tr[data-satir]"):
    y, m = int(r["data-yas"]), r["data-meslek"]
    if (m == "Öğrenci" and y > 26) or (m == "Emekli" and y < 50): hata += 1; print(f"{r['data-ad']}: {y} yaş · {m}")
print("ÜYE VERİSİ TEMİZ" if not hata else f"ÜYE VERİSİ HATASI: {hata}"); sys.exit(1 if hata else 0)
