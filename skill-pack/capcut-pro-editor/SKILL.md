---
name: capcut-pro-editor
description: Edit template CapCut layaknya pro editor memakai pyCapCut — pola daily vlog cinematic, weekend story, coming soon, birthday/recap, recap kredit film (kredit bergulir + hitungan hari), travel dump grid (kolase foto cepat), jedag-jedug (JJ), quotes/POV, pasar domestik dan non-domestik, beat sync, tipografi, cover, musik library commercial, draft CapCut desktop, dan loop improve dari performa template. Pakai saat pengguna minta bikin template CapCut, draft pyCapCut, edit pro, atau variasi template.
---

# CapCut Pro Editor

Agent mengedit seperti pro editor template CapCut: bukan asal susun klip, tapi pola terbukti kreator laris, timeline detik per detik, beat sync, dan QA sebelum serah. Detail resep: `references/pola-template.md`. Bedah video recap kredit film & travel dump grid: `references/bedah-video-recap-dump.md`. Bedah channel Calon.Editor (opening Pro Creator Lab for CapCutte, tempo grid, SFX): `references/bedah-calon-editor.md`. API terverifikasi: `references/pycapcut-api.md`. Generator: `scripts/buat_draft.py`. Log performa: `templates/log-hasil.md`.

## Prinsip pro editor

1. **Hook 1,5 detik pertama**: visual bergerak + teks judul besar masuk sebelum detik 0,5. Penonton memutuskan lanjut atau scroll di sini.
2. **Struktur tiga babak**: opening judul, isi slot pengguna, penutup emosional/CTA. Tanpa babak, template terasa asal edit dan sulit lolos kurasi Pro Creator Lab for CapCutte.
3. **Beat sync**: potong klip menempel titik beat. Non-domestik halus tiap 2-4 beat; JJ tiap beat/setengah beat di dentuman bass. Jangan potong di antara beat.
4. **Ritme**: durasi slot konsisten (2-2,5 detik non-domestik), satu speed ramp atau zoom punch per babak sebagai aksen, bukan tiap klip.
5. **Tidak ada klip diam**: tiap foto/klip punya keyframe zoom/pan pelan (Ken Burns 100-112%) atau punch JJ (103-130%).
6. **Kontinuitas warna**: satu tema satu tone. Grading film selaras antar klip: kontras +10-25, saturasi -5-15, vignette +15-30, grain halus. Jangan campur kota/tema dalam satu template.
7. **Batasi efek**: non-domestik maksimal 2 efek, 2-3 jenis transisi (whip, zoom, light leak, dissolve, film burn, 8-20 frame). Domestik JJ boleh ramai tapi polanya berulang ikut beat.
8. **Tipografi**: maksimal 3 font, idealnya 2. Judul kondensasi kapital (Bebas Neue/Anton padanan) atau serif elegan (Playfair padanan); pendukung sans bersih lowercase kecil; script hanya aksen birthday/penutup. Putih/krem, shadow lembut, hindari 15% terbawah layar (zona caption).
9. **Cover menentukan klik**: frame terbaik HD + judul besar kontras, terbaca sebagai thumbnail kecil, bukan hitam polos.
10. **Judul template = kata kunci pencarian**, tanpa typo: DAILY VLOG, WEEKEND STORY, COMING SOON, JANUARY RECAP.
11. **Musik jalur aman**: library commercial CapCut, hook masuk cepat, fade in 0,3-0,5 detik, fade out 0,8-1,5 detik. Jangan akali copyright dengan speed 1,1/0,9. Bila copyright check gagal, ganti track.
12. **Durasi non-domestik minimal 15 detik**, slot pemula 4-10. Slot sedikit = pengguna lebih mudah mengisi = uses lebih tinggi.
13. **Recap/dump beda ritme**: pola *recap kredit film* & *travel dump grid* memotong foto **0,45–1,0 dtk** (17–40 foto), hook berupa angka bergerak (penghitung hari, flip tahun) atau grid kolase yang terisi bertahap, kredit film bergulir kolom kanan (judul kuning, isi putih, placeholder "@Your Name", gradien gelap) atau babak foto full-screen tanpa teks. Jangan pakai slot 2–2,5 dtk pola daily vlog untuk pola ini. Lihat `references/bedah-video-recap-dump.md`. Ekspor 720x1280 sudah cukup untuk template laris — komposisi & ritme lebih menentukan dari resolusi.
14. **Tanpa watermark CapCut (wajib)**: setiap video final wajib bersih dari watermark/logo CapCut (pojok kiri bawah maupun end-card di akhir video). Di CapCut Export pastikan *Remove watermark* ON (akun Pro), lalu cek hasil ekspor dengan `tools/qa_mp4.py`; kalau masih ada, ekspor ulang atau crop 4–6% tepi. Jangan pernah upload template dengan watermark.
15. **Opening = pembeda Pro Creator Lab for CapCutte** (bedah Calon.Editor): mulai dari **opening** — mis. montase beku 0,1 dtk dari frame awal tiap klip + SFX timer 3× (atau mask/keyframe zoom), baru montase. Kunci **satu tempo grid** per video: recap 0,47 dtk/klip · standar 1,9–2,6 dtk/klip · lambat 3,5–3,8 dtk/klip; hold penutup 3–5 dtk. Judul **2 lapis** (sans/display tebal kuning/putih + script pendamping) + placeholder `A Video by Your Name`. Transisi hemat (hard cut default, 1–3 aksen per video), SFX berpasangan tiap transisi/teks, grading **filter ganda ±50**, audio target RMS mean −16 s/d −14 dB. Detail: `references/bedah-calon-editor.md`.
16. **THUMBNAIL/COVER WAJIB (instruksi pemilik 28 Des 2026)**: setiap video/project wajib punya thumbnail. Set **Cover** di CapCut (tombol Cover di kiri-bawah track utama → pilih frame terbaik atau upload gambar cover custom 1080x1920) — jangan biarkan cover default (sering frame hitam/pudar). Kriteria: frame terbaik + judul besar kontras, terbaca di kartu kecil (cek 360×640), subjek/tema jelas, hindari frame transisi/blur. Simpan juga file cover `output/<nama>_cover.jpg` + preview di evidence; ikut unggah ke Drive bila diminta. Belum ada di project = belum selesai (checklist QA: cover terpasang + tidak hitam).

## Pasar: domestik vs non-domestik

- **Non-domestik** (target utama pemilik): Inggris penuh judul/teks/caption/hashtag, tema universal daily vlog/cinematic/travel/recap/birthday, mentahan Pexels vertikal HD kota luar, beat halus, peluang Pro Creator Lab for CapCutte dan reward lebih besar, viral lambat, butuh konsistensi 1-3/hari.
- **Domestik**: Indonesia/slang, JJ foto, quotes/POV galau, birthday cute, JJ motor; sound viral lokal, potong tiap beat, cepat viral tapi reward kecil, umur tren pendek, musik sering copyright sehingga sulit Pro Creator Lab for CapCutte.
- Jangan campur bahasa dalam satu template. Tentukan pasar sebelum edit.

## Pola siap pakai (ringkas)

Resep timeline lengkap di `references/pola-template.md`.

- **daily-vlog** 21 dtk 8 slot: opening zoom punch + "DAILY VLOG/moments in life", slot pagi-siang-sore-malam caption kecil timestamp/frasa, penutup "thank you for everything".
- **weekend-story** 24 dtk 9 slot: satu kota, "WEEKEND STORY", day one sampai city lights, penutup "see you monday".
- **coming-soon** 20 dtk 4 slot: teaser "ARE YOU READY?", hero slow-mo, tanggal, "COMING SOON", fade to black di hit terakhir.
- **birthday** 18 dtk 6 slot: script "happy birthday", pastel, dissolve lembut, musik box. Recap: label tanggal tiap klip, penutup terima kasih bulan ini.
- **jj** 12 dtk 2 foto: siklus beat punch zoom/mirror/flash, loop mulus kembali posisi awal.
- **quotes** 15 dtk 3 latar: teks kata per kata, kata kunci kuning, latar hujan/senja gelap, penutup penyemangat.
- **recap-credits** (Pola A bedah video) 28–36 dtk: 1 klip hero kereta/jembatan + hitungan hari "16/365→365/365" & flip tahun 2026→2027 (energik, sans tebal) atau teks serif kata demi kata + "Good Night!" (reflektif) → strobo kartu hitam/krem atau flash film burn → montage 25–40 foto satu tone sunset potong 0,45–0,65 dtk + kredit film bergulir kolom kanan 35% (judul kuning, "@Your Name").
- **travel-dump-grid** (Pola B bedah video) 17,6 dtk: latar hitam + judul "TRAVEL" tebal / "DUMP" tipis di tengah, ubin foto grid 3 kolom terisi tiap ±0,5 dtk sampai menutup judul → 15–18 foto full-screen potong 0,65–1,0 dtk tanpa teks, satu tone hangat.

## Ambil alih editing lewat UI CapCut (mode utama bila pyCapCut terbatas)

Agent **mengambil alih editing langsung di aplikasi CapCut Desktop** (klik, hotkey, drag, isi panel,
screenshot) untuk semua yang tidak bisa/tidak praktis lewat pyCapCut. Playbook operasional (koordinat
terverifikasi, window/dialog, alur ekspor, roadmap): `CAPCUT_UI_AUTOMATION.md` di folder kerja
(`Capcut Creator`). Helper: `tools/capcut_ui.py`.

- **Pembagian**: pyCapCut untuk draft massal terstruktur (timeline, teks, keyframe, transisi/efek enum,
  filter, audio lokal, variasi cepat). **UI CapCut** untuk: musik library CapCut, Auto captions/lyrics,
  Text to speech, auto reframe/stabilize/noise reduction/retouch, motion tracking, mask & compound clip,
  LUT, speed curve, export MP4, (nanti) Post as template.
- **Bank skill teknik (55 skill `capcut-*`, terpasang di `~/.config/opencode/skills/` + salinan repo di
  `skill-pack/capcut-skills/`)**: panggil skill spesifik saat butuh langkah detail — mis.
  `capcut-whip-pan-transition`, `capcut-zoom-match-transition`, `capcut-beat-marker-montage`,
  `capcut-beat-speed-ramp`, `capcut-foreground-mask-wipe`, `capcut-clone-yourself`,
  `capcut-text-behind-subject`, `capcut-video-inside-text`, `capcut-moving-mosaic`, `capcut-three-panel-split`,
  `capcut-green-screen-key`, `capcut-hsl-curve-grade`, `capcut-color-wheel-balance`,
  `capcut-dialogue-music-ducking`, `capcut-layer-transition-sfx`, `capcut-caption-highlights`,
  `capcut-srt-round-trip`, `capcut-cover-still-frame`, `capcut-export-bitrate-test`, dll.
  Peta lengkap 55 skill: `CAPCUT_SKILLS_INDEX.md`.
- **Shortcut kunci CapCut Desktop**: Ctrl+B split · M marker · I/O in-out · ←/→ step frame · Alt+drag
  duplikat ke atas · Ctrl+Z undo · klik kanan klip → Create compound clip / Freeze / Extract audio /
  Replace clip / Copy-Paste attributes / Split scenes.
- **Aturan**: uji alur UI baru di draft `TT *` dulu, catat koordinat di playbook, hapus draft uji setelah
  selesai; jangan sentuh draft milik user tanpa izin; selalu verifikasi lewat screenshot + `tools/qa_mp4.py`.
  **Preferensi pemilik (27 Des 2026): setelah selesai ekspor, biarkan CapCut tetap terbuka di editor** —
  tutup hanya bila perlu rebuild/patch draft atau bersih-bersih, dan beri tahu pemilik.
- **Pelajaran draft JSON CapCut 10.1** (dari `ND-F Recap 2026 (SHOWCASE)`): `KFTypeAlpha` di klip video
  track utama bisa bikin klip blank → fade-out pakai klip hitam PNG overlay + alpha keyframe; setelah draft
  pernah dibuka CapCut, salinan draft ada di `Timelines/<uuid>/draft_content.json` (patch root + salinan itu,
  atau rebuild draft dari script); keyframe pakai batas frame 30fps & ≤ durasi klip; teks `position_y`
  positif = naik (kredit bergulir: 1 text multi-baris + 2 keyframe position_y + `content.styles[]`
  multi-range untuk warna/ukuran per baris); PNG RGBA transparan bisa jadi overlay di track video.

## Batas pyCapCut (jujur ke pemilik)

- pyCapCut membuat **file draft** dari script Python. Draft hanya dibuka di **CapCut desktop** Windows/Mac, tidak langsung di HP/Web. Jalan memutar: buka desktop, upload Cloud Space akun sama, lanjut HP.
- **Musik library CapCut — alur UI terverifikasi (27 Des 2026)**: tidak ada API pencarian, tapi lewat UI
  CapCut lagu bisa dicari & dipasang: tab **Audio** → search box → Enter → klik baris → klik tombol `+`.
  Setelah di-add, CapCut meng-cache **mp3 + file `.beat` (time/value/energy)** di `User Data/Cache/music/`
  dan menulis `music_id`, `path`, `beats_path`, `audio_fades` ke `draft_content.json` → bisa dianalisis
  dengan `python tools/music_analyze.py <mp3> --beat <.beat> --grid beat|half|bar` (BPM, regularitas beat,
  downbeat, peta seksi SEPI/SEDANG/PUNCAK, grid potongan). Panduan pilih lagu + resep beat-sync:
  `MUSIK_DAN_BEATSYNC.md`; katalog hasil panen: `assets_bank/_music/CAPCUT_MUSIC_CATALOG.md`.
  Catatan: Ctrl+V tidak jalan di field Qt CapCut — ketik per huruf pakai virtual-key; field angka panel
  (Volume/Fade in/Fade out) diedit via double-click → Ctrl+A → ketik → Enter.
- **Aset CapCut sebagai bahan editing**: kategori transisi, efek video, font, filter, animasi, efek suara, karakter, mask sudah terkatalog di `aset.db` (6.725 baris) — tulis `resource_id`/`effect_id` atau nama enum pyCapCut ke draft JSON, CapCut mengunduh & meng-cache sendiri (`User Data/Cache/effect/...`). Cek kolom `status_uji` sebelum pakai (filter VectCutAPI gagal). Stiker, template teks, template, musik belum terkatalog — panen bertahap lewat UI: tambahkan item di draft uji → baca material/ID di `draft_content.json` → catat di `aset.db`.
- **Tidak auto-export, tidak auto-upload template.** Musik library commercial, cek font tersedia, grading visual, cover, monetisasi, copyright check, upload: manual di CapCut.
- CapCut Desktop 10.1 sebenarnya punya fitur **Post as template** (terlihat di string aplikasi: "Post as template", "How to post a template?", dukungan harga template berbayar, business template) — tapi tetap lewat UI/aplikasi (bukan API/pyCapCut). Sebagian konten dibatasi hanya bisa dipost dari mobile (lip sync, AI effects/removal/expansion/remix, Magic cutout, adapted lyrics). Entry point-nya belum terlihat di menu utama CapCut Desktop saat dicek (Home, Creator Lab for CapCuttes, Menu, Share, klik kanan project) — kemungkinan muncul lewat alur/akun kreator tertentu.
- Yang diotomatiskan: susunan slot, durasi, teks, keyframe, transisi/efek enum, audio lokal, variasi massal satu pola beda tema/teks/urutan.
- Semua keputusan edit ditulis eksplisit di script; agent yang menentukan dari resep pola, bukan AI di dalam pyCapCut.

## Alur kerja agent

0. **Output default ke pemilik (28 Des 2026)**: setiap diminta edit → hasilnya adalah **project/draft di
   CapCut Desktop** yang otomatis tersinkron ke akun (Auto sync ON → space `user1458001223412 ruang/Auto
   upload`), sehingga muncul di **CapCut Mobile** pemilik (akun sama); pemilik **export lewat HP**. Pastikan
   ikon awan ☁ muncul di kartu project (Projects) sebelum lapor. Export MP4 di desktop opsional untuk
   preview/QA. Biarkan CapCut tetap terbuka setelah selesai (kecuali perlu rebuild/patch draft).

1. Brief: pola, pasar, tema, judul kata kunci, bahan (folder klip/foto) atau mentahan Pexels. Satu pertanyaan klarifikasi bila ambigu, selebihnya putuskan dari resep.
2. Siapkan bahan vertikal HD satu tema satu tone, tanpa logo brand/figur publik/watermark. Beri nama urut slot.
3. Generate draft: `~/workspace/pycapcut-venv/bin/python scripts/buat_draft.py --pola daily-vlog --bahan <folder> --judul "DAILY VLOG" --output <folder-draft> --nama <nama-draft>`
4. QA draft: `draft_content.json` terbentuk, jumlah track/segment sesuai pola, durasi total sesuai resep, teks tidak typo.
5. Setelah ekspor MP4: cek spesifikasi + watermark dengan `python tools/qa_mp4.py <file.mp4>` (sheet frame awal/tengah/akhir + potongan pojok kiri bawah + detik terakhir). Wajib bebas watermark CapCut sebelum diserahkan/diunggah.
6. Serahkan ke pemilik: path draft, cara buka di CapCut desktop, langkah manual tersisa (musik library, font, cover, upload). Jangan klaim bagus/viral sebelum pemilik melihat di desktop/HP.
7. Catat ke log hasil setelah upload.

## Loop improve

- Catat tiap template di `templates/log-hasil.md` (salin ke folder kerja pemilik): tanggal, pola, pasar, judul, uses, ekspor, komentar, status Buddy/Partner/Pro.
- Bandingkan pola yang sama: tema, cover, judul, musik, jumlah slot. Ubah **satu variabel per iterasi** agar sebab-akibat terbaca.
- Misi Buddy patokan: 5 template masing-masing 50 ekspor dalam sebulan; jaga minimal 5 template/bulan agar status tidak hilang.
- Pola yang ekspornya jalan diulang variasinya; pola mati dua iterasi ditinggalkan, bukan dipaksa.
- Klaim performa hanya dari angka log/Creator Center, bukan perkiraan.

## Larangan

- Jangan menyalin template/karya kreator lain apa adanya; tiru pola struktur, buat versi sendiri.
- Jangan pakai musik copyright, logo brand terbaca, figur publik, watermark untuk template monetisasi.
- Jangan pernah menyerahkan/mengunggah video final yang masih ada watermark CapCut (selalu buang: pojok kiri bawah & end-card di akhir video).
- Jangan janji penghasilan, uses, atau lolos Pro Creator Lab for CapCutte.
- Jangan login/daftar/upload atas nama pemilik tanpa perintah eksplisit.
