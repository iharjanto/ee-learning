---
name: rps-pertemuan
description: Gunakan saat pengguna minta RPS, rencana 16 pertemuan, atau pembagian Sub-CPMK per minggu untuk matakuliah Teknik Elektro.
---

# RPS per pertemuan

Kerja di `${CLAUDE_PLUGIN_ROOT}/skills/susun-materi-obe/`.

1. Tanyakan bila belum diketahui: jumlah pertemuan (bawaan 16, UTS minggu 8, UAS minggu 16), metode (kuliah/PjBL/praktikum), buku acuan dosen.
2. Buat kerangka: `python scripts/kerangka_rps.py data/kurikulum-66251.json <KODE_MK> -o rps.json`
3. Isi setiap pertemuan: topik, indikator, bahan_kajian, metode, referensi. Ganti semua nilai "ISI". Urutan boleh disusun ulang mengikuti prasyarat konsep; Sub-CPMK berjenis UTS tetap diajarkan sebelum minggu UTS.
4. Validasi: `python scripts/validasi.py rps rps.json data/kurikulum-66251.json`
5. Sajikan sebagai tabel ringkas dan minta persetujuan dosen.

Skema: `schemas/rps.schema.json`.
