---
name: impor-kurikulum
description: Gunakan saat pengguna mengunggah ekspor kurikulum (xlsx MK-CPMK-SubCPMK, CPL, PL, Data Mata Kuliah) atau kurikulum prodi berubah. Mengubahnya menjadi JSON sesuai skema dan mengaudit ketidakkonsistenan.
---

# Impor dan audit kurikulum

Skrip ada di `${CLAUDE_PLUGIN_ROOT}/skills/susun-materi-obe/`.

1. Jalankan:
   `python scripts/impor_kurikulum.py <kurikulum.xlsx> <data_mk.xlsx> -o kurikulum.json [--peta data/peta-cpl-66251.json]`
2. Jalankan `python scripts/validasi.py kurikulum kurikulum.json`.
3. Laporkan temuan per matakuliah dengan nilai aslinya. Jangan memperbaiki data sumber; perbaikan adalah keputusan prodi.
4. Kurikulum selain 66251: jangan pakai peta 66251. Buat usulan peta CPL dengan membandingkan isi deskripsi terhadap `references/fortei-2025.md`, tandai "usulan", minta konfirmasi Kaprodi.
5. Format berkas berbeda (docx/pdf): ekstrak ke struktur `schemas/kurikulum.schema.json`, lalu minta pengguna mencocokkan beberapa matakuliah contoh.
