# CapCut Desktop Editing Skills — Index 55 Skill Teknik (27 Des 2026)

Sumber: `capcut-en.zip` (55 folder skill, masing-masing `SKILL.md` + aset SVG/PNG), dipasang ke
`~/.config/opencode/skills/capcut-*` dan disalin ke `skill-pack/capcut-skills/` (sumber utama di repo).
Semua `category: video`, target **CapCut Desktop** (Windows/macOS). Panggil skill lewat id `capcut-*`
saat butuh langkah detailnya; index ini untuk memilih skill yang tepat dengan cepat.

## Peta skill per kebutuhan

### Editing & ritme (timeline, beat, speed)
| Skill | Inti |
|---|---|
| `capcut-beat-marker-montage` | Auto beats + marker M; rumus frame/beat = fps × 60 ÷ BPM; snapping clip ke marker; geser frame internal via trim. |
| `capcut-beat-speed-ramp` | Speed > Curve > Custom (0.5×–2×), lock marker beat, geser clip agar frame target pas ke marker. |
| `capcut-magnetic-timeline` | Main track magnet, Auto linkage, Auto snapping, lock track; hapus segmen tanpa menggeser track terkunci; Group. |
| `capcut-split-edits` | J-cut / L-cut: Extract audio, matikan magnet/linkage, geser trim handle saja. |
| `capcut-optical-flow-slow-motion` | 0.25× + Smooth slow-mo Optical flow vs Frame blending; batas fps sumber (0.5× untuk 60→30). |
| `capcut-seamless-video-loop` | Split tengah, tukar A/B, overlap 0.5 dtk + fade opacity; atau append Reverse. |
| `capcut-loop-music-bed` | Loop 8 bar = bars × beats × 60 ÷ BPM; crossfade 2–3 frame di downbeat. |
| `capcut-sync-external-audio` | Sync video & audio (waveform) + koreksi drift bertahap di jeda; mute audio kamera. |

### Transisi & gerakan kamera (keyframe)
| Skill | Inti |
|---|---|
| `capcut-whip-pan-transition` | Whip pan: Scale 120%, X keyframe A (−6,−3,−1 → 0,−35,−175), B (+175,+35,0 di 0,2,5) + directional blur 4 frame di cut. |
| `capcut-zoom-match-transition` | Zoom match: A Scale 100→108→140% (frame −7,−4,−1), still 50% opacity sebagai referensi, B 110→133→138%. |
| `capcut-foreground-mask-wipe` | Wipe pakai Mask > Horizontal di clip overlap; keyframe mask Position; feather di area occluding. |
| `capcut-impact-shake` | Camera shake: Scale 106%, Position keyframe (0,0)→(8,24)→(−5,−15)→(3,8)→(−2,−4)→(0,0) dalam 8 frame. |
| `capcut-compound-clip-zoom` | Compound clip (kanan-bawah > Create compound clip) + Scale/Position keyframe, easing Ease out via keyframe graph. |
| `capcut-auto-reframe-vertical` | Auto reframe 9:16 + Position keys; fallback canvas blur; 9:16 hanya memuat ~32% lebar 16:9. |
| `capcut-freeze-cutout-reveal` | Freeze frame B + Auto removal, 10 frame di atas akhir A, match Scale/Position akhir. |

### Mask, cutout, compositing
| Skill | Inti |
|---|---|
| `capcut-clone-yourself` | Dua take kamera terkunci: B di atas, Blend opacity 50% untuk align → 100%, Mask Horizontal + Feather; Freeze untuk extend area statis. |
| `capcut-cutout-parallax` | Remove BG > Custom removal (smart brush) untuk foreground; background Scale 105→110%, foreground 100→116% dalam 3 dtk. |
| `capcut-pen-mask-window` | Mask Pen: klik vertex keliling objek, klik vertex awal untuk tutup; Invert, Feather. |
| `capcut-clean-plate-repair` | Freeze frame bersih + Mask Rectangle berfeather untuk menutup objek; restore foreground dengan mask terpisah; alternatif AI remove. |
| `capcut-green-screen-key` | Mask Rectangle membatasi area + Remove BG > Chroma key; sample midtone; Intensity, Shadow, Feather edge. |
| `capcut-video-inside-text` | Teks hijau + latar hitam → compound → Chroma key; footage di bawah di-keyframe Scale 110→125%. |
| `capcut-text-behind-subject` | Duplikat atas (Alt-drag) + Auto removal di atas compound (teks + video bawah); animasi teks di dalam compound. |
| `capcut-framed-picture-in-picture` | PiP dengan border: plate putih + Mask Rectangle (4px), shadow plate hitam offset 8px opacity 35%, semua di-compound. |
| `capcut-three-panel-split` | Split 3 panel: seam di 640 & 1280 px (1920); overlay kiri Mask Rectangle, kanan Mask Mirror; feather 0. |
| `capcut-moving-mosaic` | Duplikat atas + efek Mosaic/Blur → compound → Mask Circle/Rectangle di-keyframe mengikuti objek. |
| `capcut-blend-light-overlays` | Screen untuk footage hitam (particles/leak), Multiply untuk detail gelap di putih, Overlay untuk abu 50%; keyframe opacity 0→65→0%. |
| `capcut-transparent-overlay-export` | Export MOV + codec alpha (ProRes 4444) bila tersedia; uji di atas solid terang & gelap. |

### Warna & perbaikan gambar
| Skill | Inti |
|---|---|
| `capcut-color-wheel-balance` | Color scopes RGB parade; Color wheels Shadows/Midtones/Highlights; Offset untuk cast menyeluruh. |
| `capcut-hsl-curve-grade` | Adjust > HSL per swatch (Hue/Sat/Brightness) + Curves Luma (25→21, 50→50, 75→79); Temp/Tint di area netral. |
| `capcut-lut-adjustment-layer` | LUT .cube sesuai gamma/gamut (mis. S-Log3 → Rec.709) per klip; share grade lewat Adjustment layer. |
| `capcut-match-camera-color` | Color match B ke frame referensi A; Temp/Tint; Paste attributes hanya Adjust. |
| `capcut-selective-recolor` | Alt-drag copy + mask (Pen/Circle) + HSL per rentang warna; tes spill dengan saturasi 0. |
| `capcut-low-light-denoise` | Reduce image noise strength ringan dulu, bandingkan edge bergerak; Sharpen 0 dulu; Shadows setelahnya. |
| `capcut-portrait-retouch` | Retouch > Face > Smooth bertahap; split bila deteksi wajah drop. |
| `capcut-stabilize-handheld` | Stabilize: Minimum cut → Recommended → Most stable; cek warp tepi; Scale untuk match crop antar cut. |
| `capcut-cover-still-frame` | Cover + player `… > Export still frame` PNG; teks penting di y 420–1500 untuk crop 1:1. |

### Audio (musik, suara, voice)
| Skill | Inti |
|---|---|
| `capcut-dialogue-music-ducking` | Isolate voice; Normalize loudness; volume keyframe music: −6 dB 0.2 dtk sebelum bicara → −18 dB saat kata pertama → tahan → −6 dB 0.4 dtk setelah. |
| `capcut-layer-transition-sfx` | 3 layer SFX: lead-in (puncak 1–2 frame sebelum marker), impact (onset di marker), tail (fade out 0.5 dtk); track terpisah. |
| `capcut-voice-effect-echo` | Duplikat audio, Voice filters (tanpa delay bawaan), offset echo = 30 ÷ BPM dtk (8th note, 120 BPM = 0.25 dtk), turunkan −9 & −15 dB. |
| `capcut-record-clean-voiceover` | Record di 1 dtk sebelum cue, Reduce noise vs Enhance voice, room tone overlap 0.1 dtk + fade. |
| `capcut-repair-one-sided-audio` | Audio > Basic > Channels: map Left → Right; dual-mono untuk 2 mic terpisah. |
| `capcut-timed-text-to-speech` | Text to speech per frasa; speed = durasi audio ÷ slot tersedia; script fonetik dipisah dari caption. |

### Teks, caption, transkrip
| Skill | Inti |
|---|---|
| `capcut-caption-highlights` | Auto captions → Apply to all captions → keyword dipisah ke text layer sendiri + Scale keyframe 0/3/6 (85→112→100%). |
| `capcut-bilingual-captions` | Bilingual captions/Translate to; koreksi transkrip dulu; satu line break; uji 9:16. |
| `capcut-srt-round-trip` | Import SRT (UTF-8) di project 0; geser blok cue; Export > Caption export SRT. |
| `capcut-karaoke-lyrics` | Auto lyrics; salinan warna kuning di-compound + Mask Horizontal keyframe per suku kata. |
| `capcut-lower-third-preset` | Text templates / Save as preset; secondary line 70% ukuran primer; offset 4 frame. |
| `capcut-tracked-callout` | Text clip + Tracking > Motion tracking: box di detail kontras tinggi, Scale off, Forward; ulang setelah occlusion. |
| `capcut-transcript-rough-cut` | Transcript-based editing: hapus filler/pengulangan, sisakan 0.25 dtk jeda, caption dibuat setelah rough cut. |

### Proyek, media, performa & ekspor
| Skill | Inti |
|---|---|
| `capcut-reusable-project-template` | Marker M batas slot, Duplicate project di Home, Replace clip (source start align), cek Scale/Position. |
| `capcut-scene-detection-selects` | Split scenes di klip panjang; perbaiki false split dengan compound; mark I/O → Export. |
| `capcut-relink-moved-media` | Media lost → Link to media/Relink per folder; cocokkan path, nama, durasi; jangan pakai proxy/export. |
| `capcut-export-bitrate-test` | Mark I/O range; bandingkan 8 vs 16 Mbps H.264 1080p30; 16 Mbps ≈ 120 MB/menit; set I/O balik ke full. |
| `capcut-proxy-4k-playback` | Settings > Performance > Proxy 720p; preview quality rendah saat rough cut; export 4K terpisah. |
| `capcut-multicam-interview` | Create multi-camera clip (Audio / First marker); switch angle saat playback (Ctrl+Z undo switch). |

## Shortcut & jalur menu CapCut Desktop yang sering dipakai

- **Ctrl+B** split di playhead · **M** marker · **I / O** mark in/out · **←/→** step frame · **Alt+drag** duplikat klip ke atas · **Ctrl+Z** undo.
- Klik kanan klip: **Create compound clip**, **Freeze**, **Extract audio**, **Replace clip**, **Copy/Paste attributes**, **Split scenes**, **Show keyframe graphs**.
- Panel kiri: **Media / Audio / Text / Stickers / Effects / Transitions / Captions / Filters / Adjustment / Creator Lab for CapCuttes / AI avatar** (tergantung layout 1920x1032).
- Panel kanan: **Details / Video > Basic (Transform, Blend, Canvas, Stabilize, Remove BG, Mask, Retouch) / Adjust (Basic, HSL, Curves, Color wheels, LUT) / Audio > Basic (Volume, Fade, Channels) / Speed / Animation / Tracking / Text > Basic**.
- Menu utama (kiri atas editor): File, Edit, Layout, More, Help, Account, Settings, Back to home page, Quit.
- Export: tombol **Export** kanan atas → dialog `Export-<nama draft>` → **Export** → selesai → **Close**; hasil di `C:\Users\asus_\AppData\Local\CapCut\Videos\<nama draft>.mp4` (lihat `CAPCUT_UI_AUTOMATION.md`).
