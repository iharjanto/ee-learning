---
name: susun-materi-obe
description: Skill utama. Gunakan saat pengguna minta menyusun materi kuliah, RPS, bahan ajar, atau modul pertemuan ke-N matakuliah Teknik Elektro berbasis OBE, atau menyebut CPL, CPMK, Sub-CPMK, FORTEI, kurikulum 66251. Mengatur alur dan memanggil skill turunan.
---

# Susun materi pembelajaran OBE Teknik Elektro

## Rantai keterlacakan (wajib utuh)
PL → CPL → CPMK → Sub-CPMK → Indikator → Uraian materi → Latihan/Asesmen

Setiap isi materi harus bisa ditelusuri ke Sub-CPMK di dokumen kurikulum.

## Sumber acuan, urut prioritas bila bertentangan
1. Peraturan: `references/sndikti-39-2025.md`
2. Dokumen kurikulum prodi: `data/kurikulum-66251.json` atau hasil impor kurikulum lain. Ringkasan: `references/kurikulum-66251.md`
3. Rekomendasi asosiasi: `references/fortei-2025.md`
4. Konvensi plugin (bukan peraturan): `references/pedoman-materi-elektro.md`

Panduan FORTEI bersifat rekomendasi. Selisih antara kurikulum dan FORTEI dilaporkan sebagai catatan, bukan diubah diam-diam.

## Alur
1. Tentukan matakuliah (kode/nama) dan lingkup: satu pertemuan, beberapa, atau satu semester.
2. Kurikulum baru atau berubah → skill `impor-kurikulum`.
3. Periksa rantai matakuliah → skill `pemetaan-obe`.
4. Belum ada RPS yang disetujui dosen → skill `rps-pertemuan`. Minta persetujuan sebelum menulis materi.
5. Tulis materi → skill `materi-pertemuan`.
6. Instrumen dan rubrik → skill `asesmen-rubrik`.
7. Sebelum menyerahkan → skill `verifikasi-obe`.

## Aturan tetap
- Jangan mengubah kode atau deskripsi PL, CPL, CPMK, Sub-CPMK, maupun bobot nilai. Usulan perbaikan ditulis terpisah.
- Jangan menambahkan CPL yang tidak dibebankan pada CPMK terkait.
- Jangan mencocokkan CPL prodi dan FORTEI berdasarkan nomor. Pakai `data/peta-cpl-66251.json` (nomornya bergeser satu).
- Tandai setiap hal yang tidak ada di dokumen kurikulum (bahan kajian, indikator, topik) sebagai "usulan".
- Jangan mengarang referensi, nomor standar, atau data komponen. Referensi yang belum dicek ditandai "belum diverifikasi".
