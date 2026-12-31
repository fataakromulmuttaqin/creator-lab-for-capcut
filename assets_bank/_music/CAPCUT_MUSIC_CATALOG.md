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
| 3 | cafe aesthetic | (library CapCut) | 02:05? | 7369849943040657409 | `capcut_cafe_aesthetic_7369849943040657409.mp3` | 125 |  | Beat 0,48 dtk, downbeat tiap 4 beat: 0,01/1,95/3,88/5,82/7,74/9,67/11,62/13,56/15,48/17,42/19,37/21,31/23,23. Dipakai di `WEEKEND IN THE CITY`. Analisis: `analysis/capcut_cafe_aesthetic_7369849943040657409.json` |
| 4 | Beautiful Wild Nature | Simon Armitage | 02:04 | 7376182933185480741 | `Cache/music/6150b9279991a52a416f6d325be316cf.mp3` (lokal: `capcut_beautiful_wild_nature_7376182933185480741.mp3`) | 82,2 | 17,6 ms | Beat 0,73 dtk; downbeat value=1 mulai 0,32 lalu tiap ~2,93 dtk (0,32/3,25/6,17/.../44,23). Energi SEDANG 0-36 dtk (-16 dB), PUNCAK 36-59 & 61-68 & 70-81 & 94-105; outro sepi 119-124. Diambil lewat panel Audio search `nature` (baris 1) di draft uji TT Audio Harvest. Dipakai di `WILD & FREE`. Analisis: `analysis/capcut_beautiful_wild_nature_7376182933185480741.json` |
| 5 | Dark Techno Driving Rhythm | Delphine Hayes | 02:49 | 7705321283537340466 | `Cache/music/51bab69614e9928f7bb432c779e36ba4.mp3` (lokal: `capcut_dark_techno_driving_rhythm_7705321283537340466.mp3`) | 133,3 (half 67,4) | onset-estimasi | Beat 0,45 dtk, bar 1,80 dtk, fase +0,045 dtk; intro/build 0-17 dtk, **DROP 18,045 dtk** (-34,6 -> -12,9 dB), PUNCAK 18-44 & 60-88, breakdown 48-60. CapCut tidak meng-cache `.beat`; grid dihitung dari onset-autocorrelation mp3. Diambil lewat panel Audio search `dark techno` (baris 3) di draft uji TT Night Harvest. Dipakai di `AFTER HOURS` (video mulai tepat di drop 18,045 s, 24 bar = 43,2 dtk). Analisis: `analysis/capcut_dark_techno_driving_rhythm_7705321283537340466.json` |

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
