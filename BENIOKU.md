# Trabzonlular Federasyonu · Yönetim Paneli (arayüz)

Referans: `dadahaber-panel-prototip` çekirdeği birebir (yazı tipi, ağırlık, satır yüksekliği, köşe, kart, tablo, düğme, form, çekmece, kategori ağacı, kabuk). Değişen yalnız tema (renk + logo): `tema/trabzonfed.css`.

## Açma
- `index.html` → giriş ekranı · `moduller/kontrol-paneli/index.html` → Kontrol Paneli
- Yerel sunucu önerilir: `python3 -m http.server 8790` (file:// altında da açılır)

## Yapı
- `cekirdek/` — kabuk, bileşen, form JS/CSS + SİSTEM ekranları
- `moduller/` — kontrol-paneli, kurumsal, dernekler, faaliyet, kultur, medya, basvuru, kariyer
- `moduller.json` — modül, rol, menü kaydı (tek kaynak) · `veri/panel.json` — personalar, rozetler, bildirimler
- `araclar/tf_uret.py` — bütün ekranları üretir, ardından `menu_yaz.py` menüyü, üst barı, `kayit.js`'i yazar ve kırık bağlantıyı denetler

## Yeniden üretme ve denetim
```
python3 -I araclar/tf_uret.py
python3 araclar/tf_denetim_test.py 1440,1024,768,390     # konsol/ağ hatası, taşma, kabuk
python3 araclar/tf_denetim_islev.py 1440,1024,768,390    # sayfalama, sayfa başına, sıralama, süzgeç, arama, CSV/JSON, toplu seçim, kategori, çekmece, zil, takvim, not
```
Tarayıcı yolu `TF_CHROME`, taban adres `TF_TABAN` ortam değişkeniyle verilir.

## Çekirdeğe TF eki (referans dilinde)
- Sayfa başına seçimi 10/25/50/100 (pager sağ sütunu; seçim hatırlanır)
- Sütun sıralama: `th[data-sirala][data-sirala-tur="metin|sayi|tarih"]`
- Dışa aktarım: `[data-disa="csv|json"]` (süzgeçten geçen bütün kayıtlar; `data-disa-secili` ile seçililer)
- Kategori ağacında sürükle/ok tuşu sıralama, aktif/pasif, not akışı (`[data-not-ekle]`)

Not: Üretici örnek veriyi sitenin kaynak betiklerinden okur (`TF_SITE_BUILD` = site `build/` klasörü, `TF_SITE_OUT` = site çıktısı). Teslim edilen HTML'ler hazırdır; yeniden üretim yalnız bu iki klasörle gerekir.
