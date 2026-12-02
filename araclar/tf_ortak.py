"""TF paneli üretici — ortak yardımcılar (referans panelin işaretlemesi birebir)."""
import html, json, os, re, unicodedata
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SITE = "trabzonlularfederasyonu.org"
SITE_URL = "https://gaviaworks-dev.github.io/trabzonfed-arayuz/"
BUGUN = "02.12.2026"
SAAT = "16.05"

def e(s):
    return html.escape(str(s), quote=True)

TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜâîû", "cgiosuCGIOSUaiu")
def slug(s):
    s = str(s).translate(TR_MAP).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "kayit"

def bas_harf(ad):
    p = [x for x in re.sub(r"[\[\]().]", "", ad).split() if x and x[0].isalpha()]
    if not p:
        return "TF"
    return (p[0][0] + (p[-1][0] if len(p) > 1 else "")).upper()

def ico(n, ek=""):
    return f'<i class="fa-solid {n}{(" " + ek) if ek else ""}" aria-hidden="true"></i>'

DURUM = {
    "yayinda": ("Yayında", "ok"), "taslak": ("Taslak", "off"), "arsiv": ("Arşiv", "info"),
    "zamanli": ("Zamanlanmış", "wait"), "cop": ("Çöpte", "off"),
    "yeni": ("Yeni", "warm"), "inceleniyor": ("İnceleniyor", "wait"), "yanitlandi": ("Yanıtlandı", "ok"),
    "arsivlendi": ("Arşivlendi", "info"), "onaylandi": ("Onaylandı", "ok"), "reddedildi": ("Reddedildi", "off"),
    "aktif": ("Aktif", "ok"), "pasif": ("Pasif", "off"), "askida": ("Askıda", "warm"), "davet": ("Davetli", "wait"),
    "bagli": ("Bağlı", "ok"), "hata": ("Hata", "warm"), "kapali": ("Kapalı", "off"),
    "abone": ("Abone", "ok"), "onay-bekliyor": ("Onay Bekliyor", "wait"), "ayrildi": ("Ayrıldı", "off"),
}
def pstat(d, ad=None):
    a, c = DURUM.get(d, (d, "info"))
    return f'<span class="pstat {c}">{e(ad or a)}</span>'

# ------------------------------------------------------------------ sayfa iskeleti
def goreli(hedef, sayfa_yolu):
    return os.path.relpath(KOK / hedef, (KOK / sayfa_yolu).parent).replace(os.sep, "/")

def sayfa(yol, anahtar, baslik, main, js=("bilesen", "form", "alan", "kirp"), editor=False, govde_ek="", sonra=""):
    r = lambda h: goreli(h, yol)
    css = [f'<link rel="stylesheet" href="{r("assets/vendor/fontawesome-6.5.2/css/all.min.css")}">',
           f'<link rel="stylesheet" href="{r("tema/trabzonfed.css")}" data-tema>',
           f'<link rel="stylesheet" href="{r("cekirdek/css/kabuk.css")}">']
    if js:
        css.append(f'<link rel="stylesheet" href="{r("cekirdek/css/bilesen.css")}">')
    scripts = [f'<script src="{r("cekirdek/js/kabuk.js")}"></script>']
    for j in js:
        scripts.append(f'<script src="{r("cekirdek/js/" + j + ".js")}"></script>')
    if editor:
        scripts.append(f'<script src="{r("assets/vendor/tiptap-2.27.3/tiptap.min.js")}"></script>')
        scripts.append(f'<script src="{r("cekirdek/js/editor.js")}"></script>')
    # liste sayfaları: referanstaki gibi başlıkta "Dışa Aktar" (çekmece şablonu liste ile gelir)
    disa = re.findall(r'<template id="(\w+Disa)"(?! data-ic)', main)
    if disa and 'class="ph-actions">' in main:
        dug = "".join(f'<button type="button" class="btn btn-ghost btn-sm" data-tanim="{x}">{ico("fa-file-export")}Dışa Aktar</button>' for x in disa[:1])
        main = main.replace('<div class="ph-actions">\n      ', '<div class="ph-actions">\n      ' + dug + "\n      ", 1)
    t = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{e(baslik)} · Trabzonlular Federasyonu Yönetim Paneli</title>
{chr(10).join(css)}
<!--P:bas--><!--/P:bas-->
</head>
<body data-sayfa="{anahtar}"{govde_ek}>
<div class="sa-app">
<!--P:menu--><!--/P:menu-->
<div class="pnl-overlay" id="pnlOverlay"></div>
<!--P:ust--><!--/P:ust-->

<main class="pnl-main" id="icerik">
{main}
</main>
</div>
{sonra}
{chr(10).join(scripts)}
</body>
</html>
"""
    p = KOK / yol
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding="utf-8")
    return yol

def sayfa_basi(h1, alt, eylemler="", yeni_metin=None):
    ym = f' data-yeni-metin="{e(yeni_metin)}"' if yeni_metin else ""
    return f"""  <div class="pnl-page-head">
    <div>
      <h1{ym}>{e(h1)}</h1>
      <div class="ph-sub">{alt}</div>
    </div>
    <div class="ph-actions">
      {eylemler}
    </div>
  </div>
"""

def btn_hedef(hedef, metin, ikon, acc=False, ek="", roller=None):
    rl = f' data-roller="{roller}"' if roller else ""
    hx = f' data-hedef-ek="{e(ek)}"' if ek else ""
    return f'<a class="btn {"btn-acc" if acc else "btn-ghost"} btn-sm" data-hedef="{hedef}"{hx}{rl} href="#icerik">{ico(ikon)}{e(metin)}</a>'

# ------------------------------------------------------------------ seçim (kb-secim)
_SEC_N = [0]
def secim(suz, etiket, secenekler, bos="Tümü", hepsi_ad=None, ara=True, alan=None, deger=None, sinif=""):
    """secenekler: [(deger, ad, alt)] ; suz=None ise form alanı (alan=...)."""
    _SEC_N[0] += 1
    mid = f"ks{_SEC_N[0]}"
    attr = f' data-suz="{suz}"' if suz else ""
    if alan:
        attr += f' data-alan="{alan}" data-alan-id="{alan}"'
    dolu = ""
    goster = bos
    if deger is not None:
        attr += f' data-deger="{e(deger)}"'
        dolu = " is-dolu"
        for v, a, *_ in secenekler:
            if v == deger:
                goster = a
    liste = []
    if suz:
        liste.append(f'<button type="button" data-deger="" data-ad="{e(hepsi_ad or "Tümü")}">{e(hepsi_ad or "Tümü")}</button>')
    for s in secenekler:
        v, a = s[0], s[1]
        alt = s[2] if len(s) > 2 and s[2] not in (None, "") else ""
        isec = ' class="is-sec"' if deger is not None and v == deger else ""
        liste.append(f'<button type="button" data-deger="{e(v)}" data-ad="{e(a)}"{isec}>{e(a)}{f"<span class=\"ks-alt\">{e(alt)}</span>" if alt != "" else ""}</button>')
    arak = (f'<div class="kb-secim-ara">{ico("fa-magnifying-glass")}<input type="search" placeholder="{e(etiket.rstrip(":"))} ara" aria-label="{e(etiket.rstrip(":"))} ara"></div>' if ara else "")
    bosmsg = f'<div class="kb-secim-bos" hidden>Bu adla kayıt yok.</div>' if ara else ""
    etk = f'<span class="ks-etk">{e(etiket)}</span>' if suz else ""
    return (f'<div class="kb-secim{dolu}{(" " + sinif) if sinif else ""}"{attr} data-bos="{e(bos)}">'
            f'<button type="button" class="kb-secim-btn" data-acilir="{mid}" aria-expanded="false" aria-haspopup="listbox"{"" if suz else f" aria-label=\"{e(etiket)}\""}>{etk}<span class="ks-deger">{e(goster)}</span>{ico("fa-chevron-down")}</button>'
            f'<div class="pnl-menu kb-secim-menu" id="{mid}">{arak}<div class="kb-secim-liste" role="listbox">{"".join(liste)}</div>{bosmsg}</div></div>')

def tarih_sec(id_, deger, enaz=None):
    ez = f' data-enaz="{enaz}"' if enaz else ""
    return (f'<div class="kb-tarih-sec" id="{id_}" data-deger="{deger}"{ez}><button type="button" class="kb-tarih-btn" data-acilir="{id_}M" aria-expanded="false" aria-haspopup="dialog">'
            f'{ico("fa-calendar-days")}<span class="kt-deger"></span></button><div class="pnl-menu kb-tarih-menu" id="{id_}M" role="dialog" aria-label="Tarih ve saat seç"></div></div>')

def toggle(baslik, alt, acik=True, ad=None, anahtar=False):
    a = f' data-anahtar="{e(baslik)}"' if anahtar else ""
    return (f'<div class="toggle-row"><span>{e(baslik)}<small>{e(alt)}</small></span><label class="toggle"><input type="checkbox"{" checked" if acik else ""}{a} aria-label="{e(ad or baslik)}">'
            f'<span class="toggle-track"></span><span class="toggle-thumb"></span></label></div>')

def dil_basi(not_=None):
    n = f'<span class="kfb-not">{ico("fa-language")}{e(not_)}</span>' if not_ else ""
    return f"""    <div class="kb-form-bas">
      <div class="kb-dil" role="group" aria-label="İçerik dili">
        <button type="button" class="is-on" aria-pressed="true">TR · Türkçe</button>
        <button type="button" disabled title="Çeviri ekranları sonraki aşamada">EN<span class="kd-etk">Sonraki aşama</span></button>
        <button type="button" disabled title="Çeviri ekranları sonraki aşamada">DE<span class="kd-etk">Sonraki aşama</span></button>
      </div>
      {n}
    </div>
"""

def sekmeler(liste, sinif="sa-form-tabs"):
    out = [f'<div class="{sinif}" role="tablist" aria-label="Düzenleme sekmeleri">']
    for i, (pid, ad, ik) in enumerate(liste):
        out.append(f'<button type="button" class="sa-form-tab{" is-on" if i == 0 else ""}" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-panel="{pid}">{ico(ik)}{e(ad)}</button>')
    out.append("</div>")
    return "\n    ".join(out)

def frow(etiket, icerik, id_=None, ipucu=None, hata=None):
    lab = f'<label for="{id_}">{e(etiket)}</label>' if id_ else f'<span class="flabel">{e(etiket)}</span>'
    ip = f'<span class="fhint">{e(ipucu)}</span>' if ipucu else ""
    he = f'<div class="ferr">{ico("fa-circle-exclamation")}{e(hata)}</div>' if hata else ""
    return f'<div class="frow">{lab}{icerik}{ip}{he}</div>'

def girdi(id_, alan, deger="", sayac=None, yer="", buyuk=False, zorunlu=None, tip=None, ipucu=None, etiket=None, hata=None):
    s = f' data-sayac="{sayac}"' if sayac else ""
    z = f' data-zorunlu-metin="{e(zorunlu)}"' if zorunlu else ""
    t = f' type="{tip}"' if tip else ""
    i = (f'<input class="finput{" kb-buyuk" if buyuk else ""}" id="{id_}"{t} data-alan-id="{alan}" data-alan="{alan}"{s}{z} value="{e(deger)}" placeholder="{e(yer)}">')
    if sayac:
        i += f'<div class="char-meter"><span>{e(ipucu or "")}</span><b>0 / {sayac.split("|")[0]}</b></div>'
        ipucu = None
    return frow(etiket or alan, i, id_, ipucu, hata)

def metin_alani(id_, alan, deger="", sayac=None, satir=3, etiket=None, ipucu=None, yer=""):
    s = f' data-sayac="{sayac}"' if sayac else ""
    i = f'<textarea class="ftext" id="{id_}" data-alan-id="{alan}" data-alan="{alan}"{s} rows="{satir}" placeholder="{e(yer)}">{e(deger)}</textarea>'
    if sayac:
        i += f'<div class="char-meter"><span>{e(ipucu or "")}</span><b>0 / {sayac.split("|")[0]}</b></div>'
        ipucu = None
    return frow(etiket or alan, i, id_, ipucu)

def editor(ad, html_, alan="metin", zorunlu="Metin boş olamaz."):
    return (f'<div class="kb-editor" data-editor-ad="{e(ad)}" data-editor-medya><div class="kz-alan ke-alan" data-alan-id="{alan}" data-zorunlu-metin="{e(zorunlu)}">{html_}</div></div>')

def madde_listesi(ad, alan1, alan2, satirlar):
    s = []
    for a, b in satirlar:
        s.append(f'<div class="km-satir" data-sira><button type="button" class="kb-tutamac" aria-label="Sırayı değiştir (sürükleyin ya da ok tuşları)">{ico("fa-grip-vertical")}</button>'
                 f'<span class="km-yazi">{e(a)}<small>{e(b)}</small></span>'
                 f'<button type="button" class="ia-btn" data-satir-duzenle aria-label="{e(ad)} düzenle">{ico("fa-pen")}</button>'
                 f'<button type="button" class="ia-btn danger" data-satir-sil aria-label="{e(ad)} kaldır">{ico("fa-trash")}</button></div>')
    return (f'<div class="kb-madde" data-satir-liste data-siralanir data-satir-ad="{e(ad)}" data-satir-alan1="{e(alan1)}" data-satir-alan2="{e(alan2)}">{"".join(s)}</div>'
            f'<button type="button" class="kb-ekle-btn" data-satir-ekle>{ico("fa-plus")}{e(ad)} Ekle</button>')

def cip_girdi(degerler, yer="Yazın; Enter ya da virgülle ekleyin"):
    c = "".join(f'<span class="kb-cip" data-deger="{e(v)}"><span>{e(v)}</span><button type="button" aria-label="Kaldır">{ico("fa-xmark")}</button></span>' for v in degerler)
    return f'<div class="kb-cip-girdi" data-serbest>{c}<input type="text" placeholder="{e(yer)}" aria-label="Ekle"></div>'

def gorsel_alan(alan, ad, gorsel, oran_web="web.kart", etk="Kart · 16:10", rel="../../"):
    return f"""      <div class="form-sec" data-gorsel-alan="{alan}" data-gorsel-ad="{e(ad)}" data-kirp-sonra>
        <div class="form-sec-tt">{ico("fa-image")}{e(ad)}<span class="fs-ek">Web görselinden mobil otomatik kırpılır</span></div>
        <div class="kb-gorsel" data-gorsel-dolu>
          <div class="kg-bolum">
            <div class="kg-bas">{ico("fa-desktop")}Web</div>
            <div class="kg-resim r-kart" data-gorsel-hedef="web" data-kirp-oran="{oran_web}" style="background-image:url({rel}veri/gorsel/{gorsel}.jpg)"><span class="kg-etk">{e(etk)}</span></div>
            <div class="kg-acts">
              <button type="button" class="btn btn-ghost btn-sm" data-kirp-ac>{ico("fa-crop-simple")}Kırp ve Odak</button>
              <button type="button" class="btn btn-ghost btn-sm" data-medya-sec>{ico("fa-photo-film")}Havuzdan Seç</button>
              <button type="button" class="btn btn-ghost btn-sm" data-gorsel-yukle>{ico("fa-upload")}Yükle</button>
              <button type="button" class="btn btn-ghost btn-sm danger" data-gorsel-kaldir>{ico("fa-trash")}Kaldır</button>
            </div>
          </div>
          <div class="kg-bolum">
            <div class="kg-bas">{ico("fa-mobile-screen")}Mobil<span class="kg-oto">{ico("fa-wand-magic-sparkles")} Webden kırpıldı</span></div>
            <div class="kg-resim r-kart" data-gorsel-hedef="mobil" data-kirp-oran="mobil.kart" style="background-image:url({rel}veri/gorsel/{gorsel}.jpg)"><span class="kg-etk">Mobil kart</span></div>
          </div>
        </div>
      </div>
"""

def seo_kisalt(b, sinir=60):
    """SEO başlığı ideal sınırı aşmasın: önce marka eki düşer, sonra kelime sınırında kısalır."""
    if len(b) <= sinir: return b
    b = b.split(" | ")[0]
    if len(b) <= sinir: return b
    return b[:sinir].rsplit(" ", 1)[0].rstrip(":,·—- ")

def serp(slug_on, sl, baslik, aciklama, id_on="s"):
    baslik = seo_kisalt(baslik)
    return f"""        <div class="form-sec">
          <div class="form-sec-tt">{ico("fa-wand-magic-sparkles")}Arama Motoru<span class="fs-ek"><button type="button" class="btn btn-ghost btn-sm" data-seo-uret>{ico("fa-rotate")}Başlıktan Yeniden Üret</button></span></div>
          <div class="form-grid">
            {girdi(id_on + "Seob", "seo-baslik", baslik, "60|70", etiket="SEO Başlığı", ipucu="Arama sonucunda görünen başlık · 50–60 karakter önerilir")}
            {metin_alani(id_on + "Seoa", "seo-aciklama", aciklama, "155|170", 3, "SEO Açıklaması", "Arama sonucunda başlığın altında · 120–155 karakter önerilir")}
            {frow("Adres", f'<div class="slug-wrap"><span class="slug-pre">{SITE}/{slug_on}</span><input class="finput" id="{id_on}Slug" data-alan-id="adres" data-alan="slug" value="{e(sl)}"></div>', id_on + "Slug", "Değiştirilirse eski adres yeniye yönlendirilir.")}
            <div class="frow"><span class="flabel">Arama Sonucu Önizlemesi</span><div class="serp"><div class="serp-url"><span class="serp-fav kb-logo-isaret"></span><span>{SITE} › <span data-alan="slug">{e(sl)}</span></span></div><div class="serp-title" data-alan="seo-baslik">{e(baslik)}</div><div class="serp-desc" data-alan="seo-aciklama">{e(aciklama)}</div></div></div>
            {toggle("Arama Motorlarında Dizinlensin", "Kapalıysa sayfaya noindex yazılır; sayfa sitede açık kalır.")}
          </div>
        </div>
"""

def kaydet_cubugu(form_id, nesne, yeni_bildir=None):
    return f"""  <div class="kb-kaydet" data-form-icin="{form_id}">
    <div class="kk-durum">{ico("fa-circle-check")}<span data-yeni-metin="Henüz kaydedilmedi">Kaydedildi · sitede yayında</span></div>
    <div class="kk-sag">
      <button type="button" class="btn btn-ghost btn-sm" data-kaydet data-kaydet-tur="taslak" data-kaydet-metin="Taslak olarak kaydedildi" data-bildir="{e(nesne)} taslak olarak kaydedildi; yayındaki hal değişmedi">{ico("fa-floppy-disk")}Taslak Kaydet</button>
      <button type="button" class="btn btn-acc btn-sm" data-kaydet data-kaydet-metin="Güncellendi" data-bildir="{e(nesne)} güncellendi; sitede yayında, önceki hal sürüm geçmişinde" data-yeni-bildir="{e(yeni_bildir or (nesne + ' yayımlandı'))}">{ico("fa-check")}<span data-yeni-metin="Yayımla">Güncelle</span></button>
    </div>
  </div>
"""

def yayin_karti(durum="yayinda", satirlar=(), toggles=(), zaman=True, durumlar=("yayinda", "taslak", "arsiv"), baslik="Yayın", surum="Sürüm 4 · son değişiklik 28.11.2026 14.20 · Nur Çakıroğlu"):
    sec = secim(None, "Durum", [(d, DURUM[d][0], {"yayinda": "sitede görünür", "taslak": "sitede görünmez", "arsiv": "arşiv sayfasında", "zamanli": "seçilen saatte yayımlanır"}.get(d, "")) for d in durumlar], bos="Taslak", ara=False, deger=durum)
    sa = "".join(f'<div><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in satirlar)
    zm = f'<div class="sc-field"><span class="flabel">Yayın Zamanı</span>{tarih_sec("ykZaman", "2026-12-02 16.05")}</div>' if zaman else ""
    tg = "".join(toggle(*t) for t in toggles)
    return f"""  <aside class="side-card" aria-label="{e(baslik)}">
    <section class="pnl-card">
      <div class="pc-head"><h2 class="pc-title">{ico("fa-paper-plane")}{e(baslik)}</h2><span class="status-dot" data-state="{durum}" data-yeni-durum="taslak" title="{DURUM[durum][0]}"></span></div>
      <div class="pc-body sc-stack">
        <div class="sc-field"><span class="flabel">Durum</span>{sec}</div>
        {zm}
        <div class="sa-durum">{sa}</div>
        {tg}
        <div data-yeni-gizle><div class="kb-surum"><span><b>{e(surum.split(" · ")[0])}</b> · {e(" · ".join(surum.split(" · ")[1:]))}</span><button type="button" class="kb-bag" data-bildir-surum>Sürüm Geçmişi</button></div></div>
      </div>
    </section>
"""
