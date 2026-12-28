# Playbook UI Automation CapCut Desktop 10.1.0.4336 (ambil alih editing)

Dokumen kerja untuk **mengambil alih editing langsung di aplikasi CapCut** lewat otomasi UI
(mouse/keyboard/screenshot) saat pyCapCut tidak cukup: musik library CapCut, auto captions,
text-to-speech, auto reframe/stabilize/noise/retouch/tracking, mask & compound clip, LUT, export, dll.
Helper: `tools/capcut_ui.py` (fungsi lama: `activate/bring_front`, `click`, `key`, `hotkey`, `shot_any`,
`rect`, `all_capcut_windows`) + `ctypes` `EnumWindows` untuk jendela dialog.

## 1. Lingkungan & jendela (terverifikasi 27 Des 2026)

- App: `C:\Users\asus_\AppData\Local\CapCut\Apps\10.1.0.4336\CapCut.exe`
- Drafts: `C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\<Nama Draft>\`
  (`root_meta_info.json` jangan diedit saat CapCut jalan; CapCut autosave ke draft saat editor terbuka).
- Export hasil: `C:\Users\asus_\AppData\Local\CapCut\Videos\<Nama Draft>.mp4`.
- Layar virtual: monitor utama 3440x1440 di (0,0), monitor atas di y negatif (0..5360, -1080..1440).
  **Jendela CapCut biasanya di monitor atas → koordinat y negatif itu normal**; semua klik pakai
  koordinat layar absolut (`SetCursorPos`).
- Jendela utama CapCut = top-level window `Qt622QWindowIcon`, title `CapCut` (bukan `MainWindow_QMLTYPE`).
  Rect window bisa berisi **margin bayangan 8 px** di kiri/atas/kanan/bawah → konten = rect + 8 px.
  Contoh: maximized editor window `(774,-1088,2710,-40)` (1936x1048) → konten 1920x1032 di `(782,-1080)`.
  Home window: `(1022,-1043,2462,-83)` = 1440x960 konten.
- Kalau jendela di-restore: 1280x720 di tengah (`(1102,-900,2382,-180)`). Selalu baca ulang rect;
  `ShowWindow(hwnd, 3)` (SW_MAXIMIZE) untuk maximize lagi.
- **Cara andal ambil screenshot**: bawa CapCut ke depan (`Alt` down → `SetForegroundWindow(hwnd)` → `Alt` up),
  lalu `ImageGrab.grab(bbox=rect, all_screens=True)`. Jangan pakai `uiautomation find_any_window` buta —
  pernah salah tangkap jendela lain (T3 Code chat) karena rect/overlap. Verifikasi dulu isi screenshot.
- Dialog & popup CapCut (export dialog, share dialog, toast) = jendela top-level terpisah milik PID
  `CapCut.exe` (`EnumWindows` filter PID, class `Qt622QWindow*`):
  - Dialog **Export**: title `Export-<Nama Draft>`, `Qt622QWindowIcon`, 720x663 di `(1382,-895)` saat
    editor 1920x1032. Tombol Export di dialog-relative `(589, 634)`, Close di `(671, 622)`.
  - **Share project** dialog: 640x444 di `(1422,-786)` → Create link / Cancel.
  - `Qt622QWindowToolSaveBits` (EditPilot bubble kecil kanan bawah, floating preview video 628x418) —
    abaikan, bukan dialog.
- **Popup menu** (Menu, submenu) dirender di dalam screenshot window editor (ambil bbox editor).
- Menu utama editor (klik kiri-atas ≈ konten `(90, 17)`): File 45, Edit 76, Layout 103, More 130,
  Help 156, Account 186, Settings 210, Back to home page 236, Quit 267 (y relatif konten).
  More ▸ hanya ToS/Privacy/copyright/Environment Testing/Version; Account ▸ hanya Delete account.
- **Export dialog** (27 Des): Name, Export to (`.../AppData/Local/CapCut/Videos`), Video ON, Remove
  watermark (Pro), Resolution 1080P, Bitrate Recommended, Codec H.264, Format mp4, Frame rate 30fps,
  Optical flow off; kiri bawah "Duration: 21s | Size: about 21 MB". Setelah klik Export (~4 dtk untuk
  21 dtk video): layar sukses "Video is saved to your desktop or laptop..." + TikTok/YouTube share;
  tombol `Open folder`, `Share`, `Close (671,622)`.
- **Home** (1440x960): sidebar Home (78,178), Creator Lab for CapCuttes (74,221) — Creator Lab for CapCuttes hanya halaman jelajah
  (For you/Favorites/Purchased + pencarian). Projects grid: kartu #1 (±306,745 thumbnail; label ±778),
  double-click buka draft → loading "Interface is being loaded. Wait a minute." ±25–35 dtk.
  Klik kanan kartu project: Upload / Rename / Duplicate / Delete. Tombol `+ Create project` di atas.

## 2. Koordinat editor 1920x1032 (konten, origin (782,-1080))

- Top bar: Menu `(90,17)` · Pro badge ~1560 · coins ~1660 · **Share `(1723,18)`** (dialog share project
  link) · **Export teal `(1735..1801, 7..28)` → klik `(1768,17)`**. (Cari ulang dengan scan piksel teal
  `R<100,G>150,B>150` kalau layout berubah.)
- Player: preview 240x420 di `(866..1106, 72..500)`; play/pause `(977,543)`; timecode `(640..920, 526..558)`.
- Timeline: ruler y≈613; konten mulai x≈182.5 (t=0). Skala zoom berubah tergantung CapCut:
  - draft 21 dtk + audio 99 dtk (BEST): **x ≈ 182.5 + 27.1 × t** (10 dtk = 453; 20 dtk = 724; 21 dtk ≈ 750);
  - draft 15 dtk + audio 1:55 (`TT Audio Flow`): **x ≈ 182.5 + 86.2 × t** (3 dtk = 441; 15 dtk = 1474);
  - draft pendek fit: `x = 185 + (1271/durasi)*t`.
  Kalibrasi selalu dengan membaca tick ruler di screenshot (tick mayor tiap 3 dtk) atau klik ruler + timecode.
- **Snapping ruler**: klik dalam ±8 px dari edge material (caption, clip, effect, transisi) akan snap ke
  edge itu — untuk sampling waktu bebas pilih x ≥10 px dari edge, atau klik ruler lalu Space
  (play) → tidur → Space (pause) untuk berhenti di waktu arbitrer.
- Track rows (BEST 1920x1032, y): text tracks ±654/688/720/744; filter ±766; effect ±793 & ±817;
  video ±838–915; audio ±930–985. (Bisa bergeser sesuai jumlah track.)
- Mode input teks: klik field → Ctrl+A → Ctrl+V dari clipboard (set clipboard via `Set-Clipboard` /
  tkinter). Hindari ketik per karakter untuk teks panjang/unicode.

## 3. Alur yang sudah terverifikasi end-to-end

**A. Buka draft tertentu**: Home → double-click kartu → tunggu ±30 dtk (sampai judul draft muncul di
top bar & panel Details menampilkan Name) → screenshot → kalibrasi timeline.
**B. Ekspor MP4**: klik Export `(1768,17)` → tunggu 2–3 dtk → cari window `Export-*` (EnumWindows) →
verifikasi setting di screenshot → klik dialog `(589,634)` → tunggu 4–60 dtk sampai teks sukses →
klik Close `(671,622)` → file di `...\CapCut\Videos\<Nama Draft>.mp4` → jalankan
`python tools/qa_mp4.py <file>` (spesifikasi, loudness, sheet watermark: pojok kiri bawah + detik akhir).
**C. Kembali ke Home / tutup app**: `PostMessage(hwnd, WM_CLOSE)` → editor → Home (5 dtk); WM_CLOSE lagi
di Home → muncul dialog kecil **"Confirm quit? A task is in progress, do you confirm to quit?"** (280x189
di `(1602,-578,1882,-389)`) → klik **OK** di `(1679,-417)`. Tunggu 2–3 dtk, cek proses CapCut = 0.
Jangan edit draft JSON / `root_meta_info.json` saat CapCut masih jalan.

**D. Alur audio library CapCut (terverifikasi 27 Des 2026, draft `TT Audio Flow`)**
1. Editor → tab **Audio** (konten `(87,55)`) → klik search box konten `(360,92)` → ketik keyword pakai
   virtual-key per huruf (Ctrl+V tidak jalan di field Qt) → Enter → tunggu 3–4 dtk.
2. Hasil list: baris ±56 px; judul (baris putih) + artis · durasi; ikon ☆ & ↓ di kanan; klik teks baris
   (mis. konten `(300,140)` utk baris #1) → preview diputar + tombol **+** teal muncul di kanan baris
   (konten `(625,147)` baris #1) → klik **+** → lagu masuk track audio di playhead sepanjang durasi penuh;
   total durasi draft ikut membesar (mis. 01:55:20). Panel kanan otomatis ke inspector audio.
3. Inspector audio (panel kanan, konten origin x=1300,y=36 crop 620x294): tab `Basic | Voice changer | Speed`
   di y≈51; Volume slider y≈145, field nilai `0.0dB` di konten `(1821,153)`; Fade in field di `(1821,194)`;
   Fade out field di `(1821,236)`; Normalize loudness (Pro) di y≈294. Edit field: double-click → Ctrl+A →
   ketik angka (VK digit/`.`=0xBE, `-`=0xBD) → Enter.
4. Trim audio ke durasi video: klik ruler di x(durasi video) → pilih clip audio (klik waveform, mis.
   konten `(700,893)` pada zoom 86 px/s) → **Ctrl+B** → klik bagian kanan → **Delete**. (Terbukti 115,67 →
   15,0 dtk.)
5. Data tersimpan: `materials.audios[]` (name, music_id, path mp3 cache), `materials.beats[].ai_beats`
   (beats_path `.beat`, beats_url), `materials.audio_fades[]` (fade_in/out_duration microseconds).
   CapCut meng-cache mp3 + `.beat` di `User Data\Cache\music\`. Analisis pakai `tools/music_analyze.py`.
6. Export MP4 membawa audio AAC stereo; fade terbukti di hasil ekspor. Lihat `MUSIK_DAN_BEATSYNC.md`.

## 4. Yang BELUM terverifikasi (roadmap ambil alih editing lewat UI)

Kerjakan bertahap, tiap alur: uji di draft uji `TT *` → screenshot → verifikasi hasil → catat koordinat
di sini → hapus draft uji. Prioritas sesuai kebutuhan template:

1. ~~Audio tab: cari lagu library, add ke timeline, volume/fade, panen music_id~~ (sudah — lihat 3D).
   Sisa: volume slider drag/-dB, keyframe volume ◆, Normalize loudness, Isolate voice, Add sound effects.
2. **Text**: Add text, edit isi via clipboard, panel Basic (font/size/warna/posisi), Text templates,
   Auto captions & Caption export SRT, Text to speech.
3. **Effects/Transitions/Filters**: buka tab, search nama, apply ke clip/range, atur durasi transisi.
4. **Keyframe & drag**: keyframe transform/scale/mask/speed curve, drag clip edges (trim), split
   Ctrl+B, marker M, hapus, duplicate Alt-drag.
5. **Mask & Remove BG & Stabilize & Auto reframe & Retouch** (properti butuh proses/analisis).
6. **Post as template** (fitur ada di string app; entry belum terlihat di menu utama — telusuri nanti).

## 5. Prinsip kerja

- **Preferensi pemilik (27 Des 2026): setelah selesai editing/ekspor, biarkan CapCut TETAP TERBUKA di
  editor** (jangan ditutup) supaya pemilik bisa langsung lihat-lihat. Tutup CapCut hanya bila memang perlu
  (rebuild/patch draft lewat pyCapCut, bersih-bersih draft uji, atau reset state UI) — dan beri tahu
  pemilik kalau harus ditutup.
- **Output default (28 Des 2026): hasil edit = PROJECT/DRAFT di CapCut Desktop yang tersinkron ke akun**
  (Auto sync ON → space `user1458001223412 ruang/Auto upload`), supaya muncul di CapCut Mobile pemilik
  (akun sama) dan **pemilik yang export lewat HP**. Pastikan ikon awan ☁ muncul di kartu project sebelum
  lapor. Detail di `CAPCUT_UI_AUTOMATION.md` §5b.

- pyCapCut dulu untuk yang massal/terstruktur (susun timeline, teks, keyframe, transisi/efek enum,
  filter, audio lokal). UI CapCut untuk yang tidak bisa pyCapCut atau butuh hasil app (musik library,
  caption otomatis, AI tools, mask, export).
- Setiap aksi UI yang mengubah draft: konfirmasi dulu draft mana, jangan menyentuh draft milik user tanpa
  izin; draft uji beri nama `TT ...` dan hapus setelah selesai.
- Selalu verifikasi visual (screenshot) + hasil akhir (MP4 via `tools/qa_mp4.py`); jangan klaim tanpa bukti.

## 5b. Sinkronisasi project ke HP pemilik (Auto sync — terverifikasi 28 Des 2026)

- **Kebutuhan pemilik**: setiap selesai edit, hasilnya jadi **project/draft di CapCut** dan muncul di HP
  (CapCut Mobile, akun sama) karena **export dilakukan pemilik lewat HP**.
- **Status di mesin ini**: Home → Projects → tombol **Project sync** (kanan toolbar Projects; di Home
  1440x960 pada (240,37) posisinya relatif `(1315, 692)`) → popup info: "Last synced … / Sync to
  `user1458001223412 ruang/Auto upload` / Settings". Klik **Settings** → dialog 512x754 (di `(704,140)`):
  tab **Draft** → **Auto sync = ON** ("Turn on to upload your projects to space automatically. You can
  also find the latest projects on CapCut Mobile and CapCut Online"), Synced items: ☑ **Projects**
  ☑ **Exported videos**, Default space `user1458001223412 ruang/Auto upload`, Size limit No limit,
  tombol Save `(704+131, 140+724)`.
- **Tanda project sudah tersinkron**: ikon awan ☁ di pojok kanan-atas kartu project (Projects). ND-I 2026
  DUMP, ND-H, ND-G, ND-F, ND-A (BEST) sudah ☁; draft baru dari pyCapCut muncul tanpa ☁ dulu → buka di CapCut
  / tunggu auto sync / klik Project sync sampai ☁ muncul sebelum lapor ke pemilik.
- **Alur produksi baru**: minta edit → build draft di Projects Desktop → buka di CapCut (biarkan terbuka) →
  pastikan ☁ sync → lapor nama draft ke pemilik → pemilik buka di HP (akun sama, Projects/Cloud) → export
  dari HP. Export MP4 di desktop hanya opsional untuk preview/QA.
- Space: kuota Space saat dicek 604,3 MB / 1027 GB; folder `Auto upload` di Space berisi video hasil export
  (auto-upload) + project. Jangan hapus isi Space tanpa izin pemilik.

## 6. Pelajaran draft JSON & keyframe (dari build showcase 27 Des 2026)

- **KFTypeAlpha di klip video track utama bisa membuat klip blank** di CapCut 10.1 (frame hitam) —
  untuk fade-out penutup pakai **klip hitam PNG overlay di track video teratas + alpha keyframe 0→1**
  (terbukti jalan di `ND-F Recap 2026 (SHOWCASE)`).
- **Draft disimpan ganda**: setelah CapCut membuka/menyimpan draft, ada salinan di
  `Timelines/<uuid>/draft_content.json`. Kalau mem-patch `draft_content.json` manual saat CapCut tertutup,
  patch **root dan salinan Timelines** (CapCut membuka dari salinan internal — patch root saja diabaikan).
  Solusi termudah: rebuild draft dari script (folder dibuat ulang bersih) lalu buka sekali.
- **Keyframe**: pakai waktu di batas frame 30fps (`round(frame*1e6/30)`), jangan melebihi durasi klip
  (CapCut membulatkan durasi segmen ke frame). ClipSettings `transform_x/y` satuan setengah kanvas;
  untuk teks/keyframe `position_y`: **positif = naik**.
- **Kredit bergulir**: 1 TextSegment multi-baris + 2 keyframe `position_y` (mis. −1,85 → +1,90) +
  `content.styles[]` multi-range (range indeks karakter) untuk warna/ukuran per baris (judul kuning, sub
  italic, role abu kecil, nama putih).
- **Kartu strobo / overlay**: PNG di-render PIL (font dari `User Data/Cache/effect/.../*.ttf`, mis.
  PlayfairDisplay-Bold) lalu dipakai sebagai klip image di main/overlay; PNG RGBA transparan (gradien)
  bekerja sebagai overlay di track video di atas `main`.

## 7. Panen aset live via UI (Fase 2–3, 28 Des 2026) — draft uji `TEMPLA LAB`

- Draft uji: `tools/build_lab_draft.py` (3 klip 4 dtk + 1 teks). CapCut harus **tertutup** saat build,
  lalu buka lagi; draft jadi kartu #1 di Home. Skrip panen: `tools/harvest/`.
- **Font**: klik text clip di timeline → panel kanan Text>Basic → baris Font (center ≈ (1650,237) saat
  panel kanan lebih lebar; sebelumnya (1514,236) — cek posisi baris) → popup `Qt622QWindowIcon` 546×640
  dipindah ke (700,90) via `SetWindowPos(hwnd,0,700,90,0,0,0x0001|0x0004)`. Search box (980,131):
  klik → Ctrl+A → clipboard paste (Win32 CF_UNICODETEXT, bukan tkinter) → **Enter** (baru filter jalan) →
  klik hasil pertama (800,233). Font terpasang → `fonts[0]` di `draft_content.json` berisi
  `resource_id`, `title`, `effect_id`, `path` (cache `.../Cache/effect/<rid>/...ttf`).
- **Transisi/Filter/Efek (grid panel)**: klik kartu di grid → CapCut masuk mode "Previewing — <tab>" dan
  tombol **+** (lingkaran teal) muncul di pojok kanan-bawah kartu → klik **+** → material tertulis ke
  `draft_content.json` (autosave instan; mtime berubah < 1 dtk).
  Grid Transitions: 5 kolom, `left=133+105*(c-1)`, `top=148+117*(r-1)`; center `(left+44, top+40)`;
  tombol + `(left+74, top+67)`. Grid Filters/Effects: `left=142+103*(c-1)`, `top=151+116*(r-1)`;
  center `(left+40, top+40)`; tombol + `(left+72, top+69)`. Baris 1–3 penuh; baris 4 terpotong (tombol +
  tidak terjangkau) → scroll panel dulu untuk baris berikutnya.
- Tab panel (y≈52, editor maximized 1920×1032): Media 37 · Audio 82 · Text 132 · Stickers 183 ·
  Effects 232 · Transitions 283 · Captions 338 · Filters 389 · Adjustment 444 · Creator Lab for CapCuttes 505 · AI avatar 558.
- Jenis material di `draft_content.json`: transisi → `materials.transitions` (duration 2.000.000 µs,
  `is_overlap: true`, `category_name`); filter → `materials.effects` `type:"filter"` (value 1.0; tiap apply
  menambah track `filter` baru — menumpuk); efek video → `materials.video_effects` `type:"video_effect"`
  dengan `adjust_params` (mis. `effects_adjust_speed`, `effects_adjust_intensity`, `effects_adjust_size`).
- Dialog kecil 320×183 "Create duplicate frames for transition" muncul tiap apply transisi di lab
  (klip 4 dtk < durasi transisi 2 dtk) → klik OK di rel (0.834, 0.858) jendela dialog (cari window
  `Qt622QWindowIcon` 150–600 × 80–400 px milik CapCut).
- Toast Windows "T3 Code — Thread completed" = notifikasi sistem (bukan window CapCut); hilangkan:
  Win+N → "Clear all" → Esc. Jangan klik X toast satu per satu.
- Kalau CapCut ter-restore (klik nyasar di title bar dsb.): `ShowWindow(hwnd, 3)` + `SetForegroundWindow`
  (Alt trick) → maximized `(-8,-8,1928,1040)`, konten origin (0,0).
- **Tombol + dideteksi warna**: setelah kartu diklik, cari blob warna teal `(0,193,205)` bulat 10–44 px
  di panel (x 0–670, y 120–580) paling dekat kartu → klik centroid (`harvest_common.find_plus_near`).
  Lebih andal daripada koordinat tetap (posisi + bergeser ±6–10 px antar kartu/baris).
- **Scroll daftar**: wheel −4 notch di (400,320) ≈ 1 layar ke bawah (nama item berganti); posisi scroll
  setelah relaunch CapCut bisa beda → selalu screenshot + cek nama sebelum panen.
- Baris ke-4 yang terpotong toolbar tidak bisa dipanen (tombol + di luar area klik).
- **Animasi teks** (panel kanan Text → Animation, bukan panel kiri): pilih text clip dengan mengklik teks di
  preview canvas (≈ (980,282) saat teks di tengah kanvas); tab `Animation` di (1391,57); segmented In/Out/Loop
  di y=118 (x 1415/1605/1800); grid 7 kolom (x 1357,1431,1506,1578,1652,1728,1802) × 4 baris (y 252,340,427,512).
  **Klik kartu langsung menerapkan** animasi (tanpa tombol +) → `materials.material_animations[].animations[]`
  bertambah/berubah (`type` in/out/loop, `duration` 500.000 µs, `category_name` In/Out/Loop). Kartu "None"
  (kol0,baris0) = hapus animasi.
- **SFX** (tab Audio → Sounds effects): ganti dropdown sidebar "Music" → "Sounds effe…" (atau klik item
  sidebar "Sounds effe…" di (55,266) saat panel ringkas). Kategori SFX: Trending, ASMR, Swooshes,
  Variety Show, Vlog, Comedy, Gaming, Machines, Ding, Copyright. Lebih cepat pakai **search box (360,105)**
  → paste keyword → Enter. Hasil = **daftar baris** (bukan grid): tinggi baris ≈59 px, baris pertama ≈ y 148,
  klik judul baris di x≈250 → tombol **+** teal muncul di sisi kanan baris (x 540..672 → `find_plus_right`)
  → klik + → material audio `type:"sound"` di `materials.audios` dengan **ID di `effect_id`**
  (`resource_id` kosong), `duration` µs, `copyright_limit_type:"none"`, file cache `Cache/music/<hash>.mp3`.
  Jangan klik "Audio generator" (AI) — itu bukan SFX.
