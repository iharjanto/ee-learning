---
name: materi-pertemuan
description: Gunakan saat pengguna minta materi, bahan ajar, modul, slide, contoh soal, atau lembar praktikum untuk pertemuan tertentu matakuliah Teknik Elektro.
---

# Materi satu pertemuan

Baca di `${CLAUDE_PLUGIN_ROOT}/skills/susun-materi-obe/`: `references/pedoman-materi-elektro.md`, `schemas/pertemuan.schema.json`, dan baris pertemuan di RPS. Tanpa RPS, jalankan `rps-pertemuan` dahulu atau, bila pengguna hanya ingin satu pertemuan, sebutkan asumsi posisinya.

Urutan isi:
1. Identitas dan tabel keterlacakan (CPL, CPMK, Sub-CPMK, indikator)
2. Prasyarat pengetahuan dan pemantik (masalah teknik nyata)
3. Uraian konsep, tiap bagian ditautkan ke indikator
4. Contoh soal dikerjakan lengkap dengan satuan
5. Latihan bertingkat dengan kunci (kunci dipisahkan untuk dosen)
6. Praktikum/simulasi dan K3, bila sks_praktik > 0 dan sesuai Sub-CPMK
7. Asesmen formatif, tugas terstruktur, belajar mandiri
8. Referensi

Simpan data terstruktur `pertemuan-NN.json`, validasi dengan
`python scripts/validasi.py pertemuan pertemuan-NN.json data/kurikulum-66251.json`,
lalu hasilkan dokumen untuk mahasiswa dalam format yang diminta (docx, pptx, atau dokumen). Hitung ulang setiap angka pada contoh dan kunci dengan kode.
