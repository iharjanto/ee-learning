---
name: pemetaan-obe
description: Gunakan saat pengguna minta memeriksa atau menampilkan pemetaan CPL, CPMK, Sub-CPMK, bahan kajian, matriks keterlacakan, atau kesesuaian matakuliah dengan FORTEI dan SN Dikti.
---

# Pemetaan OBE satu matakuliah

Baca di `${CLAUDE_PLUGIN_ROOT}/skills/susun-materi-obe/`: `references/aturan-pemetaan.md`, `references/fortei-2025.md`, `data/kurikulum-66251.json`, `data/peta-cpl-66251.json`.

1. Ambil hanya matakuliah yang diminta dari JSON.
2. Sajikan matriks: CPL (kode prodi, padanan FORTEI, PL) → CPMK → Sub-CPMK → jenis nilai, bobot.
3. Usulkan bahan kajian FORTEI (kode BK) yang relevan; tandai "usulan".
4. Laporkan: CPL matakuliah ≠ CPL CPMK, bobot ≠ 100, deskripsi Sub-CPMK ganda, Sub-CPMK yang isinya di luar lingkup matakuliah, kata kerja yang sulit diukur.
5. Bila temuan memengaruhi materi (mis. topik di luar lingkup), tanyakan dosen cara menanganinya sebelum lanjut.
