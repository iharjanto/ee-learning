# Acuan penyusunan materi: Kurikulum Teknik Elektro 2025

Gunakan juga panduan FORTEI 2025 dan [tinjauan awal keselarasan](tinjauan-awal-fortei-2025.md) sebagai acuan pada tingkat program studi.

Dua workbook berikut menjadi sumber rujukan internal untuk merancang materi mata kuliah. Berkas sumber tetap berada di lokasi pemiliknya dan tidak disalin ke repository.

1. `2. Kurikulum Teknik Elektro.xlsx`: profil dan tujuan prodi, CPL, bahan kajian, matriks CPL–MK, rancangan CPMK dan indikator, serta organisasi kurikulum.
2. `Data Mata Kuliah 66251.xlsx`: data administratif mata kuliah, kode, semester, SKS dan komponennya, serta prasyarat.

## Cara menggunakan

1. Identifikasi mata kuliah berdasarkan nama dan kode pada sheet `Data Mata Kuliah`; catat semester, komposisi SKS, dan seluruh jenis prasyarat beserta nomor baris sumber.
2. Ambil rumusan CPL dari sheet `4. CPL Prodi` dan telusuri pemetaan mata kuliah pada `10. CPL-MK`. Gunakan `8. Bahan Kajian` dan `9b. Pembentukan MK dr dskrpt BK` untuk cakupan materi.
3. Telaah `11. CPMK-Bobot SKS` untuk rancangan CPMK, indikator, strategi dan bentuk asesmen; cek juga sheet terkait pengukuran dan penilaian. Catat sel, asumsi, dan konflik, termasuk formula error, untuk diperiksa pengampu.
4. Susun matriks CPL → CPMK → indikator → bahan kajian → pertemuan → aktivitas → asesmen → bukti. Kembangkan RPS dan materi berdasarkan matriks serta dokumen RPS yang telah disahkan bila tersedia.
5. Dosen pengampu memverifikasi identitas, kesesuaian CPL/CPMK, bobot, prasyarat, dan perubahan dari kurikulum sebelum quality gate OBE dinyatakan lulus. Jangan memperlakukan data workbook sebagai bukti pengesahan tanpa konfirmasi.

## Catatan awal: Isyarat dan Sistem / Sistem Linear

- `Data Mata Kuliah`, baris 32: **Isyarat dan Sistem**, kode **6625331618**, semester 4, 3 SKS dengan kolom SKS_T = 2 dan SKS_S = 1. Prasyarat wajib lulus tercatat Variabel Kompleks dan Pemrograman Komputer. Arti kategori SKS_S perlu mengikuti ketentuan institusi.
- `11. CPMK-Bobot SKS`, baris 90–105: Isyarat dan Sistem dikaitkan dengan CPL-2 dan CPL-3; topiknya mencakup sistem linear, persamaan diferensial, fungsi transfer, ruang keadaan, simulasi, stabilitas dan transformasi. Ini adalah bahan awal yang perlu ditelaah, bukan persetujuan RPS.
- `16b. Jadwal Pengukuran CPL (khu`, baris 27 dan 158, menyebut `Isyarat Sistem 6625332617`, berbeda dari kode pada data mata kuliah. Klarifikasi kode dan nama sebelum menetapkan identitas paket.
- Pada data mata kuliah, baris 37 mencantumkan Isyarat dan Sistem sebagai mata kuliah yang ditempuh bersama Variabel Kompleks, sementara baris 32 mencantumkan Variabel Kompleks sebagai prasyarat wajib lulus Isyarat dan Sistem. Hubungan ini perlu dikonfirmasi.
- Paket `courses/sistem-linear` merupakan contoh konseptual awal; judul, kode `EE-SL-301`, CPL dan CPMK di dalamnya belum diselaraskan atau disahkan terhadap workbook. Jangan menganggapnya mata kuliah resmi yang sama tanpa keputusan pengampu.

Tinjauan ini tidak memverifikasi seluruh isi workbook atau status pengesahannya. Data berubah mengikuti sumber institusi; catat versi dan tanggal akses setiap kali dipakai.
