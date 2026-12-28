# Studi — `capcut-drafts-10-style.zip` (10 draft template market US, 28 Des 2026)

Sumber: zip dari pemilik (`capcut-drafts/top10/`) — 10 draft CapCut Desktop (1080×1920 @30fps) buatan
pyCapCut v0.0.4 (`buat_10_draft.py`), bahan foto Pexels vertikal (`bahan/slot-XX-pexels-*.jpg`), path
material **relatif**, **tanpa musik** (disarankan manual), **tanpa material_animations** — semua animasi
pakai **keyframe native** di segmen. Tiap folder: `draft_content.json`, `draft_meta_info.json`, `bahan/`.

## Tabel 10 style

| # | Style | Durasi | Slot | Transisi | Filter (value) | Efek video | Font judul | Teks khas | Gerakan klip (KF) | Animasi teks (KF) |
|---|---|---:|---:|---|---|---|---|---|---|---|
| 01 | will-be-fine | 12s | 2 × 6s | Fold Over | Peach Fuzz (0.6) | – | PlayfairDisplay-Italic + Montserrat | caption "breathe in, breathe out"… · judul **"it will be fine"** · sub "one day at a time" | ScaleX 1.0→1.1, PosY +.02→−.02 | Alpha 0→1 (fade) |
| 02 | save-the-moment | 15s | 5 × 3s | Fold Over / White Flash | Peach Fuzz (0.6) | **kirakira** (size .5, number .33) | KaushanScript + Montserrat | 5 caption ("slow mornings"…) · judul **"save the moment"** · sub "keep these little days" | ScaleX 1.0→1.08, PosY +.02→−.02 | caption: PosY .08→0 + alpha 0→1; judul sama |
| 03 | love-miss-you | 15s | 5 × 3s | Fold Over ×4 | Purple Sunset (0.6) | – | AlexBrush + Montserrat | 5 caption · judul **"i miss you"** · sub "until we meet again" | ScaleX 1.0→1.09, PosY ±.02 | Alpha 0→1 |
| 04 | birthday-scroll-frame | 15s | 3 × 5s + **overlay frame filmstrip 15s** | White Flash / Cutout Flip | Daisies Glow (0.6) | kirakira | KaushanScript + Poppins-Bold | 3 caption · judul **"happy birthday"** · sub "make a wish" | ScaleX 1.05→1.09, PosY ±.06 pan bolak-balik | **pop**: ScaleX 0.6→1.0 (3 kf) |
| 05 | aesthetic-cinema | 16s | 4 × 4s | Fold Over ×3 | BW 2 (0.6) | **Shaky Dolly** (intensity, speed, size) | CINZEL + Montserrat | 4 caption · judul **"AESTHETIC CINEMA"** · sub "stay a little longer" | ScaleX 1.0→1.12 | Alpha 0→1 |
| 06 | travel-moments-script | 19,95s | 7 × 2.85s | Cutout Flip / White Flash / Fold Over | Soft Grain (0.6) | – | KaushanScript + Montserrat | 7 caption · judul **"Travel"** · sub "collect moments, not things" | Scale 1.12 + PosX ±.05 pan bolak-balik | **tilt-in**: Rotation −8→0 + ScaleX 0.8→1.0 |
| 07 | cute-couple | 15s | 4 × 3.75s | Fold Over / White Flash | Peach Fuzz (0.6) | kirakira | AlexBrush + Montserrat | caption · judul **"cute couple"** · sub "us, always" | ScaleX 1.0→1.08, PosY ±.02 | Alpha 0→1 |
| 08 | and-with-that-the-season-ends | 25s | 12 × 2.1s | Fold Over ×11 | Soft Grain (0.6) | – | PlayfairDisplay-Italic + Montserrat | 12 caption = **januari…desember** · judul **"and with that…"** · sub "the season ends" | ScaleX 1.0→1.07, PosY ±.02 | Alpha 0→1 |
| 09 | velocity-photo-beat | 12s | 8 × 1.5s | White Flash / Cutout Flip | Party Tonight (0.6) | **Beat Shots** (speed, distortion, luminance, intensity) | Anton | 1 judul **"VELOCITY"** (tanpa caption) | Scale 1.0→1.3 (3 kf) + **Rotation ±2.5→0** bergantian | Pop ScaleX 0.6→1.0 (3 kf) |
| 10 | monthly-photo-dump-grid | 20s | **16 grid + 1 bg + 2 fullscreen** (19 foto) | White Flash (0.4) | Soft Grain (0.45 bg / 0.55 grid) | – | BebasNeue + Montserrat | judul **"JANUARY DUMP"** · sub "16 little moments" · closing "same time next month" | **grid 4×4**: 16 track `grid-0..15`, scale .25, pos x/y ∈ {−.75, −.25, .25, .75}; muncul bertahap tiap 0.4s (alpha 0→1); latar zoom 1.15→1.22; 12–17s & 17–20s fullscreen zoom 1.0→1.12 / 1.08→1.0 | caption/ judul fade |

## Pola umum (dipakai semua/ sebagian besar)
- **Teks 3 lapis**: caption per foto (size 8, putih, y **−0.62**), judul besar (size 14 — 10: 15 —, y **+0.3**),
  sub (size 11, biasanya di akhir). Semua putih, shadow lembut (diffuse .025, alpha .55, distance 5, angle −45°).
- **Gerakan klip**: Ken Burns halus — `KFTypeScaleX` naik 1.0→1.07…1.12 + geser `KFTypePositionY` (+.02→−.02)
  atau X (±.05); #04 pakai ±.06 pan, #09 zoom 1.3 + tilt, #10 background zoom + grid reveal.
- **Animasi teks via keyframe native** (bukan aset animasi CapCut): `KFTypeAlpha` 0→1, `KFTypePositionY` .08→0
  (slide-up), `KFTypeScaleX` 0.6→1.0 (pop), `KFTypeRotation` −8→0 (tilt). → **bebas risiko Pro**.
- **Transisi** (0.45 dtk; 0.4 utk #10): Fold Over `7397628078492488209`, White Flash `7345079500327096833`,
  Cutout Flip `7387771481670816257` — bergantian/ konsisten per style.
- **Filter per klip** (`materials.effects type filter`, value 0.6; #10 0.45/0.55): Peach Fuzz `7530963293570190645`,
  Purple Sunset `7309061242323227137`, Daisies Glow `7530963885273238845`, BW 2 `6857756260339552776`,
  Soft Grain `7530963947583802677`, Party Tonight `7236681895281431041`.
- **Efek video per klip** (`video_effects`): kirakira `7399469087174233349` (size .5, number .33),
  Shaky Dolly `7399466115899870470` (intensity, speed, size), Beat Shots `7399467127159278854`
  (speed, distortion, luminance, intensity).
- **Font**: PlayfairDisplay-Italic `7200960247266021889` + Montserrat `7415664293070343429`,
  KaushanScript `7148699344294646274`, AlexBrush `7148700286087860738`, Poppins-Bold `7312373689708712449`,
  CINZEL `7044872180428968449`, Anton `6807743423336944142`, BebasNeue `7202157258367570434`.
- **Overlay**: #04 pakai PNG `frame-filmstrip.png` (dibuat PIL) di track `frame-overlay` 15 dtk.
- **Tanpa musik & SFX** — `CARA_PAKAI.md` menyarankan musik CapCut commercial manual per style.

## Status aset di `aset.db` kita
Semua ID di atas ada di `aset` (pycapcut-0.0.4). Sudah `jalan`: BW 2, KaushanScript, PlayfairDisplay-Italic,
Montserrat, Poppins-Bold, Anton, BebasNeue. Belum diuji: Fold Over, White Flash (id zip), Cutout Flip,
Peach Fuzz, Purple Sunset, Daisies Glow, Soft Grain, Party Tonight, kirakira, Shaky Dolly, Beat Shots,
AlexBrush, CINZEL.

## Ide adopsi ke Creator Lab for CapCut
1. **10 preset baru** (foto-only, judul Inggris pendek, caption per foto) — bisa ditambah ke `themes/` +
   `theme-assets.json` atau dijadikan "style pack" terpisah dari 9 tema sekarang.
2. **Builder**: tambah mode gerakan klip Ken Burns (ScaleX + PosY/X) dan animasi teks **keyframe native**
   (fade/slide/pop/tilt) — seperti `assign.best_window` untuk video, foto bisa diberi gerak halus.
3. **Teknik unik layak diadopsi**: grid 4×4 reveal bertahap (#10) dan overlay frame filmstrip (#04).
4. **Transisi/filter/efek baru** dari zip (Fold Over, Cutout Flip, White Flash, Peach Fuzz, Purple Sunset,
   Daisies Glow, Soft Grain, Party Tonight, kirakira, Shaky Dolly, Beat Shots) — tambah ke pool style
   (`/api/style`) setelah diuji di build.
