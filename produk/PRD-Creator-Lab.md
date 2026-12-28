# PRD — Creator Lab for CapCut: CapCut Creator Lab for CapCutte Studio

Versi: 0.1 (28 Des 2026) · Status: draft untuk didiskusikan pemilik · Produk: aplikasi desktop Windows
Dokumen terkait: `SPESIFIKASI-AutoPick.md` (spesifikasi teknis auto-pick), `../ui-design/index.html` (mockup UI).

## 1. Ringkasan & visi

**Creator Lab for CapCut** adalah aplikasi desktop yang mengubah footage milik user (video/foto + musik) menjadi
**project CapCut yang sudah diedit rapi** sesuai tema pilihan: beat-sync, potongan, transisi, teks,
font, filter, efek, cover — lalu menulis draft ke CapCut → Projects. Karena akun CapCut user
ter-sync otomatis (☁), project langsung muncul di **CapCut HP** untuk dipreview/export/post template.

**Visi:** “Punya bahan → pilih tema → satu klik → project CapCut siap di HP.” Editing rapi tanpa
harus bisa editing, tanpa upload footage ke cloud.

## 2. Latar belakang & peluang

- Editing manual di CapCut memakan waktu; mayoritas kreator pemula/pemilik usaha cuma butuh
  “hasil rapi sesuai tren” untuk konten/template.
- Riset template populer (tab Creator Lab for CapCuttes CapCut, 28 Des 2026): template **1–5 klip + judul pendek
  emosional + teks serif/script** menembus uses raksasa (mis. *will be fine 2 foto* ±1,1 juta uses,
  *Pict aesthetic* ±912 ribu, *save the moment* ±490 ribu, *Love Me Not* ±518 ribu); keluarga
  **recap/collage 2026** (30–130+ klip) juga ramai. Artinya format sederhana & tema universal =
  peluang produk.
- Aset intelektual yang sudah dimiliki: 11 resep pola (factory), 55 skill teknik edit, 6.725 aset
  CapCut di `aset.db`, pipeline audio→beat (`music_analyze.py`), QA ekspor, playbook otomasi UI,
  dan 6 project showcase terbukti jalan (Recap, Travel Dump, Note to Myself, 2026 DUMP, City Weekend,
  Save The Moment).

## 3. Target pengguna & persona

| Persona | Kebutuhan | Kenapa pakai Creator Lab for CapCut |
|---|---|---|
| **Kreator CapCut pemula** (HP + PC) | bikin konten rapi cepat, pakai tren | 1 klik jadi project; export di HP |
| **Jualan/UMKM** | konten produk/outlet/daily tanpa editor | footage sendiri → tema aesthetic/vlog |
| **Jasa edit / reseller template** | produksi cepat banyak klip/tema | batch tema, auto-pick, hasil konsisten |
| **Kreator non-domestik** | teks Inggris rapi, judul serif/script, beat-sync | tema bawaan sudah Inggris & sesuai tren |

## 4. Value proposition

1. **Hasilnya project CapCut asli** (bisa diedit ulang, tipografi & efek nyata) — bukan MP4 jadi.
2. **Auto-pick cerdas (Level 1 + Level 2)**: sistem memilih klip/foto/segmen paling tajam, cocok tema,
   & bervariasi; beat-sync otomatis dari musik user (BPM/beat dideteksi).
3. **100% lokal/offline** — footage tidak diupload; model AI kecil opsional (unduh sekali).
4. **Sinkron ke HP** lewat akun CapCut user (Auto sync ☁) → export/post dari HP.
5. **Cover otomatis** (wajib) — thumbnail siap pakai, bukan frame hitam.

## 5. Ruang lingkup

### MVP v0.1 (in scope)
- Tema awal (spec JSON): **Minimal Aesthetic, Travel Dump, 2026 DUMP, Daily Vlog, City Weekend,
  Note to Myself, Coming Soon, Recap Kredit Film** (8 tema).
- Wizard 4 langkah: Tema → Footage → Teks & Musik → Buat Project (mengikuti `ui-design`).
- Import footage: drag/drop file/folder (mp4/mov/jpg/png), validasi & urut otomatis/manual.
- **Auto-pick Level 1** (wajib): filter teknis, skor kualitas, sinyal warna, dedupe, urutan cerdas,
  pemilihan segmen video, penugasan slot.
- **Auto-pick Level 2** (opsional, unduh model sekali): CLIP/SigLIP ONNX untuk tema-fit & tag;
  fallback otomatis ke Level 1 kalau tidak tersedia.
- Musik: upload mp3/wav → analisis BPM/downbeat/energi → beat grid → durasi slot; atau tanpa musik
  (BPM default tema) + saran lagu CapCut library.
- Teks: judul/subjudul/placeholder per tema (default tema, bisa diedit, cek panjang/typo).
- Cover otomatis (frame terbaik + judul) + override.
- Generate draft CapCut Desktop (pyCapCut) ke folder Projects user; deteksi CapCut berjalan →
  tawarkan tutup otomatis; opsi buka CapCut setelah selesai.
- Riwayat project + tombol buka folder.

### Di luar MVP (out of scope / roadmap)
- Upload/publish template ke CapCut otomatis (tidak ada API resmi — mustahil).
- Export MP4 otomatis (tanpa UI CapCut) — user export dari CapCut/HP.
- Cloud AI / API berbayar; aplikasi mobile native; multi-user/aku tim; versi macOS/Linux (v0.1 Windows).
- Smart crop 9:16 berbasis wajah/subjek (v0.3), scene detection, auto copywriting AI.

## 6. User journey (happy path)

1. Buka Creator Lab for CapCut → sidebar menunjukkan **CapCut Desktop terhubung · Auto-sync ☁ ON**.
2. Pilih tema (kartu tema + preview HP + ringkasan durasi/klip/BPM).
3. Drop footage (6–12 klip/foto; template tertentu minta lebih, mis. Travel Dump 14+20 foto) → sistem
   analisis (progress + hasil pilih otomatis: slot terisi) → user bisa drag urutan, ganti slot,
   “acak ulang”.
4. (Opsional) upload musik → terlihat BPM & waveform → beat-sync on; edit judul/placeholder.
5. Review ringkasan → klik **Buat Project di CapCut** → app menutup CapCut (jika terbuka) → draft +
   cover ditulis → toast sukses + tombol **Buka CapCut**.
6. User buka CapCut Desktop/HP → project muncul → export / post template.

## 7. Functional requirements (MoSCoW)

| ID | Requirement | Prioritas |
|---|---|---|
| FR-01 | Library tema dari spec JSON; kartu tema (nama, deskripsi, chip durasi/klip/BPM) | Must |
| FR-02 | Import footage (file/folder, drag/drop); baca metadata (durasi, resolusi, fps, EXIF) | Must |
| FR-03 | Auto-pick L1 (filter+skor teknis+warna+dedupe+urutan) dengan alasan per slot | Must |
| FR-04 | Auto-pick L2 (theme-fit + tag zero-shot) opsional + fallback L1 | Should |
| FR-05 | Penugasan slot sesuai spec tema (roles: hero/grid/tile/montage/fullscreen/band) | Must |
| FR-06 | Musik: upload → BPM/downbeat/beat grid → durasi slot; fade in/out; volume | Must |
| FR-07 | Teks per tema (judul, subjudul, placeholder) + edit + validasi lebar/typo | Must |
| FR-08 | Cover otomatis 1080x1920 + bisa pilih frame lain / regenerate | Must |
| FR-09 | Generate draft CapCut (folder Projects + draft_cover) + validasi QA draft | Must |
| FR-10 | Deteksi CapCut berjalan → prompt tutup otomatis sebelum menulis draft | Must |
| FR-11 | Panel “Kenapa dipilih?” + ganti/reshuffle per slot | Should |
| FR-12 | Riwayat project + buka folder/buka CapCut | Should |
| FR-13 | Mode Cepat (L1 saja) vs Cerdas (L1+L2) di Pengaturan | Should |
| FR-14 | Simpan/ekspor profil tema kustom (JSON) | Could |
| FR-15 | Ekspor MP4 via otomasi UI CapCut (eksperimental) | Won't (MVP) |

## 8. Non-functional requirements

- **Platform**: Windows 10/11 64-bit; CapCut Desktop versi didukung: 10.x (diuji 10.1.0.4336).
- **Offline-first**: tanpa internet untuk semua fitur inti; hanya unduh model L2 saat diminta.
- **Performa**: analisis 60 file (L1) ≤ 30–60 dtk di CPU biasa; L2 ≤ +30–60 dtk (cache per-hash);
  build draft ≤ 5 dtk; konsumsi RAM < 1 GB; installer inti ≤ 150–250 MB (model L2 terpisah ±150–300 MB).
- **Privasi**: tidak ada footage keluar dari komputer; tanpa telemetry default.
- **Keandalan**: draft yang dihasilkan selalu lolos QA internal (durasi, track, tidak ada segmen
  kosong/overlap error); pesan error jelas bila CapCut berubah format.
- **Keamanan**: app tidak memodifikasi file CapCut terpasang; hanya menulis folder draft user
  (+ `root_meta_info.json` saat CapCut tertutup, mengikuti mekanisme pyCapCut yang ada).
- **Aksesibilitas UI**: kontras AA, seluruh aksi bisa keyboard, ukuran file/drag-drop target besar.
- **Bahasa**: UI Indonesia; teks template hasil Inggris (non-domestik) sesuai tema.

## 9. Batasan, risiko & mitigasi

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Format draft CapCut berubah tiap update | draft gagal dibuka | pin versi (10.x), cek versi CapCut saat start, update berkala, QA otomatis; fallback template pack manual |
| Ketergantungan pyCapCut (tidak resmi) | risiko ToS / keberlanjutan | hanya menulis file lokal, tidak memodifikasi app; komunikasi jujur “bukan produk resmi CapCut”; hindari nama/merek CapCut di nama produk |
| Lisensi aset | klaim hukum | hanya bundle: footage Pexels (lisensi jelas), font OFL (Playfair, Pacifico, Montserrat, Anton, Bebas), musik royalty-free berlabel lisensi; **jangan** bundle musik/font library CapCut |
| Musik CapCut library tidak bisa dibundel | template publish butuh lagu CapCut | sediakan kolom “cari lagu di CapCut: keyword + BPM target” |
| Ekspektasi berlebih (“auto viral”) | refund/komplain | bahasa pemasaran jujur: hemat waktu & rapi; tanpa janji uses/Pro Creator Lab for CapCutte |
| Akurasi auto-pick tidak sempurna | user kecewa | jelaskan alasan pilihan, sediakan override/reshuffle, mode L1/L2 transparan |

## 10. Metrik keberhasilan (beta & v0.1)

- **Activation**: ≥ 70% user yang install berhasil membuat ≥ 1 project dalam sesi pertama.
- **Time-to-draft** ≤ 5 menit (dari buka app sampai draft muncul di CapCut).
- **Export rate**: ≥ 50% project yang dibuat akhirnya dibuka/diekspor di CapCut.
- **Retensi**: ≥ 35% user kembali membuat project ke-2 dalam 7 hari.
- Kualitas: < 5% project gagal dibuka CapCut; keluhan utama dari 20 beta user teratasi di v0.2.

## 11. Model bisnis & distribusi (usulan)

- **Lisensi sekali bayar** (mis. Rp 99–149rb) untuk aplikasi + 8 tema awal; **update tema** gratis
  3 bulan / langganan tahunan murah untuk theme pack baru.
- **Trial**: 1 tema gratis (mis. Minimal Aesthetic), tema lain terbuka setelah lisensi.
- **Distribusi**: Lynk.id / Gumroad / website sendiri; konten demo di TikTok/IG/YouTube Shorts
  (pakai video showcase ND-F…ND-K sebagai bukti).
- **B2B (opsional)**: lisensi agensi 5 seat + tema kustom; jasa “tema khusus” sebagai upsell.
- **Refund**: 7 hari jika app tidak bisa menulis draft di mesin user.

## 12. Roadmap

| Versi | Isi |
|---|---|
| **v0.1 MVP** | 8 tema, L1 auto-pick, musik/beat, teks, cover, tulis draft CapCut, UI local web |
| **v0.2** | L2 CLIP ONNX + panel alasan lengkap, tema baru (Ramadan, Wedding, Birthday, Travel vlog 9 klip) |
| **v0.3** | Smart crop 9:16 (wajah/subjek), multi-musik auto-pick, mode batch (banyak tema sekaligus) |
| **v0.4** | Theme pack store (JSON), AI copywriting opsional, dukungan CapCut versi baru |
| **Eksperimen** | export MP4 via otomasi UI (risiko tinggi), integrasi auto-upload |

## 13. Pertanyaan terbuka untuk pemilik

1. Nama & branding final: “Creator Lab for CapCut” atau nama lain? Bahasa UI: Indonesia saja atau dwibahasa?
2. 8 tema MVP sudah pas? Ada tema prioritas (mis. Wedding / Ramadan / OOTD)?
3. Harga: lisensi sekali bayar / langganan / per theme pack?
4. L2 (CLIP) dijadikan default unduhan atau opsional “mode cerdas”?
5. Installer: Mau dibundel sebagai .exe (PyInstaller/Tauri) atau mulai dari local web (buka browser)?
6. Apakah beta pertama diarahkan ke komunitas kreator CapCut lokal / teman dekat?
