# Arsitektur EE-Learning

Framework memakai empat lapis yang saling independen.

```text
Program OBE → rules → skills → templates → course package → quality gates → LMS/publikasi
```

1. **Rules** mendefinisikan batas minimal dan keputusan yang konsisten: keterlacakan CPL–CPMK, rubric, keselamatan laboratorium, dan lisensi.
2. **Skills** adalah peran kerja atomik. Skill hanya menerima input yang jelas dan menghasilkan artefak yang dapat ditinjau; ia tidak otomatis menerbitkan materi.
3. **Templates** menormalisasi metadata dan struktur artefak agar mudah divalidasi atau diimpor ke LMS.
4. **Course package** menyimpan bukti spesifik mata kuliah tanpa mencampurkan kebijakan lintas mata kuliah.

## Kontrak skill

| Skill | Input | Output | Gate pemilik |
| --- | --- | --- | --- |
| `obe-mapper` | CPL, profil lulusan, ruang lingkup | peta CPMK dan indikator | koordinator MK |
| `learning-designer` | CPMK dan batas waktu | urutan modul dan aktivitas | dosen pengampu |
| `content-author` | brief modul, sumber tervalidasi | naskah, contoh, latihan | reviewer substansi |
| `assessment-designer` | indikator dan level kognitif | butir/rubrik/blueprint | penilai |
| `quality-reviewer` | seluruh paket | laporan gate dan temuan | penanggung jawab akademik |

## Batas AI

AI tidak boleh mengesahkan CPL/CPMK, menyatakan eksperimen aman tanpa verifikasi, memakai sumber berlisensi tak jelas, atau menetapkan nilai akhir. Semua keluaran AI diberi status `draft` sampai persetujuan manusia dicatat.
