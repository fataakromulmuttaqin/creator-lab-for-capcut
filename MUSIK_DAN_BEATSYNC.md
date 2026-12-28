# Memilih Lagu yang Pas & Editing Keren Berbasis Beat (CapCut)

Metode kerja untuk **memilih musik** (library CapCut atau file lokal) dan **mengedit mengikuti musik**
(slot menempel beat, aksen di downbeat, energi naik-turun mengikuti seksi lagu). Diuji 27 Des 2026 di
CapCut Desktop 10.1.0.4336 (draft uji `TT Audio Flow`, terverifikasi lewat ekspor MP4).

## 1. Fakta teknis alur audio CapCut (terverifikasi)

- Tab **Audio** (editor) → search box (konten x≈360, y≈92; ketik pakai virtual-key per huruf — Ctrl+V
  tidak jalan di field Qt ini) → Enter → daftar hasil: judul, artis, durasi, tombol ☆ (favorit) & ↓.
- Klik baris → preview diputar + tombol **+** (bulat teal, kanan baris ≈ konten (625,147) untuk baris)
  → **Add to track**: lagu masuk track audio di playhead, panjang penuh; total durasi draft ikut membesar.
- Panel kanan audio (tab **Basic | Voice changer | Speed**): **Volume (dB)**, **Fade in (s)**,
  **Fade out (s)** (field angka: double-click → Ctrl+A → ketik → Enter), Normalize loudness (Pro),
  Enhance voice, Audio translator, Reduce noise, Isolate voice. Ada diamond ◆ keyframe volume.
- **Trim**: playhead ke durasi video (klik ruler) → pilih clip audio → **Ctrl+B** → pilih potongan kanan →
  **Delete**. (Terbukti: audio 115,67 dtk dipotong jadi 15,0 dtk, ekspor 15 dtk sukses.)
- Setelah lagu ditambahkan, CapCut meng-cache:
  - `User Data/Cache/music/<hash>.mp3` — file audio lokal (bisa dianalisis dengan `tools/music_analyze.py`).
  - `User Data/Cache/music/<hash>.beat` — JSON beat CapCut: `time` (ms, 200 beat pertama),
    `value` (1–4 = aksen/downbeat; di "Cinematic Piano" value 1 = downbeat tiap 4 beat), `energy` (per beat).
  - `draft_content.json`: `materials.audios[]` → `music_id`, `name`, `duration`, `path`, `app_id`,
    `category_name:"search_audio"`; `materials.beats[].ai_beats` → `beats_path`, `beats_url`,
    `melody_percents`; `materials.audio_fades[]` → `fade_in_duration`/`fade_out_duration` (microdetik).
- Kategori tab Audio: Vlog, Marketing, Cute, Dreamy, Travel, Beauty, Fitness, Party, Phonk, Hip-Hop,
  Sounds effects, Copyright (label kategori bisa berubah sesuai region/versi).
- Ekspor MP4 membawa audio AAC stereo; fade terbukti di hasil ekspor (awal 0–0,15 dtk −42,6 dB vs
  tengah 7–8 dtk −13,2 dB vs akhir 14,55–14,95 dtk −16,7 dB).

## 2. Cara memilih lagu yang pas

### 2.1 Kriteria per pola (Brief Musik)

| Pola | Keyword search CapCut | Karakter / BPM | Bentuk energi yang dicari | Durasi min |
|---|---|---|---|---|
| ND-A Daily Vlog | `cinematic piano`, `daily vlog`, `music box`, `soft cinematic` | instrumental/piano, 70–115 BPM | langsung terdengar < 2 dtk (intro sepi ≤ 2 dtk), lembut lalu naik pelan; tanpa drop kasar | ≥ 21 dtk |
| ND-B Weekend Story | `travel`, `indie acoustic`, `uplifting indie`, `happy vlog` | akustik/indie pop ceria, 90–125 BPM | hook langsung, energik stabil, ada bagian cerah untuk city lights | ≥ 24 dtk |
| ND-C Coming Soon | `trailer`, `epic cinematic`, `riser`, `cinematic intro` | trailer/epic, bebas BPM | build-up → drop/hit jelas (idealnya di 13–14 dtk utk pola 20 dtk), stop tegas | ≥ 20 dtk |
| ND-D / D-C Birthday | `birthday music box`, `cute piano`, `happy birthday acoustic` | music box/pastel, 80–110 BPM | lembut manis, stabil | ≥ 18 dtk |
| ND-E Recap / Recap Kredit Film | `nostalgic`, `emotional cinematic`, `cinematic piano`, `indie folk`, `memory` | sinematik/reflektif (serif) atau pop nostalgia (energik), 100–133 BPM | intro pelan 4–8 dtk → naik → PUNCAK panjang di bagian montage (mis. mulai detik 25–35) | ≥ 30 dtk |
| Travel Dump Grid | `travel vlog`, `happy travel`, `tropical house`, `summer indie`, `folk acoustic` | ceria/upbeat, 100–130 BPM | pelan di babak grid → penuh saat foto full-screen | ≥ 18 dtk |
| D-A JJ Loop / D-D JJ Motor | `phonk`, `breakbeat`, `dj remix`, `trap beat` | 120–160 BPM | drop menghentak di 7–15 dtk | ≥ 12–15 dtk |
| D-B Quotes | `piano sedih`, `sad cinematic`, `emotional piano`, `rain ambient` | piano/ambient, 60–80 BPM | pelan stabil, emosional | ≥ 15 dtk |

Judul track library CapCut sering deskriptif use-case (mis. *"Happy Daily Vlog Traveling Folk Indie
Acoustic Inspiring"*, *"Travel Summer Positive Tropical House"*) → keyword boleh meniru frasa itu.

### 2.2 Rubrik skor cepat (100 poin) setelah track di-add & dianalisis

| Komponen | Bobot | Cara ukur (`tools/music_analyze.py`) |
|---|---:|---|
| BPM cocok pola | 25 | `bpm` dalam rentang target ±10% (dan interval beat pas untuk slot: slot = N beat) |
| Hook cepat | 20 | RMS detik 0–2 dtk tidak lebih dari 10 dB di bawah puncak; tidak ada hening awal |
| Bentuk energi cocok | 25 | peta seksi: SEPI/SEDANG/PUNCAK — posisi PUNCAK ada di rentang waktu babak utama pola |
| Beat stabil | 15 | `beat_regularity_ms` σ < 15 ms (CapCut `.beat`); kalau tanpa `.beat`: estimasi onset |
| Durasi & ekor | 15 | durasi ≥ durasi pola + fade out, outro tidak terpotong kasar |

### 2.3 Alur memilih (5 langkah)

1. Tentukan pola → ambil keyword + BPM target dari tabel 2.1.
2. Di CapCut: Audio → ketik keyword → baca daftar (judul/artis/durasi); pilih 2–4 kandidat yang namanya
   paling cocok (kata kunci mood/use-case + durasi cukup).
3. Untuk tiap kandidat: klik baris → `+` (add ke draft scout `TT Audio Flow`) → baca `draft_content.json`
   untuk `music_id` + `path` mp3 + `beats_path` → jalankan
   `python tools/music_analyze.py "<mp3>" --beat "<.beat>" --grid beat --json "assets_bank/_music/analysis/<nama>.json"`.
4. Nilai dengan rubrik 2.2; simpan hasil di `assets_bank/_music/CAPCUT_MUSIC_CATALOG.md`.
5. Track pemenang dipakai di draft asli (add lewat UI), lalu trim + fade di panel audio.

## 3. Editing keren yang mengikuti musik (beat-driven)

### 3.1 Punya data beat CapCut → rencanakan potongan

- `.beat` CapCut memberi `time` (ms), `value` (aksen; biasanya value 1 = downbeat tiap 4 beat), `energy`.
- `music_analyze.py --grid half|beat|bar` mengeluarkan daftar waktu potong siap pakai:
  - **half** = tiap ½ beat (mis. 0,27 dtk @109 BPM → untuk montage super cepat/JJ).
  - **beat** = tiap beat (0,55 dtk @109 BPM → pas rentang pola recap 0,45–0,65 dtk).
  - **bar** = tiap 4 beat/downbeat (2,18 dtk @109 BPM → untuk aksen besar: strobo, flash, leak, impact).
- Cocokkan slot dengan beat: slot ideal = N beat (atau N bar). Contoh @109 BPM: 1 beat = 0,55 dtk,
  2 beat = 1,09 dtk, 4 beat = 2,18 dtk, 8 beat = 4,36 dtk. Kalau pola butuh 2,5 dtk, pilih track
  ~96 BPM (beat 0,625 × 4 = 2,5 dtk) atau geser boundary slot ke beat terdekat.
- Potong klip di CapCut: Ctrl+B di playhead (atau drag edge) tepat di waktu grid; aktifkan snapping.

### 3.2 Pola pemakaian energi (dari peta seksi)

- **Intro** (SEPI): hanya untuk hook visual/judul/teks pembuka (0–4 dtk). Kalau lagu punya intro sepi
  > 2 dtk dan pola butuh hook langsung, potong mulai beat setelah intro (mis. Cinematic Piano:
  intro 0–4 dtk, mulai di 4,36 dtk = beat ke-8).
- **Build (SEDANG)**: babak isi / pengenalan slot; transisi halus (Dissolve/Woosh).
- **PUNCAK**: babak montage / penutup emosional. Tempatkan: potongan tercepat, transisi besar
  (Light Beam, film burn/Leak, flash) **di downbeat pertama seksi PUNCAK**, maybe impact shake di downbeat.
- **Outro**: fade out 0,8–1,5 dtk (field Fade out di panel audio) atau potong 1–2 beat sebelum
  lagu berakhir alami.
- Layering SFX (dari skill `capcut-layer-transition-sfx`): whoosh 1–2 frame sebelum cut, impact tepat di
  downbeat, tail fade 0,5 dtk — taruh di track terpisah.

### 3.3 Volume & mixing

- Musik: 0 s/d −2 dB (field Volume), atau 80–90% linear; klip video asli dikecilkan (pyCapCut volume
  0,22 / UI volume clip ± −13 s/d −20 dB) bila ada suara asli.
- Fade in 0,3–0,5 dtk; fade out 0,8–1,5 dtk.
- Cek ekspor: `python tools/qa_mp4.py <file.mp4>` → `mean_volume` sehat sekitar −14 s/d −18 dB,
  `max_volume` ≤ −1 dB (tidak clipping).
- Voiceover/dialog + musik: ducking 4 keyframe volume (lihat skill `capcut-dialogue-music-ducking`).

## 4. Contoh analisis (Cinematic Piano — Aliaksei Yukhnevich, 01:55, music_id 7448932770816509962)

- BPM 109,1; beat 0,55 dtk; σ 6,2 ms; 200 beat dalam file `.beat` (0,55–109,1 dtk); downbeat tiap 4
  beat mulai beat idx 3 (2,18 dtk; value=1 = aksen terkuat, energy 103,9).
- Seksi: 0–4 dtk SEPI (−28,9 dB) → 4 dtk masuk SEDANG (−15,6) → PUNCAK −13,1 s/d −11,6 dB mulai 33 dtk
  (33–65, 71–100), outro fade 108–116.
- Cocok untuk: **ND-A Daily Vlog** (21 dtk): ambil 0–21 dtk dengan judul muncul < 0,5 dtk saat intro
  pelan, atau mulai audio di 4,36 dtk agar langsung terdengar. **Recap kredit film** (30–36 dtk):
  montage mulai ~10–13 dtk (SEDANG) dan masuk PUNCAK yang lebih kuat setelah 33 dtk.
- Grid beat contoh: 0.55, 1.09, 1.64, 2.18, 2.72, 3.27, 3.81, 4.36, 4.91, 5.46, 6.01, 6.55, 7.09, ...
  (lengkap: `assets_bank/_music/analysis/capcut_cinematic_piano_7448932770816509962.json`).
