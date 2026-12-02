#!/usr/bin/env python3
"""Trabzonlular Federasyonu yönetim paneli — bütün ekranları üretir.
Kullanım:  python3 -I araclar/tf_uret.py   (sonra menü/kabuk otomatik yazılır: araclar/menu_yaz.py)"""

import re, shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tf_ortak import KOK, SITE, seo_kisalt
import tf_formlar  # sitedeki bütün formlar → başvuru türleri (önce: kayıt ve rozetler bunu sayar)
import tf_kayit, tf_fed, tf_fed2, tf_sis, tf_cekirdek

# 1) temiz başlangıç: üretilen klasörler
for k in ["moduller/kontrol-paneli", "moduller/kurumsal", "moduller/dernekler", "moduller/faaliyet", "moduller/kultur", "moduller/medya", "moduller/basvuru", "moduller/kariyer",
          "cekirdek/kullanicilar", "cekirdek/kimlik-yetki", "cekirdek/site-ayarlari", "cekirdek/entegrasyonlar", "cekirdek/yasal-metinler", "cekirdek/sayfalar", "cekirdek/raporlar",
          "cekirdek/denetim-izi", "cekirdek/sistem-sagligi"]:
    shutil.rmtree(KOK / k, ignore_errors=True)

# 2) kayıt ve veri
tf_kayit.yaz()

# 3) ekranlar
tf_fed.kontrol_paneli(); tf_fed.kurumsal(); tf_fed.dernekler(); __import__("tf_istat_dernek").sayfa_uret(); __import__("tf_uyeler").uret()
tf_fed2.faaliyet(); tf_fed2.kultur(); tf_fed2.medya(); tf_fed2.basvuru(); tf_fed2.kariyer(); tf_formlar.ekran()
tf_cekirdek.hepsi()   # SİSTEM: referans çekirdek ekranları birebir iskeletle
tf_formlar.site_ayar_ek()  # Site Ayarları: Menü ve Bağış sekmeleri (referansta yok; sitede var)
tf_sis.eslesme()     # site ↔ panel eşleme tablosu (Sayfalar altında)
__import__("tf_istat_site").uret()  # Site İstatistikleri: referans iskeleti, federasyon verisiyle ayrıntılı sekmeler

# 3b) referans çekirdekteki ekip adları → federasyon ekibi (tüm çekirdek ekranlarda tek kadro)
KADRO = [("Selin Aydemir", "Selim Karaosmanoğlu"), ("Ayşe Yıldız", "Nur Çakıroğlu"), ("Mehmet Koçak", "Ayşe Karadeniz"), ("Burak Tan", "Fatma Uzun"),
         ("Ece Demirel", "Zeynep Şahin"), ("Kerem Aksoy", "Elif Demirci"), ("Sibel Arslan", "Mehmet Haliloğlu"), ("Zeynep Ak", "Seda Bayraktar"),
         ("Gizem Aktaş", "Gül Topal"), ("Can Demir", "Hasan Kalyoncu"), ("Ozan Er", "Mustafa Yazıcı"), ("Elif Aras", "Murat Hacısalihoğlu"),
         ("Arda Kılınç", "Derya Fidan"), ("Mert Yalın", "Osman Kuloğlu"), ("Hande Polat", "Hüseyin Karaosmanoğlu"), ("Aylin Sezer", "Gülsüm Çolak"),
         ("Federasyon Yöneticisi", "Selim Karaosmanoğlu")]
_TR = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
def _slug(a): return a.lower().replace("İ", "i").translate(_TR).replace(" ", ".")
for p in list((KOK / "cekirdek").rglob("*.html")) + [KOK / "veri/panel.json"]:
    t = p.read_text(encoding="utf-8"); t0 = t
    for a, b in KADRO:
        t = re.sub(re.escape(a) + r"(?![a-zçğıöşü])", b, t)
        t = t.replace(_slug(a) + "@", _slug(b) + "@")
    t = t.replace("yonetici@", "selim.karaosmanoglu@")
    # avatar baş harfleri yanındaki adla aynı olsun
    t = re.sub(r'(<span class="(?:kb-ava|pm-ava)[^"]*"[^>]*>)([A-ZÇĞİÖŞÜ]{2})(</span>(?:(?!<span class="(?:kb-ava|pm-ava)).){0,160}?(?:<b>|class="rcp-name"[^>]*>|class="pm-name"[^>]*>)([^<]+))',
               lambda m: m.group(1) + "".join(w[0] for w in m.group(4).split()[:2]).upper() + m.group(3), t, flags=re.S)
    # SEO başlığı ideal sınırı (60) aşmasın — modül sayfalarındaki kuralın aynısı
    t = re.sub(r'(data-alan="seo-baslik"[^>]*?value=")([^"]+)(")', lambda m: m.group(1) + seo_kisalt(m.group(2).replace("Sık Sorulan Sorular: sık sorulan sorular", "Sık Sorulan Sorular")) + m.group(3), t)
    if t != t0: p.write_text(t, encoding="utf-8")

# 4) giriş akışı sayfaları (referans çekirdekten): marka metinleri
GIRIS = {
    "Dada Haber Yönetim Paneli": "Trabzonlular Federasyonu Yönetim Paneli", "dadahaber.ornek": SITE, "dadahaber.com": SITE,
    "tema/dadahaber.css": "tema/trabzonfed.css", "Dada2026!": "Trabzon2026!", 
    "Haber masası tek ekranda.": "Federasyon tek ekranda.",
    "Haberler, AI haber havuzu, sosyal medya ve yayın akışı aynı panelde.": "Dernekler, etkinlikler, başvurular ve kurumsal içerik aynı panelde.",
    "Yalnızca Dada Haber ekibi içindir. Okur hesabıyla girilmez; okurlar dadahaber.com üzerinden girer.": f"Yalnızca federasyon ve dernek görevlileri içindir. Ziyaretçiler {SITE} üzerinden işlem yapar.",
    "Dada Haber": "Trabzonlular Federasyonu",
    f"Yalnızca Trabzonlular Federasyonu ekibi içindir. Okur hesabıyla girilmez; okurlar {SITE} üzerinden girer.": f"Yalnızca federasyon ve dernek görevlileri içindir. Ziyaretçiler {SITE} üzerinden işlem yapar.",
    "Okur hesabının şifresi buradan değil": "Site ziyaretçilerinin şifresi buradan değil",
}
for p in (KOK / "cekirdek/kimlik-yetki").glob("*.html"):
    t = p.read_text(encoding="utf-8")
    for a, b in GIRIS.items():
        t = t.replace(a, b)
    t = re.sub(r'\.\./\.\./tema/[a-z]+\.css(\?v=[0-9a-f]+)?', "../../tema/trabzonfed.css", t)
    p.write_text(t, encoding="utf-8")

# 5) kabuk: menü, üst bar, kayit.js, sürüm ekleri, kırık bağlantı denetimi
r = subprocess.run([sys.executable, "-I", str(KOK / "araclar/menu_yaz.py")], capture_output=True, text=True)
print(r.stdout.strip()); print(r.stderr.strip())
sys.exit(r.returncode)
