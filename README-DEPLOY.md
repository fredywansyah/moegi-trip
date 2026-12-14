# Website Moegi Trip — moegitrip.web.id

Situs statis (HTML/CSS, tanpa build) siap deploy ke Cloudflare Pages.
Domain moegitrip.web.id sudah aktif di IDwebhost (invoice 2311815, Rp3.330, perpanjangan Rp54.900/tahun).

## Halaman
- `/` Beranda — hero hijau, layanan & tarif, rute terlaris Kuningan–Majalengka
- `/layanan/` Layanan & tarif lengkap
- `/rute/` Rute & destinasi
- `/galeri/` Galeri
- `/cara-booking/` Cara booking
- `/faq/` FAQ
- `/kontak/` Kontak
- `sitemap.xml`, `robots.txt` (Sitemap alamat penuh), `404.html`

SEO: title/meta description per halaman, canonical moegitrip.web.id, Open Graph,
JSON-LD TravelAgency, kata kunci private trip Kuningan, sewa mobil plus driver
Cirebon, antar jemput Gunung Ciremai, wisata keluarga Cirebon Kuningan Majalengka.
Isi hanya dari data tarif tercatat; tidak ada testimoni karangan.

## Langkah deploy (butuh browser, akun Fredy)
1. GitHub: buat repo baru `fredywansyah/moegi-trip`, unggah seluruh isi folder ini
   (index.html, folder halaman, assets/, sitemap.xml, robots.txt, 404.html) ke branch main.
2. Cloudflare Pages: Create project → Connect to Git → repo moegi-trip.
   Build command: kosong. Build output directory: `/` (root).
3. Cloudflare: Add site `moegitrip.web.id` (free plan), catat 2 nameserver yang diberikan.
4. IDwebhost: ubah nameserver moegitrip.web.id ke nameserver Cloudflare tersebut.
5. Cloudflare Pages project → Custom domains: tambah `moegitrip.web.id` dan `www.moegitrip.web.id`.
   Tunggu status Active + HTTPS terbit.
6. Verifikasi live: https://moegitrip.web.id/ dan tiap halaman, /sitemap.xml, /robots.txt.
7. Google Search Console (fredywansyah@gmail.com): tambah properti Domain
   `moegitrip.web.id`, verifikasi via DNS TXT di Cloudflare, lalu kirim sitemap
   URL penuh: `https://moegitrip.web.id/sitemap.xml`
   (properti Domain mewajibkan URL penuh, pelajaran dari Indonesia Terkini).
8. Setelah live: ganti link bio Instagram @tourandtravelguidecirebon ke
   moegitrip.web.id. Landing page lama tinyurl.com/moegitrip tetap hidup.

## Regenerasi
`python3 build_site.py` membangun ulang semua halaman dari template.
