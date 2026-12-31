# WILD & FREE — a nature escape (project CapCut)

Project video baru (31 Des 2026), tema **alam/bebas** — sengaja beda total dari tiga project
sebelumnya yang bertema kota/diary (`1231` city vlog, `WEEKEND IN THE CITY`, `LITTLE MOMENTS`
year-end diary). Kali ini perjalanan **hutan → gunung → padang bunga → laut → sunset**, dengan
musik akustik nature yang lebih pelan (82 BPM) dan tipografi display outdoor.

- **Nama draft CapCut**: `WILD & FREE` — folder
  `C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\WILD & FREE`
- **Format**: 1080×1920, 30 fps, **44,23 detik** (15 bar lagu 82,19 BPM; beat 0,73 dtk;
  downbeat tiap ~2,93 dtk mulai 0,32 dtk: 0,32 / 3,25 / 6,17 / 9,11 / 12,04 / 14,97 / 17,91 /
  20,81 / 23,75 / 26,67 / 29,59 / 32,54 / 35,45 / 38,39 / 41,30 / 44,23)
- **Cover**: `cover_1080x1920.jpg` (terpasang juga sebagai `draft_cover.jpg`) — frame sunset
  timelapse (`slot_14` @10 dtk) + "A NATURE ESCAPE / **WILD** / **& FREE** /
  FORESTS · MOUNTAINS · MEADOWS · THE SEA" (BlackMango Black + Montserrat).
- **Builder**: `build_wild_nature.py` (salinan sinkron dari `tools/build_wild_nature.py`;
  jalankan dari root `Capcut Creator` dengan CapCut ditutup → rebuild draft + patch live CapCut
  + cover + meta + QA).
- **Meta**: `wild_nature_meta.json` (salinan `output/wild_nature_meta.json`).

## Musik

**"Beautiful Wild Nature" — Simon Armitage** (CapCut library, `music_id 7376182933185480741`,
02:04, 82,19 BPM). Diambil lewat panel **Audio → search "nature" → baris 1** di draft uji
`TT Audio Harvest` (mp3 + `.beat` ter-cache, lalu disalin ke
`assets_bank/_music/capcut_beautiful_wild_nature_7376182933185480741.mp3`).
Struktur energi: SEDANG 0–36 dtk (−16 dB), PUNCAK 36–59 dtk — klimaks video (lengan terbentang
di pantai + sunset) jatuh tepat di awal PUNCAK. Fade in 0,5 dtk / out 2,0 dtk.

## Footage (`assets_bank/wild_nature`, 15 klip dari `footage capcut/`, potong di downbeat)

| # | Waktu | Klip sumber | Isi | Teks |
|---|---|---|---|---|
| 1 | 0,00–3,25 | 02 Hutan/10 road with sun (25857709) | Jalan teduh, siluet + sun flare | "a nature escape" · **WILD** · **& FREE** · "forests · mountains · meadows · the sea" |
| 2 | 3,25–6,17 | 02 Hutan/01 autumn walk leaves (35061135) | Jalan hutan gugur, daun berjatuhan | kicker "01 · deep forest" · "the forest keeps" |
| 3 | 6,17–9,11 | 02 Hutan/02 woman in woods pines (8745450) | Deretan pinus tinggi + sun rays | "its own time." |
| 4 | 9,11–12,04 | 02 Hutan/04 bamboo path (36107220) | Jalur bambu | "breathe it all in." |
| 5 | 12,04–14,97 | 02 Hutan/09 mountain path (35254071) | Jalan tanah pegunungan | kicker "02 · higher ground" · "up where the air" · "feels new." |
| 6 | 14,97–17,91 | 02 Hutan/08 empty road (8045821) | Jalan gunung + flare | "go where the road goes." |
| 7 | 17,91–20,81 | 01 Alam/03 flowers on meadow (13828790) | Padang hijau + bunga kuning | kicker "03 · open fields" · "stay a little" · "longer in the green." |
| 8 | 20,81–23,75 | 01 Alam/10 red poppies (32332639) | Poppi merah | "color everywhere." |
| 9 | 23,75–26,67 | 01 Alam/08 golden wheat (35022864) | Gandum golden hour | "golden, even on / ordinary days." (2 baris) |
| 10 | 26,67–29,59 | 03 Pantai/05 waves person (27000820) | Ombak toska | kicker "04 · salt & wind" · "the sea doesn't" · "hurry." |
| 11 | 29,59–32,54 | 03 Pantai/03 woman at sea (5201403) | Perempuan menghadap laut | "neither should we." |
| 12 | 32,54–35,45 | 03 Pantai/09 feet on sand (4751455) | POV kaki di pasir | "bare feet, warm sand." |
| 13 | 35,45–38,39 | 03 Pantai/07 back-view arms open (15251211) | Lengan terbentang saat sunset | **"alive."** (klimaks, tepat masuk PUNCAK musik) |
| 14 | 38,39–41,30 | 08 Langit/08 river sunset (35037253) | Sungai memantulkan sunset | "take only memories." |
| 15 | 41,30–44,23 | 08 Langit/10 sunset timelapse (34177427) | Timelapse awan sunset | "stay wild." · **WILD & FREE** · "until the next trail." |

Semua klip memakai Ken Burns tipis (scale 1,04→1,08–1,10 + drift X/Y bergantian), volume klip 0.
Overlay vignette `shade_soft.png` full + fade hitam in 0,55 dtk / out 1,0 dtk.

## Transisi live CapCut (14 junction, semua beda)

Organic Holes (3,25) → Vertical Unfold (6,17) → Dot Blur Wipe (9,11) → Panel Wipe (12,04) →
Sequence Flip (14,97) → Fisheye Sweep (17,91) → Ripped Wipe (20,81) → Strip Steps (23,75) →
Tile Cover (26,67) → Water Distort (29,59) → Strip Click (32,54) → Horizontal Flip (35,45) →
Photo Stack (38,39) → Anime Shift (41,30).

## Aset CapCut

- **Filter live CapCut**: Sunny Breeze 28% (full) — cerah/hangat, beda dari Warm Teal, Latte
  Flash, dan Autumn Pastel di project sebelumnya.
- **Efek video**: **Film_Frame** full (bingkai film + butiran/tepi kromatik), **Blossom Glow**
  (17,91–26,67, babak padang bunga), **Prism Flare** (35,45–44,23, klimaks sunset). Film_Frame
  & Blossom/Prism berasal dari pool `katalog_live`/`aset` berstatus jalan; Blossom Glow &
  Prism Flare adalah efek live UI (`capcut_ui_effects`) dengan `adjust_params` sesuai panen.
- **Font**: **BlackMango_Black** (12 teks display, resource 7306445059216380417, status jalan),
  **OldStandardTT_Regular** (9 baris editorial serif, di-patch), Montserrat (6 kicker/sub).
- **Animasi teks**: 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐.
- **Teks**: 27 segmen di 8 track; 5 kicker babak memakai pill gelap (`DARK_BG`).

## SFX library CapCut (5)

| Waktu | SFX | Durasi | Volume |
|---|---|---|---|
| 0,10 | wind noise_whoosh(1397209) | 2,60 | 0,50 |
| 3,20 | Scene changes and transition sounds that cut through the wind(1432916) | 1,60 | 0,45 |
| 17,95 | Short bell sound | 2,00 | 0,35 |
| 26,62 | swish_whoosh (large)(794558) | 0,80 | 0,40 |
| 35,50 | Sparkle (for expressing the beauty of sparkling)(104410) | 3,20 | 0,32 |

## QA

- **Draft**: `qa_draft` OK — 21 track, 55 segmen, 14 transisi, 1 filter, 3 efek video, 27 teks,
  6 audio, 54 animasi (`{"ok": true, "problems": []}`).
- **MP4**: `output/WILD_FREE.mp4` — 44,23 dtk, 51,77 MB, bitrate ~9,8 Mbps, h264
  1080×1920@30, AAC stereo 44,1 kHz, audio mean −14,0 dB / max −0,4 dB, **tanpa watermark**.
- **Bukti**: `qa_mp4.jpg` (salinan `evidence/33_wild_free_qa.jpg` — sheet frame + potongan pojok
  kiri bawah + detik terakhir). Frame junction transisi juga dicek (semua sehat, tidak hitam).
- **Revisi**: baris "golden, even on ordinary days." awalnya 1 baris size 14,5 dan **overflow**
  (terpotong tepi kiri-kanan) → diubah jadi 2 baris "golden, even on / ordinary days." size 15
  dengan line spacing 6; diekspor ulang dan diverifikasi pas.

## Catatan

- Footage berasal dari folder `footage capcut/` (koleksi 100 klip Pexels-ish yang sudah ada di
  mesin); 15 klip disalin ke `assets_bank/wild_nature/` agar draft stabil; asal tiap klip dicatat
  di `assets_bank/wild_nature/sources.json`.
- Musik tetap mengacu ke file lokal repo (pola sama seperti 3 project sebelumnya); `music_id`
  library dicatat di meta & katalog untuk relink saat publish template.
- Bingkai tipis + garis tepi kromatik di sepanjang video adalah efek **Film_Frame** (bukan
  watermark); QA pojok kiri bawah & frame akhir bersih dari logo CapCut.
