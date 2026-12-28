# Referensi API pyCapCut (terverifikasi di CapCut Desktop 10.1.0.4336)

Sumber: repo lokal `C:\Project Fata\pyCapCut` (pyCapCut 0.0.4 + patch kompatibilitas 10.1, terinstall
editable di Python utama). Semua contoh memakai `import pycapcut as cc`.

## Membuat draft

```python
folder = cc.DraftFolder(r"C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft")
script = folder.create_draft("Nama Draft", 1080, 1920, fps=30, allow_replace=True)
script.add_track(cc.TrackType.video, "main", relative_index=0)
script.add_track(cc.TrackType.text, "title", relative_index=1)
# ... tambah segmen ...
script.save()
```

- Kanvas template: **1080x1920, 30 fps** (9:16). Satuan waktu internal **mikrodetik** (`SEC = 1_000_000`).
- Helper waktu: `tim("1.5s")`, `trange("0s", "2.5s")`, `trange_seconds(start, end=...)` /
  `trange_seconds(start, duration=...)` (batas dibulatkan ke µs; pakai `end` untuk segmen bersambung).
- `create_draft(..., allow_replace=True)` menghapus folder draft lama; `save()` menulis
  `draft_content.json` + sinkron ke `Timelines/<id>/draft_content.json` + update `draft_meta_info.json`.
- Draft baru muncul di CapCut Home setelah aplikasi start / kembali ke Home (CapCut memindai folder draft
  dan mengelola `root_meta_info.json` sendiri; jangan edit file itu).

## Track & segmen

- `TrackType.video / audio / text / effect / filter / sticker`. Render index default: video 0, audio 0,
  effect 10000, filter 11000, sticker 14000, text 15000; `relative_index` menaikkan layer.
- `script.add_segment(seg, "nama_track")`; nama boleh dihilangkan hanya jika track sejenis cuma satu.
  Segmen pada track yang sama tidak boleh overlap (`SegmentOverlap`).
- Material pendukung (speed, fade, animasi, efek, filter, mask, transisi, chroma, background fill)
  otomatis didaftarkan ke `materials.*` saat `add_segment`.

## Video / gambar

```python
seg = cc.VideoSegment(path_or_material, trange_seconds(0, end=2.5),
                      source_timerange=None, speed=None, volume=1.0, change_pitch=False,
                      clip_settings=cc.ClipSettings(scale_x=1.0, scale_y=1.0,
                                                    transform_x=0.0, transform_y=0.0,
                                                    rotation=0.0, flip_horizontal=False, alpha=1.0))
```

- Tanpa `source_timerange`: sumber diambil dari 0 sepanjang `target_duration * speed`.
- `source_timerange + speed` → durasi target dihitung ulang `source/speed`.
- Sumber tidak boleh melebihi durasi material (foto = 3 jam; video sesuai file).
- `seg.add_keyframe(cc.KeyframeProperty.alpha, tim("0.5s"), 1.0)`; properti:
  `position_x`, `position_y` (satuan setengah kanvas; `-1` = tengah sisi kiri), `rotation`,
  `scale_x`, `scale_y`, `uniform_scale` (pilih salah satu: uniform ATAU scale_x/y),
  `alpha`, `saturation`, `contrast`, `brightness`, `volume`.
  Waktu keyframe relatif terhadap awal segmen, harus `0 <= t <= durasi segmen`.
- `seg.add_mask(cc.MaskType.圆形, size=0.5, feather=20, center_x=.., center_y=.., rotation=.., invert=..)`
- `seg.add_chroma("#00FE00FF", intensity=36, shadow=10, edge_smooth=3, spill=26)`
- `seg.set_mix_mode(cc.MixModeType.滤色)` (10 mode; layer bawah mulai dari 0s)
- `seg.add_background_filling("blur", 0.0625)` atau `("color", blur, "#000000FF")` (track bawah)
- `seg.add_transition(cc.TransitionType.叠化, duration="0.3s")` → ditempel di segmen **sebelum** batas.
- `seg.add_animation(cc.IntroType.向上滑动)` / `OutroType.渐隐` / `GroupAnimationType.小火车`
  (group tidak boleh campur intro/outro pada segmen yang sama).
- `seg.add_filter(cc.FilterType.冷蓝, 50)` (intensity 0–100), `seg.add_effect(cc.VideoSceneEffectType.Betamax, [None, 50])`
  (params 0–100 dipetakan ke rentang asli; `None` = default).

## Audio

```python
aud = cc.AudioSegment(audio_path, trange_seconds(0, duration=5), volume=0.8, speed=1.0, change_pitch=False)
aud.add_fade("1s", "0.5s")            # hanya sekali per segmen
aud.add_keyframe("0s", 0.8)           # keyframe volume: (waktu, nilai)
aud.add_effect(cc.AudioSceneEffectType.回音, [50, 40])
aud.add_effect(cc.ToneEffectType.花栗鼠, [50, 42])   # maksimal 1 scene + 1 tone per segmen
```

## Teks

```python
text = cc.TextSegment("DAILY VLOG", trange_seconds(0.45, end=2.4),
                      font=cc.FontType.BebasNeue,
                      style=cc.TextStyle(size=38, bold=True, color=(1, 1, 1), align=1,
                                         auto_wrapping=False, max_line_width=0.86),
                      clip_settings=cc.ClipSettings(transform_x=0, transform_y=0.12),
                      border=cc.TextBorder(color=(0,0,0), width=40),
                      background=cc.TextBackground(color="#112233", alpha=0.5, round_radius=0.3),
                      shadow=cc.TextShadow(alpha=0.5, color=(0,0,0), diffuse=14, distance=2, angle=-90))
text.add_animation(cc.TextIntro.渐显, duration=0.4*SEC)
text.add_animation(cc.TextOutro.渐隐, duration=0.3*SEC)
text.add_animation(cc.TextLoopAnim.色差故障)      # urutan: intro/outro dulu, loop terakhir
```

- `align`: 0 kiri, 1 tengah, 2 kanan. `transform` satuan setengah kanvas (y negatif = ke bawah).
- Ukuran font dari kalibrasi preview 10.1 (1080x1920): judul BebasNeue ~31–38 utk lebar 70–80%;
  Anton ~19 utk 15 karakter; caption Montserrat ~6.2 (tinggi ±30 px); subjudul Montserrat ~9.6;
  script Kaushan ~13–19. Ganti font = cek ulang lebar di preview.
- `script.import_srt(path, "subtitle", time_offset="0.2s", style_reference=None,
  text_style=cc.TextStyle(size=5, align=1, auto_wrapping=True), clip_settings=cc.ClipSettings(transform_y=-0.8))`.

## Efek/filter track mandiri

```python
script.add_track(cc.TrackType.effect, "fx");   script.add_effect(cc.VideoSceneEffectType.胶片闪切, trange_seconds(0, duration=5), track_name="fx", params=[50, None, 80])
script.add_track(cc.TrackType.filter, "grade"); script.add_filter(cc.FilterType.冷蓝, trange(0, script.duration), track_name="grade", intensity=70)
```

## Creator Lab for CapCutte mode

```python
src = folder.load_template("draft")                    # draft plaintext draft_content.json
cloned = folder.duplicate_as_template("template", "baru", allow_replace=True)  # id draft/timeline/project di-refresh
track = cloned.get_imported_track(cc.TrackType.text, index=0)   # atau name="..."
cloned.replace_text(track, 0, "Teks baru")
cloned.replace_material_by_name("audio.mp3", cc.AudioMaterial("baru.mp3"))
cloned.replace_material_by_seg(media_track, 0, material, source_timerange=None,
                               handle_shrink=cc.ShrinkMode.cut_tail, handle_extend=cc.ExtendMode.cut_material_tail)
cloned.import_track(other_script, other_track, offset="0.5s", new_name="imported", relative_index=1)
cloned.save()
```

- Track hasil import tidak bisa ditambah segmen baru (terpisah dari track baru); jangan import track yang
  sama dua kali ke satu draft (ID dipertahankan). `inspect_material()` untuk sticker/bubble/fancy text.

## Catatan kompatibilitas 10.1 & pitfall

- Patch lokal: `id` draft unik, meta 10.1 lengkap, `Timelines/` sinkron, `draft_materials` dsb.
  Draft dari pyCapCut 0.0.4 murni tetap bisa dibuka tetapi dimigrasi otomatis oleh CapCut.
- **Bubble/fancy text/sticker** tidak punya katalog enum; ID harus dari draft CapCut via `inspect_material`.
  ID contoh README lama (bubble `7446997603268496646`, sticker `7343931192204463401`) sudah tidak resolve di 10.1.
- Katalog `pycapcut.metadata` = snapshot 25-08 (mayoritas katalog Jianying). Untuk nama Inggris/CapCut
  internasional gunakan database aset (VectCutAPI) + tandai `status_uji` setelah dicek di CapCut PC.
- Musik library CapCut tidak bisa lewat pyCapCut; tidak ada auto-export / auto-upload template.
