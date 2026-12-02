/* ÜRETİLMİŞ DOSYA — elle değiştirme. Kaynak: moduller.json + veri/panel.json · araclar/menu_yaz.py */
window.PANEL = {
 "proje_adi": "Trabzonlular Federasyonu",
 "menu": {
  "katlanir": true,
  "etkin_grup_acik": true,
  "durumu_hatirla": true,
  "daraltma": "ikon"
 },
 "roller": {
  "super": {
   "ad": "Süper Admin",
   "izin_gruplari": [
    "*"
   ]
  },
  "gyy": {
   "ad": "Genel Sekreter",
   "izin_gruplari": [
    "icerik",
    "vitrin",
    "yorum",
    "rapor",
    "sosyal",
    "bulten-push"
   ]
  },
  "editor": {
   "ad": "İçerik Editörü",
   "izin_gruplari": [
    "icerik",
    "vitrin",
    "yorum",
    "ai-havuz"
   ]
  },
  "kat-ed": {
   "ad": "Dernek Sorumlusu",
   "izin_gruplari": [
    "icerik",
    "spor"
   ]
  },
  "sosyal": {
   "ad": "Başvuru Sorumlusu",
   "izin_gruplari": [
    "sosyal",
    "bulten-push"
   ]
  },
  "analist": {
   "ad": "Analist",
   "izin_gruplari": [
    "rapor"
   ]
  }
 },
 "rol_degistirici": [
  "super",
  "gyy",
  "editor",
  "kat-ed",
  "sosyal",
  "analist"
 ],
 "etkilesim": {
  "satir": "sayfa",
  "kucuk_tanim": "cekmece",
  "onay": "pencere"
 },
 "personalar": {
  "super": {
   "ad": "Selim Karaosmanoğlu",
   "bas_harf": "SK",
   "unvan": "Süper Admin",
   "eposta": "selim.karaosmanoglu@trabzonlularfederasyonu.org"
  },
  "gyy": {
   "ad": "Nur Çakıroğlu",
   "bas_harf": "NÇ",
   "unvan": "Genel Sekreter",
   "eposta": "nur.cakiroglu@trabzonlularfederasyonu.org"
  },
  "editor": {
   "ad": "Ayşe Karadeniz",
   "bas_harf": "AK",
   "unvan": "İçerik Editörü",
   "eposta": "ayse.karadeniz@trabzonlularfederasyonu.org"
  },
  "kat-ed": {
   "ad": "Fatma Uzun",
   "bas_harf": "FU",
   "unvan": "Dernek Sorumlusu",
   "eposta": "fatma.uzun@trabzonlularfederasyonu.org"
  },
  "sosyal": {
   "ad": "Zeynep Şahin",
   "bas_harf": "ZŞ",
   "unvan": "Başvuru Sorumlusu",
   "eposta": "zeynep.sahin@trabzonlularfederasyonu.org"
  },
  "analist": {
   "ad": "Elif Demirci",
   "bas_harf": "ED",
   "unvan": "Analist",
   "eposta": "elif.demirci@trabzonlularfederasyonu.org"
  }
 },
 "medya": {},
 "sayfalar": {
  "kontrol-paneli.ana": {
   "baslik": "Kontrol Paneli",
   "ikon": "fa-gauge-high",
   "modul_ad": "Kontrol Paneli",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kurumsal.sayfalar": {
   "baslik": "Kurumsal Sayfalar",
   "ikon": "fa-building-columns",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.sayfa": {
   "baslik": "Kurumsal Sayfa Düzenle",
   "ikon": "fa-building-columns",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.yonetim": {
   "baslik": "Başkanlık ve Kurullar",
   "ikon": "fa-user-tie",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.kisi": {
   "baslik": "Kurul Üyesi Düzenle",
   "ikon": "fa-user-tie",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.komisyonlar": {
   "baslik": "Komisyonlar",
   "ikon": "fa-people-roof",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.komisyon": {
   "baslik": "Komisyon Düzenle",
   "ikon": "fa-people-roof",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.kollar": {
   "baslik": "Kadın ve Gençlik Kolları",
   "ikon": "fa-people-group",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.aile": {
   "baslik": "Federasyon Ailesi",
   "ikon": "fa-handshake",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.belgeler": {
   "baslik": "Şeffaflık ve Belgeler",
   "ikon": "fa-file-shield",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.temsilcilikler": {
   "baslik": "Temsilcilikler",
   "ikon": "fa-map-location-dot",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kurumsal.kayit": {
   "baslik": "Kayıt Düzenle",
   "ikon": "fa-pen-to-square",
   "modul_ad": "Federasyon ve Kurumsal Yapı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "dernekler.liste": {
   "baslik": "Dernekler",
   "ikon": "fa-landmark-flag",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed"
   ]
  },
  "dernekler.duzenle": {
   "baslik": "Dernek Düzenle",
   "ikon": "fa-landmark-flag",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed"
   ]
  },
  "dernekler.ilceler": {
   "baslik": "18 İlçe",
   "ikon": "fa-map",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed"
   ]
  },
  "dernekler.ilce": {
   "baslik": "İlçe Düzenle",
   "ikon": "fa-map",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed"
   ]
  },
  "dernekler.uyeler": {
   "baslik": "Dernek Üyeleri",
   "ikon": "fa-address-book",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed",
    "analist"
   ]
  },
  "dernekler.istatistik": {
   "baslik": "Dernek İstatistikleri",
   "ikon": "fa-chart-column",
   "modul_ad": "Bağlı Dernekler ve 18 İlçe",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "kat-ed",
    "analist"
   ]
  },
  "faaliyet.etkinlikler": {
   "baslik": "Etkinlikler ve Takvim",
   "ikon": "fa-calendar-days",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.etkinlik": {
   "baslik": "Etkinlik Düzenle",
   "ikon": "fa-calendar-days",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.duyurular": {
   "baslik": "Duyurular",
   "ikon": "fa-bullhorn",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.haberler": {
   "baslik": "Haberler ve Gündem",
   "ikon": "fa-newspaper",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.icerik": {
   "baslik": "Haber ve Duyuru Düzenle",
   "ikon": "fa-pen-to-square",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.projeler": {
   "baslik": "Projeler ve Kampanyalar",
   "ikon": "fa-hand-holding-heart",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.dayanisma": {
   "baslik": "Taziye ve Mutlu Günler",
   "ikon": "fa-dove",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "faaliyet.vitrin": {
   "baslik": "Ana Sayfa Vitrini",
   "ikon": "fa-table-cells-large",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "faaliyet.kayit": {
   "baslik": "Kayıt Düzenle",
   "ikon": "fa-pen-to-square",
   "modul_ad": "Etkinlik, Program, Gündem ve Duyuru",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed"
   ]
  },
  "kultur.yaylalar": {
   "baslik": "Yaylalar",
   "ikon": "fa-mountain-sun",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kultur.miras": {
   "baslik": "Kültürel Miras ve Tarih",
   "ikon": "fa-monument",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kultur.mutfak": {
   "baslik": "Trabzon Mutfağı",
   "ikon": "fa-utensils",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kultur.buyuklerimiz": {
   "baslik": "Büyüklerimiz",
   "ikon": "fa-user-clock",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kultur.sozluk": {
   "baslik": "Trabzon Ağzı Sözlüğü",
   "ikon": "fa-book-open",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "kultur.kayit": {
   "baslik": "Kültür Kaydı Düzenle",
   "ikon": "fa-pen-to-square",
   "modul_ad": "Kültür, Yayla, Tarih ve Gastronomi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "medya.galeri": {
   "baslik": "Foto, Video ve Belge",
   "ikon": "fa-photo-film",
   "modul_ad": "Medya, Galeri ve Arşiv",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "medya.duzenle": {
   "baslik": "Medya Düzenle",
   "ikon": "fa-photo-film",
   "modul_ad": "Medya, Galeri ve Arşiv",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "medya.basin": {
   "baslik": "Basın Odası",
   "ikon": "fa-id-badge",
   "modul_ad": "Medya, Galeri ve Arşiv",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "medya.trabzonspor": {
   "baslik": "Trabzonspor Haberleri",
   "ikon": "fa-futbol",
   "modul_ad": "Medya, Galeri ve Arşiv",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor"
   ]
  },
  "basvuru.mesajlar": {
   "baslik": "Gelen Mesajlar",
   "ikon": "fa-envelope",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "sosyal"
   ]
  },
  "basvuru.mesaj": {
   "baslik": "Mesaj Ayrıntısı",
   "ikon": "fa-envelope",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "sosyal"
   ]
  },
  "basvuru.basvurular": {
   "baslik": "Başvurular ve Talepler",
   "ikon": "fa-file-signature",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "sosyal"
   ]
  },
  "basvuru.basvuru": {
   "baslik": "Başvuru Ayrıntısı",
   "ikon": "fa-file-signature",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "sosyal"
   ]
  },
  "basvuru.bulten": {
   "baslik": "E-Bülten Aboneleri",
   "ikon": "fa-envelope-open-text",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "sosyal"
   ]
  },
  "basvuru.formlar": {
   "baslik": "Site Formları",
   "ikon": "fa-rectangle-list",
   "modul_ad": "İletişim, Başvuru, Üyelik ve Talep",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kariyer.ilanlar": {
   "baslik": "İş ve Staj İlanları",
   "ikon": "fa-briefcase",
   "modul_ad": "Kariyer, Ürünler ve TF Kart",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "sosyal"
   ]
  },
  "kariyer.profesyoneller": {
   "baslik": "Profesyoneller Rehberi",
   "ikon": "fa-user-graduate",
   "modul_ad": "Kariyer, Ürünler ve TF Kart",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "sosyal"
   ]
  },
  "kariyer.urunler": {
   "baslik": "Memleket Ürünleri",
   "ikon": "fa-basket-shopping",
   "modul_ad": "Kariyer, Ürünler ve TF Kart",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "sosyal"
   ]
  },
  "kariyer.tfkart": {
   "baslik": "TF Kart İşletmeleri",
   "ikon": "fa-id-card",
   "modul_ad": "Kariyer, Ürünler ve TF Kart",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "sosyal"
   ]
  },
  "kariyer.kayit": {
   "baslik": "Kariyer Kaydı Düzenle",
   "ikon": "fa-pen-to-square",
   "modul_ad": "Kariyer, Ürünler ve TF Kart",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "sosyal"
   ]
  },
  "kullanicilar.liste": {
   "baslik": "Kullanıcılar",
   "ikon": "fa-users",
   "modul_ad": "Kullanıcılar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kullanicilar.uye": {
   "baslik": "Ekip Üyesi",
   "ikon": "fa-user",
   "modul_ad": "Kullanıcılar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kullanicilar.davet": {
   "baslik": "Ekip Üyesi Davet Et",
   "ikon": "fa-user-plus",
   "modul_ad": "Kullanıcılar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kullanicilar.okurlar": {
   "baslik": "Site Üyeleri",
   "ikon": "fa-user-group",
   "modul_ad": "Kullanıcılar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kullanicilar.okur": {
   "baslik": "Site Üyesi",
   "ikon": "fa-user",
   "modul_ad": "Kullanıcılar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.roller": {
   "baslik": "Roller ve Yetki",
   "ikon": "fa-user-shield",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.rol": {
   "baslik": "Rol Düzenle",
   "ikon": "fa-user-shield",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.izin-gruplari": {
   "baslik": "İzin Grupları",
   "ikon": "fa-layer-group",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.izin-grubu": {
   "baslik": "İzin Grubu Düzenle",
   "ikon": "fa-layer-group",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.oturumlar": {
   "baslik": "Aktif Oturumlar",
   "ikon": "fa-laptop",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.bildirimler": {
   "baslik": "Bildirimler",
   "ikon": "fa-bell",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.guvenlik": {
   "baslik": "Güvenlik Politikası",
   "ikon": "fa-shield-halved",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.profil": {
   "baslik": "Profilim",
   "ikon": "fa-user",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.giris": {
   "baslik": "Giriş",
   "ikon": "fa-right-to-bracket",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.dogrulama": {
   "baslik": "İki Adımlı Doğrulama",
   "ikon": "fa-shield",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.sifremi-unuttum": {
   "baslik": "Şifremi Unuttum",
   "ikon": "fa-key",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.yeni-sifre": {
   "baslik": "Yeni Şifre",
   "ikon": "fa-key",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.davet-kabul": {
   "baslik": "Davet ve E-posta Onayı",
   "ikon": "fa-envelope-circle-check",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.dogrulama-kurulum": {
   "baslik": "2FA Kurulumu",
   "ikon": "fa-shield",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.davet-eposta": {
   "baslik": "Davet E-postası Önizlemesi",
   "ikon": "fa-envelope",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "kimlik-yetki.baglanti-gecersiz": {
   "baslik": "Bağlantı Geçersiz",
   "ikon": "fa-link-slash",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.yetki-yok": {
   "baslik": "Yetki Yok (403)",
   "ikon": "fa-ban",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "kimlik-yetki.bulunamadi": {
   "baslik": "Sayfa Bulunamadı (404)",
   "ikon": "fa-circle-question",
   "modul_ad": "Kimlik ve Yetki",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "site-ayarlari.ayarlar": {
   "baslik": "Site Ayarları",
   "ikon": "fa-sliders",
   "modul_ad": "Site Ayarları",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "entegrasyonlar.liste": {
   "baslik": "Entegrasyonlar",
   "ikon": "fa-plug",
   "modul_ad": "Entegrasyonlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super"
   ]
  },
  "entegrasyonlar.ayar": {
   "baslik": "Entegrasyon Ayarı",
   "ikon": "fa-gear",
   "modul_ad": "Entegrasyonlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super"
   ]
  },
  "entegrasyonlar.api": {
   "baslik": "API Anahtarları",
   "ikon": "fa-key",
   "modul_ad": "Entegrasyonlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super"
   ]
  },
  "yasal-metinler.liste": {
   "baslik": "Yasal Metinler",
   "ikon": "fa-file-contract",
   "modul_ad": "Yasal Metinler",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "yasal-metinler.duzenle": {
   "baslik": "Yasal Metin Düzenle",
   "ikon": "fa-file-pen",
   "modul_ad": "Yasal Metinler",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "yasal-metinler.surumler": {
   "baslik": "Sürüm Geçmişi",
   "ikon": "fa-clock-rotate-left",
   "modul_ad": "Yasal Metinler",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "yasal-metinler.onaylar": {
   "baslik": "Onay Kayıtları",
   "ikon": "fa-list-check",
   "modul_ad": "Yasal Metinler",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "sayfalar.liste": {
   "baslik": "Sayfalar",
   "ikon": "fa-file-lines",
   "modul_ad": "Sayfalar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "sayfalar.duzenle": {
   "baslik": "Sayfa Düzenle",
   "ikon": "fa-file-pen",
   "modul_ad": "Sayfalar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "sayfalar.eslesme": {
   "baslik": "Site ve Panel Eşlemesi",
   "ikon": "fa-diagram-project",
   "modul_ad": "Sayfalar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy"
   ]
  },
  "raporlar.liste": {
   "baslik": "Sistem Raporu",
   "ikon": "fa-chart-pie",
   "modul_ad": "Raporlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "raporlar.site": {
   "baslik": "Site İstatistikleri",
   "ikon": "fa-chart-line",
   "modul_ad": "Raporlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "analist"
   ]
  },
  "raporlar.disa-aktarim": {
   "baslik": "Dışa Aktarımlar",
   "ikon": "fa-file-export",
   "modul_ad": "Raporlar",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "editor",
    "kat-ed",
    "sosyal",
    "analist"
   ]
  },
  "denetim-izi.liste": {
   "baslik": "Denetim İzi",
   "ikon": "fa-clipboard-list",
   "modul_ad": "Denetim İzi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "analist"
   ]
  },
  "denetim-izi.loglar": {
   "baslik": "Sistem Logları",
   "ikon": "fa-terminal",
   "modul_ad": "Denetim İzi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "analist"
   ]
  },
  "denetim-izi.kayit": {
   "baslik": "Denetim Kaydı",
   "ikon": "fa-file-lines",
   "modul_ad": "Denetim İzi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "analist"
   ]
  },
  "denetim-izi.log": {
   "baslik": "Log Kaydı",
   "ikon": "fa-terminal",
   "modul_ad": "Denetim İzi",
   "hazir": true,
   "acik": true,
   "roller": [
    "super",
    "gyy",
    "analist"
   ]
  },
  "sistem-sagligi.ana": {
   "baslik": "Sistem Sağlığı",
   "ikon": "fa-heart-pulse",
   "modul_ad": "Sistem Sağlığı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super"
   ]
  },
  "sistem-sagligi.onbellek": {
   "baslik": "Önbellek ve Rutin Temizlik",
   "ikon": "fa-broom",
   "modul_ad": "Sistem Sağlığı",
   "hazir": true,
   "acik": true,
   "roller": [
    "super"
   ]
  }
 },
 "oturum_sayfalari": {
  "oturum.cikis": "Çıkış ve giriş ekranı",
  "oturum.profil": "Profilim",
  "oturum.oturumlar": "Aktif oturumlar",
  "oturum.bildirimler": "Bildirimler"
 },
 "gorsel_alanlari": {
  "kurumsal": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   },
   "portre": {
    "web": {
     "kart": {
      "oran": "4:5",
      "px": [
       320,
       400
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "4:5",
      "px": [
       280,
       350
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "dernekler": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   },
   "logo": {
    "web": {
     "kart": {
      "oran": "1:1",
      "px": [
       160,
       160
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "1:1",
      "px": [
       96,
       96
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "faaliyet": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "kultur": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "medya": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "kariyer": {
   "kapak": {
    "web": {
     "kart": {
      "oran": "16:10",
      "px": [
       400,
       250
      ]
     },
     "detay": {
      "oran": "2.4:1",
      "px": [
       1384,
       576
      ]
     }
    },
    "mobil": {
     "kart": {
      "oran": "16:10",
      "px": [
       358,
       224
      ]
     }
    },
    "mobil_webden_kirpilir": true
   }
  },
  "kimlik-yetki": {
   "profil": {
    "web": {
     "kart": {
      "oran": "1:1",
      "px": [
       256,
       256
      ]
     }
    }
   }
  }
 },
 "sosyal_platformlar": [],
 "sosyal_oranlar": [],
 "sosyal_oneriler": {},
 "sosyal_baglantilar": [
  {
   "id": "facebook",
   "ad": "Facebook",
   "ikon": "fa-brands fa-facebook",
   "onek": "facebook.com/",
   "acik": true
  },
  {
   "id": "instagram",
   "ad": "Instagram",
   "ikon": "fa-brands fa-instagram",
   "onek": "instagram.com/",
   "acik": true
  },
  {
   "id": "youtube",
   "ad": "YouTube",
   "ikon": "fa-brands fa-youtube",
   "onek": "youtube.com/@",
   "acik": true
  },
  {
   "id": "x",
   "ad": "X",
   "ikon": "fa-brands fa-x-twitter",
   "onek": "x.com/",
   "acik": true
  },
  {
   "id": "linkedin",
   "ad": "LinkedIn",
   "ikon": "fa-brands fa-linkedin",
   "onek": "linkedin.com/company/",
   "acik": true
  }
 ],
 "zorunlu": {
  "kurumsal.sayfa": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "metin"
   ],
   "sistem": [
    "adres"
   ]
  },
  "kurumsal.kisi": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad",
    "gorev",
    "kurul"
   ],
   "sistem": []
  },
  "kurumsal.komisyon": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "metin"
   ],
   "sistem": []
  },
  "kurumsal.kayit": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik"
   ],
   "sistem": []
  },
  "kurumsal.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "dernekler.dernek": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "ilce",
    "tur",
    "eposta"
   ],
   "sistem": []
  },
  "dernekler.ilce": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "metin"
   ],
   "sistem": []
  },
  "dernekler.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "faaliyet.etkinlik": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "tarih",
    "yer",
    "kategori"
   ],
   "sistem": []
  },
  "faaliyet.icerik": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "spot",
    "metin",
    "kapak"
   ],
   "sistem": []
  },
  "faaliyet.kayit": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik"
   ],
   "sistem": []
  },
  "faaliyet.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "kultur.kayit": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "metin"
   ],
   "sistem": []
  },
  "kultur.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "medya.medya": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "tur",
    "kapak"
   ],
   "sistem": []
  },
  "medya.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "basvuru.yanit": {
   "taslak": [],
   "yayin": [
    "yanit"
   ],
   "sistem": []
  },
  "basvuru.not": {
   "taslak": [],
   "yayin": [
    "not"
   ],
   "sistem": []
  },
  "kariyer.kayit": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "kategori"
   ],
   "sistem": []
  },
  "kariyer.kategori": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "kullanicilar.okur-durum": {
   "taslak": [],
   "yayin": [
    "gerekce"
   ],
   "sistem": []
  },
  "kullanicilar.okur": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": []
  },
  "kullanicilar.uye-durum": {
   "taslak": [],
   "yayin": [
    "gerekce"
   ],
   "sistem": []
  },
  "kullanicilar.uye": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad",
    "eposta"
   ],
   "sistem": []
  },
  "kullanicilar.davet": {
   "taslak": [],
   "yayin": [
    "ad",
    "eposta",
    "rol"
   ],
   "sistem": []
  },
  "kimlik-yetki.davet-kabul": {
   "taslak": [],
   "yayin": [
    "sifre",
    "sifre-tekrar",
    "kurallar"
   ],
   "sistem": []
  },
  "kimlik-yetki.yeni-sifre": {
   "taslak": [],
   "yayin": [
    "sifre",
    "sifre-tekrar"
   ],
   "sistem": []
  },
  "kimlik-yetki.sifremi-unuttum": {
   "taslak": [],
   "yayin": [
    "eposta"
   ],
   "sistem": []
  },
  "kimlik-yetki.giris": {
   "taslak": [],
   "yayin": [
    "eposta",
    "sifre"
   ],
   "sistem": []
  },
  "kimlik-yetki.profil": {
   "taslak": [],
   "yayin": [
    "ad",
    "eposta"
   ],
   "sistem": []
  },
  "kimlik-yetki.izin-grubu": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad"
   ],
   "sistem": [
    "kod"
   ]
  },
  "kimlik-yetki.rol": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad",
    "seviye"
   ],
   "sistem": []
  },
  "site-ayarlari.site": {
   "taslak": [],
   "yayin": [
    "site-adi",
    "eposta"
   ]
  },
  "entegrasyonlar.anahtar": {
   "taslak": [],
   "yayin": [
    "ad",
    "kapsam"
   ],
   "sistem": [
    "gecerlilik",
    "deger"
   ]
  },
  "entegrasyonlar.ayar": {
   "taslak": [],
   "yayin": [
    "ad",
    "adres"
   ],
   "sistem": [
    "api-anahtari",
    "imza-sirri",
    "siklik",
    "zaman-asimi",
    "deneme",
    "onbellek"
   ]
  },
  "yasal-metinler.metin": {
   "taslak": [
    "ad"
   ],
   "yayin": [
    "ad",
    "metin"
   ],
   "sistem": [
    "surum",
    "yururluk",
    "adres",
    "seo-baslik",
    "seo-aciklama"
   ]
  },
  "sayfalar.sayfa": {
   "taslak": [
    "baslik"
   ],
   "yayin": [
    "baslik",
    "metin"
   ],
   "sistem": [
    "adres",
    "seo-baslik",
    "seo-aciklama"
   ]
  },
  "raporlar.disa-aktarim": {
   "taslak": [],
   "yayin": [
    "alanlar"
   ],
   "sistem": [
    "rapor",
    "bicim",
    "aralik"
   ]
  }
 }
};
