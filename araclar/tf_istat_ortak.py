"""TF paneli — istatistik ekranları için ortak parçalar.
Referans Site İstatistikleri kalıbı: pnl-card[data-sekmeli] > sa-form-tabs + filter-bar + sa-form-panel'ler;
panel içinde form-sec-tt başlıklı grafikler (kb-cizgi, kb-halka, kb-yatay-cubuk, kb-sutun-grafik) ve pc-head + ptable tabloları.
Sayfalı tablolar [data-liste] motorunu kullanır: arama, süzgeç, sıralama, sayfa başına seçimi, dışa aktarım."""
from tf_ortak import *
from tf_liste import secim


_ROZET = {"ok", "info", "wait", "off", "warm"}
_pstat_kayit = pstat


def pstat(d, ad=None):
    """İstatistik ekranlarında ilk değer doğrudan rozet sınıfıdır (ok · info · wait · warm · off; hata → warm);
    kayıt durum anahtarı (yayinda, aktif…) gelirse ortak eşleme kullanılır."""
    if d in _ROZET or d == "hata":
        return f'<span class="pstat {"warm" if d == "hata" else d}">{e(ad or "")}</span>'
    return _pstat_kayit(d, ad)


def ico(n, ek=""):
    """fa-brands ikonları fa-solid ile karışmasın."""
    if n.startswith("fa-brands") or n.startswith("fa-solid") or n.startswith("fa-regular"):
        return f'<i class="{n}{(" " + ek) if ek else ""}" aria-hidden="true"></i>'
    return f'<i class="fa-solid {n}{(" " + ek) if ek else ""}" aria-hidden="true"></i>'


def sayi(n):
    return f"{int(round(n)):,}".replace(",", ".")


def ond(x, k=1):
    return f"{x:.{k}f}".replace(".", ",")


def kisa(n):
    if n >= 1_000_000:
        return ond(n / 1_000_000, 2) + " Mn"
    if n >= 10_000:
        return ond(n / 1000, 1) + " B"
    return sayi(n)


def yuzde(x, k=0):
    return "%" + (ond(x, k) if k else str(int(round(x))))


def sure(sn):
    sn = int(round(sn))
    return f"{sn // 60} dk {sn % 60:02d} sn" if sn >= 60 else f"{sn} sn"


def degisim(x, iyi_artis=True, birim="%"):
    """+%12 / −%4 rozeti; iyi yön yeşil."""
    if x is None:
        return '<span class="muted">—</span>'
    iyi = (x >= 0) == iyi_artis
    isaret = "+" if x >= 0 else "−"
    deg = f"{isaret}{birim}{ond(abs(x), 1).replace(',0', '')}" if birim == "%" else f"{isaret}{ond(abs(x), 1)} {birim}"
    return f'<span class="kb-degisim {"iyi" if iyi else "kotu"}">{deg}</span>'


def tt(ikon, baslik, ek=""):
    e_ = f'<span class="fs-ek">{ek}</span>' if ek else ""
    return f'<div class="form-sec-tt">{ico(ikon)}{e(baslik)}{e_}</div>'


def kpi(kartlar, sinif="k5"):
    """kartlar: [(renk, ikon, sayi, etiket, delta_yon, delta_ikon, delta_metin)]"""
    h = []
    for r, ik, n, lbl, yon, dik, dm in kartlar:
        h.append(f'<div class="kpi-card {r}"><div class="kpi-ico">{ico(ik)}</div><div><div class="kpi-num">{n}</div>'
                 f'<div class="kpi-lbl">{e(lbl)}</div><div class="kpi-delta {yon}">{ico(dik)}{dm}</div></div></div>')
    return f'<div class="kpi-grid {sinif}">' + "".join(h) + "</div>"


def cizgi(ad, degerler, etiketler, karsi=None, karsi_ad=None, birim=None):
    k = (f' data-karsi="{",".join(str(v) for v in karsi)}" data-karsi-ad="{e(karsi_ad)}"' if karsi else "")
    b = f' data-birim="{e(birim)}"' if birim else ""
    return (f'<div class="kb-cizgi" data-ad="{e(ad)}" data-degerler="{",".join(str(v) for v in degerler)}" '
            f'data-etiketler="{e(",".join(etiketler))}"{k}{b}></div>')


def halka(ad, pay, orta, orta_ad):
    """pay: [(etiket, değer)]"""
    return (f'<div class="kb-halka" data-ad="{e(ad)}" data-degerler="{",".join(str(v) for _, v in pay)}" '
            f'data-etiketler="{e(",".join(a for a, _ in pay))}" data-orta="{e(orta)}" data-orta-ad="{e(orta_ad)}"></div>')


def _guzel_ust(mx):
    """Eksen üst sınırı: 1-2-2,5-5 adımlı yuvarlak sayı."""
    import math
    if mx <= 0: return 1
    us = 10 ** math.floor(math.log10(mx))
    for k in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if mx <= k * us: return k * us
    return 10 * us


def siralama(ad, ogeler, ikonlar=None, kisa_=False, birim=None, pay=True, numara=True):
    """Sıralı çubuk listesi (TF): sıra · tam ad + alt bilgi · ince çubuk · değer (+ pay ya da değişim).
    ogeler: (etiket, değer) | (etiket, değer, alt) | (etiket, değer, alt, değişim%)"""
    top = sum(o[1] for o in ogeler) or 1
    dig = lambda o: o[0].startswith("Diğer")  # "Diğer…" toplam satırı: sıra almaz, ölçeği belirlemez, gri çizilir
    mx = max([o[1] for o in ogeler if not dig(o)] or [o[1] for o in ogeler]) or 1
    li = []
    for i, o in enumerate(ogeler):
        et, v = o[0], o[1]
        if dig(o):
            deg = (kisa(v) if kisa_ else sayi(v))
            ek = f'<small>%{ond(v * 100 / top)}</small>' if pay else ""
            li.append(f'<li class="is-diger"><span class="tf-sira-no is-diger" aria-hidden="true">…</span><div class="tf-sira-govde"><div class="tf-sira-ust"><span class="tf-sira-ad" title="{e(et)}">{e(et)}</span>'
                      f'<span class="tf-sira-deger"><b title="{e(sayi(v))}">{deg}</b>{ek}</span></div>'
                      f'<div class="tf-sira-cubuk"><i style="--w:{min(100, max(1.5, v * 100 / mx)):.1f}%"></i></div></div></li>')
            continue
        alt = o[2] if len(o) > 2 else ""
        dg = o[3] if len(o) > 3 else None
        if ikonlar and i < len(ikonlar) and ikonlar[i]:
            bas = f'<span class="tf-sira-no is-ikon"><i class="{e(ikonlar[i])}" aria-hidden="true"></i></span>'
        elif numara:
            bas = f'<span class="tf-sira-no">{i + 1}</span>'
        else:
            bas = ""
        deg = (kisa(v) if kisa_ else sayi(v)) + (f' <span class="tf-birim">{e(birim)}</span>' if birim and not pay else "")
        ek = degisim(dg) if dg is not None else (f'<small>%{ond(v * 100 / top)}</small>' if pay else "")
        ilk = ' class="is-ilk"' if i == 0 else ""
        altd = f'<div class="tf-sira-alt">{alt}</div>' if alt else ""
        li.append(f'<li{ilk}>{bas}<div class="tf-sira-govde"><div class="tf-sira-ust"><span class="tf-sira-ad" title="{e(et)}">{e(et)}</span>'
                  f'<span class="tf-sira-deger"><b title="{e(sayi(v))}">{deg}</b>{ek}</span></div>'
                  f'<div class="tf-sira-cubuk"><i style="--w:{max(1.5, v * 100 / mx):.1f}%"></i></div>{altd}</div></li>')
    sin = " numarasiz" if not numara and not ikonlar else ""
    return f'<ol class="tf-sira{sin}" aria-label="{e(ad)}">{"".join(li)}</ol>'


def yatay(ad, pay, ikonlar=None, kisa_=True, birim=None, oran=True):
    """Geriye uyum: yatay çubuk çağrıları sıralı listeye çizilir. oran=False → pay yok (toplamı anlamsız sıralamalar)."""
    return siralama(ad, pay, ikonlar=ikonlar, kisa_=kisa_, birim=birim, pay=oran)


def sutun(ad, pay, mini=False, birim=""):
    """mini → referans kb-sutun-grafik (kıvılcım). Değilse TF eksenli sütun: y ekseni (üst · yarı · 0), ızgara,
    ortak taban, değer etiketi çubuğun üstünde, en yüksek sütun vurgulu."""
    if mini:
        mx = max(v for _, v, _ in pay) or 1
        h = "".join(f'<div><b>{e(g)}</b><span class="ks-cubuk" style="--h:{max(2, round(v * 100 / mx))}%"></span><small>{e(a)}</small></div>' for a, v, g in pay)
        return f'<div aria-label="{e(ad)}" class="kb-sutun-grafik is-mini" role="img">{h}</div>'
    mx = max(v for _, v, _ in pay) or 0
    ust = _guzel_ust(mx)
    yaz = lambda x: (sayi(x) if float(x).is_integer() else ond(x, 1)) + birim
    eksen = "".join(f"<span>{yaz(x)}</span>" for x in (ust, ust / 2, 0))
    kol = []
    for a, v, g in pay:
        s = (" is-tepe" if v == mx and mx > 0 else "") + (" is-sifir" if v == 0 else "")
        kol.append(f'<div class="tf-sutun-k{s}" style="--h:{v * 100 / ust:.1f}%" title="{e(a)}: {e(g)}"><i></i><b>{e(g)}</b></div>')
    et = "".join(f'<span title="{e(a)}">{e(a)}</span>' for a, _, _ in pay)
    return (f'<div class="tf-sutun" role="img" aria-label="{e(ad)}" style="--n:{len(pay)}">'
            f'<div class="tf-sutun-eksen" aria-hidden="true">{eksen}</div><div class="tf-sutun-alan">{"".join(kol)}</div>'
            f'<div></div><div class="tf-sutun-etiket">{et}</div></div>')


def ikili(sol, sag):
    return f'<div class="dash-2">{sol and f"<div>{sol}</div>"}{sag and f"<div>{sag}</div>"}</div>'


def bosluk(icerik):
    return f'<div class="kb-ust-bosluk">{icerik}</div>'


def bant(tur, ikon, kalin, metin):
    return f'<div class="kb-bant {tur}">{ico(ikon)}<span><b>{kalin}</b> {metin}</span></div>'


def hucre_ad(ad, alt="", ikon=None):
    by = f'<div class="rcp-by">{ico(ikon) if ikon else ""}{alt}</div>' if alt else ""
    return f'<td class="kb-ana"><div class="rcp-cell"><div class="rcp-id"><div class="rcp-name" title="{e(ad)}">{e(ad)}</div>{by}</div></div></td>'


def tablo_bas(ikon, baslik, ek):
    return f'<div class="pc-head"><h2 class="pc-title">{ico(ikon)}{e(baslik)}</h2><span class="pstat off">{ek}</span></div>'


def tablo(sutunlar, satirlar, sinif="ptable"):
    """sutunlar: [(başlık, sınıf)] · satirlar: [[hücre html]] (ilk hücre hucre_ad ile)"""
    th = "".join(f'<th class="{c}">{e(b)}</th>' if c else f"<th>{e(b)}</th>" for b, c in sutunlar)
    tr = []
    for s in satirlar:
        hs = [s[0]] + [f'<td class="{sutunlar[i + 1][1]}">{v}</td>' for i, v in enumerate(s[1:])]
        tr.append("<tr>" + "".join(hs) + "</tr>")
    return f'<div class="ptable-wrap"><table class="{sinif}"><thead><tr>{th}</tr></thead><tbody>{"".join(tr)}</tbody></table></div>'


def isi(baslik_sutun, sutun_adlari, satirlar, bicim=str, ad=""):
    """Isı haritası: satirlar [(ad, [değer…])]; hücre yoğunluğu --y (0–100)."""
    mx = max(v for _, vs in satirlar for v in vs) or 1
    th = f'<th>{e(baslik_sutun)}</th>' + "".join(f'<th class="say">{e(s)}</th>' for s in sutun_adlari)
    tr = []
    for a, vs in satirlar:
        hs = "".join(f'<td class="say isi{" koyu" if v / mx > .62 else ""}" style="--y:{round(v * 100 / mx)}" title="{e(a)} · {e(sutun_adlari[i])}: {e(bicim(v))}">{e(bicim(v))}</td>'
                     for i, v in enumerate(vs))
        tr.append(f"<tr><td><b>{e(a)}</b></td>{hs}</tr>")
    return (f'<div class="ptable-wrap"><table class="ptable kb-istat-tablo kb-isi" aria-label="{e(ad)}"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(tr)}</tbody></table></div>'
            '<div class="kb-isi-lejant"><span>Az</span><i></i><span>Çok</span></div>')


def sekmeli(aria, sekmeler_, filtre, paneller):
    """sekmeler_: [(pid, ad, ikon)] · paneller: {pid: html}"""
    t = []
    for i, (pid, ad, ik) in enumerate(sekmeler_):
        t.append(f'<button aria-selected="{"true" if i == 0 else "false"}" class="sa-form-tab{" is-on" if i == 0 else ""}" data-panel="{pid}" role="tab" type="button">{ico(ik)}{e(ad)}</button>')
    p = []
    for i, (pid, _, _) in enumerate(sekmeler_):
        p.append(f'<div class="sa-form-panel"{"" if i == 0 else " hidden"} id="{pid}" role="tabpanel">{paneller[pid]}</div>')
    return (f'<section aria-label="{e(aria)}" class="pnl-card" data-sekmeli>'
            f'<div aria-label="{e(aria)} bölümleri" class="sa-form-tabs" role="tablist">{"".join(t)}</div>'
            f'{filtre}{"".join(p)}</section>')


def secici(sid, etiket, secenekler, bos):
    """Görünüm seçicisi (süzgeç değil): referans 'Karşılaştır:' kalıbı."""
    b = "".join(f'<button data-ad="{e(a)}" data-deger="{d}" type="button">{e(a)}{f"<span class=\"ks-alt\">{e(alt)}</span>" if alt else ""}</button>'
                for d, a, alt in secenekler)
    return (f'<div class="kb-secim" data-bos="{e(bos)}"><button aria-expanded="false" aria-haspopup="listbox" class="kb-secim-btn" data-acilir="{sid}" type="button">'
            f'<span class="ks-etk">{e(etiket)}</span><span class="ks-deger">{e(bos)}</span>{ico("fa-chevron-down")}</button>'
            f'<div class="pnl-menu kb-secim-menu" id="{sid}"><div class="kb-secim-liste" role="listbox">{b}</div></div></div>')


def disa_ic_sablon(on, ad):
    """Tablo içi dışa aktarım (seçim kutusu olmayan istatistik tabloları): yalnız biçim sorulur."""
    return f"""
<template id="{on}Disa" data-ic data-baslik="Dışa Aktarım" data-alt="{e(ad)} · süzgeçten geçen bütün satırlar">
  <div class="kb-bant bilgi">{ico("fa-circle-info")}<span><b>Dışa aktarım denetim izine yazılır.</b> Arama ve süzgeçlerle eşleşen bütün satırlar iner; sayfalamadan bağımsızdır.</span></div>
  <div class="kb-fs">
    <div class="kb-fs-tt">Biçim</div>
    <div class="frow"><span class="flabel">Biçim</span><div class="kb-kart-sec"><label class="kb-secenek kb-secenek-kart"><input checked name="{on}DisaBicim" type="radio" value="csv"><span><b>CSV</b><small>UTF-8, noktalı virgülle ayrılmış · Excel ve Sheets açar</small></span></label><label class="kb-secenek kb-secenek-kart"><input name="{on}DisaBicim" type="radio" value="json"><span><b>JSON</b><small>Alan adlarıyla · başka sistemlere aktarım için</small></span></label></div></div>
  </div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-ghost btn-sm" data-kapat>Vazgeç</button>
    <button type="button" class="btn btn-acc btn-sm" data-disa-baslat="{on}">{ico("fa-file-export")}Başlat</button>
  </div>
</template>
"""


def istat_liste(on, ad, baslik, ikon, ek, sutunlar, satirlar, suzgecler=(), ara_yer="Ara", sayfa_boy=10, karne=None, cipler=None, karne_veri=None):
    """Sayfalı istatistik tablosu ([data-liste] motoru, seçimsiz).
    sutunlar: [(başlık, sınıf, sıralama_anahtarı|None, tür)] · satirlar: [(data dict, [hücre html], ara metni, durum)]
    karne: satır başında 'Karne' düğmesi açan şablon kimliği (satır verisi data-oz alanlarına dolar)."""
    th = []
    for s in sutunlar:
        b, c = s[0], s[1]
        sr = f' data-sirala="{s[2]}" data-sirala-tur="{s[3]}"' if len(s) > 2 and s[2] else ""
        th.append(f'<th{f" class=\"{c}\"" if c else ""}{sr}>{e(b)}</th>')
    if karne:
        th.append('<th data-disa-yok><span class="sr-only">Karne</span></th>')
    tr = []
    for i, (d, hs, ara, durum) in enumerate(satirlar):
        at = "".join(f' data-{k}="{e(v)}"' for k, v in d.items() if v is not None)
        kb = (f'<td><div class="row-acts"><button type="button" class="ia-btn" data-karne-ac aria-label="Karneyi aç" title="Karne">{ico("fa-id-card")}</button></div></td>' if karne else "")
        tr.append(f'<tr data-satir="{on}{i}" data-durum="{durum}"{at} data-ara="{e(ara)}">{"".join(hs)}{kb}</tr>')
    n = len(th)
    suz = "".join(secim(s[0], s[1], s[2], hepsi_ad=s[3] if len(s) > 3 else "Tümü") for s in suzgecler)
    ch = ""
    if cipler:
        c = [f'<button type="button" class="chip is-on" role="tab" aria-selected="true" data-sekme="hepsi">Tümü<span class="ch-cnt">0</span></button>']
        c += [f'<button type="button" class="chip" role="tab" aria-selected="false" data-sekme="{k}">{e(a)}<span class="ch-cnt">0</span></button>' for k, a in cipler]
        ch = f'<div class="kb-liste-ust"><div class="chips" role="tablist" aria-label="Duruma göre">{"".join(c)}</div></div>'
    ks = (f' data-karne-sablon="{karne}"' if karne else "") + (f' data-karne-veri="{karne_veri}"' if karne_veri else "")
    return f"""<div class="kb-istat-liste" id="{on}Liste" data-liste data-liste-ad="{e(ad)}" data-sayfa-boy="{sayfa_boy}"{ks}>
  <div class="pc-head"><h2 class="pc-title">{ico(ikon)}{e(baslik)}</h2><div class="kb-il-ek"><span class="pstat off">{ek}</span><button type="button" class="btn btn-ghost btn-sm" data-tanim="{on}Disa">{ico("fa-file-export")}Dışa Aktar</button></div></div>
  {ch}
  <div class="filter-bar">
    <div class="fb-search">{ico("fa-magnifying-glass")}<label class="sr-only" for="{on}Ara">{e(baslik)} içinde ara</label><input id="{on}Ara" type="search" data-liste-ara placeholder="{e(ara_yer)}" autocomplete="off"></div>
    {suz}
    <button type="button" class="kb-suz-temizle" data-suz-temizle hidden>Süzgeçleri Temizle</button>
  </div>
  <div class="ptable-wrap"><table class="ptable">
    <thead><tr>{"".join(th)}</tr></thead>
    <tbody data-satirlar>{"".join(tr)}</tbody>
    <tbody><tr class="kb-bos-satir" hidden><td colspan="{n}"><div class="pnl-empty"><div class="pe-ico">{ico("fa-magnifying-glass")}</div><h2>Bu süzgeçlerle satır bulunamadı</h2><p>Arama metnini kısaltmayı ya da süzgeçleri kaldırmayı deneyin.</p><button type="button" class="pe-tag" data-suz-temizle>{ico("fa-filter-circle-xmark")}Süzgeçleri Temizle</button></div></td></tr></tbody>
  </table></div>
  <div class="pager"><div class="pager-info">—</div><div class="pager-btns"></div></div>
</div>
{disa_ic_sablon(on, ad)}"""
