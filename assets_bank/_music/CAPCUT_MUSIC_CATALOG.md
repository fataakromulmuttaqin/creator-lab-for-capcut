# Katalog Musik Library CapCut (hasil panen lewat UI, 27 Des 2026)

Data didapat dari alur UI: `Audio` → search keyword → klik baris (preview) → `+` (Add to track) di draft
uji `TT Audio Flow`. Setelah ditambahkan, CapCut meng-cache mp3 + `.beat` di
`C:\Users\asus_\AppData\Local\CapCut\User Data\Cache\music\` dan menulis material audionya di
`draft_content.json` (`materials.audios[]` + `materials.beats[]`).

## Track yang sudah diambil & dianalisis

| # | Judul | Artis | Durasi | music_id | Cache mp3 | BPM | Beat σ | Catatan |
|---|---|---|---|---|---:|---|---:|---:|---|
| 1 | Cinematic Piano | Aliaksei Yukhnevich | 01:55 | 7448932770816509962 | `Cache/music/49f9ff4017eb1c7b7ad1f89167151e54.mp3` | 109,1 | 6,2 ms | Intro sepi 0–4 dtk (−29 dB) → masuk 4 dtk (−15,6) → puncak −13,1 dB mulai 33–65 & 71–100 dtk; outro fade 108–116 dtk. `.beat`: 200 beat, downbeat value=1 (phase 3, tiap 4 beat ≈ 2,18 dtk). Analisis lengkap: `analysis/capcut_cinematic_piano_7448932770816509962.json` |
| 2 | Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring | ActualVibe | 02:05 | 7377879412664240140 | `Cache/music/a8b33ad50eae19f72cbfd25b246e65af.mp3` | 109,1 | 12,4 ms | Enerjik/cerah sejak awal (PUNCAK −11,6 dB 0–15 dtk & 18–53 dtk), jeda pelan 53–71 dtk, PUNCAK lagi 71–119; outro 121–126 dtk. `.beat`: 228 beat, beat pertama 0,41 dtk; downbeat value=1 phase 0 (tiap 4 beat: 0,41 / 2,60 / 4,78 / 6,96 / 9,15 …). Dipakai di `ND-G Travel Dump 2026 (SHOWCASE 2)`. Analisis: `analysis/capcut_travel_folk_7377879412664240140.json` |

## Hasil pencarian yang terlihat di UI (belum diambil — kandidat)

Keyword **"cinematic piano"**:
- Cinematic Piano — Aliaksei Yukhnevich · 01:55 **(diambil & dianalisis di atas)**
- Cinematic Piano — Ember · 02:56
- Atmospheric Cinematic Piano4015 — BDKsonic · 03:04
- Cinematic Piano (In Melancholic Mood) — DPmusic · 02:56
- Emotional Cinematic Piano — Cedar Creek Mile · 03:01
- Cinematic Piano Strings — Gummy MusicLab · 04:00
- Calm Peaceful Cinematic Piano — Ian Laurence · 03:00
- cinematic piano gentle(1505850)

Keyword **"travel"**:
- Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring — ActualVibe · 02:05
- Travel — SILVANA INSPIRA · 02:14
- Travel (uplifting indie rock) — AurbannAudio · 02:26
- Travel — Lady Jane · 02:08
- Travel Summer Positive Tropical House — ActualVibe · 02:08
- Travel — ZydSounds · 00:56

Keyword default tab Audio (kategori Vlog): Enjoy Life — INOD · 02:07; Santa Claus On The Way — Yuriy Shishlov · 01:42; Motivational Rock Corporate — Guz Aleksei Igorevich · 02:19; News - Simple and versatile background music(1709669) — zomap · 01:08; Mini Vlog — Neyaraf · 01:18; Marhaban Ya Ramadan — Lux-Inspira · 02:09; Vibrant Horizons — Gummy MusicLab · 01:47.

Catatan: judul/judul-artis/durasi dibaca dari hasil pencarian UI; angka BPM/σ baru ada setelah track di-add
ke draft (mp3 + .beat ter-cache) dan dijalankan `python tools/music_analyze.py`.

Cara tambah track baru ke katalog:
1. Draft uji `TT Audio Flow` (atau buat baru) → buka di CapCut → tab Audio → cari keyword → klik baris → klik `+`.
2. Baca `draft_content.json` → ambil `music_id`, `name`, `path` dari `materials.audios[]` terbaru, dan
   `beats_path` dari `materials.beats[]`.
3. `python tools/music_analyze.py "<path mp3>" --beat "<path .beat>" --grid beat --json "assets_bank/_music/analysis/<nama>.json"`.
4. Catat barisnya di tabel atas.
