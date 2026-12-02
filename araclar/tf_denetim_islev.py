"""TF paneli işlev denetimi: her listede sayfalama/sayfa başına/sıralama/süzgeç/arama/dışa aktarım/toplu seçim; kategori çekmecesi;
menü çekmecesi (mobil), menü daraltma, bildirim zili, takvim görünümü, sekmeler, not ekleme. Tıklayarak dener."""
import asyncio, glob, os, json, sys
from playwright.async_api import async_playwright
import pathlib; KOK=str(pathlib.Path(__file__).resolve().parent.parent); B=os.environ.get("TF_TABAN","http://localhost:8790/"); CHROME=os.environ.get("TF_CHROME","/usr/bin/google-chrome")
LISTELER=[]
for p in sorted(glob.glob(KOK+"/moduller/**/*.html",recursive=True)+glob.glob(KOK+"/cekirdek/**/*.html",recursive=True)):
    if "data-liste " in open(p,encoding="utf-8").read() or "data-liste\n" in open(p,encoding="utf-8").read(): LISTELER.append(os.path.relpath(p,KOK))
sorun=[]; say={"liste":0,"sayfalama":0,"boy":0,"sirala":0,"suz":0,"ara":0,"disa":0,"toplu":0,"kategori":0}
def S(x): sorun.append(x)
async def liste_dene(pg, s, w):
    await pg.goto(B+s); await pg.wait_for_timeout(300)
    n=await pg.evaluate("document.querySelectorAll('[data-liste]').length")
    for i in range(n):
        L=f"document.querySelectorAll('[data-liste]')[{i}]"
        # sekmeli ekranlarda (istatistikler) liste gizli sekmedeyse önce o sekme açılır — kullanıcı da öyle görür
        await pg.evaluate(f"()=>{{const p={L}.closest('.sa-form-panel'); if(p && p.hidden){{const t=document.querySelector('[data-panel=\"'+p.id+'\"]'); if(t) t.click();}}}}")
        gor=f"()=>[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].filter(r=>!r.hidden).length"
        toplam=await pg.evaluate(f"()=>[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].filter(r=>r.dataset.durum!=='cop').length")
        say["liste"]+=1
        info=await pg.evaluate(f"()=>{L}.querySelector('.pager .pi-uzun').textContent")
        if str(toplam) not in info.replace(".",""): S(f"{w} {s}#{i}: sayfa bilgisi '{info}' toplam {toplam} değil")
        # sayfa başına 10
        sel=await pg.evaluate(f"()=>!!{L}.querySelector('[data-sayfa-boy-sec]')")
        if not sel: S(f"{w} {s}#{i}: sayfa başına seçimi yok"); continue
        await pg.evaluate(f"()=>{{const x={L}.querySelector('[data-sayfa-boy-sec]'); x.value='10'; x.dispatchEvent(new Event('change',{{bubbles:true}}));}}")
        g=await pg.evaluate(gor)
        if g!=min(10,toplam): S(f"{w} {s}#{i}: sayfa başına 10 → {g} satır")
        else: say["boy"]+=1
        if toplam>10:
            # sonraki sayfa
            await pg.evaluate(f"()=>{L}.querySelector('[data-pg=sonraki]').click()")
            info2=await pg.evaluate(f"()=>{L}.querySelector('.pager .pi-uzun').textContent")
            g2=await pg.evaluate(gor)
            if "11–" not in info2 or g2!=min(10,toplam-10): S(f"{w} {s}#{i}: sonraki sayfa '{info2}' {g2}")
            else: say["sayfalama"]+=1
            # numara ve son
            await pg.evaluate(f"()=>{L}.querySelector('[data-pg=son]').click()")
            act=await pg.evaluate(f"()=>{L}.querySelector('.pg-sayi.is-on')?.textContent")
            son=-(-toplam//10)
            if str(son)!=act and w>640: S(f"{w} {s}#{i}: son sayfa {act}≠{son}")
            await pg.evaluate(f"()=>{L}.querySelector('[data-pg=ilk]').click()")
        # sıralama
        th=await pg.evaluate(f"()=>{L}.querySelectorAll('th[data-sirala] .kb-sirala-btn').length")
        if th:
            k=await pg.evaluate(f"""()=>{{const t={L}.querySelector('th[data-sirala]'); const k=t.dataset.sirala; t.querySelector('button').click();
               const v=[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].filter(r=>!r.hidden).map(r=>(r.dataset[k]||'').toLocaleLowerCase('tr'));
               t.querySelector('button').click(); const v2=[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].filter(r=>!r.hidden).map(r=>(r.dataset[k]||'').toLocaleLowerCase('tr'));
               return [k,t.getAttribute('aria-sort'),v.slice(0,3),v2.slice(0,3)]}}""")
            if k[1]!="descending": S(f"{w} {s}#{i}: sıralama yönü {k}")
            else: say["sirala"]+=1
        # arama
        ilk=await pg.evaluate(f"()=>{{const r=[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].find(r=>r.dataset.durum!=='cop'); return r? r.dataset.baslik:''}}")
        if ilk:
            q=ilk.split()[0][:5]
            await pg.evaluate(f"()=>{{const a={L}.querySelector('[data-liste-ara]'); a.value={json.dumps(q)}; a.dispatchEvent(new Event('input',{{bubbles:true}}));}}")
            g=await pg.evaluate(gor)
            if g<1: S(f"{w} {s}#{i}: arama '{q}' sonuç yok")
            else: say["ara"]+=1
            await pg.evaluate(f"()=>{{const a={L}.querySelector('[data-liste-ara]'); a.value=''; a.dispatchEvent(new Event('input',{{bubbles:true}}));}}")
        # süzgeç: ilk kb-secim'in dolu seçeneği
        sz=await pg.evaluate(f"""()=>{{const s={L}.querySelector('.kb-secim[data-suz]'); if(!s) return null; const o=[...s.querySelectorAll('button[data-deger]')].find(b=>b.dataset.deger && b.querySelector('.ks-alt') && b.querySelector('.ks-alt').textContent!=='0') || [...s.querySelectorAll('button[data-deger]')].find(b=>b.dataset.deger);
           const k=s.dataset.suz; o.click(); const gr=[...{L}.querySelectorAll('tbody[data-satirlar] tr[data-satir]')].filter(r=>r._kbGecti); const ok=gr.every(r=>(r.dataset[k]||'')===o.dataset.deger); return [k,o.dataset.deger,gr.length,ok];}}""")
        if sz:
            if not sz[3]: S(f"{w} {s}#{i}: süzgeç {sz}")
            else: say["suz"]+=1
            await pg.evaluate(f"()=>{{const b={L}.querySelector('.filter-bar [data-suz-temizle]'); if(b) b.click();}}")
        # dışa aktarım: referanstaki gibi başlıktaki "Dışa Aktar" → çekmece → kapsam + biçim → Başlat
        on=await pg.evaluate(f"()=>{{const l={L}; return l.id && l.id.endsWith('Liste') ? l.id.slice(0,-5) : null}}")
        if on and await pg.query_selector(f'[data-tanim="{on}Disa"]'):
            for bic in ("csv","json"):
                await pg.click(f'[data-tanim="{on}Disa"]'); await pg.wait_for_timeout(250)
                ac=await pg.evaluate(f"()=>{{const b=document.querySelector('[data-disa-baslat=\"{on}\"]'); return !!(b && b.offsetParent)}}")
                if not ac: S(f"{w} {s}#{i}: dışa aktarım çekmecesi açılmadı"); break
                await pg.evaluate(f"()=>{{document.querySelectorAll('input[name=\"{on}DisaBicim\"]').forEach(x=>{{if(x.value==='{bic}' && x.offsetParent) x.click()}})}}")
                await pg.click(f'[data-disa-baslat="{on}"]:visible'); await pg.wait_for_timeout(200)
                r=await pg.evaluate(f"()=>{{const d={L}._kbSonDisa; if(!d) return null; try{{return d.tur==='json'? JSON.parse(d.icerik).length : d.icerik.split('\\r\\n').length-1}}catch(x){{return -1}}}}")
                if not r or r<1: S(f"{w} {s}#{i}: {bic} dışa aktarım {r}")
                elif bic=="csv": say["disa"]+=1
        elif on: S(f"{w} {s}#{i}: başlıkta Dışa Aktar yok ({on})")
        # toplu seçim
        r=await pg.evaluate(f"()=>{{const h={L}.querySelector('[data-hepsini-sec]'); if(!h) return null; h.click(); const t={L}.querySelector('.kb-toplu'); const v=t && !t.hidden; const m=t && t.querySelector('[data-secili-say]').textContent; h.click(); return [v,m]}}")
        if r and not r[0]: S(f"{w} {s}#{i}: toplu çubuk açılmadı {r}")
        elif r: say["toplu"]+=1
    # kategori çekmecesi
    if await pg.evaluate("!!document.querySelector('[data-tanim]:not([data-tanim$=Disa])')"):
        await pg.click('[data-tanim]:not([data-tanim$=Disa])'); await pg.wait_for_timeout(350)
        r=await pg.evaluate("()=>{const k=document.querySelector('.kb-cekmece.open, .kb-pencere.open'); if(!k) return null; return [k.querySelectorAll('.kb-agac details').length, k.querySelectorAll('.kb-agac .kb-tutamac').length]}")
        if not r or r[0]<1: S(f"{w} {s}: kategori çekmecesi {r}")
        else:
            await pg.evaluate("()=>document.querySelector('.kb-cekmece.open .ka-btn[data-sablon-ac][data-deger-ad]:not([data-deger-ad=\"\"])').click()"); await pg.wait_for_timeout(300)
            f=await pg.evaluate("()=>{const k=document.querySelector('.kb-cekmece.open'); const a=k&&k.querySelector('[data-alan=ad]'); return a? a.value : null}")
            if not f: S(f"{w} {s}: kategori düzenle formu dolmadı")
            else: say["kategori"]+=1
            await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)
async def kabuk_dene(pg, w):
    await pg.goto(B+"moduller/kontrol-paneli/index.html"); await pg.wait_for_timeout(300)
    if w<=1024:
        await pg.click("#pnlBurger"); await pg.wait_for_timeout(350)
        r=await pg.evaluate("()=>{const m=document.querySelector('#saMenu'); const r=m.getBoundingClientRect(); return [r.left, r.width, document.querySelector('#pnlOverlay').className]}")
        if r[0]<-2: S(f"{w}: mobil menü açılmadı {r}")
        else: say.setdefault("cekmece",0); say["cekmece"]+=1
        await pg.click("#pnlOverlay", force=True); await pg.wait_for_timeout(350)
        r=await pg.evaluate("()=>document.querySelector('#saMenu').getBoundingClientRect().right")
        if r>2: S(f"{w}: mobil menü kapanmadı {r}")
    else:
        await pg.click("#saDivider"); await pg.wait_for_timeout(350)
        r=await pg.evaluate("()=>[document.querySelector('#saMenu').getBoundingClientRect().width, document.documentElement.className]")
        if r[0]>120: S(f"{w}: menü daralmadı {r}")
        else: say.setdefault("daralt",0); say["daralt"]+=1
        await pg.click("#saDivider"); await pg.wait_for_timeout(350)
    # bildirim zili
    await pg.click("button.pnl-bell[data-acilir]"); await pg.wait_for_timeout(200)
    r=await pg.evaluate("()=>[document.querySelector('#bildirimMenu').classList.contains('open'), document.querySelectorAll('#bildirimMenu .kb-bld').length]")
    if not r[0] or r[1]<3: S(f"{w}: bildirim menüsü {r}")
    else: say.setdefault("zil",0); say["zil"]+=1
    await pg.keyboard.press("Escape")
    # takvim
    await pg.goto(B+"moduller/faaliyet/index.html"); await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{const b=document.querySelector('.kb-takvim-gorunum [data-gorunum=ay]'); if(b) b.click();}"); await pg.wait_for_timeout(200)
    r=await pg.evaluate("()=>[document.querySelectorAll('.kb-takvim .kb-takvim-olay').length, document.querySelector('[data-liste]').dataset.gorunum]")
    if r[0]<1 and not (w<=640 and r[1]=='liste'): S(f"{w}: takvimde olay yok {r}")  # referans kuralı: telefonda takvim liste olur
    else: say.setdefault("takvim",0); say["takvim"]+=1
    # not ekle
    await pg.goto(B+"moduller/basvuru/mesaj.html"); await pg.wait_for_timeout(300)
    await pg.click('.sa-form-tab[data-panel="tlNot"]'); await pg.fill("#ntYeni","Test notu"); await pg.click("[data-not-ekle]"); await pg.wait_for_timeout(200)
    r=await pg.evaluate("()=>document.querySelectorAll('.kb-notlar .km-satir').length")
    if r!=3: S(f"{w}: not eklenmedi {r}")
    else: say.setdefault("not",0); say["not"]+=1
async def main():
    gen=[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else "1440,390").split(",")]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for w in gen:
            ctx=await b.new_context(viewport={"width":w,"height":900}, accept_downloads=True); pg=await ctx.new_page()
            js=[]; pg.on("pageerror", lambda e: js.append(str(e)[:200]))
            for s in LISTELER: await liste_dene(pg, s, w)
            await kabuk_dene(pg, w)
            if js: S(f"{w}: JS hataları {js[:3]}")
            await ctx.close()
        await b.close()
    print("LİSTE SAYFASI", len(LISTELER), json.dumps(say, ensure_ascii=False))
    for x in sorun: print("SORUN:", x)
    print("İŞLEV TEMİZ" if not sorun else f"{len(sorun)} sorun")
asyncio.run(main())
