"""TF paneli — düzenleme sayfası kalıbı (referans: cekirdek/sayfalar/duzenle.html birebir)."""
from tf_ortak import *

def duzen(yol, anahtar, h1, alt, form_id, zorunlu, sekme_listesi, yan, nesne, geri=None, site_href=None, yeni_metin=None, ust_bant=""):
    """sekme_listesi: [(panel_id, ad, ikon, html)]"""
    ey = []
    if geri:
        ey.append(btn_hedef(geri[0], geri[1], "fa-arrow-left"))
    if site_href:
        ey.append(f'<a class="btn btn-ghost btn-sm" href="{SITE_URL}{site_href}" target="_blank" rel="noopener">{ico("fa-arrow-up-right-from-square")}Sitede Görüntüle</a>')
    paneller = []
    for i, (pid, ad, ik, h) in enumerate(sekme_listesi):
        paneller.append(f'    <div class="sa-form-panel" id="{pid}" role="tabpanel"{"" if i == 0 else " hidden"}>\n{h}\n    </div>')
    main = sayfa_basi(h1, alt, "\n      ".join(ey), yeni_metin) + ust_bant + f"""
  <div class="form-layout">
  <section class="pnl-card" id="{form_id}" data-form data-sekmeli data-zorunlu-kayit="{zorunlu}" aria-label="{e(nesne)} formu">
{dil_basi("Dil seçici metin alanlarını birlikte değiştirir; adres, tarih ve yayın durumu bütün dillerde ortaktır.")}
    {sekmeler([(p, a, i) for p, a, i, _ in sekme_listesi])}
{chr(10).join(paneller)}
  </section>
{yan}
  </div>
{kaydet_cubugu(form_id, nesne)}"""
    return sayfa(yol, anahtar, h1, main, editor=True)

def sec_blok(baslik, ikon, ic, ek=""):
    fe = f'<span class="fs-ek">{ek}</span>' if ek else ""
    return f'      <div class="form-sec">\n        <div class="form-sec-tt">{ico(ikon)}{e(baslik)}{fe}</div>\n        {ic}\n      </div>'

def izgara(*satirlar, iki=False):
    return f'<div class="form-grid{" kb-iki-sutun" if iki else ""}">' + "".join(satirlar) + "</div>"

def bant(tur, metin):
    ik = {"bilgi": "fa-circle-info", "uyari": "fa-triangle-exclamation", "tamam": "fa-circle-check", "tehlike": "fa-circle-exclamation"}[tur]
    return f'<div class="kb-bant {tur}">{ico(ik)}<span>{metin}</span></div>'

def secenek_kart(ad, secenekler, secili):
    s = "".join(f'<label class="kb-secenek kb-secenek-kart"><input type="radio" name="{ad}" value="{v}"{" checked" if v == secili else ""}><span><b>{e(a)}</b><small>{e(al)}</small></span></label>' for v, a, al in secenekler)
    return f'<div class="kb-kart-sec">{s}</div>'

def onay_kutulari(ad, secenekler):
    return '<div class="kb-secenek-grup">' + "".join(f'<label class="kb-secenek"><input type="checkbox" name="{ad}" value="{e(v)}"{" checked" if c else ""}>{e(a)}</label>' for v, a, c in secenekler) + "</div>"

def yan_kapat(*kartlar):
    return "".join(kartlar) + "  </aside>\n"

def bilgi_karti(baslik, ikon, satirlar, alt=""):
    sa = "".join(f'<div><span>{e(a)}</span><b>{b}</b></div>' for a, b in satirlar)
    return f"""    <section class="pnl-card">
      <div class="pc-head"><h2 class="pc-title">{ico(ikon)}{e(baslik)}</h2></div>
      <div class="pc-body sc-stack"><div class="sa-durum">{sa}</div>{alt}</div>
    </section>
"""

def yan_aside(*kartlar, ad="Bilgi"):
    return f'  <aside class="side-card" aria-label="{e(ad)}">\n' + "".join(kartlar) + "  </aside>\n"
