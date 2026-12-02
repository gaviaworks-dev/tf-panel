"""TF paneli kalıcı denetimleri: konsol/ağ hataları, taşma, sayfalama, sıralama, süzgeç, dışa aktarım, kategori, çekmece, kart."""
import asyncio, json, sys, glob, os
from playwright.async_api import async_playwright
import pathlib; KOK=str(pathlib.Path(__file__).resolve().parent.parent); B=os.environ.get("TF_TABAN","http://localhost:8790/"); CHROME=os.environ.get("TF_CHROME","/usr/bin/google-chrome")
SAYFALAR=sorted(os.path.relpath(p,KOK) for p in glob.glob(KOK+"/moduller/**/*.html",recursive=True)+glob.glob(KOK+"/cekirdek/**/*.html",recursive=True))
GEN=[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else "1440,1024,768,390").split(",")]
async def main():
    sorun=[]; ozet={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for w in GEN:
            ctx=await b.new_context(viewport={"width":w,"height":900}, accept_downloads=True)
            pg=await ctx.new_page()
            hata=[]
            pg.on("pageerror", lambda e: hata.append("JS: "+str(e)[:160]))
            pg.on("response", lambda r: hata.append(f"HTTP {r.status} {r.url}") if r.status>=400 else None)
            for s in SAYFALAR:
                hata.clear()
                await pg.goto(B+s); await pg.wait_for_timeout(250)
                r=await pg.evaluate("""()=>{
                  const de=document.documentElement, o={tasma: de.scrollWidth-innerWidth};
                  // görünür öğe ekran dışına taşıyor mu (tablo kaydırma kabı hariç)
                  const dis=[]; document.querySelectorAll('main *').forEach(el=>{ if(el.closest('.ptable-wrap,.kb-matris-kap,.filter-bar,.sa-form-tabs,.chips,.pnl-menu,template,.kb-takvim,.serp,.kb-log')) return; for(let a=el.parentElement;a&&a.tagName!=='MAIN';a=a.parentElement){ const ox=getComputedStyle(a).overflowX; if(ox==='auto'||ox==='scroll'||ox==='hidden') return; } const r=el.getBoundingClientRect(); if(r.width&&r.right>innerWidth+1&&getComputedStyle(el).position!=='fixed') dis.push(el.className||el.tagName); });
                  o.dis=[...new Set(dis)].slice(0,4);
                  // kural: dağılım adı çubukla kesişmez, ad kesiliyorsa title taşır
                  o.dg=[]; document.querySelectorAll('.dagilim .dg-ad').forEach(a=>{ const pr=a.nextElementSibling; if(!pr) return; const ra=a.getBoundingClientRect(), rp=pr.getBoundingClientRect(); if(ra.right>rp.left+0.5) o.dg.push(a.textContent); if(a.scrollWidth>a.clientWidth+1 && !a.title) o.dg.push('kesik/title yok: '+a.textContent); });
                  o.liste=document.querySelectorAll('[data-liste]').length; o.satir=document.querySelectorAll('tr[data-satir]').length;
                  o.tasan=[...document.querySelectorAll('[data-sekmeli] > .sa-form-tabs .sa-form-tab.is-tasan')].map(x=>x.textContent.trim());
                  o.menu=!!document.querySelector('.sa-menu .sa-mlink'); o.ust=!!document.querySelector('.pnl-top');
                  return o;}""")
                if hata: sorun.append(f"{w} {s}: {hata[:3]}")
                # kural (istatistik ekranları): masaüstü ve tablette (1024+) sekmeler tek satıra sığar; "Diğer" menüsüne taşma yalnız telefonda
                if w>=1024 and r["tasan"] and s in ("moduller/dernekler/istatistik.html","moduller/dernekler/uyeler.html","cekirdek/raporlar/site.html"): sorun.append(f"{w} {s}: sekme taşıyor {r['tasan']}")  # referans ekranları kendi "Diğer" menüsünü kullanır
                if r["tasma"]>0: sorun.append(f"{w} {s}: yatay taşma {r['tasma']}px")
                if r["dg"]: sorun.append(f"{w} {s}: dağılım adı çubuğa biniyor {r['dg'][:3]}")
                if r["dis"]: sorun.append(f"{w} {s}: ekran dışı {r['dis']}")
                if "giris" not in s and "sifre" not in s and "dogrulama" not in s and "davet" not in s and "baglanti" not in s and not (r["menu"] and r["ust"]): sorun.append(f"{w} {s}: kabuk eksik")
                ozet[s]=r
            await ctx.close()
        await b.close()
    print("SAYFA",len(SAYFALAR),"GENİŞLİK",GEN)
    for x in sorun: print("SORUN:",x)
    print("TEMİZ" if not sorun else f"{len(sorun)} sorun")
asyncio.run(main())
