# CapCut Creator — Template Factory

Workspace produksi template CapCut (pasar **non-domestik** & **domestik**), dibangun di atas
[pyCapCut 0.0.4 yang sudah dipatch untuk CapCut 10.1](../pyCapCut/COMPATIBILITY_CAPCUT_10.md).

- Panduan gaya & timeline: [`jabaran-detail-editing.md`](jabaran-detail-editing.md)
- Kode generator: [`factory/`](factory)
- Hasil generate: draft ada di **CapCut Desktop → Projects**; salinan bundle ada di [`dist/`](dist)

### MCP CapCut Desktop (`capcut_mcp.zip`) — 31 Des 2026

- `capcut_mcp.zip` dari pemilik sudah dipelajari; source disalin utuh ke [`tools/capcut_mcp/`](tools/capcut_mcp),
  catatan lengkap (inventaris tool, cara pakai, temuan, perbandingan) di [`CAPCUT_MCP.md`](CAPCUT_MCP.md).
- Isinya server MCP `capcut-desktop` (FastMCP) **12 tool**: 9 tool otomasi UI jendela CapCut
  (`open_capcut`, `see_screen`, `click`, `drag`, `scroll`, `type_text`, `hotkey`, `click_image`,
  `save_button`) + 3 tool draft (`list_projects`, `read_project`, `replace_text`). Koordinat tool UI relatif
  terhadap jendela CapCut; gambar `see_screen` = acuan koordinatnya.
- Terverifikasi: `import server` mendaftarkan 12 tool (mcp 1.30.0), `list_projects` → 21 draft,
  `read_project` → 21/21 OK, dan uji MCP stdio (`initialize` → 12 tool → `call_tool list_projects` OK).
  Tool UI belum diuji live (tidak ada aksi UI ke jendela CapCut pemilik).
- **Sudah dipasang (31 Des 2026)**: `mcp 1.30.0` (+ `opencv-python 5.1.0.95`) di Python utama; server
  terdaftar sebagai MCP `capcut` di **T3 Code** (environment MCP) dan di **Claude Desktop**
  (`%APPDATA%\Claude\claude_desktop_config.json`, restart Claude Desktop agar dimuat). Status lengkap di
  `CAPCUT_MCP.md` §Status instalasi.
- Catatan penting: `see_screen`/`click_image` memakai screenshot `pyautogui` (monitor utama saja) → pakai
  CapCut maximized di **monitor utama**; `replace_text` hanya menulis `draft_content.json` root (bukan
  salinan `Timelines/<uuid>/`, padahal 17/21 draft punya salinan itu) dan hanya mempertahankan `styles[0]`;
  `open_capcut` default path `%LOCALAPPDATA%\CapCut\Apps\CapCut.exe` ada di mesin ini; `type_text` menimpa
  clipboard. MCP ini belum menggantikan pipeline repo (factory/pyCapCut/harvest/QA) — lihat perbandingan di
  `CAPCUT_MCP.md`.
- Pakai: `pip install -r tools\capcut_mcp\requirements.txt` lalu daftarkan `tools\capcut_mcp\server.py`
  di config MCP klien.

### Aturan wajib editing video (instruksi pemilik — 31 Des 2026)

- Setiap editing video harus **lengkap**: footage + musik + transisi + teks bervariasi + aset CapCut
  (filter/efek/font/animasi teks/SFX) + cover. Teks **opsional** — boleh tanpa teks, tapi kalau pakai
  jangan monoton 1 kalimat (minimal 2–3 layer/baris dengan font/ukuran/warna/animasi/waktu beda).
  Detail & checklist: [`AGENTS.md`](AGENTS.md).

### Demo MCP `1231` — edit lengkap (31 Des 2026)

- Draft `1231` (dibuat lewat MCP capcut) di-upgrade jadi edit lengkap oleh `tools/build_mcp_demo.py`
  (rebuild draft, CapCut ditutup dulu): **24,43 dtk**, 1080x1920@30.
  - **Footage**: 4 klip `assets_bank/nd_daily_vlog_city` — slot_00 (night city) → slot_04 (coffee/book)
    → slot_05 (sunset arch) → slot_08 (sunset drive), semua Ken Burns tipis.
  - **Musik**: library CapCut "Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring" — ActualVibe
    (music_id 7377879412664240140, 109,09 BPM, beat `.beat`), fade in 0,2 / out 1,5 dtk.
  - **Transisi live CapCut** di downbeat: Grainy Dissolve (4,78) → Textured Light (9,15) → Bokeh Burn (15,69).
  - **Filter live CapCut**: Warm Teal 22%. **Efek VectCut**: Grain (full), Light leak (8,65–10,1),
    Film Frame (15,69–end), Leak 1 (14,9–16,4).
  - **Teks**: 13 segmen di 8 track — Anton / Montserrat / PlayfairDisplay_Italic + Pacifico
    ("golden hour"); animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐; warna putih/krem/kuning:
    "a video made with / CAPCUT / MCP DEMO / clips · music · transitions"; "slow mornings, / coffee & a
    good book. / no rush."; "golden hour / chase the light, / let the city glow. / one more frame.";
    "that's a wrap. / MADE WITH CAPCUT MCP".
  - **SFX library CapCut**: camera shutter (0,41), swish whoosh (4,56), sparkle (9,15), whoosh movie (15,34).
  - **Cover**: `output/mcp_demo_cover.jpg` (+ `draft_cover.jpg` di folder draft); meta `output/mcp_demo_meta.json`.
  - **QA**: `qa_draft` OK (tracks 21, segmen 30, transisi 3, filter 1, efek 4, teks 13, audio 5, animasi 26).
  - **Ekspor MP4** (via UI CapCut lewat MCP, 1080P H.264 30fps): `output/MCP_DEMO_1231.mp4` — 24,45 dtk,
    1080x1920@30, H.264+AAC stereo, 28,81 MB, audio mean −13,0 dB / max −0,1 dB, **tanpa watermark**
    (sheet QA `evidence/30_mcp_demo_qa.jpg`).
- Status MCP: tool UI sudah teruji live (create project, import via dialog, drag klip, tambah/edit teks,
  seek, Export MP4, buka draft ulang) — lihat [`CAPCUT_MCP.md`](CAPCUT_MCP.md).

### Project `WEEKEND IN THE CITY` — musik beda (31 Des 2026)

- Draft baru (bukan `1231`): **WEEKEND IN THE CITY** — dibangun `tools/build_weekend_city.py`, **23,23 dtk**,
  1080x1920@30. Musik **BEDA**: library CapCut "cafe aesthetic" (music_id 7369849943040657409, 125 BPM,
  beat 0,48 dtk, downbeat tiap 4 beat: 0,01/1,95/3,88/5,82/7,74/9,67/11,62/13,56/15,48/17,42/19,37/21,31/23,23).
  - **Footage**: 6 klip `assets_bank/nd_weekend_newyork` — slot_00 skyline → slot_03 cafe coffee flatlay
    (1 bar) → slot_04 Brooklyn bridge → slot_06 golden hour skyline → slot_07 city lights → slot_08 going home.
  - **Transisi live CapCut** di junction: Zoom Strike (3,88) → Wide Stretch (5,82) → Bokeh Burn (9,67) →
    Textured Light (13,56) → Grainy Dissolve (17,42).
  - **Filter live CapCut**: Latte Flash 22% (beda dari Warm Teal). **Efek VectCut**: Grain (full),
    Leak 1 (9,1–10,8), Gold Sparkles (9,67–13,56).
  - **Teks**: 17 segmen di 8 track — Anton / Montserrat / Poppins_Bold / PlayfairDisplay_Italic + Pacifico
    ("magic hour", "until next weekend,"); animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐:
    "a little weekend diary / WEEKEND / IN THE CITY / coffee · bridges · golden hour"; "coffee first.";
    "then a walk / across the bridge. / no map, no rush."; "magic hour / the sky turns gold, /
    and the city glows. / stay a little longer."; "city lights on, / everyone's going somewhere. /
    so are we."; "until next weekend, / GOOD NIGHT, CITY".
  - **SFX library CapCut**: Shutter Sound of the Camera (0,03), Transition I7 (3,55), Sparkle and simple
    scene change (9,67), Whoosh 转场 (17,0).
  - **Cover**: `output/weekend_city_cover.jpg` (+ `draft_cover.jpg`); meta `output/weekend_city_meta.json`.
  - **QA**: `qa_draft` OK (tracks 20, segmen 35, transisi 5, filter 1, efek 3, teks 17, audio 5, animasi 34).
  - **Ekspor MP4** via MCP: `output/WEEKEND_CITY.mp4` — 23,24 dtk, 1080x1920@30, H.264+AAC stereo,
    27,73 MB, audio mean −19,9 dB / max −1,1 dB, tanpa watermark (`evidence/31_weekend_city_qa.jpg`).

### Project `LITTLE MOMENTS` — year-end diary (31 Des 2026)

- Draft baru: **LITTLE MOMENTS** — dibangun `tools/build_little_moments.py`, **32,74 dtk**, 1080x1920@30.
  Musik library CapCut **"Cinematic Piano" — Aliaksei Yukhnevich** (music_id 7448932770816509962,
  109,09 BPM, beat 0,55 dtk, downbeat tiap 4 beat mulai 2,18 dtk) — musik ketiga di repo ini.
  - **Footage**: 12 klip `assets_bank/nd_recap` dipotong tepat di downbeat — tram/kota (0–4,36) →
    coffee art (4,36–6,55) → golden trees (6,55–10,91) → dad & kid (10,91–13,10) → turquoise bay
    (13,10–15,28) → nyc street (15,28–17,46) → boat wake (17,46–19,64) → night street (19,64–21,83) →
    window sunset (21,83–24,01) → toddler (24,01–26,19) → autumn park (26,19–28,37) → beach sunset
    (28,37–32,74); semua Ken Burns tipis.
  - **Transisi live CapCut** (11 junction, semua beda): Ghosting Morph → Frost Merge → Woozy Grain →
    Water Wobble → Smear Sweep → Aqua Wave Wipe → Vintage Warp → Clockwipe Warp → Particle Fuzz →
    Corner Wipe → White Line Burst.
  - **Filter live CapCut**: Autumn Pastel 24%. **Efek VectCut**: Grain (full), Light_leak (6,45–8,20),
    Film_Frame (28,37–end).
  - **Teks**: 28 segmen di 8 track — PlayfairDisplay_Bold / Pacifico / PlayfairDisplay_Italic / Montserrat,
    animasi 渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐: "a little year-end diary" / LITTLE / moments /
    "coffee · golden trees · blue water · sunsets"; "01 · slow mornings" + "coffee first."; "02 · golden
    days" + "the light was golden," + "even on ordinary days."; "little hands," + "big adventures.";
    "03 · somewhere blue" + "somewhere quiet."; "the city called," + "and we said yes."; "04 · open water"
    + "time slowed down."; "evening walks," + "and slow talks."; "05 · quiet evenings" + "soft sunsets.";
    "the smallest things" + "fill the heart most."; "06 · slow afternoons" + "nowhere else to be.";
    "here's to more" + "LITTLE MOMENTS" + "see you next year." (6 kicker pakai pill gelap).
  - **SFX library CapCut**: Paper page turn sound 1 scene change swipe (0,05), Scene Transition 2 (4,30),
    Sparkle wind chime sound(23326) (13,10), Whoosh movie 6(1503715) (17,40), Sparkle Sound Short 2 (28,38).
  - **Cover**: `output/little_moments_cover.jpg` (+ `draft_cover.jpg`); meta `output/little_moments_meta.json`;
    folder project [`project_little_moments/`](project_little_moments) (README, builder, cover, meta, QA).
  - **QA**: `qa_draft` OK (tracks 21, segmen 53, transisi 11, filter 1, efek 3, teks 28, audio 6, animasi 56).
  - **Ekspor MP4** via UI CapCut: `output/LITTLE_MOMENTS.mp4` — 32,79 dtk, 1080x1920@30, H.264+AAC stereo,
    39,31 MB, audio mean −14,6 dB / max −0,6 dB, tanpa watermark (`evidence/32_little_moments_qa.jpg`).

### Project `WILD & FREE` — nature escape (31 Des 2026)

- Draft baru tema alam (**beda total** dari project kota/diary): **WILD & FREE** — dibangun
  `tools/build_wild_nature.py`, **44,23 dtk**, 1080x1920@30. Musik library CapCut
  **"Beautiful Wild Nature" — Simon Armitage** (music_id 7376182933185480741, 82,19 BPM,
  beat 0,73 dtk, downbeat ~2,93 dtk mulai 0,32) — diambil lewat panel Audio search "nature"
  (draft uji TT Audio Harvest); klimaks video jatuh di awal seksi PUNCAK musik (36 dtk).
  - **Footage**: 15 klip `assets_bank/wild_nature` (dari `footage capcut/` folder Alam/Hutan/
    Pantai/Langit), dipotong di downbeat: road sun → autumn forest → tall pines → bamboo →
    mountain path → empty road → green meadow → red poppies → golden wheat → turquoise waves →
    woman at sea → feet on sand → arms-open sunset beach → river sunset → sunset timelapse.
  - **Transisi live CapCut** (14 junction, semua beda): Organic Holes → Vertical Unfold →
    Dot Blur Wipe → Panel Wipe → Sequence Flip → Fisheye Sweep → Ripped Wipe → Strip Steps →
    Tile Cover → Water Distort → Strip Click → Horizontal Flip → Photo Stack → Anime Shift.
  - **Filter live CapCut**: Sunny Breeze 28%. **Efek**: Film_Frame (full), Blossom Glow
    (17,91–26,67 babak padang), Prism Flare (35,45–44,23 klimaks sunset) — dua efek live UI
    dengan `adjust_params` dari katalog.
  - **Teks**: 27 segmen di 8 track — **BlackMango_Black** (display outdoor),
    **OldStandardTT_Regular** (editorial serif), Montserrat (kicker pill gelap); animasi
    渐显 / 向上弹入 / 放大 / 向上滑动 / 渐隐: "a nature escape / WILD / & FREE / forests · mountains ·
    meadows · the sea"; "01 · deep forest / the forest keeps / its own time. / breathe it all
    in."; "02 · higher ground / up where the air / feels new. / go where the road goes.";
    "03 · open fields / stay a little / longer in the green. / color everywhere. / golden, even
    on / ordinary days."; "04 · salt & wind / the sea doesn't / hurry. / neither should we. /
    bare feet, warm sand. / alive."; "take only memories." / "stay wild. / WILD & FREE / until
    the next trail."
  - **SFX library CapCut**: wind noise whoosh (0,10), wind transition (3,20), Short bell (17,95),
    swish whoosh large (26,62), Sparkle beauty (35,50).
  - **Cover**: `output/wild_nature_cover.jpg` (+ `draft_cover.jpg`); meta
    `output/wild_nature_meta.json`; folder project [`project_wild_nature/`](project_wild_nature)
    (README, builder, cover, meta, QA).
  - **QA**: `qa_draft` OK (tracks 21, segmen 55, transisi 14, filter 1, efek 3, teks 27, audio 6,
    animasi 54). **Ekspor MP4** via UI CapCut: `output/WILD_FREE.mp4` — 44,23 dtk, 1080x1920@30,
    H.264+AAC stereo, 51,77 MB, audio mean −14,0 dB / max −0,4 dB, tanpa watermark
    (`evidence/33_wild_free_qa.jpg`). Revisi: 1 baris gandum overflow → dijadikan 2 baris,
    ekspor ulang & diverifikasi.

### Project `AFTER HOURS` — neon-noir editorial (31 Des 2026, "paling keren")

- Draft baru tema **neon-noir / fashion editorial malam kota** (beda total dari 4 project
  sebelumnya): **AFTER HOURS** — dibangun `tools/build_after_hours.py`, **43,20 dtk**,
  1080x1920@30. Musik library CapCut **"Dark Techno Driving Rhythm" — Delphine Hayes**
  (music_id 7705321283537340466), 133,3 BPM (beat 0,45 dtk, bar 1,80 dtk); **video dimulai
  tepat di DROP 18,045 dtk** (grid beat onset-autocorrelation karena CapCut tidak meng-cache
  `.beat` untuk track ini).
  - **Footage**: 24 klip `assets_bank/after_hours` (folder Kota/Lifestyle/Mobil/Abstrak dari
    `footage capcut/`), 1 bar (1,80 dtk) per shot di downbeat: neon red fashion → hujan & jalan
    malam → foggy crosswalk → neon magenta → driving & bokeh/fluid chrome → portrait editorial.
    Motion: zoom punch, impact shake 8 frame, whip pan berpasangan, Ken Burns.
  - **23 transisi live CapCut, SEMUA beda** (1 di tiap junction): Digital Tear → Dual Core
    Burst → Zoom Strike → Rave Rays → Atomic Charge → Pixel Wipe → Grid Build → Framed Pump →
    Photo Card Spin → Spinner Transition → Wide Stretch → Retract Piecuts → Smear Sweep →
    White Line Burst → Dot Blur Wipe → Clockwipe Warp → Ripped Wipe → Photo Frame Fan →
    Textured Light → Left → Bokeh Burn → Grainy Dissolve → Corner Wipe.
  - **7 efek video** (Grain full, Analog Fever, Neon Dot Sweep, Prism Flare, Tape Burn Sweep,
    RGB Aura Pulse, Light_leak) + **4 filter live** (Scarlet Night, Duotone Break, Blue Light
    Glow, Mono Glitch) + 7 flash overlay warna + vignette + fade.
  - **Teks anti-alay**: 31 segmen uppercase staccato 1–3 kata + timecode teknis —
    `N° 01 // 02:14 AM` / **AFTER** / **HOURS** / `NO SIGNAL.` / `ALL LIGHTS ON.` / `MOVE.` /
    `WET CONCRETE.` / `NO CURFEW.` / `RED LIGHT.` / `KEEP MOVING.` / `NO PLANS.` /
    `03:09` / `OFF GRID.` / `SIGNAL LOST.` / `NO DESTINATION.` / `NO BRAKES.` / `ALL NIGHT.` /
    `03:41 // LIVE` / `NO EXIT.` / `END OF LINE.` / `LIGHTS OUT.` / `AFTER HOURS` / `02:14 AM`.
    3 font editorial **BebasNeue + Inter_Black + XanhMono**, animasi glitch/neon/chromatic
    (`故障闪动`, `色差拖尾`, `霓虹流动`, `冲屏位移`, `放大震动`, `电光`, `故障打字机`, `字符闪烁`
    + loop `故障抖动`) — tanpa kalimat manis/diary.
  - **9 SFX library CapCut**: Bass impact, Camera shutter analog, swish whoosh, Glitch noise,
    Transition I7, Click finger snapping, Sundon impact, Sparkle beauty, Whoosh movie 6.
  - **Cover**: `output/after_hours_cover.jpg` (+ `draft_cover.jpg`); meta
    `output/after_hours_meta.json`; folder project [`project_after_hours/`](project_after_hours)
    (README, builder, cover, meta, QA).
  - **QA**: `qa_draft` OK (33 track, 86 segmen, 23 transisi, 4 filter, 7 efek, 31 teks,
    10 audio, 67 animasi). **Ekspor MP4** via UI CapCut: `output/AFTER_HOURS.mp4` — 43,21 dtk,
    1080x1920@30, H.264+AAC stereo, 51,30 MB, audio mean −15,7 dB / max −0,5 dB, tanpa
    watermark (`evidence/34_after_hours_qa.jpg`; seluruh 24 frame kunci & 10 junction dicek).

## Alur produksi terbaru (28 Des 2026): hasil edit = project CapCut tersinkron → export di HP pemilik

- **THUMBNAIL WAJIB (instruksi pemilik 28 Des 2026)**: setiap video/project wajib punya **thumbnail/cover**.
  Set **Cover** di CapCut (tombol Cover di kiri-bawah track utama → pilih frame terbaik atau upload cover
  custom 1080x1920) — jangan biarkan cover default (sering frame hitam/pudar). Kriteria: frame terbaik +
  judul besar kontras, terbaca di kartu kecil, bukan frame transisi/blur. Simpan file cover
  `output/<nama>_cover.jpg` + evidence. Checklist: cover terpasang, tidak hitam, sinkron ke cloud.

- **Auto sync AKTIF** di CapCut Desktop (`Project sync` → Settings → Draft: Auto sync ON; Synced items:
  ☑ Projects ☑ Exported videos; space `user1458001223412 ruang/Auto upload`; pesan dialog: *"You can also
  find the latest projects on CapCut Mobile and CapCut Online"*).
- Mulai sekarang tiap diminta edit: draft dibuat di Projects CapCut Desktop → buka di CapCut (biarkan
  terbuka) → tunggu ikon awan ☁ muncul di kartu project (tanda tersinkron) → lapor nama draft ke pemilik →
  pemilik buka di CapCut Mobile (akun sama) dan **export di HP**. Export MP4 desktop opsional (QA/preview).
- Semua draft showcase (ND-I 2026 DUMP, ND-H, ND-G, ND-F, ND-A BEST, dst.) sudah ber-ikon ☁ per 28 Des 2026.
- Detail teknis: `CAPCUT_UI_AUTOMATION.md` §5b.

## Status 27 Des 2026

- `pycapcut` sudah terinstall **editable** di Python utama (`pip install -e "C:\Project Fata\pyCapCut"`),
  dependencies: `pymediainfo`, `imageio`, `uiautomation`.
- 9 draft demo sudah masuk ke project CapCut (CapCut Desktop 10.1.0.4336):

| Key | Pasar | Draft di CapCut | Durasi | Slot |
|---|---|---|---|---|
| `nd_daily_vlog` | Non-domestik | ND-A Daily Vlog (demo) | 21 dtk | 8 |
| `nd_weekend_story` | Non-domestik | ND-B Weekend Story (demo) | 24 dtk | 9 |
| `nd_coming_soon` | Non-domestik | ND-C Coming Soon (demo) | 20 dtk | 4 |
| `nd_birthday` | Non-domestik | ND-D Birthday Aesthetic (demo) | 18 dtk | 6 |
| `nd_recap` | Non-domestik | ND-E January Recap (demo) | 24 dtk | 10 |
| `d_jj_loop` | Domestik | D-A JJ Loop (demo) | 12 dtk | 2 |
| `d_quotes` | Domestik | D-B Quotes Galau (demo) | 15 dtk | 3 |
| `d_birthday_cute` | Domestik | D-C Birthday Cute (demo) | 16 dtk | 5 |
| `d_jj_motor` | Domestik | D-D JJ Motor Cinematic (demo) | 15 dtk | 6 |

- Bundle batch `20261227-demo` sudah diunggah ke Google Drive:
  <https://drive.google.com/drive/folders/1EZB2gMg2o_Lk9_KSDzPVu5G2CrUqk05E>
  (folder `My Drive/CapCut Creator/20261227-demo`, 48 file: contact sheet 9 cover, manifest, zip, dan
  bundle per template).

> Semua visual awalnya memakai **placeholder card** (gradient + label slot). ND-A Daily Vlog sudah
> diganti **footage Pexels asli** (lihat bagian *Footage Pexels* di bawah); pola lain masih placeholder.
> Ganti dengan footage asli dengan menaruh file di `assets_bank/<tema>/slot_NN.mp4|jpg` lalu rebuild.

### Update footage Pexels — ND-A Daily Vlog

- 9 klip Pexels (portrait, 1080x1920/1440x2560, 720x1280 untuk opening) sudah diunduh ke
  `assets_bank/nd_daily_vlog_city/slot_00.mp4` … `slot_08.mp4`; sumber per slot (halaman + URL file)
  tercatat di `assets_bank/nd_daily_vlog_city/sources.json`.
- Draft `ND-A Daily Vlog (demo)` di CapCut sudah di-rebuild dengan footage asli (21 dtk, 9 klip).
- Bundle baru: `dist/20261227-nda-pexels/` (+ zip) dan sudah diunggah ke Drive:
  <https://drive.google.com/drive/folders/1YtNykQA_kyAIUS7sCfsYGwV9ujD2wJPt>
  (`My Drive/CapCut Creator/20261227-nda-pexels`).
- Bukti preview di CapCut: `evidence/08_nd_daily_vlog_real_footage_title.png`,
  `evidence/09_nd_daily_vlog_real_footage_coffee.png`, contact sheet `evidence/07_..._sheet.jpg`.

### Video terbaik — `ND-A Daily Vlog (BEST)` (ekspor MP4)

Draft `ND-A Daily Vlog (BEST)` di CapCut Projects dibangun ulang oleh `tools/build_best_video.py` dan
**diekspor lewat UI CapCut Desktop 10.1.0.4336** (Export → 1080P, Recommended bitrate, H.264, mp4, 30 fps).

- Hasil ekspor: [`output/DAILY_VLOG_BEST.mp4`](output/DAILY_VLOG_BEST.mp4) — 1080x1920, 30 fps, H.264 + AAC stereo,
  21,01 dtk, 24,8 MB (≈9,4 Mbps), audio mean −18,1 dB / max −3,2 dB. Sumber: `AppData/Local/CapCut/Videos/`.
- Isi: 9 klip Pexels (`assets_bank/nd_daily_vlog_city`), transisi VectCutAPI **Woosh / Dissolve / Light Beam**,
  efek VectCutAPI **Grain** (0–21 dtk) + **Leak 1** (17,85–19,4 dtk, film-burn ke closing), font penutup
  **PlayfairDisplay-Bold**, filter pyCapCut **冷蓝** 18%, musik **Mixkit "The Journey"** (Ahjay Stelino).
- Bukti frame dari MP4 final: `evidence/18_best_video_frames.jpg`. Metadata: `output/best_video_meta.json`.
- ⚠️ Musik Mixkit hanya untuk preview/ekspor uji — untuk upload template, ganti dengan musik dari library
  CapCut (manual), karena CapCut tidak mengizinkan musik non-library untuk template komersial.
- Sudah diunggah ke Google Drive (folder `My Drive/CapCut Creator/20261227-best-video`):
  <https://drive.google.com/drive/folders/1C6ujlkMxYV_o2lm0KCYN-wcBCA32rmqW>
  — isi: `DAILY_VLOG_BEST.mp4`, `DAILY_VLOG_BEST_preview.jpg`, `best_video_meta.json`.

### Skills teknik editing CapCut (55 skill) + ambil alih editing via UI

- Pack `capcut-en.zip` (55 skill teknik editing CapCut Desktop) sudah dipelajari, dipasang ke
  `~/.config/opencode/skills/capcut-*` (55 folder) dan disalin ke `skill-pack/capcut-skills/`.
  Peta lengkap + shortcut: [`CAPCUT_SKILLS_INDEX.md`](CAPCUT_SKILLS_INDEX.md). Isi: speed curve, beat
  marker montage, whip pan/zoom match transition, mask & compound clip, clone/cutout/parallax, text behind
  subject, video inside text, blending light leak, color wheels/HSL/curves/LUT, color match, audio ducking,
  layered SFX, karaoke, auto captions, SRT round-trip, text-to-speech, motion tracking, transcript rough cut,
  stabilize, denoise, retouch, auto reframe, proxy, relink, scene detection, export bitrate, dll.
- **Mode kerja baru: agent mengambil alih editing langsung di UI CapCut Desktop** untuk hal yang tidak bisa
  pyCapCut (musik library CapCut, auto captions/lyrics, TTS, mask, AI removal, auto reframe/stabilize,
  retouch, motion tracking, export MP4). Playbook koordinat & alur: [`CAPCUT_UI_AUTOMATION.md`](CAPCUT_UI_AUTOMATION.md);
  helper UI: `tools/capcut_ui.py`. pyCapCut tetap dipakai untuk bikin draft massal (timeline, teks,
  keyframe, transisi/efek, filter) lalu tahap lanjutan dikerjakan lewat UI.

### Video showcase — `ND-F Recap 2026 (SHOWCASE)` (37,1 dtk, semua skill)

- Hasil: [`output/RECAP_2026_SHOWCASE.mp4`](output/RECAP_2026_SHOWCASE.mp4) — 1080x1920, 30 fps, H.264+AAC,
  37,105 dtk, 45,6 MB (~10,3 Mbps), audio mean −15,8 dB / max −1,9 dB, **tanpa watermark**.
  Draft CapCut: `ND-F Recap 2026 (SHOWCASE)`; generator: `tools/build_showcase_video.py`;
  meta: `output/showcase_video_meta.json`; bukti: `evidence/20_showcase_qa.jpg` (QA watermark),
  `evidence/21_showcase_frames.jpg` (12 frame kunci), `evidence/22_showcase_export_dialog.png`.
- **Yang dipakai di dalamnya (gabungan semua skill):**
  - **Pola Recap Kredit Film** (bedah video): hero sunset drive 0–8,73 dtk + judul serif bertahap
    "AND WITH THAT," → "The / 2026 SEASON" (Pacifico script + Playfair Bold) → "COMES TO AN END";
    **kartu strobo tahun** 8,73–10,91 dtk ("2" krem → "20" hitam → "202" → "2026"), tiap 1 beat; **montage
    37 shot** (10,91–37,10 dtk) ritme bar 2-1-1 / 1-1-1-1 / 2-2 / 1-2-1; **kredit film bergulir** kolom kanan
    36% (judul kuning "THE END OF 2026", sub italic, role abu + nama putih, "Next Chapter: 2027" kuning,
    penutup) di atas gradien gelap sisi kanan.
  - **Beat-sync penuh** dari file `.beat` CapCut — musik library CapCut "Cinematic Piano — Aliaksei
    Yukhnevich" (109,1 BPM, beat 0,55 dtk, downbeat tiap 4 beat = 2,18 dtk, PUNCAK mulai ±33 dtk).
  - **Transisi VectCutAPI**: White Flash (strobe→montage), Light Beam (masuk PUNCAK 32,74 dtk).
    **Efek VectCutAPI**: Grain (0–37,1 dtk) + Leak 1 (32,30–33,85 dtk, film-burn ke PUNCAK).
    **Filter pyCapCut** 冷蓝 18%. **Font VectCut**: PlayfairDisplay-Bold + Pacifico-Regular.
  - Ken Burns tipis tiap shot (scale 1,03↔1,075 + drift X ±0,012), volume klip 0 (musik saja), musik 0,85
    dengan fade in 0,35 dtk / fade out 1,5 dtk, fade-out penutup lewat kartu hitam overlay (alpha 0→1).
  - Export lewat UI CapCut (1080P recommended, 30 fps) + QA `tools/qa_mp4.py`.
- **Pelajaran teknis baru (dicatat):**
  - `KFTypeAlpha` pada klip video track utama → klip blank di CapCut 10.1; fade-out pakai klip hitam
    overlay + alpha keyframe (terbukti jalan).
  - Setelah draft dibuka CapCut sekali, CapCut menyimpan salinan di `Timelines/<uuid>/draft_content.json`;
    kalau mem-patch JSON setelahnya, patch root **dan** salinan Timelines (kalau tidak, patch diabaikan).
  - Keyframe waktu sebaiknya di batas frame 30fps dan ≤ durasi klip.
  - Teks: `position_y` positif = naik; kredit bergulir = 1 text multi-baris + 2 keyframe position_y
    (−1,85 → +1,90), gaya per baris via `content.styles[]` multi-range (range karakter).

### Video showcase 2 — `ND-G Travel Dump 2026 (SHOWCASE 2)` (24,45 dtk, variasi editing lain)

- Hasil: [`output/TRAVEL_DUMP_2026_SHOWCASE2.mp4`](output/TRAVEL_DUMP_2026_SHOWCASE2.mp4) — 1080x1920, 30 fps,
  H.264+AAC, 24,45 dtk, 30,2 MB (~10,4 Mbps), audio mean −13,1 dB / max −1,1 dB, **tanpa watermark**.
  Draft: `ND-G Travel Dump 2026 (SHOWCASE 2)`; generator: `tools/build_showcase2.py`;
  meta: `output/showcase2_video_meta.json`; bukti: `evidence/23_showcase2_qa.jpg`, `evidence/24_showcase2_frames.jpg`.
- **Pola Travel Dump Grid** + **variasi teknik berbeda dari showcase 1**:
  - **Babak 1 (0–6,96 dtk)**: latar hitam + judul `TRAVEL` (Anton) / `DUMP` (Montserrat letter-spacing 14);
    14 ubin foto grid 3 kolom (border krem, PNG bertahap) muncul satu per satu di beat (mulai 0,10 dtk, lalu
    tiap beat 0,41…6,40 dtk); lalu **band foto lebar** menutup baris tengah di belakang judul (5,88 dtk).
  - **Babak 2 (6,96–24,43 dtk)**: 20 foto full-screen di beat (8 bar ritme `2-2 / 2-2 / 2-1-1 / 2-1-1 / 2-1-1 /
    2-2 / 1-1-2 / 2-2`), tanpa caption.
  - **Variasi editing**: Ken Burns tipis semua foto · **Impact shake** (position keyframe decay 8 frame) di
    downbeat b20 (foto arsitektur sunset) · **Zoom punch** (scale 1,0→1,28 / 1,26→1,02) di slot 1-beat ·
    **Whip pan berpasangan** (outgoing slide kiri −0,24 lalu incoming dari +0,24, scale 1,25) di b28/b30 +
    **Woosh** transition · **Light leak** VectCut (15,0–15,95 dtk) · **Film Frame** VectCut full ·
    filter pyCapCut **温柔 15%** · closing text `until next time` (Pacifico) + `SEE YOU ON THE ROAD`
    (Montserrat, letter-spacing) di 2 beat terakhir · fade-out overlay hitam.
  - **Musik**: library CapCut baru — **"Happy Daily Vlog Traveling Folk Indie Acoustic Inspiring" — ActualVibe**
    (02:05, music_id 7377879412664240140, 109,1 BPM, beat 0,55 dtk) diambil lewat alur UI audio
    (Audio → search `travel` → baris #1 → `+`), di-cache mp3+.beat → dianalisis `music_analyze.py`.
    Katalog: `assets_bank/_music/CAPCUT_MUSIC_CATALOG.md` (#2).

### Video showcase 3 — `ND-H Note to Myself 2027 (SHOWCASE 3)` (15,3 dtk, kinetic typography)

- Hasil: [`output/NOTE_TO_MYSELF_2027_SHOWCASE3.mp4`](output/NOTE_TO_MYSELF_2027_SHOWCASE3.mp4) — 1080x1920,
  30 fps, H.264+AAC, 15,30 dtk, 17,1 MB (~9,4 Mbps), audio mean −17,1 dB / max −2,3 dB, **tanpa watermark**.
  Draft: `ND-H Note to Myself 2027 (SHOWCASE 3)`; generator: `tools/build_showcase3.py`;
  meta: `output/showcase3_video_meta.json`; bukti: `evidence/25_showcase3_qa.jpg`, `evidence/26_showcase3_frames.jpg`.
- **Variasi ketiga — quote reel kinetic typography** (beda total dari 2 showcase sebelumnya):
  - 2 klip sunset sinematik (sunset drive → arch sunset) + transisi **Dissolve** VectCut di 7,64 dtk.
  - 11 baris kata muncul di beat dengan **animasi TextIntro berbeda**: `渐显` (fade), `向上弹入` (slide-up pop),
    `放大` (zoom-in), `向上滑动` (slide-up); kata hero `YOURSELF.` (Anton 31, kuning) & `START AGAIN.`
    (Anton 25, kuning); label kecil `a note for the new year` (Montserrat, letter-spacing 8).
    Stanza A: "this year, choose YOURSELF. not the version they settled for." → Dissolve → Stanza B:
    "you are allowed to outgrow old rooms, old rules, old versions of you. START AGAIN."
  - Overlay vignette gelap (PNG RGBA) + fade-in dari hitam & fade-out ke hitam (overlay alpha keyframe),
    efek **Grain** full, filter **冷蓝 14%**.
  - Musik CapCut library **"Cinematic Piano — Aliaksei Yukhnevich"** dimanfaatkan struktur energinya:
    intro sepi 0–4 dtk untuk 3 baris pertama, swell di 4,36 dtk saat "not the version…" muncul.
- **Google Drive (semua showcase)**: folder `My Drive/CapCut Creator/20261227-showcase` —
  <https://drive.google.com/drive/folders/1AQg_QVtJ-1wiu9NqSzSoBnu5NiBluroP>
  (9 file: 3 MP4 + 3 preview sheet + 3 meta JSON).

### Pelajaran bedah channel Calon.Editor (108 tutorial + 124 Shorts, 27 Des 2026)

Dokumen `bedah-calon-editor.md` (531 KB) sudah dipelajari; ringkasan siap pakai ada di
`skill-pack/capcut-pro-editor/references/bedah-calon-editor.md` (+ prinsip #15 di `SKILL.md`). Inti:

- **Shorts = katalog template**: struktur baku `hook perangkat 0–4,5 dtk → judul dua lapis 2,5–6,5 dtk →
  montase slot tanpa teks → hold penutup 3–5 dtk`; total 18–38 dtk. Tiga tempo grid: **recap ±0,47 dtk**,
  **standar 1,9–2,6 dtk**, **lambat 3,5–3,8 dtk** per klip (satu tempo per video). Hook pilih satu: mask teks,
  strobo 0,13 dtk, kolase/triptych, paper tear, mockup IG/HP/TV, panel 3D. Judul: kata kunci bold kuning/putih
  (CINEMATIC + WEEKEND/HOLIDAY/STORY/RECAP/TRAVEL/NATURE) + script pendamping; placeholder "A Video by Your Name".
  Transisi hard cut default + 1–3 aksen (flash kuning-oranye, paper tear, light streak, burn). Grading teal-oranye
  saturasi tinggi; audio satu trek instrumental RMS −16 s/d −14 dB.
- **Resep Pro Template (video panjang)**: bisukan audio klip → Irama otomatis Ringan → potong semua ke beat →
  **opening freeze 0,1 dtk frame awal tiap klip + SFX timer 3–4×** / mask Tutupi + keyframe zoom (skala 121,
  rotasi 5) → judul 2–4 lapis (Pudar Masuk 0,7 / Mesin Ketik 1,4–1,7 / Berulang Perubahan Font) → transisi
  selang-seling tiap 2–3 klip + SFX pasangan (kertas-sobek, flash-shutter, film-proyektor, klik-teks) →
  **filter ganda ±50 tumpuk sampai akhir** → fade sound in 2–2,5 / out 1,5–1,6 → hold penutup → QC (tanpa frame UI
  bocor, typo, placeholder tertinggal).
- **Catatan**: banyak nama aset dari auto-caption ditandai `[ragu]` → wajib diverifikasi di UI CapCut sebelum
  dijadikan preset; trik speed 0,9/1,1 untuk lolos copyright bukan jaminan; jangan salin template kreator lain.

### Versi `2026 DUMP` — `ND-I 2026 DUMP` (24,45 dtk, turunan Travel Dump, template-ready)

- Hasil: [`output/DUMP_2026.mp4`](output/DUMP_2026.mp4) — 1080x1920, 30 fps, 24,45 dtk, 30,2 MB, audio mean
  −13,1 dB / max −1,1 dB. Draft `ND-I 2026 DUMP`; generator `tools/build_dump_2026.py`;
  meta `output/dump2026_video_meta.json`; bukti `evidence/27_dump2026_qa.jpg`, `evidence/28_dump2026_frames.jpg`.
  Sudah diunggah ke Drive `20261227-showcase` (sekarang 12 file).
- Struktur sama dengan `ND-G Travel Dump 2026 (SHOWCASE 2)` (grid 14 ubin + band + 20 foto full-screen di beat,
  impact shake, zoom punch, whip pan + Woosh, Light leak, Film Frame, 温柔 15%, musik ActualVibe 109,1 BPM),
  dengan tema tahun: judul **`2026`** (Anton putih) / **`DUMP`** (Montserrat kuning, letter-spacing 14) +
  placeholder **`a video by @Your Name`**; closing **`that was 2026.`** (Pacifico) + **`SEE YOU IN 2027`**.

### Alur audio CapCut + memilih lagu & editing beat-sync (terverifikasi 27 Des 2026)

- **Alur UI audio** (draft uji `TT Audio Flow`, sukses sampai ekspor MP4 15 dtk ber-audio + fade):
  Audio tab → search keyword → klik baris → `+` (Add to track) → trim (Ctrl+B + Delete) → panel kanan
  `Basic`: Volume (dB), Fade in (s), Fade out (s). Detail koordinat di `CAPCUT_UI_AUTOMATION.md` §3D.
- **Temuan penting**: setelah lagu ditambahkan, CapCut meng-cache **mp3 + `.beat`** (JSON
  `time/value/energy`: timestamp beat, aksen/downbeat, energi per beat) di `User Data/Cache/music/` dan
  menulis `music_id`, `path`, `beats_path`, `audio_fades` di `draft_content.json`.
- **Tool baru**: `python tools/music_analyze.py "<mp3>" --beat "<.beat>" --grid half|beat|bar` → durasi,
  BPM, regularitas beat (σ ms), dugaan downbeat, peta seksi (SEPI/SEDANG/PUNCAK dari RMS per detik),
  grid waktu potong siap pakai. Contoh: **Cinematic Piano — Aliaksei Yukhnevich** (music_id
  7448932770816509962, 1:55): 109,1 BPM, beat 0,55 dtk, σ 6,2 ms, intro sepi 0–4 dtk, puncak 33–65 &
  71–100 dtk, downbeat value=1 tiap ~2,18 dtk.
- **Panduan lengkap**: [`MUSIK_DAN_BEATSYNC.md`](MUSIK_DAN_BEATSYNC.md) — kriteria lagu per pola
  (keyword CapCut + BPM + bentuk energi), rubrik skor 100 poin, 5 langkah memilih lagu, resep editing
  beat-driven (slot = N beat, aksen di downbeat/seksi PUNCAK, fade, volume, QA).
- **Katalog**: [`assets_bank/_music/CAPCUT_MUSIC_CATALOG.md`](assets_bank/_music/CAPCUT_MUSIC_CATALOG.md)
  — track yang sudah diambil + hasil pencarian (kandidat). Analisis JSON di `assets_bank/_music/analysis/`.
- Catatan: pemilik sudah riset bahwa template video boleh memakai musik komersial & non-komersial (bebas);
  untuk upload template tetap pilih dari library CapCut agar copyright check aman.

### Aturan watermark CapCut (WAJIB — instruksi pemilik 27 Des 2026)

- **Setiap video final wajib bebas watermark CapCut** — logo CapCut pojok kiri bawah sepanjang video maupun
  end-card/logo di akhir video. Jangan pernah upload template / serahkan hasil akhir yang masih ada watermark.
- Di CapCut 10.1 (akun Pro): dialog Export → pastikan *Remove watermark* ON. Ekspor `DAILY_VLOG_BEST.mp4`
  sudah dicek bersih (pojok kiri bawah + 2 dtk terakhir tanpa logo; `evidence/19_best_video_qa.jpg`).
- Cek tiap ekspor dengan: `python tools/qa_mp4.py "path\video.mp4" --sheet "evidence\qa_video.jpg"` →
  mencetak spesifikasi + loudness, membuat sheet frame awal/tengah/akhir + potongan pojok kiri bawah + detik
  terakhir.
- Kalau watermark masih muncul (non-Pro / lupa toggle): ekspor ulang dengan Remove watermark ON; alternatif
  zoom/crop 4–6% tepi (skala 104–106%) atau `ffmpeg -vf delogo=...`, tapi utamakan ekspor ulang bersih.

### Pelajaran bedah video 27 Des 2026 (recap kredit film & travel dump grid)

Dokumen bedah pemilik (`bedah-video-2026-12-27.md`, 3 video template non-domestik Inggris) sudah dipelajari
dan diringkas ke skill: `skill-pack/capcut-pro-editor/references/bedah-video-recap-dump.md` (+ ringkasan di
`references/pola-template.md` §15–16). Inti yang diambil:

- **Dua pola non-domestik baru**:
  - **Recap Kredit Film** (28–36 dtk): 1 klip hero (kereta/jembatan) + hook angka bergerak (penghitung hari
    "16/365 → 365/365", flip tahun 2026→2027; varian energik sans tebal) atau teks serif kata demi kata +
    "Good Night!" (varian reflektif, voiceover opsional) → strobo kartu hitam/krem atau flash film burn →
    montage 25–40 foto satu tone sunset potong **0,45–0,65 dtk** + kredit film bergulir kolom kanan ±35%
    (judul kuning, isi putih sans kecil, placeholder "@Your Name", gradien gelap kanan).
  - **Travel Dump Grid** (17,6 dtk): latar hitam + judul "TRAVEL" tebal / "DUMP" tipis di tengah; ubin foto
    grid 3 kolom terisi tiap ±0,5 dtk sampai menutup area judul → 15–18 foto full-screen potong
    **0,65–1,0 dtk**, tanpa teks, satu tone hangat.
- **Aturan kunci**: slot foto recap/dump **0,45–1,0 dtk** (bukan 2–2,5 dtk agenda daily vlog); hook berupa
  angka bergerak / grid terisi bertahap, teks muncul < 0,5 dtk; teks besar hanya di babak awal, montage
  bersih tanpa caption per foto; satu tone sunset/senja mengikat semua foto; kredit/isi jangan masuk 15%
  terbawah; musik instrumental membangun (pelan di hook → penuh di montage) dan potongan menempel beat;
  Ken Burns tipis 100–105% atau diam; strobo/flash hanya sekali di perbatasan babak.
- **Format**: ekspor 720x1280 sudah cukup untuk template laris — komposisi & ritme lebih menentukan dari
  resolusi 1080p.
- **Status di factory**: 9 pola yang ada memakai slot 2–2,5 dtk; resep recap/dump belum dibuat di
  `factory/patterns.py` — kandidat berikutnya `nd_recap_credits` dan `nd_travel_dump`.

### Update footage lokal (folder `telegram-download-ps-agency\...\video-ps-agency`)

- Folder sumber: 1.234 MP4 (6,48 GB), campuran; 829 klip portrait. Semua di-scan (`tools/local_footage_scan.py`),
  dibuat 21 contact sheet (`assets_bank/_local_footage_sheets/`), lalu dipilih manual secara visual.
- Terpilih 40 klip (semua 720x1280) untuk 6 pola, disalin ke `assets_bank/<tema>/slot_NN.mp4` lewat
  `tools/apply_local_picks.py`; shortlist: `evidence/10_local_footage_picks_shortlist.jpg`:
  - `nd_weekend_newyork` (10 klip: skyline Chicago/NYC, Times Square, Brooklyn Bridge, cafe, dll)
  - `nd_coming_soon` (6 klip: garage supercar, Lamborghini, BMW sunset road)
  - `nd_recap` (12 klip: tram, coffee art, autumn, turquoise bay, Times Square, beach sunset)
  - `d_jj_foto` (2 klip: Lamborghini kuning + Times Square)
  - `d_quotes_galau` (3 klip: street malam, dusk palm street, interior mobil klasik)
  - `d_jj_motor` (7 klip: BMW headlight, mountain/coastal road, garage, sunset)
- 6 draft tersebut sudah di-rebuild dengan footage lokal; bundle: `dist/20261227-local-demo/` (+ zip) dan
  sudah diunggah ke Drive: <https://drive.google.com/drive/folders/1DKoyUIObySWiPkcUO36t6FxkvJkYMUxY>
  (`My Drive/CapCut Creator/20261227-local-demo`).
- ND-D Birthday & D-C Birthday Cute masih placeholder (tidak ada klip birthday yang cocok di folder lokal).
- Catatan: klip mobil menampilkan logo/badge brand & klip kota berasal dari akun lain di Telegram — untuk
  upload template Pro, pastikan hak pakai footage; klip Pexels (ND-A) lebih aman untuk monetisasi.

## Footage Pexels

- Lisensi Pexels: gratis dipakai (termasuk template), tanpa atribusi; jangan dijual ulang sebagai
  stock mentah; hindari menampilkan figur publik/brand secara menonjol — cek klip sebelum upload.
- Pexels tidak punya API key di mesin ini, jadi pengambilan dilakukan lewat browser (halaman search
  `?orientation=portrait`, lalu unduh varian `hd_1080_1920` / `uhd_1440_2560` dari URL
  `videos.pexels.com/video-files/<id>/...`).
- Minta klip untuk tema/pola lain → simpan ke `assets_bank/<tema>/slot_NN.mp4`, lalu rebuild pola
  terkait. Kuota: 1 pola penuh = 9–10 klip; ND-A sudah selesai.

## Perintah

Jalankan dari folder `Capcut Creator`:

```powershell
python factory/build.py --list                      # daftar pola
python factory/build.py                             # generate semua pola -> draft CapCut + bundle dist/<timestamp>/
python factory/build.py --pattern d_jj_loop         # satu pola saja
python factory/build.py --name "Judul Draft Baru"   # ganti nama draft (harus 1 pola)
python factory/build.py --no-export                 # draft CapCut saja
```

Setelah generate: buka CapCut (atau kembali ke Home) → draft baru muncul di Projects.
Durasi sudah tampil di kartu Home karena `tm_duration` diisi; cover CapCut dibuat saat draft pertama dibuka.

## Produk Creator Lab for CapCut — PRD & pemetaan aset per tema

- `produk/PRD-Creator-Lab.md` — PRD Creator Lab for CapCut (ruang lingkup MVP v0.1, 15 FR, roadmap).
- `produk/SPESIFIKASI-AutoPick.md` — spesifikasi auto-pick L1 + L2, skor, assignment slot.
- `produk/theme-assets.json` + `produk/THEME-ASSETS.md` — pemetaan 8 tema MVP → font, transisi, filter,
  efek video, animasi teks, SFX, musik saran (semua ber-ID CapCut; 194 referensi / 142 aset unik dari
  `katalog_live` + `aset`). Dibangun `tools/build_theme_assets.py`, divalidasi `tools/check_theme_assets.py`.
- `ui-design/index.html` — mockup UI Creator Lab for CapCut.

### T1–T2 — auto-pick L1 + builder draft (paket `creator_lab/`)

- Kode: `creator_lab/core/ingest.py` (scan + ffprobe/PIL + frame sampel, cache per hash di
  `%LOCALAPPDATA%/CreatorLab/cache`), `creator_lab/core/l1.py` (sharpness/exposure/colorfulness/warmth/motion/faces +
  hard filter), `creator_lab/core/scoring.py` (diversity cosine histogram hue-sat, role_fit, skor akhir L1),
  `creator_lab/core/assign.py` (slot per role, greedy + diversity, ordering chronology/energy_arc/warm_to_cool/given,
  `best_window` video), `creator_lab/core/plan.py` (orkestrasi), `creator_lab/cli.py`.
- ThemeSpec: `creator_lab/themes/*.json` — 8 tema (minimal_aesthetic 4 slot · travel_dump 14 · dump_2026 14 ·
  daily_vlog 9 · city_weekend 4 · note_to_myself 4 · coming_soon 4 · recap_credit 4) lengkap dengan mood,
  ordering, bpm, l2_prompts.
- CLI: `python -m creator_lab themes` · `python -m creator_lab plan --theme travel_dump --dir "<folder>" [--seed 42]
  [--out plan.json] [--json]` (dari folder `Capcut Creator`).
- Uji: `python -m unittest creator_lab.tests.test_t1 -v` — 8 test (blur/gelap kalah skor, dedupe hash, low-res
  fallback + warning, video gelap/<1 dtk ditolak, best_window, ordering, determinisme seed).
- Contoh hasil: `output/plan_city_weekend_nd_weekend.json`, `output/plan_daily_vlog_nd_city.json`,
  `output/plan_travel_dump_showcase2.json` (55 kandidat lolos, 1 duplikat skip, 14/14 slot terisi).

### T2 — builder draft + cover + QA

- `creator_lab/core/build.py`: plan JSON + `produk/theme-assets.json` → pyCapCut (`factory.kit`) → patch
  `resource_id` aset live (transisi/filter/efek/font; pola ND-K/ND-J) → `draft_cover.jpg` + cover & meta
  di `output/` → QA. `creator_lab/core/qa.py`: cek durasi, track/segmen (overlap, keyframe bounds), file media
  ada, jumlah transisi/filter/efek/teks/audio, cover ada.
- CLI: `python -m creator_lab build --theme minimal_aesthetic --plan "output\plan_minimal_aesthetic_demo.json"
  --name "CREATOR LAB DEMO Minimal Aesthetic"` (CapCut harus TERTUTUP).
- Demo end-to-end (28 Des 2026): draft **CREATOR LAB DEMO Minimal Aesthetic** — 15,33 dtk · 4 klip
  (slot_05, slot_07, slot_01, slot_06) · transisi Dissolve → Grainy Dissolve → Dot Blur Wipe · filter
  Latte Flash 20% · efek Grain · font Playfair Bold + Pacifico · musik café mp3 · **animasi teks live**
  (Fade-In Reveal in / Slow Fade-Out out, 0.5 dtk, material_animations dipatch) · **3 SFX** (Camera shutter
  analog di 0.3 dtk, Flip the paper di junction pertama, Paper page turn di junction terakhir; audio
  material lokal dipatch jadi `type:"sound"` + `effect_id`) · cover 1080x1920
  (`output/creator_lab_demo_minimal_aesthetic_cover.jpg` + draft_cover.jpg) · QA OK (tracks 7, segments 12,
  audios 4) · dibuka di CapCut Desktop → tampil normal (CapCut me-resolve font, animasi, & SFX via
  resource_id/effect_id dan meng-cache ulang). Meta: `output/creator_lab_demo_minimal_aesthetic_meta.json`.
- Batasan v1: efek video hanya 1 (`efek_video[0]`); animasi loop belum disisipkan; penempatan SFX pakai
  heuristik 4 slot (judul 0.3 dtk → junction pertama → junction terakhir → penutup); SFX butuh mp3 cache
  hasil panen (`TEMPLA LAB` → `Cache/music/*.mp3`, dipetakan lewat `_sfx_cache_map`).

### T3 — UI lokal (local web): layout EDITOR VIDEO (29 Des 2026)

- `creator_lab/web/index.html` diganti total ke layout **aplikasi editing video** (mockup: `ui-design/samples/editor-dark.html`):
  top bar (brand + nama project + step 1 Tema / 2 Footage / 3 Gaya & Teks / 4 Buat Project + Preview + Buat Project),
  **panel kiri** tab Tema (19 preset) · Footage (folder, analisis, slot + Opsi ganti klip + kunci) · Musik (putar & pakai) · Aset (cari aset CapCut),
  **player tengah** HP 9:16 dengan **storyboard playback** (▶ / Spasi: ganti thumbnail klip + caption + playhead + timecode) atau `<video>` preview MP4,
  **inspector kanan** tab Gaya (transisi/filter+intensitas/efek/font/animasi/SFX + Acak gaya) · Teks (judul/sub + ide teks) · Output (nama draft, opsi, preview, build + hasil QA),
  **timeline bawah**: toolbar (Auto-pick ✓, Analisis, Acak ulang, Preview MP4) + ruler + track TEKS (caption) / JUDUL / FILTER / VIDEO (thumbnail klip) / AUDIO (waveform) + playhead.
- `GET /api/state` kini menyertakan `slot_plan` (detik per slot) & `captions` (top10).
- Jalankan: **`Creator Lab.bat`** (klik dua kali di Windows; `python -m creator_lab ui`, browser terbuka otomatis di http://127.0.0.1:8765) atau `python -m creator_lab ui`.

### (arsip) T3 awal — layout Split Preview
### T3 — UI lokal (local web) 4 langkah — layout Split Preview

- Backend stdlib `http.server`: `creator_lab/web/server.py` — `GET /api/state`, `POST /api/pick-folder` (dialog
  folder tkinter), `POST /api/plan` (T1), `POST /api/build` (T2; deteksi CapCut berjalan → balas
  `need_close` atau `close_capcut:true` → tutup CapCut otomatis lalu build).
- Frontend `creator_lab/web/index.html` (satu file, tanpa dependensi; layout A Split Preview):
  1. **Tema** — daftar 8 tema bernomor di kiri, HP preview + spesifikasi + CTA di kanan;
  2. **Footage** — input folder + tombol "Pilih folder…", "Analisis footage", "Acak ulang (seed+1)",
     daftar slot terpilih + skor + ditolak/skip/warnings;
  3. **Teks & Musik** — edit 2 baris teks (live ke preview HP), info musik tema;
  4. **Buat Project** — nama draft, opsi musik, opsi "tutup CapCut otomatis", hasil QA + path cover/meta.
- Jalankan: `python -m creator_lab ui` (default http://127.0.0.1:8765, browser auto-open) atau
  `python -m creator_lab ui --port 8765 --no-open`.
- Diuji via API: `/api/state` 8 tema · `/api/plan` → 4 slot (slot_05, slot_07, slot_01, slot_06) ·
  `/api/build` → draft **CREATOR LAB DEMO Minimal Aesthetic** QA OK (tracks 7, seg 12, audios 4, anims 4), CapCut
  ditutup otomatis oleh backend. Override teks `line1/line2` ikut ke teks video & cover.
- Screenshot UI (1440×900, dari aplikasi berjalan):

  ![UI langkah 1 — Pilih tema](docs/screenshots/ui-1-tema.png)

| Langkah 2 — Footage | Langkah 3 — Teks & Musik | Langkah 4 — Buat Project |
|---|---|---|
| ![](docs/screenshots/ui-2-footage.png) | ![](docs/screenshots/ui-3-teks-musik.png) | ![](docs/screenshots/ui-4-buat-project.png) |
- **Presets** — galeri 9 resep editing lengkap (termasuk **Neon Glitch** — gaya glitch neon: Bungee + XanhMono, transisi Atomic Charge/Rave Rays/Digital Tear/Zoom Strike/Clockwipe Warp, filter Mono Glitch 45%, efek Pale Static, animasi Pixel Crash/Signal Tear → RGB Text Shrink/Neon Spin Out, SFX glitch/boom/riser, musik Cinematic Piano, 8 cut cepat 2,2 dtk) (font, transisi, filter, efek, animasi teks, SFX, musik, slot) +
  tombol "Pakai preset ini di Studio" (`GET /api/presets`).
- **Library** — tab Footage (49 file bank lokal + thumbnail), Musik (5 track + BPM/durasi + pemutar),
  Aset CapCut (335 item `katalog_live`, filter kategori + cari) (`GET /api/library`, `/api/thumb`, `/api/music`).
- **Gaya editing (override penuh)** — langkah 3: pilih Transisi (45), Filter (43) + intensitas, Efek video (53),
  Font judul & baris 2 (42), Animasi teks masuk/keluar (27+27) — semua dari pool hasil panen CapCut Pro
  (`GET /api/style`); tombol **Acak gaya — aset CapCut Pro** memilih acak dari seluruh pool; SFX bisa
  dimatikan; chip ide teks dari contoh tema. Override diteruskan ke `/api/build` → `build_from_plan(style=…)`.
  Screenshot: `docs/screenshots/ui-9-gaya-edit.png`.
- **Override auto-pick** (langkah 2): tiap slot menampilkan kandidat alternatif top-5 + skor → tombol
  "Pakai ini"; tombol 🔒 untuk mengunci slot dari "Acak ulang (seed+1)". Plan JSON kini memuat `alternatif[]`
  per slot (`assign(alt_n=5)`).
- **Pilih musik** (langkah 3): default tema atau lagu lain dari Library → `music_file` diteruskan ke
  `/api/build` → `build_from_plan(music_file=…)`.
- **Preview** (langkah 4): storyboard thumbnail per slot (bisa diputar) + **Render pratinjau MP4** via ffmpeg
  (1080×1920, judul 2 baris, musik, tanpa transisi/filter/efek CapCut — perkiraan) →
  `output/previews/preview_<tema>.mp4`, diputar inline (`POST /api/preview`, `GET /api/preview-video/<f>`).

| Presets | Library (Footage) | Override auto-pick | Preview MP4 |
|---|---|---|---|
| ![](docs/screenshots/ui-5-presets.png) | ![](docs/screenshots/ui-6-library-footage.png) | ![](docs/screenshots/ui-7-override-auto-pick.png) | ![](docs/screenshots/ui-8-preview.png) |

## Database aset CapCut (7.059 aset)

- Sumber: `skill-pack/capcut-pro-editor/assets/capcut-aset-database/aset.db` (SQLite; juga `aset.csv`,
  `aset.json`) — gabungan katalog `pycapcut-0.0.4` (Jianying/CN, 4.933 baris) dan `vectcutapi-capcut`
  (CapCut internasional, 1.792 baris bernama Inggris: transisi `Fade In/Black Fade/White Flash/Dissolve`,
  efek `Black Flash/Leak/VHS/Grain`, font `Caveat-Regular/Pacifico-Regular/PlayfairDisplay-Bold`,
  animasi `Fade In/Pop Up/Random Typewriter`, dll.).
- Akses cepat: `python tools/aset.py stats`, `python tools/aset.py search transisi --sumber vectcutapi-capcut`,
  `python tools/aset.py search font -q caveat`, `python tools/aset.py params "Black Flash" --kategori efek_video`.
- Modul: `factory/aset_db.py` (`search`, `stats`, `params`, `mark_tested`). Kolom `status_uji`:
  30 aset pyCapCut sudah ditandai `jalan` (teruji di CapCut 10.1); aset lain `belum_diuji` — tandai lewat
  `python tools/aset.py mark "transisi:叠化" --status jalan` setelah dicek di CapCut.
- Catatan: ID `vectcutapi-capcut` bisa berbeda dari `pycapcut-0.0.4` untuk nama sama; `style_swap` saat ini
  memakai enum pyCapCut, jadi aset VectCutAPI dipakai dulu sebagai referensi desain / kandidat yang perlu diuji.

### Panen katalog live CapCut Pro via UI — Fase 2 (font) & Fase 3 (ID + parameter) — 28 Des 2026

Tabel `katalog_live` di `aset.db` (kolom: `kategori, nama, pro, urutan, sumber, catatan, diambil_at,
resource_id, effect_id, nama_file, params, status_uji, diuji_at, durasi_detik`) + baris padanan di
`aset` (sumber `capcut_ui_live`) — total **7.059 aset** (387 `jalan`, termasuk 334 hasil panen live).

| Kategori | Item | resource_id lengkap | Cara panen |
|---|---:|---:|---|
| font | 29 (28 ber-ID + System default) | 28 | panel Text → dropdown Font → popup 546×640 (search + Enter) |
| transisi | 45 | 45 | panel Transitions → Trending, 3 layar (scroll wheel −4 di (400,320)) |
| filter | 43 | 43 | panel Filters → Featured, 3 layar (value 1.0) |
| efek_video | 53 | 53 | panel Effects → Video effects → Trending, 4 layar (adjust_params speed/intensity/size/filter/background_animation) |
| animasi_teks_masuk | 27 | 27 | panel kanan Text → Animation → tab In (7 kol × 4 baris, klik kartu = langsung ter-apply, tanpa +) |
| animasi_teks_keluar | 27 | 27 | idem tab Out |
| animasi_teks_loop | 27 | 27 | idem tab Loop |
| efek_suara (SFX) | 84 (74 ≤15 dtk + 10 panjang) | 84 | Audio → Sounds effects → search keyword → klik baris → klik + di kanan baris |

Semua animasi teks default durasi 0.5 dtk (`duration` 500.000 µs), tersimpan di
`materials.material_animations[].animations[]` (type `in`/`out`/`loop`). Skrip: `harvest_textanim.py`. Untuk
memilih text clip di lab yang penuh track: klik teks di preview canvas (bukan timeline); tab Animation di
(1391,57); segmented In/Out/Loop di y=118 (x 1415/1605/1800); pusat kolom x = 1357,1431,1506,1578,1652,1728,1802;
pusat baris y = 252,340,427,512. Kartu "None" (kol0,baris0) = hapus animasi → dilewati.
- **SFX** (`harvest_sfx.py`): tab Audio → pilih "Sounds effe…" (sidebar) → search box (360,105) → keyword →
  Enter → hasil berupa **daftar baris** (bukan grid), baris ke-i center ≈ y 148+59·i → klik baris →
  tombol + teal muncul di kanan baris (x 540..672, dideteksi `find_plus_right`) → klik + → material audio
  `type:"sound"` masuk `materials.audios`. ID SFX ada di `effect_id` (`resource_id` kosong!), durasi
  `duration` (µs), `copyright_limit_type:"none"`, folder cache `User Data/Cache/music/<hash>.mp3`.
  Keyword dipakai: whoosh, click, camera shutter, ding, pop, riser, impact, glitch, sparkle, typing, bell,
  boom, transition, notification, paper (6 hasil teratas per keyword). 10 item berdurasi >15 dtk (musik/loop
  yang ikut muncul di pencarian SFX) ditandai di `catatan`.

- Draft uji: `tools/build_lab_draft.py` → draft **TEMPLA LAB** (3 klip video 4 dtk + 1 teks) di Projects.
- Skrip panen: `tools/harvest/` — `capcut_live.py` (window/klik/JSON), `win_clip.py` (clipboard),
  `harvest_common.py` (deteksi tombol + teal #00C1CD via color blob), `harvest_fonts.py`,
  `harvest_transitions.py`, `harvest_filters.py`, `harvest_effects.py`.
  Contoh: `python tools/harvest/harvest_transitions.py 2,1 3,1` (col,row) atau tanpa argumen = grid penuh.
- Alur apply via UI: klik kartu → tombol **+** (lingkaran teal) muncul di pojok kanan-bawah kartu → klik **+**
  (posisi dideteksi otomatis oleh `find_plus_near`) → CapCut menulis material baru ke `draft_content.json`
  (autosave instan) → skrip membaca JSON & menyimpan resource_id/effect_id/params ke `katalog_live` +
  `aset` (status_uji `jalan`). Scroll daftar: wheel −4 notch di (400,320) ≈ 1 layar (3 baris baru);
  baris ke-4 yang terpotong tidak bisa diklik tombol +-nya. Nama kembar (Color Galaxy, Latte Flash)
  ternyata resource_id sama → tidak dobel.
- Grid panel (kalibrasi 28 Des, editor maximized 1920×1032): 5 kolom × 3 baris penuh (+ baris 4 terpotong).
  Transitions: left=133+105·(c−1), top=148+117·(r−1), center +44/+40, tombol + +74/+67.
  Filters/Effects: left=142+103·(c−1), top=151+116·(r−1), center +40/+40, tombol + +72/+69.
  Tab panel (y≈52): Media 37 · Audio 82 · Text 132 · Stickers 183 · Effects 232 · Transitions 283 ·
  Captions 338 · Filters 389 · Adjustment 444 · Templates 505 · AI avatar 558.
- Catatan: dialog "Create duplicate frames for transition" muncul tiap apply transisi di lab → klik OK
  (rel 0.834/0.858). Filter menumpuk jadi track filter baru tiap apply; efek video masuk
  `materials.video_effects`; transisi mengganti transisi di junction playhead (id transisi sama).
- Nama tampilan layar ≠ nama asli (nama asli tersimpan di kolom `nama_file`): Rumelt→Rumble,
  UGLY SVELTER→ZY Elegant, Italiana→Italianno, Luccette→Lucette-Regular, GOLANG GOTHIC→กาหลง,
  Stilu-ScBd→Stilu-Bd, Rubik→Rubik-Bold.
- Belum: animasi teks, SFX/efek suara, teks template, item hasil scroll lanjutan, font non-Latin.

### Hasil uji aset VectCutAPI di CapCut 10.1.0.4336 (27 Des 2026)

Draft uji dibuat dengan `tools/build_vectcut_tests.py` (transisi/font/efek/filter), dibuka di CapCut, preview dicek per item, lalu dibersihkan lagi. Bukti: `evidence/14_vectcut_transitions.jpg`, `15_vectcut_fonts.jpg`, `16_vectcut_effects.jpg`, `17_vectcut_filters.jpg`.

| Kategori | Diuji | Jalan (status_uji) | Gagal | Catatan |
|---|---:|---:|---:|---|
| Transisi | 8 | **8** — Black Fade, White Flash, Dissolve, Light Beam, Woosh, Shake 3, Vintage Screening, Color Glitch | 0 | semua tampil di preview |
| Font | 10 | **9** — Pacifico, Playfair Display Bold, Inter Black, Bungee, DMSans BoldItalic, Poppins Bold, Anson, Coiny, BlackMango | 1 — Caveat Regular (fallback) | CapCut meng-cache font ke `Cache/effect/...ttf` |
| Efek video | 8 | **6** — Grain, B&W VHS, Film Frame, Gold Sparkles, Leak 1, Light leak | 0 | Color Glitch & Mini Zoom belum jelas di latar uji → tetap `belum_diuji` |
| Filter | 8 | 0 | **8** — 1980, VHS III, 低保真, 富士CC II, 冷蓝, 奶油, 小镇, 仲夏绿光 | tidak ada perubahan warna; sanity check filter pyCapCut 冷蓝 jalan → ID filter VectCutAPI tidak resolve |

- Hasil sudah ditulis ke `aset.db` (kolom `status_uji` + `catatan`): VectCutAPI kini 23 `jalan`, 9 `gagal`, 1.736 `belum_diuji`.
- Pakai `python tools/aset.py search <kategori> --sumber vectcutapi-capcut --status jalan` untuk daftar yang terverifikasi.

### Akses musik & aset library CapCut — batas & cara

- **Musik library CapCut**: tidak ada API/katalog publik; CapCut tidak menyimpan file lagu lokal (folder
  `User Data/Cache/music` kosong — lagu di-stream/di-fetch app saat dipakai). pyCapCut tidak bisa
  mencari/mengunduh lagu library. Satu-satunya jalan: **UI CapCut** (tab Audio → cari → add ke timeline,
  manual atau otomasi klik) — aku bisa bantu bacakan hasil pencarian (judul/artis/durasi), kamu yang
  mendengarkan & memilih. Setelah track ditambahkan lewat UI, CapCut menulis material audionya (termasuk
  `music_id`/metadata) ke `draft_content.json` — ID itu bisa "dipanen" jadi katalog & dipakai ulang di draft
  lain lewat patch JSON (belum diuji untuk music_id; app tetap perlu online untuk fetch audionya).
- **Aset CapCut (transisi, efek, font, filter, animasi, efek suara, karakter, mask)**: 6.725 aset sudah
  terkatalog di `aset.db` (enum pyCapCut + daftar VectCutAPI). Cara pakai: tulis `resource_id`/`effect_id`
  (atau nama enum pyCapCut) di draft JSON → CapCut app mengunduh & meng-cache sendiri saat draft dibuka
  (`User Data/Cache/effect/...`). Status verifikasi ada di kolom `status_uji` (jangan pakai filter VectCutAPI).
- **Belum terkatalog**: stiker, template teks, template, efek baru, musik. CapCut tidak menyediakan API
  publik untuk kategori ini; bisa "dipanen" bertahap lewat UI: tambahkan 1 item ke draft uji lewat app →
  baca material/ID barunya di `draft_content.json` → catat di `aset.db` lalu uji tampil di preview.

## Katalog aset & varian style (memperbanyak variasi)

- [`ASSET_CATALOG.md`](ASSET_CATALOG.md) — katalog non-VIP lengkap: 412 nama pilihan dalam pool bertema
  (transisi, filter, efek video, animasi video/teks, audio, font) + **19 style pack** untuk 9 pola.
  Digenerate & divalidasi otomatis oleh `python tools/build_catalog.py` (semua nama wajib ada di
  `pycapcut.metadata` dan `is_vip == False`; data mesin di `factory/asset_catalog.json`).
- [`factory/style_catalog.py`](factory/style_catalog.py) — sumber kurasi pool + style pack + daftar
  aset yang sudah terverifikasi di CapCut 10.1.
- **Varian visual otomatis** — `tools/make_variant.py` menyalin draft dasar lalu menukar transisi,
  filter (nama + intensitas), animasi teks (in/out/loop) dan animasi video (in/out) sesuai style pack;
  timeline, media, teks, dan durasi tidak berubah:

```powershell
python tools/make_variant.py --list
python tools/make_variant.py --base "ND-A Daily Vlog (demo)" --pack nd_daily_vlog:retro-film
python tools/make_variant.py --base "D-A JJ Loop (demo)" --pack d_jj_loop:glitch-rave --seed 7 --name "D-A JJ Loop (glitch)"
```

  Contoh yang sudah dibuat: `ND-A Daily Vlog (retro)` (pack `retro-film`: transisi 旧胶片/回忆/眩光叠化/叠化,
  filter 复古2 30%, teks typewriter) — muncul di Projects setelah CapCut kembali ke Home / di-restart.
  Aset di luar daftar terverifikasi tetap non-VIP di katalog, tapi cek sekali di CapCut sebelum dipakai massal.

## Struktur

```text
Capcut Creator/
  jabaran-detail-editing.md      panduan gaya domestik vs non-domestik
  factory/
    config.py                    path & konstanta (font, ukuran kanvas 1080x1920@30)
    media.py                     placeholder generator, resolusi assets_bank, cover 1080x1920
    kit.py                       helper pyCapCut: clip/keyframe/transisi/teks/animasi/filter track
    patterns.py                  9 pola timeline + metadata upload (judul, caption, hashtag, checklist)
    export.py                    bundle per draft + manifest + zip
    build.py                     CLI
  assets_bank/                   footage asli per tema: <tema>/slot_00.mp4, slot_01.jpg, ...
    _placeholders/               placeholder PNG (cache otomatis)
  dist/
    20261227-demo/               bundle siap upload (cover.jpg, README.md, metadata.json, draft_*.json)
    20261227-demo.zip
  tools/rclone/                  rclone.exe (lihat catatan Google Drive di bawah)
  evidence/                      screenshot verifikasi di CapCut 10.1
```

## Pakai footage asli

1. Buat folder `assets_bank/<tema>/`, mis. `assets_bank/nd_daily_vlog_city/`.
2. Taruh file `slot_00.mp4`, `slot_01.jpg`, ... sesuai urutan slot (lihat `specs` di `factory/patterns.py`).
   Video harus minimal sepanjang slot; gambar bebas (CapCut memberi durasi 3 jam).
3. Jalankan ulang `python factory/build.py --pattern nd_daily_vlog`.
4. Cover bundle otomatis memakai frame slot pertama.

Tema yang dipakai: `nd_daily_vlog_city`, `nd_weekend_newyork`, `nd_coming_soon`, `nd_birthday_pastel`,
`nd_recap`, `d_jj_foto`, `d_quotes_galau`, `d_birthday_cute`, `d_jj_motor`.

## Google Drive

- Upload batch `20261227-demo` dilakukan lewat browser (akun `fatamuttaqinn@gmail.com`, folder
  `My Drive/CapCut Creator/20261227-demo`).
- `tools/rclone/rclone.exe` (v1.76.1) sudah disiapkan untuk upload berikutnya lewat CLI, tapi login
  OAuth dengan client bawaan rclone ditolak Google (`Error 403: rate_limit_exceeded` — batas login
  aplikasi rclone). Supaya rclone bisa dipakai rutin, buat OAuth Client ID sendiri di Google Cloud
  Console (Drive API aktif) lalu:
  `tools\rclone\rclone.exe config` → New remote `gdrive` → type `drive` → isi client_id & client_secret.
- Sementara belum ada rclone, upload manual: buka Drive → folder tujuan → Upload file →
  ambil isi `dist/<batch>/` (atau zip-nya).

## Musik — bagaimana caranya

pyCapCut **tidak bisa** mengambil musik dari library CapCut (bukan file lokal; CapCut menyimpan
resource musiknya sendiri dan mengecek copyright saat upload). Jadi draft hasil generate selalu
**tanpa audio** dan musik dipasang manual — ini juga jalur aman untuk template monetisasi:

1. Buka draft di CapCut Desktop → tab **Audio** → cari di library CapCut.
2. Untuk pasar non-domestik: aktifkan filter **Commercial** (bukan Sounds biasa), cari sesuai brief
   pola, dengarkan 5 detik pertama (hook), lalu add ke timeline.
3. Potong mulai hook, pasang fade in/out di panel audio, volume 80–100% (bila suara asli klip
   dipertahankan: klip 10–20%, musik 80–90%).
4. Saat upload template, pastikan **copyright verification passed**; bila gagal, ganti track (jangan
   diakali dengan speed 1,1/0,9).

Brief musik per pola (detail di `jabaran-detail-editing.md`):

| Pola | Keyword pencarian | Karakter / BPM | Edit |
|---|---|---|---|
| ND-A Daily Vlog | cinematic piano, daily vlog, music box | instrumental/piano, 70–95 | potong hook, fade in 0,3–0,5 dtk, fade out 0,8–1,5 dtk di penutup (19,6–21 dtk) |
| ND-B Weekend Story | travel acoustic, indie pop, cinematic | travel/piano/indie pop, 90–115 | fade out 1,2 dtk (22,8–24 dtk); opsional SFX shutter di slot detail |
| ND-C Coming Soon | trailer, cinematic intro, epic | trailer riser + hit | drop di "READY?" (1,6 dtk) / "COMING SOON" (13,15 dtk), stop tegas di 20 dtk |
| ND-D / D-C Birthday | birthday music box, piano birthday, acoustic | lembut/pastel | fade out 1,5 dtk di penutup |
| ND-E Recap | nostalgic pop, january recap, soft pop | pop Inggris ringan/instrumental | fade out di 22,5–24 dtk |
| D-A JJ Loop | DJ remix, breakbeat, phonk (tren lokal) | 120–160, menghentak | potong drop 7–15 dtk, tanpa fade, loop; cek copyright |
| D-B Quotes | lagu galau, piano sedih | emosional | fade in 0,5 dtk, fade out 1,5 dtk; opsional SFX hujan 15–25% |
| D-D JJ Motor | phonk, DJ motor, breakbeat | 120–160 | drop di bagian JJ (8–12 dtk), fade out di penutup |

Catatan: kalau butuh **musik preview** saja (untuk cek feel sebelum upload), track royalty-free lokal
bisa dimasukkan lewat `AudioSegment` pyCapCut — tapi untuk template yang diupload tetap gunakan
library commercial CapCut.

### Musik dari luar CapCut — yang bisa agent lakukan

- **Bisa**: cari & unduh lagu royalty-free dari luar (Mixkit, Pixabay Music, Free Music Archive, dll),
  analisis tempo/BPM & loudness per detik, pilih potongan hook, potong + fade sesuai pola, lalu masukkan
  ke draft lewat `AudioSegment` pyCapCut untuk preview / ekspor MP4. Contoh: `assets_bank/_music/`
  berisi `mixkit_the_journey_79.mp3` (Mixkit Free License — dipakai di `ND-A Daily Vlog (BEST)`) dan
  `mixkit_a_new_life_543.mp3` (backup).
- **Batasan**: track eksternal hanya untuk preview/ekspor video promo di luar CapCut (TikTok/IG/YouTube,
  ikuti lisensi — Mixkit Free License: boleh komersial, tanpa atribusi). Untuk **upload template di
  CapCut** tetap wajib pilih musik dari library **Commercial** CapCut (copyright verification);
  pyCapCut tidak bisa mengakses library musik CapCut, jadi pemilihan track CapCut tetap manual di editor.

## Yang masih manual di CapCut (tidak bisa diotomasi pyCapCut)

- Pilih musik dari library commercial CapCut + pasang di track audio, atur fade in/out sesuai catatan
  pola; pastikan copyright verification passed saat posting. (Draft demo belum berisi audio.)
- Cek ketersediaan font & elemen Pro; sesuaikan grading/cover; ganti placeholder dengan footage asli.
- Upload sebagai template: judul kata kunci, caption, hashtag, monetisasi ON di Creator Center.
  Catatan: CapCut Desktop 10.1 punya fitur **Post as template** (terlihat di string aplikasinya; termasuk
  dukungan template berbayar & business template), tapi bukan API — tetap lewat UI/app. Beberapa konten
  (lip sync, AI effects/removal/expansion/remix, Magic cutout, adapted lyrics) hanya bisa dipost dari
  mobile. Entry point "Post as template" belum terlihat di menu utama desktop (Home, Templates, Menu,
  Share, klik kanan project) saat dicek 27 Des 2026 — kemungkinan lewat alur/akun kreator tertentu.
  Alternatif termudah: posting lewat aplikasi CapCut mobile / alur Creator Center.
- Catat performa ekspor per template (misi Buddy/Partner).
