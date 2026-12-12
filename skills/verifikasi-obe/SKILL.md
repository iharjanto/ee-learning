---
name: verifikasi-obe
description: Gunakan sebelum menyerahkan RPS, materi, atau asesmen, atau saat pengguna minta mengecek kesesuaian OBE dokumen yang sudah ada.
---

# Verifikasi mutu

1. Jalankan `validasi.py` (di `${CLAUDE_PLUGIN_ROOT}/skills/susun-materi-obe/scripts/`) sampai tanpa GALAT.
2. Periksa hal yang tidak bisa diperiksa skrip:
   - isi uraian benar-benar membahas Sub-CPMK, bukan hanya mencantumkan kodenya
   - level soal setara kata kerja CPMK
   - rumus, satuan, hasil hitung benar
   - referensi nyata; yang belum dicek ditandai
   - K3 ada untuk kegiatan bertegangan, menyolder, atau mesin berputar
   - semua usulan ditandai
3. Laporkan: LULUS / PERLU PERBAIKAN, daftar temuan, dan hal yang perlu keputusan dosen atau Kaprodi.

Untuk dokumen dari luar plugin, petakan dulu ke rantai keterlacakan lalu tunjukkan mata rantai yang putus.
