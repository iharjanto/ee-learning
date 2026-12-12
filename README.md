# obe-elektro-materi

Menyusun RPS dan materi per pertemuan matakuliah Teknik Elektro berbasis OBE.

| Skill | Fungsi |
|---|---|
| susun-materi-obe (utama) | alur, aturan, referensi, skema, data |
| impor-kurikulum | xlsx kurikulum → JSON + audit |
| pemetaan-obe | matriks CPL–CPMK–Sub-CPMK, padanan FORTEI |
| rps-pertemuan | 16 pertemuan sesuai bobot |
| materi-pertemuan | bahan ajar satu pertemuan |
| asesmen-rubrik | soal, kisi-kisi, rubrik, ketercapaian |
| verifikasi-obe | pemeriksaan akhir |

Semua berkas pendukung ada di `skills/susun-materi-obe/`: `references/`, `schemas/`, `data/`, `scripts/`, `examples/`.

Contoh permintaan:
- "Susun RPS Dasar Sistem Kendali"
- "Buat materi pertemuan 4 Elektronika Analog"
- "Petakan CPL dan CPMK matakuliah PLC"
- "Buat kisi-kisi dan soal UTS Transmisi dan Distribusi"

Skrip memerlukan Python 3, `openpyxl` (impor), dan `jsonschema` (opsional, pemeriksaan skema).

Sebelum dipakai resmi: sahkan `data/peta-cpl-66251.json` dan tindak lanjuti temuan di `references/kurikulum-66251.md`.
