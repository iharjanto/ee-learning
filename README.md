# EE-Learning

Framework modular untuk merancang, memproduksi, menilai, dan meningkatkan pembelajaran Teknik Elektro berbasis **Outcome-Based Education (OBE)**. Framework ini memisahkan kebijakan akademik (rules), kemampuan kerja AI (skills), artefak siap pakai (templates), serta pemeriksaan mutu (quality gates).

## Mulai cepat

1. Salin `templates/course.yml` ke `courses/<kode-mk>/course.yml`.
2. Nyatakan CPL, CPMK, indikator, asesmen, dan evidensi secara terukur.
3. Susun modul memakai `templates/lesson.yml` dan jalankan workflow pada `docs/workflow.md`.
4. Jalankan `npm run validate` sebelum meminta review.

Contoh yang dapat dipelajari tersedia di `courses/sistem-linear/`.

Untuk penyusunan materi berbasis dokumen prodi, lihat [acuan kurikulum 2025](docs/acuan-kurikulum-2025.md). Contoh Sistem Linear masih merupakan draf konseptual dan belum disahkan terhadap kurikulum.

## Struktur

| Direktori | Peran |
| --- | --- |
| `rules/` | Kontrak OBE dan ambang quality gate yang dapat diaudit. |
| `skills/` | Kontrak kerja modular untuk perencanaan, penulisan, validasi, dan reviewer AI/manusia. |
| `templates/` | Template data course dan lesson yang dapat digunakan ulang. |
| `courses/` | Paket mata kuliah dan bukti implementasinya. |
| `docs/` | Arsitektur, workflow, dan panduan quality gate. |

## Prinsip desain

- **Evidence first:** setiap CPMK ditautkan pada aktivitas, asesmen, dan artefak bukti.
- **Human accountable:** AI boleh menyusun draf; dosen penanggung jawab menyetujui substansi, keselamatan, dan nilai.
- **Gated delivery:** sebuah modul tidak bergerak ke publikasi sebelum gate OBE, teknis, aksesibilitas, dan lisensi lulus.
- **Portable:** rules dan template tidak bergantung pada satu LMS atau satu penyedia AI.

Lihat [arsitektur](docs/architecture.md), [workflow](docs/workflow.md), dan [quality gates](docs/quality-gates.md).
