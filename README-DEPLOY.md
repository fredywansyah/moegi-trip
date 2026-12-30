# Website Moegi Trip — moegitrip.web.id

Situs statis (HTML/CSS/JS, tanpa build) di Cloudflare Pages, dari repo
GitHub `fredywansyah/moegi-trip` (branch main, output root `/`).
Domain moegitrip.web.id aktif di IDwebhost, nameserver Cloudflare
(mira.ns.cloudflare.com, stan.ns.cloudflare.com). Search Console sudah
terverifikasi; sitemap https://moegitrip.web.id/sitemap.xml sudah diterima.

## Redesain 15 Desember 2026
Sesuai prompt Fredy: travel agency modern hijau + putih, mobile-first,
card paket, CTA WhatsApp (format pesan konsultasi/booking) di semua
halaman, animasi ringan, gambar WebP + fallback JPG.

Halaman:
- `/` Beranda — hero, keunggulan, layanan unggulan, paket & tarif,
  destinasi favorit per kota, 3 contoh itinerary, mengapa memilih,
  testimoni (placeholder), galeri, FAQ, CTA penutup
- `/layanan/` Layanan & tarif detail per paket (tanpa foto) + private
  trip luar kota Cirebon (Bandung, Jakarta, Pangandaran, Yogyakarta,
  tarif via WhatsApp) + rental mobil wisata
- `/open-trip/` Open Trip Jelajah Majalengka dari Bandung
  (Rp330.000/orang, kuota 6, 1/3/5/10 Jan 2027) + kartu CTA ke
  aplikasi pemesanan (form data diri, denah kursi, DP 20% BCA, unggah
  bukti JPG, kirim ke WhatsApp). Iframe aplikasi diblokir
  (ERR_BLOCKED_BY_RESPONSE dari muse.ai, terverifikasi 30 Des 2026),
  jadi jangan sematkan lagi; tombol membuka tautan aplikasi di tab baru
- `/destinasi/` Destinasi Cirebon, Kuningan (Telaga Biru Cicerem, Waduk
  Darma, Sungai Cipaniis, Curug Putri, Curug Sidomba, Woodland, Cibulan,
  Gedung Linggarjati, Arunika, kaki Gunung Ciremai), Majalengka
  (termasuk Curug Ibun Pelangi)
- `/rute/` Rute & contoh itinerary
- `/galeri/` Galeri dengan filter kategori
- `/cara-booking/` 7 tahap booking + kebijakan (placeholder)
- `/faq/` 13 pertanyaan
- `/kontak/` WA 0877-3000-0373, IG @tourandtravelguidecirebon,
  TikTok @tourtravelguidewisata, formulir konsultasi ke WhatsApp
- `/artikel/private-trip-kuningan-sehari-dari-cirebon/` (URL lama)
- `/artikel/antar-jemput-gunung-ciremai-dari-cirebon/` (URL lama)
- `/artikel/paket-wisata-keluarga-kuningan/` (artikel SEO 21 Des 2026,
  keyword "Paket Wisata Keluarga Kuningan" + "Wisata Keluarga di Kuningan")
- `sitemap.xml` (12 URL), `robots.txt`, `404.html`

Fakta resmi saja: private trip 12 jam Rp650.000 (BBM, driver, parkir),
paket libur keluarga Rp750.000, wisata kuliner Cirebon Rp500.000,
trip mancing Rp1.150.000, antar jemput Gunung Ciremai PP Rp600.000 /
sekali antar Rp400.000. Foto destinasi dari media sosial dengan kredit
kecil di bawah foto (daftar sumber: workspace/moegi-trip/foto-destinasi-sumber/).

Placeholder menunggu data Fredy (cari "PLACEHOLDER ADMIN" di build_site.py):
kapasitas penumpang, jenis kendaraan, kebijakan
pembatalan/perubahan jadwal/overtime, testimoni asli, foto kendaraan
asli. TikTok sudah diisi @tourtravelguidewisata dan Google Maps
https://maps.app.goo.gl/5wANvDab5kFZAcCj7 ada di kontak + footer semua
halaman (konfirmasi Fredy 15 Des 2026).

Revisi Fredy 15 Des 2026 sore: logo header "Moegi Trip" (M tidak dobel),
hero "Melayani Tanpa Batas", destinasi Kuningan/Majalengka ditambah
(kartu tanpa foto memakai pola visual hijau, bukan foto karangan),
spasi halaman Rute & Itinerary dirapikan, DP booking 20% dari total
tarif, foto halaman Layanan & Tarif dihapus, layanan Private Trip
Luar Kota Cirebon ditambahkan tanpa angka tarif.

## Regenerasi
`python3 build_site.py` membangun ulang semua halaman, CSS, JS, WebP,
sitemap, dan robots dari template. Edit konten di build_site.py, jangan
edit HTML hasil generate langsung.

## Deploy revisi
Unggah isi folder ini ke repo `fredywansyah/moegi-trip` branch main
(termasuk build_site.py terbaru); Cloudflare Pages auto-deploy.
Jangan ubah domain/nameserver. Setelah deploy, verifikasi live semua
halaman + sitemap + robots di https://moegitrip.web.id/.
