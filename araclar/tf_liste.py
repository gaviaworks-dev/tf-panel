"""TF paneli — liste ve kategori ağacı üreticileri (referans liste standardı birebir)."""
from tf_ortak import *

def satir(id_, durum, baslik, href, hucreler, data=None, ara="", sil=True, secilebilir=True, goruntule=None):
    d = data or {}
    attrs = "".join(f' data-{k}="{e(v)}"' for k, v in d.items() if v is not None)
    kutu = (f'<input type="checkbox" class="kb-onay-kutu" aria-label="Seç: {e(baslik)}"' + ("" if secilebilir else " disabled") + ">")
    gor = goruntule or href
    acts = (f'<div class="row-acts"><a class="ia-btn" href="{e(gor)}" aria-label="Görüntüle" title="Görüntüle">{ico("fa-eye")}</a>'
            f'<a class="ia-btn" href="{e(href)}" aria-label="Düzenle" title="Düzenle">{ico("fa-pen")}</a>'
            + (f'<button type="button" class="ia-btn danger" data-sil aria-label="Çöpe Taşı" title="Çöpe Taşı">{ico("fa-trash")}</button>' if sil else
               f'<button type="button" class="ia-btn kb-kilit" disabled aria-label="Silinemez" title="Bu kayıt silinemez">{ico("fa-lock")}</button>')
            + f'<button type="button" class="ia-btn" data-diger aria-haspopup="true" aria-expanded="false" aria-label="Diğer işlemler" title="Diğer">{ico("fa-ellipsis")}</button></div>')
    hs = "".join(hucreler)
    return (f'<tr data-satir="{e(id_)}" data-durum="{durum}"{attrs} data-baslik="{e(baslik)}" data-href="{e(href)}" data-ara="{e(ara or baslik)}">'
            f'<td class="kb-sec-hucre">{kutu}</td>{hs}<td>{acts}</td></tr>')

def h_ana(ad, alt, ava=None, gorsel=None, ikon=None, rel="../../"):
    if gorsel:
        on = f'<span class="rcp-thumb" style="background-image:url({rel}veri/gorsel/{gorsel}.jpg)"></span>'
    elif ava is not None:
        on = f'<span class="kb-ava">{e(ava)}</span>'
    else:
        on = ""
    by = f'<div class="rcp-by">{ico(ikon) if ikon else ""}{alt}</div>' if alt else ""
    return f'<td class="kb-ana"><div class="rcp-cell">{on}<div class="rcp-id"><div class="rcp-name" title="{e(ad)}">{e(ad)}</div>{by}</div></div></td>'

def h_kat(ana, alt=None, sinif="kb-gizle-m"):
    a = f'{ico("fa-chevron-right")}{e(alt)}' if alt else ""
    return f'<td class="{sinif}"><span class="kb-kat"><b>{e(ana)}</b>{a}</span></td>'

def h_durum(d, ad=None, sinif=""):
    c = f' class="{sinif}"' if sinif else ""
    return f"<td{c}>{pstat(d, ad)}</td>"

def h_tarih(t, sinif="kb-gizle-m", muted=False):
    return f'<td class="{sinif}"><span class="kb-tarih{" muted" if muted else ""}">{e(t)}</span></td>'

def h_say(v, sinif="kb-gizle-t"):
    return f'<td class="say {sinif}">{e(v)}</td>'

def h_metin(v, sinif="kb-gizle-m"):
    return f'<td class="{sinif}">{v}</td>'

def disa_menu(on):
    return (f'<div class="kb-disa"><button type="button" class="btn btn-ghost btn-sm" data-acilir="{on}Disa" aria-expanded="false" aria-haspopup="true">{ico("fa-file-export")}<span>Dışa Aktar</span></button>'
            f'<div class="pnl-menu" id="{on}Disa" role="menu"><div class="pmenu-head"><b>Dışa aktar</b><span>Süzgeçten geçen bütün kayıtlar</span></div>'
            f'<button type="button" role="menuitem" data-disa="csv">{ico("fa-file-csv")}CSV (Excel ile açılır)</button>'
            f'<button type="button" role="menuitem" data-disa="json">{ico("fa-file-code")}JSON</button></div></div>')

STANDART_TOPLU = [
    ("yayinda", "Yayımla", "fa-paper-plane", "Yayında", "ok"),
    ("taslak", "Taslağa Al", "fa-eye-slash", "Taslak", "off"),
    ("arsiv", "Arşivle", "fa-box-archive", "Arşiv", "info"),
]

def diger_menu(ad, durumlar=("yayinda", "taslak", "arsiv"), ekler=""):
    ds = " ".join(durumlar)
    return f"""    <div class="pnl-menu kb-diger-menu" role="menu">
      <div class="kb-dm-grup" data-durum-icin="{ds}">Durum</div>
      <button type="button" data-durum-icin="taslak arsiv zamanli" data-bildir="{e(ad)} yayımlandı; sitede görünür">{ico("fa-paper-plane")}Şimdi Yayımla</button>
      <button type="button" data-durum-icin="yayinda" data-bildir="{e(ad)} taslağa alındı; sitede artık görünmüyor">{ico("fa-eye-slash")}Taslağa Al</button>
      <button type="button" data-durum-icin="yayinda taslak" data-bildir="{e(ad)} arşive taşındı; arşiv sayfasında görünür">{ico("fa-box-archive")}Arşive Taşı</button>
      {ekler}
      <div class="pmenu-div" data-durum-icin="{ds}"></div>
      <div class="kb-dm-grup" data-durum-icin="{ds}">Kayıt</div>
      <button type="button" data-durum-icin="{ds}" data-bildir="Kopyası taslak olarak oluşturuldu">{ico("fa-copy")}Kopyasını Oluştur</button>
      <button type="button" data-durum-icin="yayinda" data-kopyala>{ico("fa-link")}Bağlantıyı Kopyala</button>
      <a data-durum-icin="{ds}" data-hedef="denetim-izi.liste" href="#icerik">{ico("fa-clipboard-list")}Denetim İzinde Gör</a>
      <div class="pmenu-div" data-durum-icin="cop"></div>
      <button type="button" data-durum-icin="cop" data-geri-al>{ico("fa-rotate-left")}Çöpten Geri Al</button>
      <button type="button" class="danger" data-durum-icin="cop" data-kalici-sil>{ico("fa-trash-can")}Kalıcı Olarak Sil</button>
    </div>
"""

def liste(on, ad, baslik_sr, sekmeler_, suzgecler, sutunlar, satirlar, toplu=None, diger="", cop_not=None, takvim=None,
          ara_yer="Ara", bos_ikon="fa-folder-open", yeni=None, sayfa_boy=25, ilk_sekme=None, cop=True, ek_ust=""):
    """sekmeler_: [(anahtar, ad)] — 'hepsi' kendiliğinden eklenir. sutunlar: [(baslik, sinif, sirala, tur)]"""
    n = len(sutunlar) + 2
    ch = [f'<button type="button" class="chip is-on" role="tab" aria-selected="true" data-sekme="hepsi">Tümü<span class="ch-cnt">0</span></button>'] if not ilk_sekme else []
    for i, (k, a) in enumerate(sekmeler_):
        on_ = ilk_sekme == k
        ch.append(f'<button type="button" class="chip{" is-on" if on_ else ""}" role="tab" aria-selected="{"true" if on_ else "false"}" data-sekme="{k}">{e(a)}<span class="ch-cnt">0</span></button>')
    cop_b = (f'<button type="button" class="chip kb-cop" role="tab" aria-selected="false" data-sekme="cop">{ico("fa-trash")}Çöp<span class="ch-cnt">0</span></button>' if cop else "")
    suz = "".join(secim(s[0], s[1], s[2], hepsi_ad=s[3] if len(s) > 3 else "Tümü") for s in suzgecler)
    th = ['<th class="kb-sec-hucre"><input type="checkbox" class="kb-onay-kutu" data-hepsini-sec aria-label="Görünen bütün kayıtları seç"></th>']
    for s in sutunlar:
        b, sinif = s[0], s[1]
        sr = f' data-sirala="{s[2]}" data-sirala-tur="{s[3]}"' if len(s) > 2 and s[2] else ""
        th.append(f'<th{f" class=\"{sinif}\"" if sinif else ""}{sr}>{e(b)}</th>')
    th.append('<th data-disa-yok><span class="sr-only">İşlemler</span></th>')
    tl = toplu if toplu is not None else STANDART_TOPLU
    tb = []
    for x in tl:
        k, a, ik, dad, dsin = x
        tb.append(f'<button type="button" class="btn btn-ghost btn-sm" data-toplu="{k}" data-toplu-durum="{k}" data-toplu-durum-ad="{e(dad)}" data-toplu-durum-sinif="{dsin}" data-bildir="Seçilen kayıtlar: {e(dad.lower())}">{ico(ik)}<span>{e(a)}</span></button>')
    if cop:
        tb.append(f'<button type="button" class="btn btn-ghost btn-sm danger" data-toplu="cop">{ico("fa-trash")}<span>Çöpe Taşı</span></button>')
    tk = f'\n    <div class="kb-takvim" data-baslangic="{takvim}" data-bugun="{takvim}" data-gorunum="ay"></div>' if takvim else ""
    yen = (f'<a class="pe-tag" data-hedef="{yeni[0]}" data-hedef-ek="?yeni=1" href="#icerik">{ico("fa-plus")}{e(yeni[1])}</a>' if yeni else "")
    cn = f' data-liste-cop-not="{e(cop_not)}"' if cop_not else ""
    ik = f' data-sekme-ilk="{ilk_sekme}"' if ilk_sekme else ""
    return f"""  <section class="pnl-card" id="{on}Liste" data-liste data-liste-ad="{e(ad)}"{cn}{ik} data-sayfa-boy="{sayfa_boy}" aria-labelledby="{on}Bas">
    <h2 class="sr-only" id="{on}Bas">{e(baslik_sr)}</h2>
    <div class="kb-liste-ust">
      <div class="chips" role="tablist" aria-label="Duruma göre">
        {"".join(ch)}
      </div>
      {cop_b}
    </div>
{ek_ust}
    <div class="filter-bar">
      <div class="fb-search">{ico("fa-magnifying-glass")}
        <label class="sr-only" for="{on}Ara">{e(baslik_sr)} içinde ara</label>
        <input id="{on}Ara" type="search" data-liste-ara placeholder="{e(ara_yer)}" autocomplete="off">
      </div>
      {suz}
      <button type="button" class="kb-suz-temizle" data-suz-temizle hidden>Süzgeçleri Temizle</button>
    </div>

    <div class="kb-toplu" hidden>
      <b data-secili-say>0 {e(ad)} seçildi</b>
      <span class="kb-toplu-ayir"></span>
      {"".join(tb)}
      <button type="button" class="kb-suz-temizle" data-secim-temizle>Seçimi Temizle</button>
    </div>
{tk}
    <div class="ptable-wrap">
      <table class="ptable">
        <thead>
          <tr>{"".join(th)}</tr>
        </thead>
        <tbody data-satirlar>{"".join(satirlar)}</tbody>
        <tbody>
          <tr class="kb-bos-satir" hidden><td colspan="{n}"><div class="pnl-empty">
            <div class="pe-ico">{ico("fa-magnifying-glass")}</div>
            <h2>Bu süzgeçlerle kayıt bulunamadı</h2>
            <p>Arama metnini kısaltmayı ya da süzgeçleri kaldırmayı deneyin.</p>
            <button type="button" class="pe-tag" data-suz-temizle>{ico("fa-filter-circle-xmark")}Süzgeçleri Temizle</button>
          </div></td></tr>
        </tbody>
        <tbody data-durum-goster="bos" hidden>
          <tr><td colspan="{n}"><div class="pnl-empty">
            <div class="pe-ico">{ico(bos_ikon)}</div>
            <h2>Henüz kayıt yok</h2>
            <p>İlk kaydı oluşturun; kaydettikleriniz burada listelenir.</p>
            {yen}
          </div></td></tr>
        </tbody>
        <tbody data-durum-goster="hata" hidden>
          <tr><td colspan="{n}"><div class="pnl-empty kb-hata">
            <div class="pe-ico">{ico("fa-triangle-exclamation")}</div>
            <h2>Kayıtlar yüklenemedi</h2>
            <p>Sunucuya ulaşılamadı. Bağlantınızı kontrol edip yeniden deneyin.</p>
            <button type="button" class="pe-tag" onclick="location.search=''">{ico("fa-rotate-right")}Yeniden Dene</button>
          </div></td></tr>
        </tbody>
      </table>
    </div>

    <div class="pager">
      <div class="pager-info">—</div>
      <div class="pager-btns"></div>
    </div>
{diger}
  </section>
{disa_sablon(on, ad)}"""

# ------------------------------------------------------------------ kategori ağacı (hbKategoriler kalıbı)
RENKLER = [("lacivert", "Lacivert"), ("bordo", "Bordo"), ("petrol", "Petrol"), ("altin", "Altın"), ("pembe", "Pembe"),
           ("yesil", "Yeşil"), ("mor", "Mor"), ("turuncu", "Turuncu"), ("gri", "Gri")]
IKONLAR = [("fa-landmark", "Kurum"), ("fa-people-group", "Topluluk"), ("fa-city", "Şehir"), ("fa-house-chimney", "Köy"),
           ("fa-masks-theater", "Kültür"), ("fa-briefcase", "Meslek"), ("fa-earth-europe", "Gurbet"), ("fa-graduation-cap", "Eğitim"),
           ("fa-hand-holding-heart", "Dayanışma"), ("fa-futbol", "Spor"), ("fa-mountain-sun", "Yayla"), ("fa-music", "Müzik"),
           ("fa-utensils", "Mutfak"), ("fa-camera", "Fotoğraf"), ("fa-video", "Video"), ("fa-bullhorn", "Duyuru"), ("fa-file-lines", "Belge")]

def kategori_sablonlari(tid, birim, baslik, alt, dugumler, slug_on="", zorunlu_kayit=None):
    """dugumler: [(ad, renk, sayi, aktif, [(altad, sayi, aktif)])]"""
    fid = tid + "Form"
    agac = []
    for ad, renk, sayi, aktif, cocuk in dugumler:
        pas = "" if aktif else '<span class="pstat off">Pasif</span>'
        sl = slug(ad)
        def btn_duz(a, ust_tur, ust, sl_, akt):
            return (f'<button type="button" class="ka-btn" data-sablon-ac="{fid}" data-baslik-yaz="{e(a)} · Düzenle" data-deger-ad="{e(a)}" data-deger-ust-tur="{ust_tur}" data-deger-ust="{e(ust)}" '
                    f'data-deger-slug="{sl_}" data-deger-seo-baslik="{e(a)} | Trabzonlular Federasyonu" data-deger-seo-aciklama="{e(a)} kategorisindeki {e(birim)} kayıtları." aria-label="{e(a)} düzenle" title="Düzenle">{ico("fa-pen")}</button>')
        lis = []
        for ca, cs, cakt in cocuk:
            cp = "" if cakt else '<span class="pstat off">Pasif</span>'
            lis.append(f'<li data-sira><button type="button" class="kb-tutamac" aria-label="Sırayı değiştir (sürükleyin ya da ok tuşları)">{ico("fa-grip-vertical")}</button>{e(ca)}{cp}<span class="ka-say">{cs}</span>'
                       + btn_duz(ca, "alt", ad, slug(ca), cakt)
                       + f'<button type="button" class="ka-btn danger" data-kat-sil data-ad="{e(ca)}" data-ust="{e(ad)}" data-haber="{cs}" data-alt="0" aria-label="{e(ca)} sil" title="Sil">{ico("fa-trash")}</button></li>')
        ul = f'<ul data-siralanir>{"".join(lis)}</ul>' if lis else '<ul data-siralanir></ul>'
        agac.append(f'<details class="kat-{renk}" data-sira open><summary>{ico("fa-chevron-right")}<button type="button" class="kb-tutamac" aria-label="Sırayı değiştir (sürükleyin ya da ok tuşları)">{ico("fa-grip-vertical")}</button><span class="ka-renk"></span>{e(ad)}{pas}'
                    f'<span class="ka-say">{len(cocuk)} alt kategori · {sayi} {e(birim)}</span>'
                    f'<button type="button" class="ka-btn" data-sablon-ac="{fid}" data-baslik-yaz="{e(ad)} · Yeni Alt Kategori" data-deger-ad="" data-deger-ust-tur="alt" data-deger-ust="{e(ad)}" data-deger-slug="" data-deger-seo-baslik="" data-deger-seo-aciklama="" aria-label="{e(ad)} altına alt kategori ekle" title="Alt kategori ekle">{ico("fa-plus")}</button>'
                    + btn_duz(ad, "ana", "", sl, aktif)
                    + f'<button type="button" class="ka-btn danger" data-kat-sil data-ad="{e(ad)}" data-ust="" data-haber="{sayi}" data-alt="{len(cocuk)}" aria-label="{e(ad)} sil" title="Sil">{ico("fa-trash")}</button></summary>{ul}</details>')
    ust_sec = "".join(f'<button type="button" data-deger="{e(d[0])}" data-ad="{e(d[0])}">{e(d[0])}<span class="ks-alt">{len(d[4])} alt kategori</span></button>' for d in dugumler)
    renk = "".join(f'<label class="kb-renk kat-{k}" title="{a}"><input type="radio" name="{fid}Renk" value="{k}"{" checked" if i == 0 else ""}><span></span><span class="sr-only">{a}</span></label>' for i, (k, a) in enumerate(RENKLER))
    zk = f' data-zorunlu-kayit="{zorunlu_kayit}"' if zorunlu_kayit else ""
    toplam = sum(d[2] for d in dugumler)
    return f"""
<template id="{tid}" data-baslik="{e(baslik)}" data-alt="{e(alt)}">
  <div class="kb-bant bilgi">{ico("fa-circle-info")}<span>Sırayı tutamaçtan sürükleyerek ya da ok tuşlarıyla değiştirin; sıra sitedeki süzgeç ve menü sırasına hemen yansır. Pasif kategori sitede gizlenir, kayıtları korunur.</span></div>
  <div class="kb-agac" data-siralanir data-birim="{e(birim)}">{"".join(agac)}</div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-acc btn-sm" data-sablon-ac="{fid}" data-baslik-yaz="Yeni Kategori" data-deger-ad="" data-deger-ust-tur="ana" data-deger-ust="" data-deger-slug="" data-deger-seo-baslik="" data-deger-seo-aciklama="">{ico("fa-plus")}Yeni Kategori</button>
  </div>
</template>

<template id="{fid}" data-baslik="Kategori" data-alt="Ana kategori ya da alt kategori · kaydedilince sitede süzgeçte ve adreste görünür"{zk}>
  <div data-sekmeli>
    <div class="kb-form-bas kb-kap-dil">
      <div class="kb-dil" role="group" aria-label="İçerik dili">
        <button type="button" class="is-on" aria-pressed="true">TR · Türkçe</button>
        <button type="button" disabled title="Çeviri ekranları sonraki aşamada">EN<span class="kd-etk">Sonraki aşama</span></button>
      </div>
    </div>
    <div class="sa-form-tabs kb-kap-sekme" role="tablist">
      <button type="button" class="sa-form-tab is-on" role="tab" aria-selected="true" data-panel="{fid}D">{ico("fa-circle-info")}Detay</button>
      <button type="button" class="sa-form-tab" role="tab" aria-selected="false" data-panel="{fid}S">{ico("fa-magnifying-glass-chart")}SEO</button>
    </div>
    <div class="sa-form-panel" id="{fid}D">
      <div class="kb-fs">
        <div class="kb-fs-tt">Temel Bilgiler</div>
        <div class="frow"><label for="{fid}Ad">Ad</label>
          <input class="finput" id="{fid}Ad" data-alan="ad" data-alan-id="ad" data-sayac="30|40" data-slug-hedef="{fid}Slug" placeholder="ör. İlçe dernekleri">
          <div class="char-meter"><span>Süzgeçte, menüde ve sayfa başlığında görünür</span><b>0 / 30</b></div>
          <div class="ferr">{ico("fa-circle-exclamation")}Kategori adı zorunlu.</div></div>
        <div class="frow"><span class="flabel">Türü</span>
          <div class="kb-kart-sec">
            <label class="kb-secenek kb-secenek-kart"><input type="radio" name="{fid}Tur" value="ana" data-alan="ust-tur" data-ac="{fid}Gor" checked><span><b>Ana Kategori</b><small>Süzgeçte başlık olarak görünür</small></span></label>
            <label class="kb-secenek kb-secenek-kart"><input type="radio" name="{fid}Tur" value="alt" data-alan="ust-tur" data-ac="{fid}Ust"><span><b>Alt Kategori</b><small>Bir ana kategorinin altında listelenir</small></span></label>
          </div></div>
        <div class="frow" id="{fid}Ust" hidden><span class="flabel">Üst Kategori</span>
          <div class="kb-secim" data-alan="ust" data-alan-id="ust" data-zorunlu-metin="Alt kategorinin bağlı olduğu ana kategoriyi seçin" data-bos="Ana kategori seçin">
            <button type="button" class="kb-secim-btn" data-acilir="{fid}UstM" aria-expanded="false" aria-haspopup="listbox"><span class="ks-deger">Ana kategori seçin</span>{ico("fa-chevron-down")}</button>
            <div class="pnl-menu kb-secim-menu" id="{fid}UstM"><div class="kb-secim-ara">{ico("fa-magnifying-glass")}<input type="search" placeholder="Kategori ara" aria-label="Kategori ara"></div><div class="kb-secim-liste" role="listbox">{ust_sec}</div><div class="kb-secim-bos" hidden>Bu adla kategori yok.</div></div>
          </div></div>
        <div class="frow"><label for="{fid}Acik">Açıklama</label>
          <textarea class="ftext" id="{fid}Acik" data-sayac="160|200" rows="3" placeholder="Kategori sayfasının başında görünen kısa açıklama"></textarea>
          <div class="char-meter"><span>Sitede kategori sayfasının başında</span><b>0 / 160</b></div></div>
      </div>
      <div class="kb-fs">
        <div class="kb-fs-tt">Adres</div>
        <div class="frow"><label for="{fid}Slug">Sayfa Adresi</label>
          <div class="slug-wrap"><span class="slug-pre">{SITE}/{slug_on}</span><input class="finput" id="{fid}Slug" data-alan="slug" placeholder="ilce-dernekleri"></div>
          <span class="fhint">Addan kendiliğinden üretilir. Yayındaki bir adres değiştirilirse eskisi yeniye yönlendirilir.</span></div>
      </div>
      <div class="kb-fs" id="{fid}Gor">
        <div class="kb-fs-tt">Görünüm</div>
        <div class="frow"><span class="flabel">Renk</span>
          <div class="kb-renkler" role="radiogroup" aria-label="Kategori rengi">{renk}</div>
          <span class="fhint">Kategori etiketinde ve süzgeç vurgusunda. Renkler kurumsal paletten gelir.</span></div>
        <div class="frow"><span class="flabel">İkon</span>{secim(None, "İkon", IKONLAR, bos="İkon seçin", deger="fa-landmark")}</div>
      </div>
      <div class="kb-fs">
        <div class="kb-fs-tt">Yayın</div>
        {toggle("Aktif", "Pasif kategori sitede ve süzgeçlerde gizlenir; kayıtları silinmez.", True, "Kategori aktif")}
        {toggle("Süzgeçte Göster", "Sitedeki liste sayfasının süzgeç çubuğunda yer alır.", True)}
      </div>
    </div>
    <div class="sa-form-panel" id="{fid}S" hidden>
      <div class="kb-fs">
        <div class="kb-fs-tt">Arama Motoru</div>
        <div class="frow"><label for="{fid}SeoB">SEO Başlığı</label>
          <input class="finput" id="{fid}SeoB" data-alan="seo-baslik" data-sayac="60|70">
          <div class="char-meter"><span>Arama sonucunda görünen başlık</span><b>0 / 60</b></div></div>
        <div class="frow"><label for="{fid}SeoA">SEO Açıklaması</label>
          <textarea class="ftext" id="{fid}SeoA" data-alan="seo-aciklama" data-sayac="155|170"></textarea>
          <div class="char-meter"><span>Arama sonucunda başlığın altında</span><b>0 / 155</b></div></div>
        <div class="frow"><span class="flabel">Arama Sonucu Önizlemesi</span>
          <div class="serp"><div class="serp-url"><span class="serp-fav kb-logo-isaret"></span><span>{SITE} › <span data-alan="slug"></span></span></div>
          <div class="serp-title" data-alan="seo-baslik"></div><div class="serp-desc" data-alan="seo-aciklama"></div></div></div>
      </div>
    </div>
  </div>
  <div class="kb-kap-alt-cubuk">
    <button type="button" class="btn btn-ghost btn-sm kb-sol" data-sablon-ac="{tid}">{ico("fa-arrow-left")}Kategorilere Dön</button>
    <button type="button" class="btn btn-ghost btn-sm danger" data-kat-sil-form="{tid}" data-yeni-kayitta-gizle>{ico("fa-trash")}Sil</button>
    <button type="button" class="btn btn-acc btn-sm" data-sablon-ac="{tid}" data-bildir-sonra="Kategori kaydedildi; değişiklik denetim izine yazıldı">{ico("fa-floppy-disk")}Kaydet</button>
  </div>
</template>
"""

def kategori_btn(tid):
    return f'<button type="button" class="btn btn-ghost btn-sm" data-tanim="{tid}">{ico("fa-sitemap")}Kategoriler</button>'


def disa_sablon(on, ad):
    """Referans rpDisa kalıbı: başlıktaki Dışa Aktar düğmesi çekmecede kapsam ve biçim sorar."""
    return f"""
<template id="{on}Disa" data-baslik="Dışa Aktarım" data-alt="CSV ya da JSON · süzgeçteki ya da seçili kayıtlar">
  <div class="kb-bant bilgi">{ico("fa-circle-info")}<span><b>Dışa aktarım denetim izine yazılır.</b> Dosya tarayıcıya iner; kişisel veri içeren listelerde e-posta ve telefon maskeli gelir.</span></div>
  <div class="kb-fs">
    <div class="kb-fs-tt">Kapsam</div>
    <div class="frow"><span class="flabel">Hangi Kayıtlar</span><div class="kb-kart-sec"><label class="kb-secenek kb-secenek-kart"><input checked name="{on}DisaKapsam" type="radio" value="suzgec"><span><b>Süzgeçten geçenler</b><small>Sekme, arama ve süzgeçlerle eşleşen bütün {e(ad)} kayıtları · sayfalamadan bağımsız</small></span></label><label class="kb-secenek kb-secenek-kart"><input name="{on}DisaKapsam" type="radio" value="secili"><span><b>Yalnız seçilenler</b><small>Listede işaretlediğiniz kayıtlar</small></span></label></div></div>
  </div>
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

def disa_btn(on):
    return f'<button type="button" class="btn btn-ghost btn-sm" data-tanim="{on}Disa">{ico("fa-file-export")}Dışa Aktar</button>'
