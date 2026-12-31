# AFTER HOURS — neon-noir / editorial malam kota (project CapCut paling keren)

Project video kelima (31 Des 2026), sengaja **beda total** dari 4 project sebelumnya:
bukan city diary (`1231`), bukan weekend diary (`WEEKEND IN THE CITY`), bukan year-end diary
(`LITTLE MOMENTS`), bukan nature escape (`WILD & FREE`). Kali ini: **film editorial neon-noir**
dengan tempo 133,3 BPM, cut 1 bar sekali, tipografi staccato uppercase ala majalah fashion,
glitch/chromatic/neon, dan seluruh aset CapCut yang bisa dipakai.

- **Nama draft CapCut**: `AFTER HOURS` — folder
  `C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft\AFTER HOURS`
- **Format**: 1080×1920, 30 fps, **43,20 detik** (24 bar × 1,80 dtk; beat 0,45 dtk = 133,3 BPM)
- **Cover**: `cover_1080x1920.jpg` (terpasang juga sebagai `draft_cover.jpg`) — frame neon merah
  (`slot_00` @1,5 dtk) + `N° 01 // CITY EDITION` / **AFTER** / **HOURS** (BebasNeue) + garis
  cyan + `02:14 AM · ALL LIGHTS ON` (Inter-Black).
- **Builder**: `build_after_hours.py` (salinan sinkron dari `tools/build_after_hours.py`;
  jalankan dari root `Capcut Creator` dengan CapCut ditutup).
- **Meta**: `after_hours_meta.json` (salinan `output/after_hours_meta.json`).

## Musik & beat (mulai tepat di DROP)

**"Dark Techno Driving Rhythm" — Delphine Hayes** (library CapCut,
`music_id 7705321283537340466`, 02:49). Diambil lewat panel Audio → search `dark techno`
→ baris 3 di draft uji `TT Night Harvest`; mp3 di-cache lalu disalin ke
`assets_bank/_music/capcut_dark_techno_driving_rhythm_7705321283537340466.mp3`.

Analisis onset-autocorrelation: **133,3 BPM** (beat 0,45 dtk; half-time 67,4 BPM), drop besar
tepat di **18,045 dtk** (RMS loncat dari −34,6 dB ke −12,9 dB). Video **dimulai dari drop itu**
lewat `source_timerange=18.045s` — jadi frame pertama langsung nendang, downbeat tiap 1,80 dtk
(bar) sepanjang video. Fade in 0,10 dtk / out 1,00 dtk.

## Shot list — 24 klip × 1 bar (1,80 dtk), semua cut di downbeat

| Bar | Waktu | Sumber (`assets_bank/after_hours/`) | Isi | Teks (uppercase, staccato) |
|---|---|---|---|---|
| 0 | 0,00–1,80 | 04/01 woman posing neon red (7062335) | jaket merah di cahaya neon merah | `N° 01 // 02:14 AM` · **AFTER** · **HOURS** · `CITY EDITION · NIGHT` |
| 1 | 1,80–3,60 | 04/02 woman posing neon sign (7114937) | neon sign + portrait | *(bersih — jeda visual)* |
| 2 | 3,60–5,40 | 10/01 abstract neon bokeh (41202105) | bokeh merah/biru gelap | `NO SIGNAL.` · `02:14` (loop glitch) |
| 3 | 5,40–7,20 | 04/03 moody night street (36244117) | jalan malam berkabut | `ALL LIGHTS ON.` |
| 4 | 7,20–9,00 | 04/04 vibrant city nightlife (35304178) | hujan + jalan kota | `MOVE.` · `THROUGH THE NOISE.` |
| 5 | 9,00–10,80 | 04/09 rainy street reflections (30169690) | genangan + refleksi lampu | `WET CONCRETE.` |
| 6 | 10,80–12,60 | 04/10 foggy crosswalk (29615714) | crosswalk kabut + lampu | `NO CURFEW.` · `02:47` |
| 7 | 12,60–14,40 | 04/06 stylish woman at night (30719014) | portrait malam | `RED LIGHT.` |
| 8 | 14,40–16,20 | 04/07 woman holding neon light (8111922) | neon magenta | `KEEP MOVING.` |
| 9 | 16,20–18,00 | 10/02 red-blue bokeh (36627993) | bokeh merah-biru | `NO PLANS.` · `JUST MOTION.` |
| 10 | 18,00–19,80 | 04/05 woman on sidewalk (5705723) | trotoar malam | `STILL AWAKE.` |
| 11 | 19,80–21,60 | 04/08 woman street poses (13189496) | fashion jalanan | `03:09` (timecode besar) |
| 12 | 21,60–23,40 | 06/02 driving car (6944949) | interior mobil gelap | `OFF GRID.` |
| 13 | 23,40–25,20 | 06/04 side mirror (6291875) | kaca spion senja | `SIGNAL LOST.` · `03:22` |
| 14 | 25,20–27,00 | 10/05 bokeh circles (41388309) | lingkaran neon | `NO DESTINATION.` |
| 15 | 27,00–28,80 | 10/04 city lights bokeh (40326846) | bokeh kota malam | `NO BRAKES.` |
| 16 | 28,80–30,60 | 10/09 blue light patterns (34534564) | pola cahaya biru | `ALL NIGHT.` |
| 17 | 30,60–32,40 | 10/08 abstract fluid chrome (29816822) | fluid krom hitam-putih | `03:41 // LIVE` |
| 18 | 32,40–34,20 | 10/03 golden bokeh (40326845) | bokeh emas | `NO EXIT.` |
| 19 | 34,20–36,00 | 04/09 rainy reflections @8s | refleksi hujan (moment lain) | `END OF LINE.` |
| 20 | 36,00–37,80 | 05/03 woman in black dress (18148527) | portrait hitam | `LIGHTS OUT.` |
| 21 | 37,80–39,60 | 04/06 stylish woman @5s | portrait malam | `AFTER HOURS` · `N° 01 // CITY EDITION` |
| 22 | 39,60–41,40 | 04/03 night street @7s | jalan malam + light leak | `02:14 AM` |
| 23 | 41,40–43,20 | 05/10 blue-hair portrait (30600423) | editorial blue hair + fade out | *(bersih, fade ke hitam)* |

Motion: Ken Burns tipis di semua klip + **zoom punch** (bar 0, 19), **impact shake** 8 frame
decay (bar 7, 15), **whip pan berpasangan** (bar 3→4 dan 11→12).

## 23 transisi live CapCut — SEMUA beda

Digital Tear · Dual Core Burst · Zoom Strike · **Rave Rays** (→ACT II, 7,20) · Atomic Charge ·
Pixel Wipe · Grid Build · Framed Pump · Photo Card Spin · Spinner Transition · Wide Stretch ·
**Retract Piecuts** (→ACT III, 21,60) · Smear Sweep · White Line Burst · Dot Blur Wipe ·
Clockwipe Warp (28,80) · Ripped Wipe · Photo Frame Fan · **Textured Light** (→ACT IV, 34,20) ·
Left · Bokeh Burn · Grainy Dissolve · Corner Wipe.

## Aset CapCut (7 efek + 4 filter + 7 flash + 9 SFX)

- **Efek video (7, status jalan)**:
  `Grain` (full, VectCut) · `Analog Fever` (0–7,20, live) · `Neon Dot Sweep` (7,20–14,40, live) ·
  `Prism Flare` (14,40–21,60, live) · `Tape Burn Sweep` (21,60–25,20, live) ·
  `RGB Aura Pulse` (28,80–34,20, live) · `Light_leak` (39,60–END, VectCut).
- **Filter live CapCut (4, status jalan)**:
  `Scarlet Night` 28% (0–14,40) · `Duotone Break` 26% (14,40–28,80) ·
  `Blue Light Glow` 30% (28,80–36,00) · `Mono Glitch` 35% (28,80–30,60, bertumpuk).
- **Flash overlay** (PNG merah/cyan/putih + alpha keyframe) di 7 downbeat kunci: 0,00 · 7,20 ·
  14,40 · 21,60 · 28,80 · 34,20 · 36,00. Vignette `shade_soft.png` full + fade in/out hitam.
- **Font (3 keluarga, status jalan)**:
  **BebasNeue** (15 judul display kondensasi tinggi), **Inter_Black** (5 pernyataan tebal),
  **XanhMono** (11 label indeks/timecode monospace). Semua di-patch ke resource CapCut.
- **Animasi teks**: glitch/neon/chromatic (`故障闪动`, `色差拖尾`, `霓虹流动`, `冲屏位移`,
  `放大震动`, `电光`, `故障打字机`, `字符闪烁`, `霓虹灯闪烁`; outro `信号失真`, `故障`, `渐隐`;
  loop `故障抖动` / `字符闪烁` pada timecode). 67 animasi total.
- **SFX library CapCut (9)**: Bass impact (0,00) · Camera shutter analog (1,80) ·
  swish whoosh large (7,18) · Glitch noise (14,38) · Transition I7 (21,58) ·
  Click finger snapping (25,20) · Sundon impact (28,78) · Sparkle beauty (37,80) ·
  Whoosh movie 6 (39,60).

## Kenapa teksnya tidak alay

Tanpa kata manis/diary ("little", "heart", "forever", "stay wild", "see you next year").
Semua **UPPERCASE, 1–3 kata, staccato**, dipadukan label teknis (`N° 01 // 02:14 AM`,
`03:09`, `03:41 // LIVE`) — ritme majalah fashion/neon-noir, bukan caption perasaan.
Satu bar sengaja dibiarkan tanpa teks (bar 1) dan penutup bersih sebelum fade.

## QA

- **Draft**: `qa_draft` OK — 33 track, 86 segmen, 23 transisi, 4 filter, 7 efek video, 31 teks,
  10 audio, 67 animasi (`{"ok": true, "problems": []}`).
- **MP4**: `output/AFTER_HOURS.mp4` — 43,21 dtk, 51,30 MB, bitrate ~9,96 Mbps, h264
  1080×1920@30, AAC stereo 44,1 kHz, audio mean −15,7 dB / max −0,5 dB, **tanpa watermark**.
- **Bukti**: `qa_mp4.jpg` (salinan `evidence/34_after_hours_qa.jpg`) + seluruh 24 frame kunci &
  10 frame junction dicek: tidak ada overflow teks, transisi/efek tidak hitam/putus, pojok kiri
  bawah & detik terakhir bersih dari logo CapCut.

## Catatan

- 24 klip disalin ke `assets_bank/after_hours/` dari `footage capcut/`; asal tiap klip ada di
  `assets_bank/after_hours/sources.json`.
- Musik memakai salinan lokal repo (pola sama seperti 4 project sebelumnya); `music_id` library
  dicatat di meta & katalog untuk relink saat publish template. CapCut tidak meng-cache `.beat`
  untuk track ini, jadi grid beat dihitung dari onset-autocorrelation mp3 (lihat
  `assets_bank/_music/analysis/capcut_dark_techno_driving_rhythm_7705321283537340466.json`).
