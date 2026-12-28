# Spesifikasi Teknis — Auto-Pick (Level 1 + Level 2)

Pendamping `PRD-Creator-Lab.md`. Fokus: bagaimana sistem memilih footage/foto/musik secara otomatis,
dengan skor yang bisa dijelaskan & di-override.

## 1. Prinsip

1. **Funnel**: murah dulu (metadata → L1 → L2 hanya untuk kandidat lolos) → hemat waktu.
2. **Explainable**: tiap slot menyimpan alasan (skor + tag).
3. **Fallback**: L2 opsional; tanpa model L2 app tetap jalan (mode Cepat).
4. **Offline & deterministik**: hash-seeded; “acak ulang” reproducible dengan seed.
5. **Tema = data**: semua aturan pemilihan per tema ada di JSON (mudah tambah tema tanpa kode).

## 2. Struktur data

### 2.1 `AssetAnalysis` (satu file bahan)
```json
{
  "id": "slot_03", "path": "…/IMG_2041.MP4", "type": "video",        // video | photo | audio
  "hash": "ab12…", "width": 1080, "height": 1920, "fps": 30, "duration": 8.4,
  "captured_at": "2026-12-20T17:42:10",                                  // EXIF/mtime (opsional)
  "tech": { "sharpness": 0.82, "exposure": 0.74, "colorfulness": 0.66,
            "motion": 0.55, "warmth": 0.78, "darkness": 0.22 },          // 0..1
  "tech_score": 81.5,                                                    // 0..100
  "l2": { "model": "siglip-base-onnx", "theme_fit": 0.81,               // cosine 0..1
          "tags": [["sunset", 0.94], ["beach", 0.88], ["sky", 0.71]],
          "embedding": [0.013, -0.041, "…"] },                          // float32[], cached
  "rejected": null,                                                      // atau alasan hard-filter
  "best_window": { "start": 1.2, "end": 5.2, "score": 79.0 },           // video saja
  "frames": [ {"t": 1.2, "sharp": 0.8, "luma": 0.6}, "…" ]
}
```

### 2.2 `ThemeSpec` (kartu tema, JSON)
```json
{
  "id": "travel_dump", "name": "Travel Dump", "duration_beats": 32, "bar": 4,
  "slots": [
    { "role": "grid_tile", "count": 14, "tile": true },
    { "role": "band", "count": 1 },
    { "role": "fullscreen", "count": 20, "rhythm": [[2,2],[2,2],[2,1,1],[2,1,1],[2,1,1],[2,2],[1,1,2],[2,2]] }
  ],
  "media": { "accept": ["photo","video"], "min_total": 21, "prefer": "photo" },
  "l2_prompts": {
    "positive": ["a travel photo of nature", "sunset beach", "city trip", "mountain landscape"],
    "negative": ["screenshot of text", "meme", "document", "blurry"]
  },
  "music": { "bpm_range": [100, 130], "energy": "bright_upbeat", "default_bpm": 109 },
  "ordering": "energy_arc",             // chronology | energy_arc | warm_to_cool | given
  "style": { "transitions": ["Woosh"], "effects": ["Film_Frame","Light_leak"], "filter": ["温柔", 15],
             "fonts": ["Montserrat", "Pacifico"] },
  "text": { "title": "TRAVEL DUMP", "fields": ["title","subtitle","credit"] },
  "cover": { "role": "band", "title_font": "Montserrat" }
}
```
`ordering` menentukan cara mengurutkan hasil pilihan: `chronology` (EXIF/waktu), `energy_arc`
(tenang → puncak → tenang, dari skor `motion+colorfulness`), `warm_to_cool` (hue).

## 3. Pipeline

```
Import → Ingest(ffprobe, thumb) → L1 hard-filter → L1 metrics/tech_score
      → (opsional) L2 embed + theme_fit + tags → dedupe/variety
      → assignment slot(role) → ordering → beat mapping → build draft + cover → QA
```

### 3.1 Ingest
- ffprobe: durasi, resolusi, fps, rotasi; ekstrak frame sampel:
  foto → 1 frame (downscale 336px sisi pendek); video → 1 frame tiap 0,5–1 dtk (maks 12 sampel).
- Cache di `%LOCALAPPDATA%/Creator Lab for CapCut/cache/<hash>.json` (hash = sha1 isi file 1MB pertama + ukuran).

### 3.2 L1 metrics (semua 0..1 setelah normalisasi)
| Metrik | Cara hitung | Catatan |
|---|---|---|
| sharpness | varians Laplacian (grey) dinormalisasi persentil dataset | frame buram < 0.20 → tolak utk cover |
| exposure | deviasi mean-luma dari 0.45–0.55; clip highlight/shadow dihukum | frame terlalu gelap < 0.15 → tolak |
| colorfulness | Hasler–Süsstrunk (std RG, YB + mean) | |
| warmth | proporsi piksel hue 0–50° & 330–360° berbobot saturasi | sinyal “sunset/golden” |
| darkness | 1 − mean-luma | sinyal “malam” |
| motion | mean abs diff antar sampel video | dipakai energy_arc & pilih segmen |
| faces | (opsional) Haar/MediaPipe jumlah & ukuran wajah | role-fit hero/cover |

`tech_score = 100 × (0.38·sharpness + 0.27·exposure + 0.20·colorfulness + 0.15·warmth_alignment)`
— `warmth_alignment` disesuaikan `theme.mood` (mis. tema sunset menghargai warmth tinggi; tema
minimal aesthetic menghargai soft/low-contrast).

### 3.3 Hard filter (reject → `rejected` berisi alasan)
- File rusak / tidak bisa didecode; resolusi < 720×1280 (kecuali tidak ada pilihan → warning).
- Durasi video < 1 dtk; foto < 200 KB dan blur (sharpness < 0.12).
- Video hampir statis & gelap total (luma < 0.08) → tolak kecuali tema butuh.
- Duplikat: hash sama (persis) → ambil satu.

### 3.4 L2 semantic (opsional)
- Model: **SigLIP-base atau CLIP ViT-B/32 ONNX** (quantized, ±150–300 MB, CPU 0,05–0,3 dtk/gambar;
  1 embedding per gambar; video = rata-rata 2–3 frame terbaik).
- `theme_fit = max_{p ∈ positive} cosine(emb, text_emb(p)) − 0.5 × max_{n ∈ negative} cosine(emb, text_emb(n))`
  dinormalisasi ke 0..1 (clip 0–1).
- `tags` = top-5 label dari daftar konsep standar (sunset, beach, mountain, city night, coffee,
  food, person, selfie, car, pet, indoor, forest, snow, sky, water, …) dengan probabilitas.
- Model & prompt text di-cache; ganti model cukup ganti `l2.model`.

### 3.5 Skor akhir
```
final_score = 100 × ( w_theme·theme_fit + w_tech·(tech_score/100) + w_div·diversity_gain + w_role·role_fit )
default: w_theme 0.40, w_tech 0.35, w_div 0.15, w_role 0.10   (mode L1: w_theme=0, w_tech=0.6, w_div=0.25, w_role=0.15)
```
- `role_fit`: hero/cover = bonus ada subjek/wajah + motion sedang + sharpness tinggi; grid_tile =
  square-crop aman (subjek tidak di tepi); montage/fullscreen = netral.
- `diversity_gain`: 1 − max cosine/HistSim ke aset yang sudah terpilih sebelumnya (penalti mirip).
- Ambang: bila kandidat < kebutuhan slot → longgarkan hard-filter bertahap (resolusi → blur) dan
  tandai `warning: "slot X memakai kandidat di bawah standar"`.

### 3.6 Assignment & urutan
1. Kebutuhan diambil dari `ThemeSpec.slots` (flat list role × count).
2. **Hero/cover/band duluan** (paling ketat). Lalu grid_tile (variasi hue maksimal via Farthest-Point
   Sampling di ruang warna/embedding). Lalu fullscreen/montage.
3. Greedy: urutkan kandidat `final_score` desc; ambil terbaik yang lolos syarat role & belum mirip
   aset terpilih (penalti diversity diterapkan saat memilih).
4. Urutan akhir sesuai `ordering`:
   - `chronology`: sort `captured_at` (tanpa tanggal → urutan nama file natural sort).
   - `energy_arc`: normalisasi skor `motion + colorfulness + warm` → urut naik lalu sisa turun.
   - `warm_to_cool`: sort hue dominan.
5. Untuk video: pilih `best_window` — jendela sepanjang durasi slot (dibulatkan ke frame) yang
   memaksimalkan Σ sharp/exposure/motion dari frame sampel; default crop tengah 9:16 (smart crop = v0.3).

### 3.7 Musik → beat grid
- Input: mp3/wav user (atau tanpa musik → pakai `default_bpm` tema).
- BPM & beat: coba `.beat` CapCut bila ada; kalau tidak → onset autocorrelation (seperti
  `music_analyze.py`); detect downbeat (aksen energi tiap 4 beat).
- Pemetaan: slot `N beat` → durasi = N × (60/BPM); mulai clip 1 di downbeat pertama setelah offset
  (buang intro / hening awal); `duration_beats` tema = total beat project.
- Multi-file musik: skor = 40% kecocokan BPM (`bpm_range`), 35% kecocokan bentuk energi
  (`energy` vs kurva RMS/detik: rising/bright/soft), 25% durasi cukup.

### 3.8 Menuju draft CapCut (integrasi yang sudah ada)
- Builder memakai modul yang sudah terbukti: `factory/kit.py` (`add_clip`/`add_text`), pola
  patch VectCut (transisi/efek/font), `qsec`/`qkf` kuantisasi frame, `draft_cover.jpg` + output cover,
  `factory-qa.py` (validasi draft), aturan watermark/cover.
- Output: folder `<draft_name>` di `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\`;
  cek proses CapCut (harus tertutup; tawarkan close otomatis); setelah buka, Auto sync ☁ meng-upload.

## 4. Cache & performa
- Cache analisis per-file hash; manifest project `creator_lab_history.json`.
- Target: L1 untuk 60 file ≤ 30 dtk (paralel thread pool); L2 ≤ 60 dtk utk 60 kandidat (CPU 4 core).
- Model L2 di `%LOCALAPPDATA%/Creator Lab for CapCut/models/`; opsional diunduh saat user pertama aktifkan “Mode Cerdas”.

## 5. Struktur folder yang diusulkan

```
Creator Lab for CapCut/
  app/            FastAPI + static UI (dari ui-design/index.html)  atau Tauri shell
  core/
    ingest.py     ffprobe/frame extraction/cache
    l1.py         metrik teknis & hard filter
    l2.py         ONNX CLIP/SigLIP + prompt themes
    scoring.py    final_score, weights
    assign.py     assignment role + ordering + best_window
    music.py      bpm/beat/downbeat/energy → beat grid (adaptasi music_analyze.py)
  builder/
    draft.py      orkestrasi tulis draft (adaptasi factory/kit + pola builder kita)
    cover.py      PIL cover generator
  themes/         8 JSON ThemeSpec + prompts
  assets/         font OFL, contoh footage Pexels, musik royalty-free
  tests/          fixture foto/video contoh + skenario acceptance
```

## 6. Acceptance criteria (contoh uji)

- **AC-1 Travel Dump**: fixture 40 file (10 makanan, 10 selfie indoor, 10 sunset pantai, 10 screenshot):
  mode Cerdas memilih ≥ 8 dari 10 sunset pantai untuk slot utama, 0 screenshot terpilih, cover = foto
  pantai; mode Cepat hanya L1 → memilih berdasarkan warmth/sharpness (boleh bercampur).
- **AC-2 Daily Vlog**: 9 klip tanpa EXIF → urutan natural sort; dengan EXIF → urut jam, caption jam otomatis.
- **AC-3 Musik**: upload 2 mp3 (BPM 80 vs 125) pada tema Minimal Aesthetic (target 110–130) → terpilih
  125; beat grid dipakai; durasi draft = `duration_beats × 60/BPM` ± 1 frame.
- **AC-4 Robustness**: CapCut berjalan saat klik Buat → app minta tutup → setelah tutup draft tertulis;
  draft lolos QA (tidak ada overlap/keyframe error), cover ada, sinkron ☁.
- **AC-5 Determinisme**: “acak ulang” dengan seed sama → urutan sama; seed beda → variasi berbeda
  tanpa melanggar filter.

## 7. Tahapan implementasi (estimasi kasar)

| Tahap | Isi | Output |
|---|---|---|
| **T1** | Struktur data + ingest + L1 + scoring + assign L1 + fixture test | CLI: `creator_lab plan --theme travel_dump --dir …` → JSON rencana pilihan |
| **T2** | Integrasi builder: render draft nyata dari rencana + cover + QA | 1 tema end-to-end di CapCut |
| **T3** | UI local web (mockup → fungsional) 4 langkah + preview + alasan pilihan | MVP 8 tema mode Cepat |
| **T4** | L2 ONNX + prompt tema + dedupe embedding + cache | Mode Cerdas + panel “kenapa dipilih” |
| **T5** | Musik multi-file + drag override + riwayat + pengaturan | v0.1 lengkap |
| **T6** | Packaging installer (.exe) + lisensi/trial + dokumentasi | Siap distribusi beta |
