#!/usr/bin/env python3
"""Generator situs statis Moegi Trip (moegitrip.web.id).

Redesain 15 Desember 2026 sesuai prompt Fredy: travel agency modern,
hijau dominan + putih, mobile-first, card paket, CTA WhatsApp di semua
halaman, SEO per halaman. Isi HANYA dari fakta tercatat; data yang belum
ada (kapasitas, jenis kendaraan, DP/pembatalan/overtime, testimoni, foto
kendaraan) tampil sebagai placeholder yang mudah diedit admin — cari
tanda "PLACEHOLDER ADMIN" di file ini untuk mengisinya nanti.

Jalankan: python3 build_site.py
"""
import os, json
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://moegitrip.web.id"
WA_NUM = "6287730000373"
WA = f"https://wa.me/{WA_NUM}"
IG = "https://www.instagram.com/tourandtravelguidecirebon"
IG_HANDLE = "@tourandtravelguidecirebon"
# Aplikasi pemesanan open trip (form data diri, denah kursi, DP, unggah
# bukti pembayaran, kirim ke WhatsApp). Ditautkan dari halaman /open-trip/
# lewat kartu CTA (iframe ke muse.ai diblokir ERR_BLOCKED_BY_RESPONSE).
OPEN_TRIP_FORM_URL = ("https://muse.ai/s/aplikasi-pemesanan-open-trip-"
                      "xwxp6xlxgfxzoxlpa/iILu6FuCxhLVN2lgL7WfIsqkQOJ8hFJ9jsG2r-hA-Ys")


def wa_msg(paket=""):
    """Pesan WhatsApp otomatis persis format prompt Fredy."""
    text = (
        "Halo Moegi Trip, saya ingin konsultasi dan booking perjalanan.\n\n"
        "Nama:\n"
        f"Paket wisata: {paket}\n"
        "Tanggal perjalanan:\n"
        "Jumlah peserta:\n"
        "Lokasi penjemputan:\n"
        "Destinasi yang diinginkan:\n\n"
        "Mohon informasi lebih lanjut. Terima kasih."
    )
    return WA + "?text=" + quote(text)


NAV = [
    ("Beranda", "/"),
    ("Layanan & Tarif", "/layanan/"),
    ("Open Trip", "/open-trip/"),
    ("Destinasi", "/destinasi/"),
    ("Rute & Itinerary", "/rute/"),
    ("Galeri", "/galeri/"),
    ("Cara Booking", "/cara-booking/"),
    ("FAQ", "/faq/"),
    ("Kontak", "/kontak/"),
]

CSS = """
:root{
 --green:#0b6b43;--green-dark:#07402a;--green-deep:#052e1e;--mint:#e7f4ec;
 --lime:#9bd84f;--sun:#f5a623;--ink:#16241c;--mut:#5c6f63;--line:#dce9df;
 --bg:#fbfdfb;--card:#fff;--radius:20px;--shadow:0 10px 34px rgba(7,64,42,.10);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:"Segoe UI",system-ui,-apple-system,Roboto,Helvetica,Arial,sans-serif;
 color:var(--ink);background:var(--bg);line-height:1.65;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:var(--green)}
h1,h2,h3{line-height:1.18;color:var(--green-deep);margin:0 0 .5em}
h2{font-size:clamp(26px,4.4vw,38px);letter-spacing:-.02em}
h3{font-size:20px}
p{margin:0 0 1em}
.wrap{max-width:1180px;margin:auto;padding:0 20px}
section{padding:64px 0}
section.alt{background:var(--mint)}
.eyebrow{display:inline-block;background:var(--mint);color:var(--green-dark);font-weight:800;
 font-size:13px;letter-spacing:.08em;text-transform:uppercase;padding:6px 14px;border-radius:999px;margin-bottom:14px}
.alt .eyebrow{background:#fff}
.lead{font-size:18px;color:var(--mut);max-width:760px}
.center{text-align:center}.center .lead{margin-left:auto;margin-right:auto}

/* Header */
header{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);
 border-bottom:1px solid var(--line)}
.bar{max-width:1180px;margin:auto;display:flex;align-items:center;gap:16px;padding:12px 20px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:900;font-size:23px;
 color:var(--green-deep);letter-spacing:.02em}
.logo .mark{width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,var(--green),var(--lime));
 display:grid;place-items:center;color:#fff;font-size:19px}
.logo span{color:var(--green)}
nav{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}
nav a{color:var(--ink);text-decoration:none;font-size:15px;font-weight:600;padding:8px 11px;border-radius:999px}
nav a:hover{background:var(--mint);color:var(--green-dark)}
nav a[aria-current="page"]{background:var(--green);color:#fff}
.btn{display:inline-block;background:var(--green);color:#fff!important;padding:14px 26px;border-radius:999px;
 font-weight:800;text-decoration:none;border:2px solid var(--green);transition:transform .15s,box-shadow .15s}
.btn:hover{transform:translateY(-2px);box-shadow:var(--shadow)}
.btn.wa{background:#1faa55;border-color:#1faa55}
.btn.ghost{background:transparent;color:var(--green-dark)!important}
.btn.light{background:#fff;color:var(--green-deep)!important;border-color:#fff}
.btn.small{padding:10px 20px;font-size:15px}
.bar .btn{padding:10px 20px;font-size:15px}

/* Hero */
.hero{position:relative;color:#fff;padding:110px 0 96px;
 background:linear-gradient(100deg,rgba(5,46,30,.93) 34%,rgba(5,46,30,.45) 72%,rgba(5,46,30,.25)),
 url('/assets/img/hero-kuningan.webp') center/cover}
.hero h1{color:#fff;font-size:clamp(34px,6.2vw,62px);letter-spacing:-.02em;max-width:820px}
.hero .sub{font-size:clamp(17px,2.6vw,22px);max-width:640px;color:#e6f5ea}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.hero .chips{display:flex;gap:10px;flex-wrap:wrap;margin-top:34px}
.chip{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);color:#fff;
 padding:8px 16px;border-radius:999px;font-size:14px;font-weight:700}
.page-hero{color:#fff;padding:72px 0 60px;
 background:linear-gradient(100deg,rgba(5,46,30,.94),rgba(11,107,67,.72)),
 url('/assets/img/hero-kuningan.webp') center/cover}
.page-hero h1{color:#fff;font-size:clamp(30px,5vw,48px);letter-spacing:-.02em;max-width:820px}
.page-hero p{color:#e6f5ea;font-size:18px;max-width:720px}
.crumbs{font-size:14px;color:#cdeeda;margin-bottom:14px}
.crumbs a{color:#fff}

/* Cards & grids */
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:22px;margin-top:34px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;
 box-shadow:0 4px 20px rgba(7,64,42,.06);display:flex;flex-direction:column}
.card .body{padding:24px;display:flex;flex-direction:column;gap:6px;flex:1}
.card img.ph{width:100%;height:205px;object-fit:cover}
.card .foot{margin-top:auto;padding-top:14px}
.icon{width:52px;height:52px;border-radius:16px;background:var(--mint);display:grid;place-items:center;
 font-size:25px;margin-bottom:8px}
.tag{display:inline-block;background:var(--mint);color:var(--green-dark);padding:3px 12px;border-radius:999px;
 font-size:13px;font-weight:800}
.price{font-size:30px;font-weight:900;color:var(--green);line-height:1.1}
.price small{font-size:14px;font-weight:700;color:var(--mut)}
.dest-visual{height:205px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;
 text-align:center;padding:20px;color:#fff;
 background:radial-gradient(circle at 85% 15%,rgba(155,216,79,.55),transparent 45%),
 linear-gradient(135deg,var(--green-deep),var(--green) 65%,#128a57)}
.dest-visual span{font-size:40px;line-height:1}
.dest-visual strong{font-size:24px;line-height:1.25}
.dest-visual small{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#cdeeda}
.credit{display:block;font-size:11px;color:#93a89a;margin-top:3px;padding:0 4px}
.credit a{color:#93a89a}
figure{margin:0}
figcaption{color:var(--mut);font-size:14px;padding:10px 4px}
ul.tick{list-style:none;padding:0;margin:0 0 1em}
ul.tick li{padding-left:28px;position:relative;margin-bottom:8px}
ul.tick li::before{content:"✓";position:absolute;left:0;color:var(--green);font-weight:900}
.spec{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:18px 0}
.spec div{background:var(--mint);border-radius:14px;padding:14px 18px}
.spec dt{font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
.spec dd{margin:2px 0 0;font-weight:700}
.placeholder{border:2px dashed #b9d3c0;background:#f4faf5;border-radius:14px;padding:16px 20px;color:var(--mut)}
.note{font-size:14px;color:var(--mut)}

/* Itinerary */
.itin{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:30px 28px;box-shadow:0 4px 20px rgba(7,64,42,.06)}
.itin h3{margin-bottom:6px}
.itin .note{margin-bottom:4px;line-height:1.7}
.timeline{list-style:none;padding:0;margin:20px 0 0;position:relative}
.timeline::before{content:"";position:absolute;left:64px;top:8px;bottom:8px;width:2px;background:var(--line)}
.timeline li{display:flex;gap:18px;padding:12px 0;position:relative}
.timeline .t{flex:0 0 52px;font-weight:900;color:var(--green);text-align:right;letter-spacing:.02em}
.timeline .dot{flex:0 0 14px;width:14px;height:14px;border-radius:50%;background:var(--lime);
 border:3px solid var(--green);margin-top:5px;z-index:1}
.timeline .what{line-height:1.7;color:var(--mut)}
.timeline .what strong{display:block;color:var(--green-deep);margin-bottom:3px;line-height:1.4}
.rute-copy p{line-height:1.85;margin-bottom:1.15em}
.rute-copy h2{margin-top:0;margin-bottom:.55em}
.rute-copy h2 + p{margin-top:0}

/* Steps */
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:22px;margin-top:34px;counter-reset:step}
.step{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:26px;position:relative}
.step .no{width:44px;height:44px;border-radius:50%;background:var(--green);color:#fff;font-weight:900;
 display:grid;place-items:center;font-size:19px;margin-bottom:14px}

/* FAQ / details */
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 24px;margin:12px 0}
summary{font-weight:800;cursor:pointer;color:var(--green-deep);font-size:17px}
details p{margin-top:10px;color:var(--mut)}

/* Gallery filter */
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:28px 0 6px}
.filters button{border:2px solid var(--green);background:#fff;color:var(--green-dark);font-weight:800;
 padding:9px 20px;border-radius:999px;cursor:pointer;font-size:15px;font-family:inherit}
.filters button.active{background:var(--green);color:#fff}
.gal-item.hide{display:none}
.gal-item img{width:100%;height:250px;object-fit:cover;border-radius:16px}

/* CTA band */
.cta-band{background:linear-gradient(120deg,var(--green-deep),var(--green));color:#fff;text-align:center}
.cta-band h2{color:#fff}
.cta-band p{color:#dff2e4;font-size:18px}

/* Form */
form.consult{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:28px;box-shadow:var(--shadow)}
form.consult label{display:block;font-weight:800;margin:16px 0 6px;color:var(--green-deep)}
form.consult input,form.consult select,form.consult textarea{width:100%;padding:13px 16px;border:1.5px solid var(--line);
 border-radius:12px;font:inherit;background:#fbfdfb}
form.consult input:focus,form.consult select:focus,form.consult textarea:focus{outline:2px solid var(--lime);border-color:var(--green)}

/* Article */
.article{max-width:800px;margin:auto}
.article img{border-radius:18px;width:100%}
.article h2{margin-top:1.4em}

/* Footer & floating WA */
footer{background:var(--green-deep);color:#d7ecdd;padding:56px 0 34px}
footer a{color:#fff}
.foot-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:30px}
footer h3{color:#fff}
.float-wa{position:fixed;right:18px;bottom:18px;z-index:60;background:#1faa55;color:#fff!important;
 padding:14px 22px;border-radius:999px;font-weight:900;text-decoration:none;box-shadow:0 10px 28px rgba(0,0,0,.28)}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
/* Kartu CTA pemesanan open trip */
.booking-cta{background:linear-gradient(135deg,var(--green-dark),var(--green));
 color:#fff;border-radius:var(--radius);box-shadow:var(--shadow);
 padding:38px 32px;margin-top:30px}
.booking-cta h3{color:#fff;font-size:25px;margin-bottom:6px}
.booking-steps{margin:18px 0 28px;padding-left:24px}
.booking-steps li{margin-bottom:12px}
.booking-cta .btn{font-size:18px;padding:16px 36px}
.booking-cta .note{color:#d7ecdd;margin:18px 0 0}
@media (max-width:640px){
 section{padding:46px 0}.hero{padding:74px 0 64px}
 nav{order:3;width:100%;margin-left:0}
 nav a{padding:7px 9px;font-size:14px}
 .timeline::before{left:60px}
 .float-wa{right:12px;bottom:12px;padding:12px 18px}
}
"""

JS = """
document.addEventListener('DOMContentLoaded',function(){
  // Animasi ringan saat elemen masuk layar
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}
    });},{threshold:.12});
    els.forEach(function(el){io.observe(el);});
  }else{els.forEach(function(el){el.classList.add('in');});}

  // Filter galeri
  var btns=document.querySelectorAll('.filters button');
  btns.forEach(function(b){b.addEventListener('click',function(){
    btns.forEach(function(x){x.classList.remove('active');});
    b.classList.add('active');
    var f=b.getAttribute('data-filter');
    document.querySelectorAll('.gal-item').forEach(function(it){
      it.classList.toggle('hide', f!=='semua' && it.getAttribute('data-cat')!==f);
    });
  });});

  // Formulir konsultasi -> WhatsApp (tanpa backend)
  var form=document.getElementById('form-konsultasi');
  if(form){form.addEventListener('submit',function(ev){
    ev.preventDefault();
    var g=function(id){return document.getElementById(id).value.trim();};
    var text='Halo Moegi Trip, saya ingin konsultasi dan booking perjalanan.\\n\\n'
      +'Nama: '+g('f-nama')+'\\n'
      +'Paket wisata: '+g('f-paket')+'\\n'
      +'Tanggal perjalanan: '+g('f-tanggal')+'\\n'
      +'Jumlah peserta: '+g('f-peserta')+'\\n'
      +'Lokasi penjemputan: '+g('f-jemput')+'\\n'
      +'Destinasi yang diinginkan: '+g('f-destinasi')+'\\n\\n'
      +'Mohon informasi lebih lanjut. Terima kasih.';
    window.open('https://wa.me/6287730000373?text='+encodeURIComponent(text),'_blank');
  });}
});
"""

# ---------------------------------------------------------------- data
# Foto destinasi dari media sosial; kredit kecil WAJIB tampil di bawah foto.
PHOTOS = {
    "destinasi-keraton-kasepuhan": ("Keraton Kasepuhan, Cirebon", "wikubs", "https://www.instagram.com/p/DP--bgikfOz/"),
    "destinasi-gua-sunyaragi": ("Gua Sunyaragi, Cirebon", "farafitsabil", "https://www.instagram.com/p/DafJJXIkSUo/"),
    "destinasi-batik-trusmi": ("BT Batik Trusmi, Cirebon", "btbatiktrusmi", "https://www.instagram.com/p/Dg2CkNlk9vB/"),
    "destinasi-kuliner-jamblang": ("Kuliner nasi jamblang, Cirebon", "callmecipeb", "https://www.instagram.com/p/Dfv4AcpkXJw/"),
    "destinasi-telaga-cicerem": ("Telaga Biru Cicerem, Kuningan", "telagabiruciceremofficial", "https://www.instagram.com/p/DaK6uh8AeCQ/"),
    "destinasi-curug-putri": ("Curug Putri Palutungan, Kuningan", "wisatakuningan.official", "https://www.instagram.com/p/DbW59tPD-v6/"),
    "destinasi-gunung-ciremai": ("Kaki Gunung Ciremai, Kuningan", "wisatakuningan.official", "https://www.instagram.com/p/DZFTDAED0rj/"),
    "destinasi-terasering-panyaweuyan": ("Terasering Panyaweuyan, Majalengka", "alfiinurfauziah_", "https://www.instagram.com/p/DaKySVrmhdt/"),
    "destinasi-curug-muara-jaya": ("Curug Muara Jaya, Majalengka", "_rryy02", "https://www.instagram.com/p/DgkjM-3kqkq/"),
    "destinasi-situ-cipanten": ("Situ Cipanten, Majalengka", "adindacdr", "https://www.instagram.com/p/DaEqzzsGOoI/"),
    # Foto lampiran Fredy 21 Des 2026 untuk artikel keluarga; tanpa kredit akun.
    "artikel-telaga-cicerem-keluarga": ("Telaga Biru Cicerem, Kuningan", "", ""),
    "artikel-arunika-kuningan-sore": ("Joglo Arunika, Kuningan", "", ""),
}

# PLACEHOLDER ADMIN: isi username TikTok Moegi Trip di sini bila sudah
# dikonfirmasi Fredy, contoh TIKTOK_HANDLE = "@namatiktok". Selama kosong,
# situs menampilkan teks "TikTok: segera hadir" tanpa tautan karangan.
TIKTOK_HANDLE = "@tourtravelguidewisata"

# Google Maps Moegi Trip, diberikan Fredy 15 Des 2026. Wajib ada di template
# ini supaya tidak hilang saat situs digenerate ulang (di versi live awalnya
# ditambahkan lewat GitHub web editor).
GMAPS_URL = "https://maps.app.goo.gl/5wANvDab5kFZAcCj7"


def credit(img):
    if img not in PHOTOS:
        return ""
    _, akun, url = PHOTOS[img]
    if not akun:
        return ""
    return f'<span class="credit">Foto: <a href="{url}" rel="noopener">@{akun} / Instagram</a></span>'


def img_tag(img, alt, cls="ph", eager=False):
    """Gambar WebP dengan fallback JPG; kredit ditambah pemanggil."""
    load = "" if eager else ' loading="lazy"'
    return (
        f'<picture><source srcset="/assets/img/{img}.webp" type="image/webp">'
        f'<img class="{cls}" src="/assets/img/{img}.jpg" alt="{alt}"{load}></picture>'
    )


def photo_fig(img, alt=None):
    cap = PHOTOS[img][0] if img in PHOTOS else (alt or "")
    return (
        f"<figure>{img_tag(img, alt or cap, cls='')}"
        f"<figcaption>{cap}{credit(img)}</figcaption></figure>"
    )


def maps_link(query):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(query)


# Paket resmi — harga/fasilitas HANYA dari catatan Fredy, jangan diubah
# tanpa konfirmasi. Field kosong = placeholder yang tampil apa adanya.
PACKAGES = [
    {
        "slug": "private-trip-12-jam", "name": "Private Trip 12 Jam",
        "price": "Rp650.000", "price_note": "per perjalanan (mobil + driver)",
        "tag": "Terlaris", "img": "destinasi-telaga-cicerem",
        "desc": "Jelajahi Kuningan, Cirebon, atau Majalengka selama 12 jam dengan mobil plus driver. Rute fleksibel mengikuti kebutuhan keluarga atau rombongan — rute Kuningan–Majalengka adalah yang paling sering dipesan.",
        "durasi": "12 jam", "area": "Kuningan / Cirebon / Majalengka",
        "termasuk": ["Mobil dan driver", "BBM", "Parkir", "Kamera DSLR gratis dipakai selama trip (sesuai ketentuan layanan)"],
        "tidak": "Tiket masuk destinasi, makan, dan pengeluaran pribadi — konfirmasi ke admin saat booking.",
    },
    {
        "slug": "paket-libur-keluarga", "name": "Paket Libur Keluarga",
        "price": "Rp750.000", "price_note": "per perjalanan (mobil + driver)",
        "tag": "Keluarga", "img": "keluarga",
        "desc": "Liburan keluarga tanpa repot menyetir dan mencari parkir. Cocok untuk akhir pekan dan libur sekolah, dengan ritme perjalanan yang mengikuti kebutuhan keluarga.",
        "durasi": "Dikonfirmasi admin saat booking", "area": "Cirebon / Kuningan / Majalengka",
        "termasuk": ["Mobil dan driver", "Rute dan titik jemput sesuai kesepakatan"],
        "tidak": "Rincian fasilitas di luar yang tercantum — konfirmasi ke admin saat booking.",
    },
    {
        "slug": "wisata-kuliner-cirebon", "name": "Wisata Kuliner Cirebon",
        "price": "Rp500.000", "price_note": "per perjalanan (mobil + driver)",
        "tag": "Kuliner", "img": "destinasi-kuliner-jamblang",
        "desc": "Keliling 3–4 titik kuliner Cirebon dalam satu perjalanan, ditemani info kuliner dan layanan foto supaya momen makan bersama keluarga terdokumentasi.",
        "durasi": "3–4 titik kuliner", "area": "Cirebon",
        "termasuk": ["Driver", "Mobil", "Info kuliner", "Layanan foto", "Parkir"],
        "tidak": "Biaya makan dan oleh-oleh — konfirmasi ke admin saat booking.",
    },
    {
        "slug": "trip-mancing", "name": "Trip Mancing",
        "price": "Rp1.150.000", "price_note": "per perjalanan",
        "tag": "Mancing", "img": "mancing",
        "desc": "Trip mancing santai dengan perlengkapan dasar sudah disiapkan dan antar jemput mobil, tinggal berangkat dan menikmati waktu di air.",
        "durasi": "Dikonfirmasi admin saat booking", "area": "Dikonfirmasi admin saat booking",
        "termasuk": ["Umpan udang", "Snack", "Perahu", "Air mineral", "Antar jemput mobil"],
        "tidak": "Rincian fasilitas di luar yang tercantum — konfirmasi ke admin saat booking.",
    },
    {
        "slug": "antar-jemput-gunung-ciremai", "name": "Antar Jemput Gunung Ciremai",
        "price": "Rp600.000", "price_note": "pulang-pergi dari Cirebon · sekali antar Rp400.000",
        "tag": "Pendaki", "img": "destinasi-gunung-ciremai",
        "desc": "Antar jemput dari Cirebon ke basecamp Gunung Ciremai, supaya rombongan fokus ke pendakian dan tidak perlu menyetir dalam keadaan lelah setelah turun gunung. Paket lengkap kebutuhan pendaki bisa dinegosiasikan.",
        "durasi": "Pulang-pergi atau sekali antar", "area": "Cirebon — basecamp Gunung Ciremai",
        "termasuk": ["Mobil dan driver", "Titik jemput dan jadwal sesuai kesepakatan"],
        "tidak": "Paket lengkap kebutuhan pendaki di luar antar jemput — dinegosiasikan lewat WhatsApp.",
    },
]

# Layanan unggulan (6 card) — rental mobil wisata tanpa harga karangan.
SERVICES = [
    ("Private Trip", "destinasi-telaga-cicerem",
     "Perjalanan privat 12 jam ke Kuningan, Cirebon, atau Majalengka. Fleksibel, tanpa bergabung rombongan lain.",
     "/layanan/#private-trip-12-jam"),
    ("Wisata Keluarga", "keluarga",
     "Paket Libur Keluarga untuk akhir pekan dan libur sekolah, ritme santai mengikuti kebutuhan anak dan orang tua.",
     "/layanan/#paket-libur-keluarga"),
    ("Wisata Kuliner Cirebon", "destinasi-kuliner-jamblang",
     "3–4 titik kuliner Cirebon dalam satu perjalanan, lengkap dengan info kuliner dan layanan foto.",
     "/layanan/#wisata-kuliner-cirebon"),
    ("Trip Mancing", "mancing",
     "Umpan udang, snack, perahu, dan air mineral sudah termasuk, plus antar jemput mobil.",
     "/layanan/#trip-mancing"),
    ("Antar Jemput Gunung Ciremai", "destinasi-gunung-ciremai",
     "Dari Cirebon ke basecamp pulang-pergi Rp600.000 atau sekali antar Rp400.000.",
     "/layanan/#antar-jemput-gunung-ciremai"),
    ("Rental Mobil Wisata", "perjalanan",
     "Mobil plus driver untuk kebutuhan wisata di Cirebon, Kuningan, dan Majalengka. Tarif mengikuti paket private trip atau dikonfirmasi admin sesuai rute dan durasi.",
     "/layanan/#rental-mobil-wisata"),
]

DESTINATIONS = {
    "Cirebon": [
        ("destinasi-keraton-kasepuhan", "Keraton Kasepuhan",
         "Keraton bersejarah di jantung Kota Cirebon, titik awal yang pas untuk mengenal budaya dan sejarah kota udang.",
         "Berjalan santai melihat arsitektur keraton dan berfoto di kawasan bersejarah.",
         "Pagi hari, sebelum lanjut kuliner."),
        ("destinasi-gua-sunyaragi", "Gua Sunyaragi",
         "Kompleks gua buatan bersejarah dengan bentuk batu karang yang unik, salah satu ikon wisata Cirebon.",
         "Menjelajahi lorong gua dan berfoto di spot-spot uniknya.",
         "Pagi atau sore hari."),
        ("destinasi-batik-trusmi", "BT Batik Trusmi",
         "Pusat batik khas Cirebon di kawasan Trusmi, tempat melihat langsung motif mega mendung dan membawa pulang oleh-oleh.",
         "Belanja batik dan oleh-oleh khas Cirebon.",
         "Siang hari, sekalian perjalanan pulang."),
        ("destinasi-kuliner-jamblang", "Kuliner Nasi Jamblang",
         "Nasi jamblang adalah kuliner wajib Cirebon: nasi dibungkus daun jati dengan pilihan lauk yang beragam.",
         "Makan bersama keluarga dan mencoba lauk khas Cirebon.",
         "Jam makan siang atau malam."),
    ],
    # Destinasi tambahan dari Fredy 15 Des 2026. Entri tanpa foto memakai
    # img=None -> kartu pola visual hijau, bukan foto karangan/orang lain.
    "Kuningan": [
        ("destinasi-telaga-cicerem", "Telaga Biru Cicerem",
         "Terkenal dengan ikan dan spot foto ayunan. Telaga Biru Cicerem adalah ikon wisata alam Kuningan, dengan air jernih dan suasana yang tenang.",
         "Berjalan santai, melihat ikan, berfoto di spot ayunan, dan menikmati udara pagi Kuningan.",
         "Pagi hari sebagai pemberhentian pertama."),
        (None, "Waduk Darma",
         "Keindahan danau dengan banyak pilihan rekreasi wisata air, seperti banana boat, perahu, dan speedboat. Sangat pas dinikmati saat senja.",
         "Menikmati pemandangan danau dan rekreasi wisata air bersama keluarga.",
         "Sore hari menjelang senja."),
        (None, "Sungai Cipaniis",
         "Rekreasi alam sungai dengan mata air yang jernih. Suasana dan airnya begitu dingin, cocok untuk keluarga bermain air sungai.",
         "Bermain air sungai dan menikmati kesejukan mata air bersama keluarga.",
         "Menjelang siang."),
        ("destinasi-curug-putri", "Curug Putri Palutungan",
         "Air terjun di kawasan kaki Gunung Ciremai. Berada di kawasan camping, di tengah hutan pinus yang sejuk.",
         "Menikmati suasana curug dan hutan pinus, lalu berfoto bersama rombongan.",
         "Menjelang siang atau sore."),
        (None, "Curug Sidomba",
         "Wisata air terjun dan rekreasi keluarga di Kuningan, pilihan pemberhentian sejuk untuk rombongan keluarga.",
         "Menikmati suasana air terjun dan rekreasi keluarga.",
         "Menjelang siang."),
        (None, "Woodland",
         "Berada di sekitar hutan pinus, Woodland merupakan wahana bermain buat keluarga: kolam renang, outbound, dan wahana lainnya. Cocok untuk keluarga yang membawa anak-anak.",
         "Anak-anak bermain wahana dan berenang, orang tua bersantai di kawasan hutan pinus.",
         "Pagi sampai siang hari."),
        (None, "Cibulan",
         "Kolam ikan dewa Kuningan yang legendaris. Di kawasan ini terdapat tujuh sumur dan kolam renang.",
         "Melihat ikan dewa, mengunjungi tujuh sumur, dan berenang bersama keluarga.",
         "Pagi atau menjelang siang."),
        (None, "Gedung Linggarjati",
         "Bangunan bersejarah tempat berlangsungnya Perundingan Linggarjati, saksi penting sejarah Indonesia di Kuningan.",
         "Wisata sejarah dan edukasi untuk keluarga dan rombongan.",
         "Pagi atau siang hari."),
        (None, "Arunika",
         "Wisata taman tematik dengan spot foto dan pemandangan pegunungan, cocok untuk bersantai dan berfoto bersama keluarga.",
         "Berfoto di taman tematik dan menikmati pemandangan pegunungan.",
         "Sore hari saat cahaya lembut."),
        ("destinasi-gunung-ciremai", "Kaki Gunung Ciremai",
         "Kawasan kaki Gunung Ciremai yang sejuk, juga menjadi tujuan layanan antar jemput pendaki Moegi Trip dari Cirebon.",
         "Menikmati udara pegunungan; pendaki bisa memakai layanan antar jemput basecamp.",
         "Pagi hari."),
    ],
    "Majalengka": [
        ("destinasi-terasering-panyaweuyan", "Terasering Panyaweuyan",
         "Hamparan terasering hijau di Majalengka yang fotogenik, favorit untuk foto keluarga berlatar perbukitan.",
         "Berfoto dan menikmati pemandangan terasering.",
         "Pagi hari saat cahaya lembut."),
        ("destinasi-curug-muara-jaya", "Curug Muara Jaya",
         "Air terjun di Majalengka dengan suasana alami yang sejuk, cocok untuk keluarga yang suka wisata air.",
         "Menikmati suasana curug dan udara sejuk.",
         "Menjelang siang."),
        ("destinasi-situ-cipanten", "Situ Cipanten",
         "Danau tenang di Majalengka untuk berhenti santai di tengah rute jelajah Majalengka.",
         "Duduk santai menikmati pemandangan danau dan berfoto.",
         "Sore hari."),
        (None, "Curug Ibun Pelangi",
         "Air terjun yang berada di kaki Gunung Ciremai. Jadi pilihan spot foto yang estetik karena saat matahari muncul selalu ada pelangi di sekitar air terjun.",
         "Menikmati suasana air terjun dan berfoto dengan latar pelangi.",
         "Pagi hari saat matahari muncul."),
    ],
}

ADVANTAGES = [
    ("🧭", "Private Trip Lebih Fleksibel",
     "Berangkat, berhenti, dan pulang mengikuti ritme rombongan sendiri, bukan jadwal rombongan lain."),
    ("🗺️", "Pilihan Destinasi Beragam",
     "Telaga, curug, keraton, kuliner, sampai kaki Gunung Ciremai dalam satu wilayah perjalanan."),
    ("👨‍👩‍👧‍👦", "Cocok untuk Keluarga dan Rombongan",
     "Dirancang untuk liburan keluarga dan perjalanan rombongan yang mengutamakan kenyamanan."),
    ("🚗", "Penjemputan Sesuai Kesepakatan",
     "Titik jemput dibicarakan sejak awal saat booking, supaya perjalanan mulai tanpa ribet."),
    ("🔒", "Kenyamanan dan Privasi",
     "Satu mobil untuk rombongan Anda sendiri, pengalaman perjalanan yang tenang dan privat."),
    ("📷", "Dokumentasi DSLR Gratis",
     "Kamera DSLR bisa dipakai gratis selama trip sesuai ketentuan layanan, momen keluarga terdokumentasi."),
]

ITINERARIES = [
    ("One Day Trip Kuningan", "Rute terlaris Moegi Trip, udara sejuk seharian.",
     [("07.00", "Berangkat dari Cirebon", "Penjemputan di titik yang disepakati."),
      ("09.00", "Telaga Biru Cicerem", "Berjalan santai dan berfoto di tepi telaga yang jernih."),
      ("11.30", "Waduk Darma", "Berhenti lebih lama menikmati pemandangan air dan perbukitan."),
      ("14.00", "Curug Putri Palutungan", "Menikmati udara sejuk curug sebagai penutup rute."),
      ("16.30", "Perjalanan pulang", "Kembali ke Cirebon, tiba sesuai kondisi perjalanan.")]),
    ("City Tour Cirebon", "Sejarah, batik, dan kuliner dalam satu hari.",
     [("08.00", "Penjemputan di Cirebon", "Titik jemput sesuai kesepakatan."),
      ("08.30", "Keraton Kasepuhan", "Mengenal sejarah dan arsitektur keraton Cirebon."),
      ("10.30", "Gua Sunyaragi", "Menjelajahi kompleks gua bersejarah yang unik."),
      ("12.30", "Kuliner nasi jamblang", "Makan siang kuliner khas Cirebon."),
      ("14.30", "BT Batik Trusmi", "Belanja batik dan oleh-oleh sebelum pulang."),
      ("16.00", "Selesai", "Diantar kembali ke titik awal atau tujuan lain yang disepakati.")]),
    ("Explore Majalengka", "Terasering, curug, dan danau dalam satu rute.",
     [("07.00", "Berangkat dari Cirebon", "Penjemputan di titik yang disepakati."),
      ("09.30", "Terasering Panyaweuyan", "Berfoto berlatar hamparan terasering hijau."),
      ("12.00", "Curug Muara Jaya", "Menikmati suasana air terjun yang sejuk."),
      ("15.00", "Situ Cipanten", "Berhenti santai di tepi danau sebelum pulang."),
      ("17.00", "Perjalanan pulang", "Kembali ke Cirebon sesuai kondisi perjalanan.")]),
]

FAQS = [
    ("Apakah harga paket berlaku untuk satu mobil atau per orang?",
     "Tarif yang tercantum adalah tarif per perjalanan dengan mobil dan driver, bukan per orang. Misalnya Private Trip 12 jam Rp650.000 sudah termasuk BBM, driver, dan parkir untuk satu perjalanan."),
    ("Berapa kapasitas maksimal penumpang?",
     "Kapasitas kendaraan dikonfirmasi admin saat booking, menyesuaikan jumlah peserta rombongan Anda. Sampaikan jumlah peserta lewat WhatsApp 0877-3000-0373 agar disiapkan kendaraan yang sesuai."),
    ("Apakah bisa request destinasi sendiri?",
     "Bisa. Private trip Moegi Trip fleksibel: rute dan lama berhenti di setiap titik bisa disesuaikan dengan kebutuhan keluarga atau rombongan, termasuk destinasi pilihan sendiri di Cirebon, Kuningan, dan Majalengka."),
    ("Apakah bisa dijemput dari hotel, stasiun, atau terminal?",
     "Titik penjemputan dibicarakan dan dikonfirmasi saat booking. Sampaikan lokasi penjemputan yang Anda inginkan lewat WhatsApp, admin akan mengonfirmasi ketersediaannya."),
    ("Apakah tiket masuk wisata sudah termasuk?",
     "Tarif Private Trip 12 jam sudah termasuk BBM, driver, dan parkir. Untuk tiket masuk destinasi dan biaya lain di luar paket, konfirmasi ke admin saat booking agar tidak ada biaya tak terduga."),
    ("Apakah bisa booking mendadak?",
     "Bisa ditanyakan langsung lewat WhatsApp 0877-3000-0373. Ketersediaan tanggal dan kendaraan dikonfirmasi admin, jadi semakin awal booking semakin aman."),
    ("Apakah harus membayar DP?",
     "Ya. Pembayaran DP adalah sebesar 20% dari total tarif paket yang dipilih, dibayarkan setelah harga dan fasilitas dikonfirmasi admin untuk mengunci jadwal perjalanan. Cara pembayaran dan pelunasan sisanya dikonfirmasi admin saat booking lewat WhatsApp."),
    ("Bagaimana jika terjadi pembatalan?",
     "Kebijakan pembatalan dan perubahan jadwal dikonfirmasi admin saat booking. Jika ada perubahan rencana, segera hubungi admin lewat WhatsApp agar bisa dibicarakan solusinya."),
    ("Apakah tersedia layanan wisata rombongan?",
     "Tersedia. Layanan Moegi Trip cocok untuk keluarga maupun rombongan. Sampaikan jumlah peserta dan destinasi yang diinginkan, admin membantu menyusun rute dan mengonfirmasi tarifnya."),
    ("Apakah tersedia perjalanan beberapa hari?",
     "Rencana perjalanan beberapa hari bisa dibicarakan dengan admin. Sampaikan tanggal, destinasi, dan jumlah peserta lewat WhatsApp untuk dibantu susun itinerary dan tarifnya."),
    ("Apakah kendaraan dilengkapi AC?",
     "Fasilitas kendaraan dikonfirmasi admin saat booking, menyesuaikan kendaraan yang disiapkan untuk rombongan Anda. Tanyakan langsung lewat WhatsApp 0877-3000-0373."),
    ("Apakah tersedia dokumentasi foto?",
     "Tersedia. Selama private trip, tamu bisa memakai kamera DSLR gratis sesuai ketentuan layanan. Paket Wisata Kuliner Cirebon juga sudah termasuk layanan foto."),
    ("Apakah tersedia layanan penjemputan dari luar Cirebon?",
     "Area layanan utama Moegi Trip adalah Cirebon, Kuningan, dan Majalengka, termasuk antar jemput Gunung Ciremai dari Cirebon. Untuk penjemputan dari luar area tersebut, tanyakan ke admin lewat WhatsApp."),
]


# ------------------------------------------------------------- template
def tiktok_html():
    if TIKTOK_HANDLE:
        h = TIKTOK_HANDLE.lstrip("@")
        return f'TikTok <a href="https://www.tiktok.com/@{h}">@{h}</a>'
    return "TikTok: segera hadir"


def page(path, title, desc, body, hero="", extra_ld=None, og_img="hero-kuningan", footer_private_trip=True):
    nav = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == path else ""}>{n}</a>'
        for n, u in NAV
    )
    ld = {
        "@context": "https://schema.org", "@type": "TravelAgency",
        "name": "Moegi Trip", "url": SITE + "/",
        "telephone": "+6287730000373",
        "description": "Private trip, wisata keluarga, wisata kuliner, trip mancing, rental mobil wisata, dan antar jemput Gunung Ciremai di Cirebon, Kuningan, dan Majalengka.",
        "areaServed": ["Cirebon", "Kuningan", "Majalengka"],
        "sameAs": [IG] + ([f"https://www.tiktok.com/@{TIKTOK_HANDLE.lstrip('@')}"] if TIKTOK_HANDLE else []),
    }
    lds = [ld] + (extra_ld or [])
    ld_html = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in lds
    )
    footer_private = ('<a href="/layanan/#private-trip-12-jam">Private Trip 12 Jam</a><br>\n'
                      if footer_private_trip else "")
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/{og_img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="image" href="/assets/img/hero-kuningan.webp" type="image/webp">
<link rel="stylesheet" href="/assets/style.css">
{ld_html}
</head>
<body>
<header><div class="bar">
<a class="logo" href="/" aria-label="Moegi Trip — Beranda"><span style="color:var(--green-deep)">Moegi</span>&nbsp;<span>Trip</span></a>
<nav aria-label="Navigasi utama">{nav}</nav>
<a class="btn wa" href="{wa_msg()}">Booking WhatsApp</a>
</div></header>
{hero}
<main>
{body}
</main>
<footer><div class="wrap">
<div class="foot-grid">
<div><h3>Moegi Trip</h3>
<p>Private trip, wisata keluarga, wisata kuliner, trip mancing, rental mobil wisata, dan antar jemput Gunung Ciremai di Cirebon, Kuningan, dan Majalengka.</p></div>
<div><h3>Layanan</h3>
<p>{footer_private}<a href="/layanan/#paket-libur-keluarga">Paket Libur Keluarga</a><br>
<a href="/layanan/#wisata-kuliner-cirebon">Wisata Kuliner Cirebon</a><br>
<a href="/layanan/#trip-mancing">Trip Mancing</a><br>
<a href="/layanan/#antar-jemput-gunung-ciremai">Antar Jemput Gunung Ciremai</a><br>
<a href="/layanan/#private-trip-luar-kota-cirebon">Private Trip Luar Kota Cirebon</a><br>
<a href="/layanan/#rental-mobil-wisata">Rental Mobil Wisata</a></p></div>
<div><h3>Jelajahi</h3>
<p><a href="/open-trip/">Open Trip Jelajah Majalengka</a><br>
<a href="/destinasi/">Destinasi Wisata</a><br>
<a href="/rute/">Rute &amp; Itinerary</a><br>
<a href="/galeri/">Galeri</a><br>
<a href="/cara-booking/">Cara Booking</a><br>
<a href="/faq/">FAQ</a><br>
<a href="/artikel/paket-wisata-keluarga-kuningan/">Artikel: Paket Wisata Keluarga Kuningan</a><br>
<a href="/artikel/private-trip-kuningan-sehari-dari-cirebon/">Artikel: Private Trip Kuningan</a><br>
<a href="/artikel/antar-jemput-gunung-ciremai-dari-cirebon/">Artikel: Antar Jemput Ciremai</a></p></div>
<div><h3>Kontak</h3>
<p>WhatsApp booking: <a href="{wa_msg()}">0877-3000-0373</a><br>
Instagram: <a href="{IG}">{IG_HANDLE}</a><br>
{tiktok_html()}<br>
Google Maps: <a href="{GMAPS_URL}">Petunjuk Arah</a><br>
Area layanan: Cirebon, Kuningan, Majalengka</p></div>
</div>
<p class="note" style="color:#9fc7ae;margin-top:34px">© 2026 Moegi Trip · moegitrip.web.id · Foto destinasi dari media sosial, sumber tercantum di bawah tiap foto.</p>
</div></footer>
<a class="float-wa" href="{wa_msg()}" aria-label="Chat WhatsApp Moegi Trip">💬 Chat WhatsApp</a>
<script src="/assets/app.js" defer></script>
</body>
</html>"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def page_hero(title, sub, crumb):
    return f"""<div class="page-hero"><div class="wrap">
<p class="crumbs"><a href="/">Beranda</a> › {crumb}</p>
<h1>{title}</h1><p>{sub}</p>
</div></div>"""


def cta_band():
    return f"""<section class="cta-band"><div class="wrap reveal">
<h2>Sudah Siap Menjelajahi Cirebon, Kuningan &amp; Majalengka?</h2>
<p>Diskusikan rencana perjalanan Anda bersama Moegi Trip.</p>
<p style="margin-top:26px"><a class="btn light" href="{wa_msg()}">Booking Sekarang via WhatsApp</a></p>
</div></section>"""


def package_card(p):
    inc = "".join(f"<li>{i}</li>" for i in p["termasuk"])
    return f"""<article class="card reveal">
{img_tag(p['img'], p['name'] + ' — Moegi Trip')}{credit(p['img'])}
<div class="body">
<p><span class="tag">{p['tag']}</span> <span class="tag">{p['durasi']}</span></p>
<h3>{p['name']}</h3>
<p class="price">{p['price']} <small>{p['price_note']}</small></p>
<p>{p['desc']}</p>
<ul class="tick">{inc}</ul>
<p class="note">Kapasitas penumpang &amp; jenis kendaraan: hubungi admin untuk info sesuai jumlah peserta.</p>
<div class="foot">
<a class="btn wa small" href="{wa_msg(p['name'])}">Booking via WhatsApp</a>
<a class="btn ghost small" href="/layanan/#{p['slug']}">Detail Paket</a>
</div></div></article>"""


def service_cards():
    out = ""
    for name, img, desc, url in SERVICES:
        out += f"""<article class="card reveal">
{img_tag(img, name + ' — Moegi Trip')}{credit(img)}
<div class="body"><h3>{name}</h3><p>{desc}</p>
<div class="foot"><a class="btn ghost small" href="{url}">Lihat Detail</a></div>
</div></article>"""
    return f'<div class="grid">{out}</div>'


def destination_cards(city, limit=None):
    items = DESTINATIONS[city][:limit] if limit else DESTINATIONS[city]
    out = ""
    for img, name, desc, act, when in items:
        # Destinasi tanpa foto: pola visual hijau rapi, bukan foto karangan.
        visual = (
            img_tag(img, name + ", " + city) + credit(img) if img else
            f'<div class="dest-visual" aria-hidden="true"><span>🌿</span>'
            f"<strong>{name}</strong><small>Wisata {city}</small></div>"
        )
        out += f"""<article class="card reveal">
{visual}
<div class="body"><p><span class="tag">Wisata {city}</span></p>
<h3>{name}</h3><p>{desc}</p>
<p class="note"><strong>Aktivitas:</strong> {act}<br><strong>Saran waktu:</strong> {when}</p>
<div class="foot">
<a class="btn ghost small" href="{maps_link(name + ' ' + city)}" rel="noopener">Lihat di Google Maps</a>
<a class="btn wa small" href="{wa_msg('Private Trip ke ' + name)}">Private Trip ke Sini</a>
</div></div></article>"""
    return f'<div class="grid">{out}</div>'


def itinerary_cards():
    out = ""
    for name, sub, steps in ITINERARIES:
        lis = "".join(
            f'<li><span class="t">{t}</span><span class="dot"></span>'
            f'<span class="what"><strong>{w}</strong>{d}</span></li>'
            for t, w, d in steps
        )
        out += f"""<article class="itin reveal"><h3>{name}</h3><p class="note">{sub}</p>
<ul class="timeline">{lis}</ul>
<p style="margin-top:18px"><a class="btn wa small" href="{wa_msg(name)}">Booking Itinerary Ini</a></p></article>"""
    return f'<div class="grid">{out}</div>'


def faq_items(items):
    return "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items
    )


def faq_ld(items):
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in items
        ],
    }


# ---------------------------------------------------------------- pages
URLS = []


def build_home():
    adv = "".join(
        f'<article class="card reveal"><div class="body"><div class="icon">{i}</div>'
        f"<h3>{t}</h3><p>{d}</p></div></article>"
        for i, t, d in ADVANTAGES
    )
    pkgs = "".join(package_card(p) for p in PACKAGES)
    dest = "".join(
        f"<h3 style='margin-top:40px'>Wisata {city}</h3>" + destination_cards(city, limit=3)
        for city in DESTINATIONS
    )
    gal = "".join(
        f"<div class='reveal'>{photo_fig(i)}</div>"
        for i in ["destinasi-telaga-cicerem", "destinasi-keraton-kasepuhan",
                  "destinasi-terasering-panyaweuyan", "destinasi-kuliner-jamblang"]
    )
    hero = f"""<section class="hero" style="padding-top:110px"><div class="wrap">
<p class="eyebrow">Private Trip · Wisata Keluarga · Rental Mobil Wisata</p>
<h1>Melayani Tanpa Batas</h1>
<p class="sub">Private Trip Nyaman, Fleksibel, dan Berkesan untuk Setiap Perjalanan.</p>
<div class="cta">
<a class="btn wa" href="{wa_msg()}">Konsultasi &amp; Booking</a>
<a class="btn light" href="#paket">Lihat Paket Wisata</a>
</div>
<div class="chips">
<span class="chip">Private Trip 12 Jam Rp650.000</span>
<span class="chip">Sudah Termasuk BBM, Driver &amp; Parkir</span>
<span class="chip">DSLR Gratis Selama Trip</span>
<span class="chip">Booking WA 0877-3000-0373</span>
</div>
</div></section>"""
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Keunggulan Moegi Trip</span>
<h2>Kenapa Wisatawan Memilih Moegi Trip?</h2>
<p class="lead">Pengalaman perjalanan wisata lokal yang mengutamakan kenyamanan, fleksibilitas, dan privasi pelanggan.</p></div>
<div class="grid">{adv}</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Layanan Unggulan</span>
<h2>Layanan Wisata Moegi Trip</h2>
<p class="lead">Dari private trip seharian, wisata kuliner Cirebon, trip mancing, sampai antar jemput Gunung Ciremai.</p></div>
{service_cards()}
</div></section>

<section id="paket"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Paket &amp; Tarif</span>
<h2>Paket Wisata dan Tarif Resmi</h2>
<p class="lead">Tarif jelas sejak awal, berlaku per perjalanan dengan mobil dan driver. Detail lengkap tiap paket ada di halaman <a href="/layanan/">Layanan &amp; Tarif</a>.</p></div>
<div class="grid">{pkgs}</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Destinasi Favorit</span>
<h2>Destinasi Wisata Cirebon, Kuningan &amp; Majalengka</h2>
<p class="lead">Pilihan destinasi yang bisa digabung dalam satu rute private trip. Lihat semua di halaman <a href="/destinasi/">Destinasi Wisata</a>.</p></div>
{dest}
</div></section>

<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Contoh Itinerary</span>
<h2>Gambaran Perjalanan Sehari</h2>
<p class="lead">Itinerary berikut adalah contoh dan dapat disesuaikan dengan kondisi perjalanan serta permintaan pelanggan.</p></div>
{itinerary_cards()}
<p class="center" style="margin-top:26px"><a class="btn ghost" href="/rute/">Lihat Rute &amp; Itinerary Selengkapnya</a></p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Mengapa Memilih Moegi Trip</span>
<h2>Pelayanan yang Membuat Perjalanan Tenang</h2></div>
<div class="grid">
<article class="card reveal"><div class="body"><div class="icon">🤝</div><h3>Pelayanan Ramah Wisatawan</h3>
<p>Admin membantu menyusun rute dan mengonfirmasi tarif serta fasilitas sebelum berangkat, tanpa biaya tersembunyi.</p></div></article>
<article class="card reveal"><div class="body"><div class="icon">🕐</div><h3>Fleksibilitas Perjalanan</h3>
<p>Urutan destinasi dan lama berhenti bisa diubah mengikuti kebutuhan keluarga, termasuk di tengah perjalanan.</p></div></article>
<article class="card reveal"><div class="body"><div class="icon">🌿</div><h3>Kenyamanan &amp; Privasi</h3>
<p>Satu mobil untuk rombongan Anda sendiri. Tidak perlu menyetir, mencari parkir, atau mengejar jadwal orang lain.</p></div></article>
<article class="card reveal"><div class="body"><div class="icon">💬</div><h3>Kemudahan Booking</h3>
<p>Cukup chat WhatsApp 0877-3000-0373, diskusikan tanggal dan destinasi, lalu terima konfirmasi booking.</p></div></article>
</div>
</div></section>

<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Testimoni Pelanggan</span>
<h2>Kata Wisatawan Moegi Trip</h2></div>
<!-- PLACEHOLDER ADMIN: isi testimoni asli pelanggan (foto, nama/inisial,
     destinasi, ulasan) di bagian ini. Jangan tampilkan testimoni karangan. -->
<div class="placeholder reveal" style="max-width:760px;margin:30px auto 0;text-align:center">
<p style="margin:0">Testimoni pelanggan akan ditampilkan di sini. Pernah berwisata bersama Moegi Trip?
Bagikan pengalaman Anda lewat <a href="{wa_msg()}">WhatsApp</a> atau Instagram
<a href="{IG}">{IG_HANDLE}</a>.</p></div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center reveal"><span class="eyebrow">Galeri Perjalanan</span>
<h2>Destinasi dalam Gambar</h2>
<p class="lead">Foto destinasi dari media sosial, sumber tercantum kecil di bawah tiap foto. Galeri lengkap ada di halaman <a href="/galeri/">Galeri</a>.</p></div>
<div class="grid">{gal}</div>
</div></section>

<section><div class="wrap" style="max-width:860px">
<div class="center reveal"><span class="eyebrow">FAQ</span>
<h2>Pertanyaan yang Sering Diajukan</h2></div>
{faq_items(FAQS[:5])}
<p class="center" style="margin-top:22px"><a class="btn ghost" href="/faq/">Lihat Semua FAQ</a></p>
</div></section>

{cta_band()}
"""
    URLS.append(page(
        "/",
        "Moegi Trip — Private Trip Cirebon, Kuningan & Majalengka | Paket Wisata & Rental Mobil Wisata",
        "Private trip Cirebon, paket wisata Kuningan, wisata Majalengka, wisata kuliner Cirebon, trip mancing, rental mobil wisata, dan antar jemput Gunung Ciremai. Tarif jelas mulai Rp500.000, booking WA 0877-3000-0373.",
        body, hero=hero))


def build_layanan():
    sections = ""
    for p in PACKAGES:
        inc = "".join(f"<li>{i}</li>" for i in p["termasuk"])
        # Revisi Fredy 15 Des 2026: halaman Layanan & Tarif tanpa foto.
        sections += f"""
<section id="{p['slug']}"><div class="wrap" style="max-width:860px">
<div class="reveal">
<p><span class="tag">{p['tag']}</span></p>
<h2>{p['name']}</h2>
<p class="price">{p['price']} <small>{p['price_note']}</small></p>
<p>{p['desc']}</p>
<dl class="spec">
<div><dt>Durasi</dt><dd>{p['durasi']}</dd></div>
<div><dt>Area Layanan</dt><dd>{p['area']}</dd></div>
<div><dt>Kapasitas Penumpang</dt><dd>Hubungi admin untuk info sesuai jumlah peserta</dd></div>
<div><dt>Jenis Kendaraan</dt><dd>Dikonfirmasi admin saat booking</dd></div>
</dl>
<h3>Fasilitas yang Termasuk</h3>
<ul class="tick">{inc}</ul>
<h3>Biaya yang Tidak Termasuk</h3>
<p>{p['tidak']}</p>
<h3>Ketentuan Tambahan</h3>
<p class="note">Kebijakan overtime dan biaya tambahan lain dikonfirmasi admin saat booking.
Rute dapat disesuaikan dengan permintaan pelanggan selama masih dalam area layanan dan durasi paket.</p>
<p><a class="btn wa" href="{wa_msg(p['name'])}">Booking {p['name']} via WhatsApp</a></p>
</div>
</div></section>"""
    # Layanan baru dari Fredy 15 Des 2026, tanpa angka tarif.
    luar_kota = f"""
<section id="private-trip-luar-kota-cirebon"><div class="wrap" style="max-width:860px">
<div class="reveal">
<p><span class="tag">Luar Kota</span></p>
<h2>Private Trip Luar Kota Cirebon</h2>
<p>Selain rute Cirebon, Kuningan, dan Majalengka, Moegi Trip juga melayani
private trip luar kota dari Cirebon menuju:</p>
<div class="grid" style="margin-top:22px">
<article class="card"><div class="body"><div class="icon">🏙️</div>
<h3>Bandung</h3>
<p>Private trip dari Cirebon ke Bandung bersama rombongan Anda.</p>
<div class="foot"><a class="btn wa small" href="{wa_msg('Private Trip Luar Kota Cirebon — Bandung')}">Tanya Tarif via WhatsApp</a></div>
</div></article>
<article class="card"><div class="body"><div class="icon">🌆</div>
<h3>Jakarta</h3>
<p>Private trip dari Cirebon ke Jakarta bersama rombongan Anda.</p>
<div class="foot"><a class="btn wa small" href="{wa_msg('Private Trip Luar Kota Cirebon — Jakarta')}">Tanya Tarif via WhatsApp</a></div>
</div></article>
<article class="card"><div class="body"><div class="icon">🏖️</div>
<h3>Pangandaran</h3>
<p>Private trip dari Cirebon ke Pangandaran bersama rombongan Anda.</p>
<div class="foot"><a class="btn wa small" href="{wa_msg('Private Trip Luar Kota Cirebon — Pangandaran')}">Tanya Tarif via WhatsApp</a></div>
</div></article>
<article class="card"><div class="body"><div class="icon">🏛️</div>
<h3>Yogyakarta</h3>
<p>Private trip dari Cirebon ke Yogyakarta bersama rombongan Anda.</p>
<div class="foot"><a class="btn wa small" href="{wa_msg('Private Trip Luar Kota Cirebon — Yogyakarta')}">Tanya Tarif via WhatsApp</a></div>
</div></article>
</div>
<p style="margin-top:22px"><strong>Detail tarif hubungi WhatsApp
<a href="{wa_msg('Private Trip Luar Kota Cirebon')}">0877-3000-0373</a>.</strong>
Sampaikan kota tujuan, tanggal perjalanan, jumlah peserta, dan lokasi penjemputan,
admin akan mengonfirmasi tarif serta ketersediaan jadwalnya.</p>
<p><a class="btn wa" href="{wa_msg('Private Trip Luar Kota Cirebon')}">Tanya Private Trip Luar Kota via WhatsApp</a></p>
</div>
</div></section>"""
    rental = f"""
<section id="rental-mobil-wisata" class="alt"><div class="wrap" style="max-width:860px">
<div class="reveal">
<p><span class="tag">Mobil + Driver</span></p>
<h2>Rental Mobil Wisata Cirebon</h2>
<p>Butuh mobil plus driver untuk perjalanan wisata di Cirebon, Kuningan, dan Majalengka?
Moegi Trip melayani rental mobil wisata dengan driver yang menemani perjalanan Anda,
tanpa perlu menyetir dan mencari parkir sendiri.</p>
<p>Tarif mengikuti paket <a href="#private-trip-12-jam">Private Trip 12 Jam Rp650.000</a>
(sudah termasuk BBM, driver, dan parkir) atau dikonfirmasi admin sesuai rute dan durasi kebutuhan Anda.</p>
<dl class="spec">
<div><dt>Kapasitas Penumpang</dt><dd>Hubungi admin untuk info sesuai jumlah peserta</dd></div>
<div><dt>Jenis Kendaraan</dt><dd>Dikonfirmasi admin saat booking</dd></div>
<div><dt>Area Layanan</dt><dd>Cirebon, Kuningan, Majalengka</dd></div>
<div><dt>Penyesuaian Rute</dt><dd>Bisa, sesuai kesepakatan</dd></div>
</dl>
<p><a class="btn wa" href="{wa_msg('Rental Mobil Wisata')}">Tanya Rental Mobil Wisata via WhatsApp</a></p>
</div>
</div></section>"""
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Paket Wisata</span>
<h2>Semua Paket dan Tarif Moegi Trip</h2>
<p class="lead">Harga di bawah adalah tarif resmi yang sudah dipublikasikan. Kapasitas penumpang,
jenis kendaraan, dan ketentuan tambahan dikonfirmasi admin saat booking agar sesuai jumlah peserta Anda.</p></div>
</div></section>
{sections}
{luar_kota}
{rental}
{cta_band()}
"""
    URLS.append(page(
        "/layanan/",
        "Layanan & Tarif — Moegi Trip | Private Trip Kuningan, Paket Wisata Cirebon, Rental Mobil Wisata",
        "Tarif resmi Moegi Trip: private trip 12 jam Rp650.000, paket libur keluarga Rp750.000, wisata kuliner Cirebon Rp500.000, trip mancing Rp1.150.000, antar jemput Gunung Ciremai PP Rp600.000, rental mobil wisata Cirebon.",
        body,
        hero=page_hero("Layanan & Tarif Moegi Trip",
                       "Paket wisata Cirebon, Kuningan, dan Majalengka dengan tarif jelas per perjalanan. Pilih paket, lalu booking lewat WhatsApp.",
                       "Layanan & Tarif")))


def build_open_trip():
    itinerary = [
        ("08.00", "Terasering Panyaweuyan",
         "Menikmati hamparan terasering hijau khas Majalengka di pagi hari."),
        ("09.30", "Curug Ibun Pelangi",
         "Bermain air dan berfoto di air terjun Curug Ibun Pelangi."),
        ("12.15", "Makan Siang Nasi Liwet di Sinapeul",
         "Istirahat dan makan siang nasi liwet bersama rombongan."),
        ("14.30", "Situ Cipanten",
         "Bersantai dan berfoto di danau Situ Cipanten yang jernih."),
        ("16.30", "Pulang ke Bandung",
         "Perjalanan kembali ke Bandung, perkiraan tiba pukul 19.30–20.30."),
    ]
    timeline = "".join(
        f'<li><span class="t">{t}</span><span class="dot"></span>'
        f'<span class="what"><strong>{w}</strong>{d}</span></li>'
        for t, w, d in itinerary
    )
    termasuk = [
        "Transportasi + sopir",
        "BBM, tol, dan parkir",
        "Tiket wisata",
        "Makan siang nasi liwet di Sinapeul",
        "Free jasa foto kamera DSLR",
        "Free air mineral",
    ]
    meeting = [
        "McDonald's Cibiru",
        "Sekitar Pintu Tol Pasteur",
        "Sekitar Pintu Tol Buah Batu",
        "Jatinangor (Unpad)",
        "Alun-Alun Tanjungsari",
    ]
    tick = lambda items: "".join(f"<li>{i}</li>" for i in items)
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Open Trip</span>
<h2>Open Trip Jelajah Majalengka dari Bandung</h2>
<p class="lead">One day trip berangkat dari Bandung menjelajahi Terasering
Panyaweuyan, Curug Ibun Pelangi, makan siang nasi liwet di Sinapeul, dan
Situ Cipanten. Kuota hanya 6 orang, jadi kursi cepat habis.</p></div>
<dl class="spec reveal">
<div><dt>Harga</dt><dd>Rp330.000/orang</dd></div>
<div><dt>Kuota</dt><dd>6 orang</dd></div>
<div><dt>Pilihan Tanggal</dt><dd>1, 3, 5, dan 10 Januari 2027</dd></div>
<div><dt>Berangkat Dari</dt><dd>Bandung (one day trip)</dd></div>
</dl>
<p class="center reveal" style="margin-top:26px">
<a class="btn wa" href="#pesan">Pesan Kursi Sekarang</a></p>
<div class="grid">
<article class="card reveal">
{img_tag("destinasi-terasering-panyaweuyan", "Terasering Panyaweuyan, Majalengka")}{credit("destinasi-terasering-panyaweuyan")}
<div class="body"><h3>Terasering Panyaweuyan</h3>
<p>Sawah terasering berundak mengikuti kontur bukit, ikon wisata Majalengka.</p></div></article>
<article class="card reveal">
{img_tag("destinasi-situ-cipanten", "Situ Cipanten, Majalengka")}{credit("destinasi-situ-cipanten")}
<div class="body"><h3>Situ Cipanten</h3>
<p>Danau jernih dikelilingi pepohonan, penutup santai sebelum pulang ke Bandung.</p></div></article>
</div>
</div></section>

<section class="alt"><div class="wrap" style="max-width:860px">
<div class="center reveal"><span class="eyebrow">Itinerary</span>
<h2>Rundown Sehari Jelajah Majalengka</h2></div>
<article class="itin reveal" style="margin-top:30px">
<ul class="timeline">{timeline}</ul>
</article>
</div></section>

<section><div class="wrap">
<div class="grid" style="margin-top:0">
<article class="card reveal"><div class="body">
<h3>Sudah Termasuk</h3>
<ul class="tick">{tick(termasuk)}</ul>
</div></article>
<article class="card reveal"><div class="body">
<h3>Titik Kumpul di Bandung</h3>
<ul class="tick">{tick(meeting)}</ul>
<p class="note">Pilih titik kumpul terdekat saat mengisi form pemesanan.</p>
</div></article>
<article class="card reveal"><div class="body">
<h3>Pilih Kursi &amp; Pembayaran DP</h3>
<ul class="tick">
<li>Pilih sendiri kursi Anda pada denah mobil di form pemesanan; kursi yang sudah terbooking tidak bisa dipilih.</li>
<li>Kursi 1 di depan, di samping sopir, ada tambahan biaya Rp25.000.</li>
<li>Pembayaran DP 20% dari total ke rekening BCA; detail rekening tampil di form pemesanan.</li>
<li>Unggah screenshot bukti pembayaran DP (JPG) di form, lalu data pemesanan terkirim ke WhatsApp Moegi Trip.</li>
</ul>
</div></article>
</div>
</div></section>

<section class="alt" id="pesan"><div class="wrap" style="max-width:860px">
<div class="center reveal"><span class="eyebrow">Pemesanan</span>
<h2>Pesan Kursi Open Trip</h2>
<p class="lead">Isi data diri, pilih tanggal, titik kumpul, dan kursi pada
denah, bayar DP 20%, unggah bukti pembayarannya, lalu kirim. Data Anda
langsung masuk ke WhatsApp Moegi Trip 0877-3000-0373.</p></div>
<div class="booking-cta reveal">
<h3>Cara Pesan Kursi Anda</h3>
<ol class="booking-steps">
<li>Ketuk tombol <strong>Buka Form Pemesanan</strong> di bawah ini.</li>
<li>Pilih tanggal <strong>1, 3, 5, atau 10 Januari 2027</strong>, titik kumpul
di Bandung, dan kursi Anda pada denah mobil. Kursi 1 di depan ada tambahan
biaya Rp25.000; kursi yang sudah terbooking tidak bisa dipilih.</li>
<li>Isi data diri, transfer <strong>DP 20%</strong> ke rekening BCA (detail
rekening tampil di form pemesanan), lalu unggah bukti pembayarannya (JPG).</li>
<li>Kirim — data pemesanan Anda langsung masuk ke WhatsApp Moegi Trip
0877-3000-0373. Lampirkan juga screenshot bukti pembayaran di chat yang sama.</li>
</ol>
<p class="center" style="margin:0">
<a class="btn light" href="{OPEN_TRIP_FORM_URL}" target="_blank" rel="noopener">Buka Form Pemesanan</a></p>
<p class="center note">Kuota hanya 6 kursi per tanggal keberangkatan —
amankan kursi Anda sebelum habis.</p>
</div>
</div></section>
{cta_band()}
"""
    ld = {
        "@context": "https://schema.org", "@type": "TouristTrip",
        "name": "Open Trip Jelajah Majalengka dari Bandung",
        "description": ("One day trip dari Bandung ke Terasering Panyaweuyan, "
                        "Curug Ibun Pelangi, makan siang nasi liwet Sinapeul, "
                        "dan Situ Cipanten. Kuota 6 orang."),
        "touristType": "Wisata alam",
        "itinerary": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": w}
                for i, (_, w, _) in enumerate(itinerary)
            ],
        },
        "offers": {
            "@type": "Offer", "price": "330000", "priceCurrency": "IDR",
            "availability": "https://schema.org/InStock",
            "url": SITE + "/open-trip/",
        },
        "provider": {"@type": "TravelAgency", "name": "Moegi Trip",
                     "url": SITE + "/", "telephone": "+6287730000373"},
    }
    URLS.append(page(
        "/open-trip/",
        "Open Trip Jelajah Majalengka dari Bandung — Rp330.000/Orang | Moegi Trip",
        "Open trip Majalengka one day trip dari Bandung: Terasering Panyaweuyan, Curug Ibun Pelangi, nasi liwet Sinapeul, Situ Cipanten. Rp330.000/orang, kuota 6, tanggal 1, 3, 5, 10 Januari 2027. Pilih kursi dan pesan online, DP 20%.",
        body,
        hero=page_hero("Open Trip Jelajah Majalengka",
                       "One day trip dari Bandung, Rp330.000/orang, kuota hanya 6 orang. Pilih kursi Anda dan pesan lewat form pemesanan online.",
                       "Open Trip"),
        extra_ld=[ld], og_img="destinasi-terasering-panyaweuyan"))


def build_destinasi():
    body = ""
    for city in DESTINATIONS:
        alt = ' class="alt"' if city == "Kuningan" else ""
        body += f"""
<section{alt}><div class="wrap">
<span class="eyebrow">Wisata {city}</span>
<h2>Destinasi Wisata {city}</h2>
<p class="lead">Destinasi {city} yang bisa dikunjungi dengan private trip Moegi Trip,
sendiri atau digabung dengan destinasi lain dalam satu rute.</p>
{destination_cards(city)}
</div></section>"""
    body += f"""
<section class="alt"><div class="wrap" style="max-width:860px">
<h2>Rute Favorit: Kuningan–Majalengka</h2>
<p>Rute private trip Moegi Trip yang paling sering dipesan adalah Kuningan–Majalengka:
<strong>Telaga Cicerem, Waduk Darma, dan Curug Putri</strong>, ditambah destinasi lain sesuai waktu.
Tamu menyukai udara sejuknya, waktu yang fleksibel, dan kamera DSLR yang bisa dipakai gratis selama trip.</p>
<p>Baca gambaran rutenya di artikel
<a href="/artikel/private-trip-kuningan-sehari-dari-cirebon/">Private Trip Kuningan Sehari dari Cirebon</a>,
atau lihat <a href="/rute/">contoh itinerary</a> untuk tiga wilayah.</p>
<p><a class="btn wa" href="{wa_msg('Private Trip Kuningan–Majalengka')}">Booking Rute Kuningan–Majalengka</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/destinasi/",
        "Destinasi Wisata Cirebon, Kuningan & Majalengka — Moegi Trip",
        "Destinasi wisata Cirebon (Keraton Kasepuhan, Gua Sunyaragi, Batik Trusmi, kuliner nasi jamblang), Kuningan (Telaga Biru Cicerem, Waduk Darma, Sungai Cipaniis, Curug Putri, Curug Sidomba, Woodland, Cibulan, Gedung Linggarjati, Arunika), dan Majalengka (Terasering Panyaweuyan, Curug Muara Jaya, Situ Cipanten, Curug Ibun Pelangi) bersama Moegi Trip.",
        body,
        hero=page_hero("Destinasi Wisata Cirebon, Kuningan & Majalengka",
                       "Telaga, curug, keraton, kuliner, sampai terasering — semua bisa dijelajahi dengan private trip yang fleksibel.",
                       "Destinasi")))


def build_rute():
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Contoh Itinerary</span>
<h2>Tiga Contoh Rute Perjalanan Sehari</h2>
<p class="lead">Itinerary berikut adalah contoh dan dapat disesuaikan dengan kondisi perjalanan
serta permintaan pelanggan. Urutan dan lama berhenti di tiap titik fleksibel.</p></div>
{itinerary_cards()}
</div></section>

<section class="alt"><div class="wrap rute-copy" style="max-width:860px">
<h2>Rute Terlaris: Kuningan – Majalengka</h2>
<p>Rute yang paling sering dibooking tamu Moegi Trip adalah rute Kuningan – Majalengka, dengan pemberhentian utama di <strong>Telaga Cicerem, Waduk Darma, dan Curug Putri</strong>, ditambah destinasi lain sesuai waktu yang tersedia.</p>
<p>Private trip selama 12 jam dikenakan tarif Rp650.000, dan tarif tersebut sudah termasuk BBM, driver, dan parkir.</p>
<p>Baca gambaran lengkapnya pada artikel <a href="/artikel/private-trip-kuningan-sehari-dari-cirebon/">Private Trip Kuningan Sehari dari Cirebon</a>. Untuk pendaki, tersedia layanan <a href="/layanan/#antar-jemput-gunung-ciremai">antar jemput Gunung Ciremai</a>, yang juga dibahas pada artikel <a href="/artikel/antar-jemput-gunung-ciremai-dari-cirebon/">Antar Jemput Gunung Ciremai dari Cirebon</a>.</p>
<h2 style="margin-top:1.6em">Request Rute Sendiri</h2>
<p>Punya daftar destinasi sendiri di Cirebon, Kuningan, atau Majalengka? Sampaikan daftar tersebut lewat WhatsApp.</p>
<p>Admin akan membantu menyusun urutan rute yang masuk akal dalam durasi paket, lalu mengonfirmasi tarifnya sebelum perjalanan dimulai.</p>
<p style="margin-top:24px"><a class="btn wa" href="{wa_msg()}">Diskusikan Rute via WhatsApp</a>&nbsp;
<a class="btn ghost" href="/destinasi/">Lihat Semua Destinasi</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/rute/",
        "Rute & Contoh Itinerary — Moegi Trip | One Day Trip Kuningan, City Tour Cirebon, Explore Majalengka",
        "Contoh itinerary Moegi Trip: one day trip Kuningan (Telaga Cicerem, Waduk Darma, Curug Putri), city tour Cirebon, dan explore Majalengka. Itinerary contoh, dapat disesuaikan dengan permintaan pelanggan.",
        body,
        hero=page_hero("Rute & Contoh Itinerary",
                       "Gambaran perjalanan sehari di Kuningan, Cirebon, dan Majalengka. Semua rute fleksibel dan bisa disesuaikan.",
                       "Rute & Itinerary")))


def build_galeri():
    cats = [("semua", "Semua"), ("private-trip", "Private Trip"),
            ("family-trip", "Family Trip"), ("wisata-alam", "Wisata Alam"),
            ("wisata-kuliner", "Wisata Kuliner"), ("trip-mancing", "Trip Mancing"),
            ("kendaraan", "Kendaraan")]
    items = [
        ("destinasi-telaga-cicerem", "private-trip"), ("destinasi-curug-putri", "wisata-alam"),
        ("destinasi-gunung-ciremai", "wisata-alam"), ("destinasi-keraton-kasepuhan", "private-trip"),
        ("destinasi-gua-sunyaragi", "private-trip"), ("destinasi-batik-trusmi", "private-trip"),
        ("destinasi-kuliner-jamblang", "wisata-kuliner"),
        ("destinasi-terasering-panyaweuyan", "wisata-alam"),
        ("destinasi-curug-muara-jaya", "wisata-alam"), ("destinasi-situ-cipanten", "family-trip"),
        ("keluarga", "family-trip"), ("mancing", "trip-mancing"),
        ("perjalanan", "private-trip"), ("kuliner", "wisata-kuliner"),
    ]
    caps = {"keluarga": "Wisata keluarga bersama Moegi Trip",
            "mancing": "Trip mancing Moegi Trip",
            "perjalanan": "Perjalanan wisata Moegi Trip",
            "kuliner": "Wisata kuliner Cirebon"}
    figs = ""
    for img, cat in items:
        cap = PHOTOS[img][0] if img in PHOTOS else caps.get(img, "Moegi Trip")
        figs += (f'<figure class="gal-item reveal" data-cat="{cat}">'
                 f"{img_tag(img, cap, cls='')}"
                 f"<figcaption>{cap}{credit(img)}</figcaption></figure>")
    # PLACEHOLDER ADMIN: ganti kartu ini dengan foto kendaraan asli Moegi Trip.
    figs += """<figure class="gal-item reveal" data-cat="kendaraan">
<div class="placeholder" style="height:250px;display:grid;place-items:center;text-align:center">
<p style="margin:0">🚗<br><strong>Foto kendaraan menyusul</strong><br>
Hubungi admin untuk info kendaraan yang disiapkan untuk rombongan Anda.</p></div>
<figcaption>Kendaraan Moegi Trip</figcaption></figure>"""
    buttons = "".join(
        f'<button type="button" data-filter="{k}"{" class=\"active\"" if k == "semua" else ""}>{label}</button>'
        for k, label in cats
    )
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Galeri Perjalanan</span>
<h2>Dokumentasi Destinasi &amp; Perjalanan</h2>
<p class="lead">Foto destinasi dari media sosial dengan sumber tercantum kecil di bawah tiap foto.
Konten terbaru ada di Instagram <a href="{IG}">{IG_HANDLE}</a>.</p></div>
<div class="filters" role="group" aria-label="Filter kategori galeri">{buttons}</div>
<div class="grid">{figs}</div>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/galeri/",
        "Galeri — Moegi Trip | Destinasi Cirebon, Kuningan, Majalengka",
        "Galeri Moegi Trip: private trip, family trip, wisata alam, wisata kuliner Cirebon, dan trip mancing di Cirebon, Kuningan, dan Majalengka.",
        body,
        hero=page_hero("Galeri Perjalanan Moegi Trip",
                       "Destinasi dan momen perjalanan di Cirebon, Kuningan, dan Majalengka.",
                       "Galeri")))


def build_cara_booking():
    steps = [
        ("Pilih Paket Wisata", "Lihat daftar <a href='/layanan/'>paket dan tarif</a>, atau tentukan destinasi yang ingin dikunjungi."),
        ("Hubungi Admin via WhatsApp", "Chat <a href='" + wa_msg() + "'>0877-3000-0373</a> untuk konsultasi dan booking."),
        ("Diskusikan Rencana Perjalanan", "Sampaikan destinasi, tanggal, jumlah peserta, dan titik penjemputan yang diinginkan."),
        ("Konfirmasi Harga dan Fasilitas", "Admin mengonfirmasi tarif, fasilitas yang termasuk, dan ketersediaan tanggal sebelum berangkat."),
        ("Pembayaran DP", "Lakukan pembayaran DP sebesar <strong>20% dari total tarif</strong> untuk mengunci jadwal perjalanan Anda. Sisa pembayaran dan cara pelunasannya dikonfirmasi admin saat booking."),
        ("Terima Konfirmasi Booking", "Setelah pembayaran, Anda menerima konfirmasi booking dari admin."),
        ("Nikmati Perjalanan", "Driver menjemput di titik yang disepakati. Tinggal duduk dan nikmati perjalanan bersama Moegi Trip."),
    ]
    cards = "".join(
        f'<article class="step reveal"><div class="no">{i}</div><h3>{t}</h3><p>{d}</p></article>'
        for i, (t, d) in enumerate(steps, 1)
    )
    body = f"""
<section><div class="wrap">
<div class="center reveal"><span class="eyebrow">Cara Booking</span>
<h2>Tujuh Langkah Booking Moegi Trip</h2>
<p class="lead">Semua proses booking dilakukan lewat WhatsApp, tanpa formulir rumit.</p></div>
<div class="steps">{cards}</div>
<p class="center" style="margin-top:34px"><a class="btn wa" href="{wa_msg()}">Mulai Booking via WhatsApp</a></p>
</div></section>

<section class="alt"><div class="wrap" style="max-width:860px">
<h2>Kebijakan Pembayaran, Pembatalan &amp; Perubahan Jadwal</h2>
<div class="reveal">
<p><strong>Pembayaran DP adalah sebesar 20% dari total tarif</strong> paket yang dipilih.
DP dibayarkan setelah harga dan fasilitas dikonfirmasi admin, sebagai tanda jadi untuk
mengunci jadwal perjalanan Anda. Cara pembayaran dan ketentuan pelunasan sisanya
dikonfirmasi admin saat booking.</p>
<!-- PLACEHOLDER ADMIN: isi ketentuan resmi pembatalan dan perubahan
     jadwal di bagian ini bila sudah ditetapkan. -->
<div class="placeholder">
<p style="margin:0">Ketentuan pembatalan dan perubahan jadwal dikonfirmasi admin saat booking.
Jika ada perubahan rencana, segera hubungi admin lewat
<a href="{wa_msg()}">WhatsApp 0877-3000-0373</a> agar bisa dibicarakan solusinya.</p></div>
</div>
<p style="margin-top:22px">Masih ada pertanyaan? Lihat halaman <a href="/faq/">FAQ</a>
atau langsung chat admin.</p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/cara-booking/",
        "Cara Booking — Moegi Trip | Booking Private Trip via WhatsApp",
        "Cara booking Moegi Trip: pilih paket wisata, hubungi admin WhatsApp 0877-3000-0373, diskusikan destinasi dan tanggal, konfirmasi harga, pembayaran DP 20% dari total tarif, terima konfirmasi booking, lalu berangkat.",
        body,
        hero=page_hero("Cara Booking Moegi Trip",
                       "Booking private trip, wisata keluarga, sampai antar jemput Gunung Ciremai cukup lewat WhatsApp.",
                       "Cara Booking")))


def build_faq():
    body = f"""
<section><div class="wrap" style="max-width:860px">
<div class="center reveal"><span class="eyebrow">FAQ</span>
<h2>Pertanyaan yang Sering Diajukan</h2>
<p class="lead">Jawaban berdasarkan informasi resmi Moegi Trip. Hal yang bergantung pada
jumlah peserta dan tanggal dikonfirmasi admin saat booking.</p></div>
{faq_items(FAQS)}
<p class="center" style="margin-top:26px">
<a class="btn wa" href="{wa_msg()}">Tanya Admin via WhatsApp</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/faq/",
        "FAQ — Moegi Trip | Tarif, Kapasitas, DP, dan Cara Booking Private Trip",
        "Pertanyaan umum Moegi Trip: harga per mobil atau per orang, kapasitas penumpang, request destinasi, penjemputan, tiket masuk, booking mendadak, DP, pembatalan, rombongan, dan dokumentasi foto.",
        body,
        hero=page_hero("Pertanyaan yang Sering Diajukan",
                       "Semua yang perlu diketahui sebelum booking private trip bersama Moegi Trip.",
                       "FAQ"),
        extra_ld=[faq_ld(FAQS)]))


def build_kontak():
    options = "".join(
        f'<option value="{p["name"]}">{p["name"]} — {p["price"]}</option>' for p in PACKAGES
    ) + '<option value="Private Trip Luar Kota Cirebon">Private Trip Luar Kota Cirebon (Bandung / Jakarta / Pangandaran / Yogyakarta)</option>' \
        '<option value="Rental Mobil Wisata">Rental Mobil Wisata</option>' \
        '<option value="Lainnya / konsultasi rute">Lainnya / konsultasi rute</option>'
    tiktok_card = (
        f'<p><a href="https://www.tiktok.com/@{TIKTOK_HANDLE.lstrip("@")}">{TIKTOK_HANDLE}</a></p>'
        if TIKTOK_HANDLE else
        '<p class="note">Akun TikTok Moegi Trip segera hadir. Sementara itu, ikuti Instagram kami.</p>'
    )
    body = f"""
<section><div class="wrap">
<div class="grid" style="margin-top:0;align-items:start">
<div class="reveal">
<span class="eyebrow">Kontak Moegi Trip</span>
<h2>Konsultasi &amp; Booking Perjalanan</h2>
<p class="lead">Ceritakan rencana perjalanan Anda, admin membantu menyusun rute
dan mengonfirmasi tarif serta ketersediaan tanggal.</p>
<div class="grid" style="grid-template-columns:1fr;margin-top:24px">
<article class="card"><div class="body"><div class="icon">💬</div>
<h3>WhatsApp Booking</h3>
<p class="price">0877-3000-0373</p>
<p>Untuk tanya tarif, tanggal kosong, dan susun rute.</p>
<div class="foot"><a class="btn wa small" href="{wa_msg()}">Chat Sekarang</a></div>
</div></article>
<article class="card"><div class="body"><div class="icon">📸</div>
<h3>Instagram</h3>
<p><a href="{IG}">{IG_HANDLE}</a></p>
<p>Konten rute, destinasi, dan info trip terbaru.</p>
</div></article>
<article class="card"><div class="body"><div class="icon">🎵</div>
<h3>TikTok</h3>
{tiktok_card}
</div></article>
<article class="card"><div class="body"><div class="icon">🗺️</div>
<h3>Google Maps</h3>
<p><a href="{GMAPS_URL}">Petunjuk Arah ke Moegi Trip</a></p>
<p>Buka lokasi Moegi Trip di Google Maps untuk petunjuk arah.</p>
</div></article>
<article class="card"><div class="body"><div class="icon">📍</div>
<h3>Area Layanan</h3>
<p>Cirebon, Kuningan, dan Majalengka, termasuk antar jemput Gunung Ciremai dari Cirebon.
Titik penjemputan sesuai kesepakatan saat booking.</p>
</div></article>
</div>
</div>
<div class="reveal">
<form class="consult" id="form-konsultasi">
<h3 style="margin-bottom:4px">Formulir Konsultasi Perjalanan</h3>
<p class="note">Isi formulir ini, lalu kirim — pesan akan diteruskan ke WhatsApp admin Moegi Trip.</p>
<label for="f-nama">Nama</label>
<input id="f-nama" type="text" placeholder="Nama Anda" autocomplete="name">
<label for="f-paket">Paket wisata</label>
<select id="f-paket">{options}</select>
<label for="f-tanggal">Tanggal perjalanan</label>
<input id="f-tanggal" type="date">
<label for="f-peserta">Jumlah peserta</label>
<input id="f-peserta" type="number" min="1" placeholder="Contoh: 6">
<label for="f-jemput">Lokasi penjemputan</label>
<input id="f-jemput" type="text" placeholder="Contoh: Stasiun Cirebon / hotel / alamat rumah">
<label for="f-destinasi">Destinasi yang diinginkan</label>
<textarea id="f-destinasi" rows="3" placeholder="Contoh: Telaga Cicerem, Waduk Darma, Curug Putri"></textarea>
<p style="margin-top:22px"><button class="btn wa" type="submit" style="border:none;cursor:pointer;font:inherit">
Kirim via WhatsApp</button></p>
</form>
</div>
</div>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/kontak/",
        "Kontak — Moegi Trip | Booking WhatsApp 0877-3000-0373",
        "Kontak Moegi Trip: WhatsApp booking 0877-3000-0373, Instagram @tourandtravelguidecirebon, area layanan Cirebon, Kuningan, dan Majalengka. Isi formulir konsultasi perjalanan dan kirim via WhatsApp.",
        body,
        hero=page_hero("Kontak Moegi Trip",
                       "Konsultasi rute, tarif, dan ketersediaan tanggal langsung dengan admin.",
                       "Kontak")))


def build_artikel():
    # Isi artikel dipertahankan dari versi live 14 Des 2026, URL tidak berubah.
    kuningan = f"""
<section><div class="wrap article">
<p class="crumbs" style="color:var(--mut)"><a href="/">Beranda</a> › <a href="/rute/">Rute &amp; Itinerary</a> › Artikel</p>
<h1 style="font-size:clamp(28px,4.6vw,42px)">Private Trip Kuningan Sehari dari Cirebon: Telaga Cicerem, Waduk Darma, dan Curug Putri</h1>
<p>Kuningan adalah tujuan favorit keluarga dari Cirebon yang ingin udara sejuk tanpa perjalanan terlalu jauh. Rute Kuningan–Majalengka juga merupakan rute private trip Moegi Trip yang paling sering dipesan. Tamu biasanya menyukai tiga hal: udara yang sejuk, waktu yang fleksibel, dan kamera DSLR yang bisa dipakai gratis selama perjalanan.</p>
<p>Artikel ini memberi gambaran urutan rute sehari yang paling sering dipilih, supaya keluarga bisa membayangkan perjalanan sebelum berangkat. Urutannya tidak kaku — rute dan lama berhenti di setiap titik bisa disesuaikan dengan kebutuhan rombongan.</p>
<h2>Telaga Cicerem</h2>
<p>Telaga Cicerem dikenal dengan airnya yang jernih dan suasana yang tenang. Titik ini cocok sebagai pemberhentian pertama untuk berjalan santai, berfoto, dan menikmati udara pagi Kuningan sebelum melanjutkan perjalanan.</p>
{photo_fig("destinasi-telaga-cicerem")}
<h2>Waduk Darma</h2>
<p>Waduk Darma memberi pemandangan air yang luas dengan latar perbukitan. Bagi keluarga, titik ini enak untuk berhenti lebih lama: duduk santai, menikmati pemandangan, dan berfoto bersama rombongan.</p>
<h2>Curug Putri</h2>
<p>Curug Putri di kawasan Palutungan menjadi penutup rute yang menyegarkan. Udara di sekitar curug sejuk, dan suasananya berbeda dari dua titik sebelumnya, sehingga satu hari perjalanan terasa lengkap: telaga, waduk, lalu air terjun.</p>
{photo_fig("destinasi-curug-putri")}
<h2>Kenapa memakai private trip?</h2>
<p>Dengan private trip, keluarga tidak perlu menyetir sendiri, mencari parkir di setiap titik, atau mengejar jadwal rombongan lain. Berangkat dan pulang mengikuti waktu rombongan sendiri, dan urutan destinasi bisa diubah di tengah jalan sesuai kondisi keluarga.</p>
<p>Private trip Moegi Trip berjalan 12 jam untuk area Kuningan, Cirebon, atau Majalengka dengan tarif Rp650.000, sudah termasuk BBM, driver, dan parkir. Selama trip, tamu juga bisa memakai DSLR gratis untuk dokumentasi keluarga.</p>
<p>Untuk keluarga yang ingin liburan lebih santai, tersedia juga Paket Libur Keluarga Rp750.000. Rincian semua layanan bisa dilihat di halaman <a href="/layanan/">Layanan &amp; Tarif</a>, pilihan destinasi lain ada di halaman <a href="/destinasi/">Destinasi Wisata</a>, dan contoh itinerary ada di halaman <a href="/rute/">Rute &amp; Itinerary</a>.</p>
<h2>Cara booking</h2>
<p>Chat WhatsApp Moegi Trip di 0877-3000-0373, sebutkan tanggal, jumlah rombongan, dan titik jemput. Tarif dan ketersediaan tanggal dikonfirmasi sebelum berangkat.</p>
<p><a class="btn wa" href="{wa_msg('Private Trip Kuningan Sehari dari Cirebon')}">Booking Rute Ini via WhatsApp</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/artikel/private-trip-kuningan-sehari-dari-cirebon/",
        "Private Trip Kuningan Sehari dari Cirebon — Telaga Cicerem, Waduk Darma, Curug Putri | Moegi Trip",
        "Rute private trip Kuningan sehari dari Cirebon bersama Moegi Trip: Telaga Cicerem, Waduk Darma, dan Curug Putri. Mobil plus driver 12 jam Rp650.000 termasuk BBM dan parkir, waktu fleksibel, DSLR gratis selama trip.",
        kuningan, og_img="destinasi-telaga-cicerem"))

    ciremai = f"""
<section><div class="wrap article">
<p class="crumbs" style="color:var(--mut)"><a href="/">Beranda</a> › <a href="/layanan/#antar-jemput-gunung-ciremai">Antar Jemput Gunung Ciremai</a> › Artikel</p>
<h1 style="font-size:clamp(28px,4.6vw,42px)">Antar Jemput Gunung Ciremai dari Cirebon: Tarif Pulang-Pergi dan Sekali Antar</h1>
{photo_fig("destinasi-gunung-ciremai")}
<p style="margin-top:18px">Bagi pendaki yang berangkat dari Cirebon, urusan menuju basecamp Gunung Ciremai sering jadi bagian yang paling merepotkan: harus mengatur kendaraan sendiri sebelum pendakian, lalu memikirkan kendaraan pulang saat badan sudah lelah turun gunung.</p>
<p>Moegi Trip menyediakan layanan antar jemput Gunung Ciremai dari Cirebon, supaya rombongan bisa fokus ke pendakiannya dan urusan perjalanan diserahkan ke driver.</p>
<h2>Tarif antar jemput Gunung Ciremai</h2>
<ul class="tick">
<li><strong>Pulang-pergi (PP): Rp600.000</strong> — diantar dari Cirebon ke basecamp, lalu dijemput kembali setelah turun.</li>
<li><strong>Sekali antar: Rp400.000</strong> — untuk rombongan yang hanya membutuhkan keberangkatan dari Cirebon ke basecamp.</li>
</ul>
<p>Untuk rombongan yang membutuhkan lebih dari sekadar antar jemput, tersedia juga paket lengkap kebutuhan pendaki yang bisa dinegosiasikan langsung lewat WhatsApp, menyesuaikan kebutuhan rombongan.</p>
<h2>Kenapa memakai antar jemput?</h2>
<p>Dengan antar jemput, rombongan tidak perlu menyetir sendiri dalam keadaan lelah setelah pendakian, dan tidak perlu menitipkan kendaraan selama berada di gunung. Titik jemput dan jadwal keberangkatan dikonfirmasi sejak awal, jadi rombongan tinggal menyiapkan perlengkapan pendakian.</p>
<p>Layanan ini melengkapi layanan Moegi Trip lainnya, seperti <a href="/layanan/#private-trip-12-jam">Private Trip 12 jam</a> untuk rute Kuningan, Cirebon, dan Majalengka. Pilihan destinasi lain bisa dilihat di halaman <a href="/destinasi/">Destinasi Wisata</a>.</p>
<h2>Cara booking</h2>
<p>Chat WhatsApp Moegi Trip di 0877-3000-0373, sebutkan tanggal keberangkatan, jumlah rombongan, dan titik jemput di Cirebon. Tarif dan ketersediaan tanggal dikonfirmasi sebelum berangkat.</p>
<p><a class="btn wa" href="{wa_msg('Antar Jemput Gunung Ciremai')}">Booking Antar Jemput via WhatsApp</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/artikel/antar-jemput-gunung-ciremai-dari-cirebon/",
        "Antar Jemput Gunung Ciremai dari Cirebon — Tarif PP Rp600.000 | Moegi Trip",
        "Antar jemput Gunung Ciremai dari Cirebon bersama Moegi Trip: pulang-pergi Rp600.000, sekali antar Rp400.000. Paket lengkap kebutuhan pendaki bisa dinegosiasikan. Booking WA 0877-3000-0373.",
        ciremai, og_img="destinasi-gunung-ciremai"))

    # Artikel SEO 21 Des 2026, keyword target Fredy: "Paket Wisata
    # Keluarga Kuningan" dan "Wisata Keluarga di Kuningan". Harga tiket
    # destinasi adalah perkiraan dari sumber web 21 Des 2026, ditulis
    # sebagai perkiraan yang bisa berubah di loket.
    keluarga_faq = [
        ("Berapa tarif paket wisata keluarga Kuningan di Moegi Trip?",
         "Paket Libur Keluarga Rp750.000 per trip, bukan per orang. Booking cukup DP 20%. Pada peak season 24 Desember 2026 sampai 3 Januari 2027 tarifnya Rp940.000. Di luar tanggal itu tarif berlaku normal."),
        ("Apakah tiket masuk destinasi sudah termasuk tarif trip?",
         "Belum. Tiket masuk tiap destinasi dibayar sendiri di loket; harga yang disebut di artikel ini perkiraan dan bisa berubah, terutama pada musim liburan."),
        ("Bisa mengubah urutan atau pilihan destinasi?",
         "Bisa. Rute wisata keluarga di Kuningan ini gambaran urutan yang enak seharian, bukan jadwal kaku. Urutan, lama berhenti, dan pilihan destinasi bisa disesuaikan dengan kebutuhan keluarga, misalnya mengganti Cibulan dengan Gedung Perundingan Linggarjati yang lebih santai."),
        ("Bagaimana cara booking paket wisata keluarga Kuningan?",
         "Chat WhatsApp Moegi Trip di 0877-3000-0373, sebutkan tanggal perjalanan, jumlah rombongan, titik jemput, dan destinasi yang diinginkan. Tarif dan ketersediaan tanggal dikonfirmasi sebelum berangkat, lalu booking diamankan dengan DP 20%."),
    ]
    keluarga = f"""
<section><div class="wrap article">
<p class="crumbs" style="color:var(--mut)"><a href="/">Beranda</a> › <a href="/rute/">Rute &amp; Itinerary</a> › Artikel</p>
<h1 style="font-size:clamp(28px,4.6vw,42px)">Paket Wisata Keluarga Kuningan: Rute Seharian Telaga Cicerem, Woodland, Cibulan, dan Arunika</h1>
<p>Mencari <strong>paket wisata keluarga Kuningan</strong> yang bisa tuntas seharian tanpa membuat anak dan orang tua kelelahan? Kuncinya memilih destinasi yang searah dalam satu klaster, bukan loncat-loncat antarwilayah. Rute wisata keluarga di Kuningan berikut ini menyusuri sisi utara Kuningan dari Cirebon: pagi di telaga, siang anak-anak bermain, sore berendam, lalu ditutup makan santai menghadap Gunung Ciremai.</p>
<p>Empat titik ini cukup untuk satu hari penuh dengan tempo keluarga. Urutannya tidak kaku — rute dan lama berhenti di setiap titik bisa disesuaikan dengan kebutuhan rombongan. Harga tiket masuk yang disebut di artikel ini adalah perkiraan dari informasi publik per Desember 2026 dan bisa berubah di loket, terutama pada musim liburan.</p>
<h2>1. Telaga Biru Cicerem — pagi yang jernih</h2>
<p>Berangkat pagi dari Cirebon dan jadikan Telaga Biru Cicerem di Desa Kaduela, Kecamatan Pasawahan, pemberhentian pertama. Usahakan tiba sebelum pukul 10.00: cahaya di permukaan air paling bagus dan antrean ayunan gantung berlatar telaga belum panjang. Airnya jernih berwarna hijau toska, ikan terlihat dari tepi, dan anak-anak senang mengamatinya dari dekat.</p>
{photo_fig("artikel-telaga-cicerem-keluarga", alt="Ayunan gantung di atas air biru Telaga Biru Cicerem Kuningan, destinasi paket wisata keluarga Kuningan")}
<p>Tiket masuknya sekitar Rp15.000–20.000 per orang, buka setiap hari pukul 08.00–17.00. Luangkan sekitar satu sampai satu setengah jam untuk berjalan santai dan berfoto, lalu lanjutkan perjalanan sebelum telaga makin ramai.</p>
<h2>2. Woodland Kuningan — jatah anak-anak bermain</h2>
<p>Dari Cicerem, perjalanan berlanjut ke Woodland di Desa Setianegara, Kecamatan Cilimus. Inilah pemberhentian favorit anak-anak dalam rute wisata keluarga di Kuningan: perosotan pelangi, kolam renang di tengah hutan pinus, flying fox, panahan, dan outbound. Orang tua bisa duduk piknik di bawah pepohonan yang sejuk sambil mengawasi anak bermain.</p>
<p>Tiket masuknya sekitar Rp15.000 pada hari biasa dan Rp20.000 pada akhir pekan atau hari libur, dengan wahana tambahan berbayar. Siapkan baju ganti bila anak ingin berenang, dan beri waktu sekitar dua jam supaya anak tidak merasa buru-buru.</p>
<h2>3. Objek Wisata Cibulan — berendam bareng ikan dewa</h2>
<p>Sore harinya, mampir ke Objek Wisata Cibulan di Desa Manis Kidul, Kecamatan Jalaksana. Kolam alami legendaris ini dihuni ikan dewa yang jinak, dialiri tujuh mata air, dan menyediakan pemandian air hangat untuk yang ingin lebih rileks. Suasananya klasik dan teduh, cocok untuk menurunkan tempo setelah anak-anak puas bermain di Woodland.</p>
<p>Tiket masuknya sekitar Rp22.000 untuk dewasa dan Rp20.000 untuk anak, buka setiap hari pukul 08.00–17.00. Karena tutup pukul 17.00, atur waktu agar tiba sebelum sore terlalu larut.</p>
<h2>4. Joglo Arunika — penutup menghadap Gunung Ciremai</h2>
<p>Penutup hari paling enak di Joglo Arunika, kawasan Palutungan, Desa Cisantana, Kecamatan Cigugur. Tempat makan bernuansa Jepang ini menghadap langsung ke Gunung Ciremai dengan udara sejuk khas pegunungan. Keluarga bisa makan kuliner Nusantara sambil menikmati pemandangan, dan yang berani bisa mencoba Sky Walk, jembatan kaca dengan tiket sekitar Rp20.000 per orang.</p>
<p>Arunika buka pukul 10.00–21.00 pada hari biasa dan 08.00–21.00 pada akhir pekan, jadi paling fleksibel ditaruh terakhir sebelum perjalanan pulang ke Cirebon.</p>
{photo_fig("artikel-arunika-kuningan-sore", alt="Suasana sore bernuansa Jepang dengan lampion di Joglo Arunika Kuningan untuk wisata keluarga di Kuningan")}
<h2>Alternatif lebih santai: Gedung Perundingan Linggarjati</h2>
<p>Bila rombongan membawa orang tua atau ingin tempo yang lebih pelan, Cibulan bisa diganti Gedung Perundingan Linggarjati. Wisata sejarah ini tiketnya mulai sekitar Rp5.000, suasananya tenang, dan anak-anak bisa sekalian belajar sejarah perundingan Linggarjati. Pilihan destinasi lain bisa dilihat di halaman <a href="/destinasi/">Destinasi Wisata</a>.</p>
<h2>Perkiraan urutan seharian</h2>
<ul class="tick">
<li><strong>Pagi</strong> — berangkat dari Cirebon, tiba di Telaga Biru Cicerem sebelum pukul 10.00.</li>
<li><strong>Menjelang siang</strong> — Woodland Kuningan, anak-anak bermain dan berenang.</li>
<li><strong>Sore</strong> — berendam di Cibulan sebelum tutup pukul 17.00.</li>
<li><strong>Petang sampai malam</strong> — makan dan bersantai di Joglo Arunika, lalu pulang ke Cirebon.</li>
</ul>
<p>Jam-jam di atas perkiraan gambaran, bukan jadwal kaku. Supaya perjalanan keluarga tetap santai, berangkatlah lebih awal, siapkan baju ganti untuk anak, dan beri jeda istirahat di antara destinasi. Urutan dan lama berhenti bisa disesuaikan dengan kondisi rombongan pada hari perjalanan.</p>
<h2>Tarif paket wisata keluarga Kuningan bersama Moegi Trip</h2>
<p>Dengan Paket Libur Keluarga, keluarga tidak perlu menyetir sendiri, mencari parkir di setiap titik, atau mengejar jadwal rombongan lain. Tarifnya <strong>per trip, bukan per orang</strong>, dan rute fleksibel mengikuti kebutuhan keluarga.</p>
<ul class="tick">
<li><strong>Paket Libur Keluarga: Rp750.000 per trip</strong>, untuk liburan keluarga yang lebih santai.</li>
<li><strong>DP cukup 20%</strong> untuk mengamankan tanggal perjalanan.</li>
<li><strong>Peak season 24 Desember 2026–3 Januari 2027</strong> tarif Paket Libur Keluarga Rp940.000. Di luar tanggal itu tarif berlaku normal.</li>
</ul>
<p>Tiket masuk destinasi dibayar sendiri di loket dan tidak termasuk tarif trip. Rincian semua layanan ada di halaman <a href="/layanan/">Layanan &amp; Tarif</a>, contoh itinerary lain di halaman <a href="/rute/">Rute &amp; Itinerary</a>.</p>
<h2>Pertanyaan yang sering diajukan</h2>
{faq_items(keluarga_faq)}
<h2>Booking paket wisata keluarga Kuningan</h2>
<p>Siap mengajak keluarga liburan ke Kuningan? Chat WhatsApp Moegi Trip di 0877-3000-0373, sebutkan tanggal perjalanan, jumlah rombongan, titik jemput, dan destinasi yang diinginkan. Tarif dan ketersediaan tanggal dikonfirmasi sebelum berangkat.</p>
<p><a class="btn wa" href="{wa_msg('Paket Libur Keluarga — Paket Wisata Keluarga Kuningan')}">Booking Paket Ini via WhatsApp</a></p>
</div></section>
{cta_band()}
"""
    URLS.append(page(
        "/artikel/paket-wisata-keluarga-kuningan/",
        "Paket Wisata Keluarga Kuningan Sehari — Telaga Cicerem, Woodland, Cibulan, Arunika | Moegi Trip",
        "Paket wisata keluarga Kuningan seharian dari Cirebon: Telaga Biru Cicerem, Woodland, Cibulan, dan Joglo Arunika. Paket Libur Keluarga Rp750.000 per trip, DP 20%. Booking WA 0877-3000-0373.",
        keluarga, og_img="artikel-telaga-cicerem-keluarga",
        extra_ld=[faq_ld(keluarga_faq)], footer_private_trip=False))


def build_assets():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    with open(os.path.join(ROOT, "assets/style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(ROOT, "assets/app.js"), "w", encoding="utf-8") as f:
        f.write(JS)
    # Versi WebP tiap gambar JPG (loading lebih cepat), JPG tetap fallback.
    try:
        from PIL import Image
        img_dir = os.path.join(ROOT, "assets/img")
        for fn in sorted(os.listdir(img_dir)):
            if fn.lower().endswith((".jpg", ".jpeg")):
                src = os.path.join(img_dir, fn)
                dst = os.path.join(img_dir, fn.rsplit(".", 1)[0] + ".webp")
                im = Image.open(src).convert("RGB")
                if im.width > 1600:
                    im = im.resize((1600, int(im.height * 1600 / im.width)))
                im.save(dst, "WEBP", quality=80)
    except ImportError:
        print("Peringatan: Pillow tidak tersedia, WebP tidak dibuat ulang.")


def main():
    build_home()
    build_layanan()
    build_open_trip()
    build_destinasi()
    build_rute()
    build_galeri()
    build_cara_booking()
    build_faq()
    build_kontak()
    build_artikel()
    build_assets()
    # 404 memakai template yang sama
    page("/404/", "Halaman Tidak Ditemukan — Moegi Trip",
         "Halaman yang Anda cari tidak ditemukan di website Moegi Trip.",
         f"""<section><div class="wrap center">
<h1 style="font-size:44px">404 — Halaman Tidak Ditemukan</h1>
<p class="lead">Halaman yang Anda cari mungkin sudah berpindah. Kembali ke beranda
atau langsung konsultasi perjalanan lewat WhatsApp.</p>
<p><a class="btn" href="/">Kembali ke Beranda</a>
<a class="btn wa" href="{wa_msg()}">Chat WhatsApp</a></p>
</div></section>""")
    src = os.path.join(ROOT, "404/index.html")
    dst = os.path.join(ROOT, "404.html")
    with open(src, encoding="utf-8") as f:
        html = f.read()
    with open(dst, "w", encoding="utf-8") as f:
        f.write(html)
    os.remove(src)
    os.rmdir(os.path.join(ROOT, "404"))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in URLS:
            f.write(f"<url><loc>{SITE}{u}</loc></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(URLS), "pages:", URLS)


if __name__ == "__main__":
    main()
