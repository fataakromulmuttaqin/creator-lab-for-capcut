# Catatan untuk agent — CapCut Creator

## Aturan wajib editing video (instruksi pemilik — 31 Des 2026)

Setiap editing video **harus lengkap** dan enak ditonton — jangan cuma klip polos:

1. **Footage** — klip video/foto asli (bukan placeholder).
2. **Musik** — wajib ada track musik (utamakan library CapCut, mis. `assets_bank/_music/capcut_*.mp3`),
   dengan fade in/out.
3. **Transisi** — wajib ada transisi di junction antar klip/babak (aset CapCut terverifikasi).
4. **Teks** — kalau pakai teks, **jangan monoton 1 kalimat**: minimal 2–3 baris/layer berbeda
   (font, ukuran, warna, animasi, dan waktu muncul beda — mis. label kecil + judul besar + sub + penutup).
   Teks **opsional**: video tanpa teks tetap boleh/aman.
5. **Aset CapCut** — wajib pakai aset dari CapCut (filter, efek video, font, animasi teks, SFX) dari pool
   terverifikasi (`aset.db` status_uji `jalan` / `katalog_live`), bukan hard cut polos.
6. **Cover/thumbnail wajib** + QA (`creator_lab.core.qa.qa_draft`), cek watermark saat ekspor MP4.

Checklist sebelum lapor: footage ✓ musik ✓ transisi ✓ teks bervariasi (atau tanpa teks) ✓ aset CapCut ✓
cover ✓ QA ✓. Contoh lengkap: draft `1231` / `tools/build_mcp_demo.py`.

## Hasil belajar rea-video: simpan di sini (konvensi sejak 31 Des 2026)

Semua hasil belajar dari bedah video dengan **rea-video** disimpan di:
`C:\Project Fata\Capcut Creator\rea-video-belajar\`

- `REKAP_GAYA_EDITING.md` — rangkuman gaya lintas video + 7 resep siap pakai (mulai dari sini)
- `CATATAN_PER_VIDEO.md` — catatan mentah per video
- `video\<id>\` — laporan lengkap tiap video (`report.html`, `report.md`, `VIDEO.md`, `storyboard.jpg`,
  `breakdown.json`, `review_answers.json`, `video\`, `packaging\`, `shots\`)

Aturan ke depan:
1. Untuk rea-video baru, jalankan CLI rea-video dengan output di
   `C:\Project Fata\Capcut Creator\rea-video-belajar\video\<id>` (bukan di `rea-video\out\`).
   Repo tool-nya tetap `C:\Project Fata\rea-video`.
2. Setelah satu video selesai di-rea, perbarui `REKAP_GAYA_EDITING.md` dan `CATATAN_PER_VIDEO.md`
   di `rea-video-belajar\`.
3. Project video jadi dari hasil belajar/edit disimpan di `Capcut Creator\project_<nama>\`
   (script build, definisi layer, cover, README, bukti QA); asetnya di `Capcut Creator\assets_bank\<nama>\`;
   draft CapCut di folder draft CapCut biasa (`%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft`).

Contoh yang sudah ada:
- `rea-video-belajar\` — pusat hasil belajar (16 video: 115858, 115953–115966, 115972)
- `project_golden_hour\` — project "GOLDEN HOUR (evening diary)" (belajar → karya)
- `rea-video-belajar\video\115858\capcut\` — script draft "FASHION Teaser (rea-video)"
