# LITTLE MOMENTS — a little year-end diary (project CapCut)

Project video baru (31 Des 2026): edit lengkap year-end diary di atas musik library CapCut
**"Cinematic Piano — Aliaksei Yukhnevich"** — musik ketiga yang dipakai di repo ini
(beda dari `1231` travel folk & `WEEKEND IN THE CITY` cafe aesthetic).

- **Nama draft CapCut**: `LITTLE MOMENTS` — folder
  `C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\LITTLE MOMENTS`
- **Format**: 1080×1920, 30 fps, **32,74 detik** (15 bar lagu 109,09 BPM; beat 0,55 dtk; downbeat tiap
  4 beat mulai 2,18 dtk → 2,18 / 4,36 / 6,55 / 8,73 / 10,91 / 13,10 / 15,28 / 17,46 / 19,64 / 21,83 /
  24,01 / 26,19 / 28,37 / 30,56 / 32,74)
- **Cover**: `cover_1080x1920.jpg` (terpasang juga sebagai `draft_cover.jpg` di folder draft) — frame pantai
  sunset (`slot_11` @2,5 dtk) + "A LITTLE YEAR-END DIARY / **LITTLE** / *moments* / COFFEE · GOLDEN TREES ·
  BLUE WATER · SUNSETS"
- **Builder**: `build_little_moments.py` (salinan sinkron dari `tools/build_little_moments.py`; jalankan dari
  root `Capcut Creator` dengan CapCut ditutup → rebuild draft + patch live CapCut + cover + meta + QA)
- **Meta**: `little_moments_meta.json` (salinan `output/little_moments_meta.json`)

## Footage (`assets_bank/nd_recap`, 12 klip, potong tepat di downbeat)

| # | Waktu | Dur | Klip | Isi | Teks |
|---|---|---|---|---|---|
| 1 | 0,00–4,36 | 4,36 | slot_00 | tram / kota | "a little year-end diary" · **LITTLE** · *moments* · "coffee · golden trees · blue water · sunsets" |
| 2 | 4,36–6,55 | 2,18 | slot_01 | coffee art flatlay | "01 · slow mornings" · "coffee first." |
| 3 | 6,55–10,91 | 4,36 | slot_02 | golden trees | "02 · golden days" · "the light was golden," · "even on ordinary days." |
| 4 | 10,91–13,10 | 2,18 | slot_03 | dad & kid | "little hands," · "big adventures." |
| 5 | 13,10–15,28 | 2,18 | slot_04 | turquoise bay | "03 · somewhere blue" · "somewhere quiet." |
| 6 | 15,28–17,46 | 2,18 | slot_05 | nyc street | "the city called," · "and we said yes." |
| 7 | 17,46–19,64 | 2,18 | slot_06 | boat wake | "04 · open water" · "time slowed down." |
| 8 | 19,64–21,83 | 2,18 | slot_07 | night street | "evening walks," · "and slow talks." |
| 9 | 21,83–24,01 | 2,18 | slot_08 | window sunset | "05 · quiet evenings" · "soft sunsets." |
| 10 | 24,01–26,19 | 2,18 | slot_09 | toddler | "the smallest things" · "fill the heart most." |
| 11 | 26,19–28,37 | 2,18 | slot_10 | autumn park | "06 · slow afternoons" · "nowhere else to be." |
| 12 | 28,37–32,74 | 4,36 | slot_11 | beach sunset | "here's to more" · **LITTLE MOMENTS** · "see you next year." |

Semua klip pakai Ken Burns tipis (scale 1,03→1,09–1,12 + drift X/Y bergantian), volume 0 (musik saja).
Overlay vignette `shade_soft.png` full + fade hitam in 0,55 dtk & out 0,95 dtk.

## Transisi live CapCut (11 junction, semua beda)

| Junction | Transisi | Durasi |
|---|---|---|
| 4,36 | Ghosting Morph | 0,45 |
| 6,55 | Frost Merge | 0,45 |
| 10,91 | Woozy Grain | 0,40 |
| 13,10 | Water Wobble | 0,45 |
| 15,28 | Smear Sweep | 0,40 |
| 17,46 | Aqua Wave Wipe | 0,50 |
| 19,64 | Vintage Warp | 0,40 |
| 21,83 | Clockwipe Warp | 0,45 |
| 24,01 | Particle Fuzz | 0,50 |
| 26,19 | Corner Wipe | 0,40 |
| 28,37 | White Line Burst | 0,50 |

## Aset CapCut

- **Filter live CapCut**: Autumn Pastel 24% (full).
- **Efek VectCut**: Grain (full 0–END) · Light_leak (6,45–8,20) · Film_Frame (28,37–END).
- **Font**: PlayfairDisplay_Bold (14 teks, di-patch ke VectCut) · Pacifico (2 teks) ·
  PlayfairDisplay_Italic native · Montserrat (kicker & sub).
- **Animasi teks**: 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐 (out).
- **Teks**: 28 segmen di 8 track. 6 kicker babak pakai pill gelap (`DARK_BG`, r=0,4) + Montserrat 4,6 peach
  agar terbaca di latar terang.

## SFX library CapCut (5)

| Waktu | SFX | Durasi | Volume |
|---|---|---|---|
| 0,05 | Paper page turn sound 1 scene change swipe | 1,28 | 0,55 |
| 4,30 | Scene Transition 2 | 0,73 | 0,45 |
| 13,10 | Sparkle wind chime sound(23326) | 2,38 | 0,35 |
| 17,40 | Whoosh movie 6(1503715) | 1,18 | 0,40 |
| 28,38 | Sparkle Sound Short 2 | 0,98 | 0,45 |

## QA

- **Draft**: `qa_draft` OK — 21 track, 53 segmen, 11 transisi, 1 filter, 3 efek video, 28 teks, 6 audio,
  56 animasi (`{"ok": true, "problems": []}`).
- **MP4**: `output/LITTLE_MOMENTS.mp4` — 32,79 dtk, 39,31 MB, bitrate 10057 kbps, h264 1080×1920@30,
  AAC stereo 44,1 kHz, audio mean −14,6 dB / max −0,6 dB, **tanpa watermark**.
- **Bukti**: `qa_mp4.jpg` (salinan `evidence/32_little_moments_qa.jpg` — sheet frame + potongan pojok kiri
  bawah + detik terakhir, bersih dari logo CapCut).
- Catatan revisi: `Leak_1` (21,7–24,0) sempat dipasang lalu dihapus karena mencuci-habis frame window sunset;
  copy "take up the most room." diganti "fill the heart most." dan judul penutup diperkecil (27→20,5) agar
  tidak overflow.

## Catatan musik
`Cinematic Piano — Aliaksei Yukhnevich` (music_id 7448932770816509962, 109,09 BPM) — file
`assets_bank/_music/capcut_cinematic_piano_7448932770816509962.mp3` (+ `.beat`). Dipakai juga oleh showcase
`ND-H Note to Myself 2027 (SHOWCASE 3)` (kinetic typography) — di sini dipakai untuk edit 12 klip
year-end diary ber-beat-sync downbeat.
