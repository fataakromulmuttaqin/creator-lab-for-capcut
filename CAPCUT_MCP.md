# CapCut Desktop MCP — studi `capcut_mcp.zip` (31 Des 2026)

Server MCP Python `capcut-desktop` (FastMCP) untuk mengendalikan **jendela CapCut Desktop di Windows**
lewat screenshot + mouse/keyboard, plus 3 tool baca/ubah file draft. Source asli disalin utuh ke
[`tools/capcut_mcp/`](tools/capcut_mcp) (tidak diubah).

## Ringkasan

- **Isi zip**: 5 file kode/konfigurasi (`server.py`, `window.py`, `ui.py`, `drafts.py`, `requirements.txt`)
  + `README.md` + folder `buttons/` (kosong, `.keep`) — total ±5,6 KB.
- **12 tool MCP**: 9 tool otomasi UI (`open_capcut`, `see_screen`, `click`, `drag`, `scroll`, `type_text`,
  `hotkey`, `click_image`, `save_button`) + 3 tool draft (`list_projects`, `read_project`, `replace_text`).
- **Filosofi**: koordinat semua tool UI adalah **koordinat piksel relatif jendela CapCut** (sama dengan
  koordinat pada gambar hasil `see_screen`), bukan koordinat layar. `window.to_screen()` yang mengonversi.
- **Beda kelas dengan tool repo**: ini pembungkus tipis untuk dipakai dari chat/klien MCP (mis. Claude
  Desktop). Tidak membangun draft, tidak mengenal koordinat editor 1920×1032 / deteksi tombol teal /
  harvest aset / QA — itu tetap wilayah `tools/capcut_ui.py`, `tools/harvest/`, `factory/`, `creator_lab/`.

## Peta file (`tools/capcut_mcp/`)

| File | Isi |
|---|---|
| `server.py` (11 baris) | `FastMCP("capcut-desktop")`; mendaftarkan `ui.ALL + drafts.ALL` lewat `mcp.tool()(tool)`; `mcp.run()` (stdio). |
| `window.py` (55 baris) | `SetProcessDpiAwareness(2)` **sebelum** import pyautogui (koordinat akurat di skala 125%/150%); `pyautogui.PAUSE=0.3`, `FAILSAFE=True` (mouse ke pojok kiri atas = stop). `_is_capcut(win)` cek PID → `psutil` nama proses `capcut.exe`. `focus()`: kalau jendela aktif milik CapCut → pakai itu (termasuk dialog); else ambil jendela CapCut terbesar, `restore()` bila minimized, `activate()`, tunggu 0,5 dtk, error jika tetap bukan CapCut. `to_screen(x,y)`: koordinat relatif → layar via `win.left + x, win.top + y`, validasi `0 <= x < width` & `0 <= y < height`. |
| `ui.py` (114 baris) | 9 tool UI (detail di bawah). `CAPCUT_EXE` = env `CAPCUT_EXE` atau `%LOCALAPPDATA%\CapCut\Apps\CapCut.exe`. `BUTTONS` = folder `buttons/` sebelah `ui.py`. |
| `drafts.py` (69 baris) | 3 tool draft. `ROOT` = env `CAPCUT_DRAFTS` atau `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft`. `_file(project)` = `ROOT / os.path.basename(project) / draft_content.json` (basename mencegah path traversal). |
| `requirements.txt` | `mcp>=1.2,<2`, `pyautogui`, `pillow`, `opencv-python`, `pygetwindow`, `pyperclip`, `psutil`. |
| `README.md` | Panduan pasang singkat: `pip install -r requirements.txt` → daftarkan `server.py` di `claude_desktop_config.json` → restart Claude Desktop. Catatan: monitor utama, jendela CapCut dimaksimalkan, darurat geser mouse ke pojok kiri atas, screenshot dikirim ke model AI (jangan tampilkan data sensitif), uji di proyek salinan dulu. |
| `buttons/.keep` | Folder template gambar untuk `click_image` / `save_button` (masih kosong). |

## Inventaris 12 tool

| Tool | Parameter | Fungsi & catatan |
|---|---|---|
| `open_capcut` | — | `focus()`; kalau gagal & `CAPCUT_EXE` ada: `subprocess.Popen([exe])` → `sleep(10)` → `focus()`. |
| `see_screen` | — | `focus()` → `pyautogui.screenshot(region=(left, top, width, height))` → `[f"Ukuran jendela: {w}x{h}", Image(PNG)]`. Koordinat gambar = koordinat `click`/`drag`. |
| `click` | `x, y, button="left", clicks=1` | Klik relatif jendela; `clicks=2` dobel klik; `button`: left/right/middle. |
| `drag` | `x1, y1, x2, y2, duration=0.8` | `moveTo(start)` → `dragTo(end, button="left")`. |
| `scroll` | `x, y, amount, ctrl=False` | `pyautogui.scroll(amount)` (positif = atas); `ctrl=True` tahan Ctrl = zoom timeline. |
| `type_text` | `text, replace=False` | `pyperclip.copy(text)` → (opsional `Ctrl+A`) → `Ctrl+V`. Mendukung Unicode/emoji; **menimpa clipboard user**. |
| `hotkey` | `keys` (mis. `"ctrl+b"`, `"space"`, `"delete"`) | Pecah per `+`, lowercase, `pyautogui.hotkey(*parts)`. **Diblokir**: `win`, `alt+tab`, `ctrl+esc`. |
| `click_image` | `name, timeout=10, confidence=0.85` | Cari `buttons/<basename(name)>` di layar via `pyautogui.locateCenterOnScreen(confidence=...)` (butuh OpenCV), retry tiap 0,5 dtk sampai timeout, klik tengahnya. |
| `save_button` | `name, x, y, width, height` | Crop screenshot region relatif jendela → simpan ke `buttons/<basename(name)>` sebagai template. |
| `list_projects` | — | List nama folder draft yang punya `draft_content.json`. |
| `read_project` | `project` | `{duration_sec, tracks:[{type, segments}], texts:[{id, content}]}` (content = string JSON mentah). Error "Draft tidak bisa dibaca (kemungkinan terenkripsi)" kalau JSON gagal parse. |
| `replace_text` | `project, text_id, new_text` | **Tolak jalan kalau proses `CapCut.exe` aktif.** Parse `content` teks → ganti `text`; ambil `styles[0]`, set `range=[0, len(new_text)]`, buang style lain; backup `draft_content.json.<epoch>.bak`; tulis ulang `draft_content.json`. |

## Cara pakai

```powershell
# dari folder Capcut Creator — dependency selain `mcp` sudah ada di Python utama mesin ini
pip install -r "tools\capcut_mcp\requirements.txt"
```

Konfigurasi klien MCP (contoh README asli, path disesuaikan):

```json
{"mcpServers": {"capcut": {"command": "python",
  "args": ["C:\\Project Fata\\Capcut Creator\\tools\\capcut_mcp\\server.py"]}}}
```

Env opsional: `CAPCUT_EXE` (default `%LOCALAPPDATA%\CapCut\Apps\CapCut.exe` — **ada** di mesin ini,
launcher versi 10.1.0.4336; proses yang benar-benar jalan di `Apps\10.1.0.4336\CapCut.exe`),
`CAPCUT_DRAFTS` (default folder draft CapCut biasa).

## Status instalasi (31 Des 2026 — sudah dipasang)

- **Dependency**: `pip install -r tools\capcut_mcp\requirements.txt` → `mcp 1.30.0` terpasang di Python
  utama (`C:\Users\asus_\AppData\Local\Programs\Python\Python313\python.exe`), `opencv-python 5.1.0.95`;
  dependency lain sudah ada.
- **T3 Code (environment MCP)**: server terdaftar atas nama `capcut` —
  `command`: `C:\Users\asus_\AppData\Local\Programs\Python\Python313\python.exe`,
  `args`: `["C:\Project Fata\Capcut Creator\tools\capcut_mcp\server.py"]`, tanpa env tambahan.
- **Claude Desktop**: entri `capcut` ditambahkan ke `mcpServers` di
  `%APPDATA%\Claude\claude_desktop_config.json` (command & args sama). Restart Claude Desktop agar dimuat.
- **Verifikasi end-to-end (MCP stdio client, cwd `%TEMP%`)**: `initialize` → server `capcut-desktop 1.30.0`;
  `list_tools` → 12 tool; `call_tool list_projects` → daftar draft terbaca. Jalur
  `python server.py` dari folder mana pun bekerja (import `drafts`/`ui` dari folder script).
- **Tool UI sudah diuji live (31 Des 2026)**: `open_capcut`, `see_screen`, `click`, `drag`, `scroll`,
  `type_text`, `hotkey` dipakai membuat project `1231` (Create project → Import From device via dialog →
  drag 3 klip ke timeline → tambah Default text → edit jadi "CAPCUT MCP DEMO") lalu ekspor MP4 lewat
  dialog Export dan buka ulang draft hasil rebuild. `click_image`/`save_button` belum dipakai live.
  Catatan: editor CapCut sempat terbuka di monitor atas (koordinat y negatif) → `see_screen` hitam total;
  jendela dipindah ke monitor utama via Win32 dulu. Dialog Export 720x663: tombol Export di (588, 634),
  Close di (669, 604) relatif dialog.

Alur khas: `open_capcut` → `see_screen` → `click`/`hotkey`/`type_text` berdasarkan koordinat di gambar →
`see_screen` lagi untuk verifikasi. Baca draft: `list_projects` → `read_project`. Ganti teks: **tutup
CapCut** → `replace_text` → buka lagi.

## Temuan & risiko untuk mesin ini (CapCut 10.1.0.4336, multi-monitor)

1. **Multi-monitor / layar atas (paling penting)** — di mesin ini CapCut sering berada di monitor atas
   sehingga `win.top` **negatif** (mis. -1088). `see_screen` memakai `pyautogui.screenshot(region=...)`;
   pyscreeze 1.0.1 di sini memanggil `ImageGrab.grab(all_screens=False)` lalu crop region → hanya
   menangkap monitor utama, jadi region dengan `top` negatif tidak andal (gagal/salah potong). `click_image`
   (`locateCenterOnScreen`) juga memakai screenshot monitor utama yang sama. **Solusi tanpa mengubah kode**:
   taruh/maksimalkan CapCut di **monitor utama** (sesuai catatan README MCP). Helper repo
   (`tools/capcut_ui.py`) sudah memakai `ImageGrab.grab(bbox, all_screens=True)` sehingga lolos masalah ini.
2. **`focus()` bisa gagal fokus** — `pygetwindow.Win32Window.activate()` memanggil `SetForegroundWindow`
   mentah yang bisa ditolak Windows foreground lock; `focus()` menelan error itu lalu mengecek
   `getActiveWindow()` dan melempar `RuntimeError("Gagal memfokuskan CapCut. Klik jendelanya sekali, lalu
   ulangi.")`. Fail-safe (klik tidak nyasar ke aplikasi lain), tapi siap-siap klik manual sekali. Helper
   repo memakai trik Alt / `AttachThreadInput` yang lebih andal.
3. **`focus()` mengembalikan jendela CapCut mana pun yang sedang aktif** — termasuk dialog (Export dsb.)
   dan jendela floating kecil milik CapCut (mis. bubble EditPilot `Qt622QWindowToolSaveBits`). `see_screen`
   dan `click` sama-sama memanggil `focus()` di setiap panggilan → kalau jendela aktif berganti di antara
   dua panggilan, basis koordinat ikut berganti. Jendela tanpa title diabaikan (`w.title and …`).
4. **Margin/bayangan jendela 8 px** — pengalaman repo: rect jendela CapCut bisa berisi margin 8 px; karena
   screenshot diambil dari rect yang sama dengan basis `to_screen`, koordinat gambar tetap konsisten
   relatif terhadap screenshot itu sendiri (klik pakai `win.left/top` yang sama), tapi bisa meleset ±8 px
   dibanding koordinat konten 1920×1032 yang sudah dikalibrasi di `CAPCUT_UI_AUTOMATION.md`.
5. **`open_capcut` buta waktu** — `sleep(10)` tetap setelah `Popen`; start CapCut bisa lebih lama dari itu
   sehingga `focus()` langsung gagal pada percobaan pertama (panggil `open_capcut` lagi).
6. **`type_text` menimpa clipboard** — `pyperclip.copy()` tanpa memulihkan isi clipboard sebelumnya
   (di repo, `win_clip.py` / `Set-Clipboard` mengelola ini terpisah). Di field Qt CapCut, paste clipboard
   biasa dipakai; catatan lama repo: search box Audio tidak menerima Ctrl+V (pakai virtual-key per huruf).
7. **`replace_text` hanya menulis `draft_content.json` root** — sesuai temuan repo
   (`CAPCUT_UI_AUTOMATION.md` §6): setelah draft dibuka/disimpan CapCut 10.1, CapCut menyimpan salinan di
   `Timelines/<uuid>/draft_content.json` dan membuka dari salinan internal; patch root saja bisa
   **diabaikan**. Di mesin ini **17 dari 21 draft** punya folder `Timelines/` (dicek 31 Des 2026; contoh
   `ND-G Travel Dump 2026 (SHOWCASE 2)/Timelines/6F94E4DC-…/draft_content.json` = 285.622 byte, sama
   dengan root). Aman untuk draft yang belum pernah dibuka CapCut / hasil rebuild bersih; untuk draft lama
   patch juga salinan `Timelines` (atau rebuild draft).
8. **`replace_text` hanya mempertahankan `styles[0]`** — teks dengan gaya multi-range (mis. kredit film
   bergulir, campuran warna/ukuran) akan kehilangan semua style selain yang pertama. Teks non-Latin/emoji
   aman (`ensure_ascii=False`).
9. **`read_project` sangat ringkas** — hanya durasi, tipe + jumlah segmen, dan semua teks mentah; tidak
   membaca transisi/filter/efek/keyframe/audio seperti `creator_lab/core/qa.py`. `list_projects` tidak
   menyertakan folder tanpa `draft_content.json`.
10. **`click_image` butuh OpenCV + template** — `buttons/` kosong; harus `save_button` dulu (crop relatif
    jendela) sebelum `click_image` berguna. `save_button` menolak koordinat di luar jendela lewat
    `to_screen`.
11. **Privasi** — screenshot dikirim ke model AI (catatan README); jangan arahkan ke data sensitif.

## Perbandingan dengan tool Capcut Creator yang sudah ada

| Kapabilitas | MCP `capcut_mcp` | Repo ini |
|---|---|---|
| Screenshot jendela | `pyautogui.screenshot(region)` — monitor utama saja | `tools/capcut_ui.py` `ImageGrab.grab(..., all_screens=True)` + `EnumWindows` untuk dialog |
| Fokus jendela | `pygetwindow.activate()` (SetForegroundWindow mentah) | `bring_front()` AttachThreadInput + trik Alt |
| Deteksi tombol | template PNG di `buttons/` (manual `save_button`) | `tools/harvest/harvest_common.py` blob teal `find_plus_near` / `find_plus_right` |
| Klik/drag/scroll/hotkey/teks | ada, koordinat relatif jendela | ada (koordinat absolut layar terkalibrasi) |
| Baca draft | `list_projects`, `read_project` | `creator_lab/core/qa.py`, skrip factory, `drafts.py` (MCP) |
| Ganti teks draft | `replace_text` (root saja, style pertama) | patch/manual script di repo (root + `Timelines`) |
| Bangun/patch draft | — | `factory/build.py`, pyCapCut, `creator_lab`, `make_variant.py` |
| Harvest aset / musik / QA MP4 | — | `tools/harvest/`, `music_analyze.py`, `aset.py`, `qa_mp4.py` |

**Kesimpulan**: MCP ini = lapisan "mata + tangan" generik untuk chat (lihat layar → klik/ketik) + 3 tool
draft dasar. Belum menggantikan pipeline repo; paling cocok untuk eksplorasi manual terpandu atau klien
yang butuh MCP. Tidak ada kemampuan baru dibanding tool repo, tapi berguna sebagai antarmuka MCP standar
kalau pemilik ingin mengendalikan CapCut dari Claude Desktop / klien MCP lain.

## Rekomendasi

- Kalau mau dipakai: install `mcp` (`pip install -r tools\capcut_mcp\requirements.txt`), daftarkan
  `server.py` di config MCP klien, pakai CapCut **maximized di monitor utama**.
- Patch kecil yang disarankan bila nanti dipakai serius (belum dilakukan, source dibiarkan utuh):
  `see_screen`/`click_image` pakai `ImageGrab.grab(all_screens=True)`; `focus()` pakai AttachThreadInput/
  trik Alt; `replace_text` patch root **dan** `Timelines/*/draft_content.json`; `read_project` tambah
  ringkasan material/segmen.
- Selalu uji di draft `TT *` / salinan; jangan menyentuh draft milik pemilik tanpa izin (aturan
  `CAPCUT_UI_AUTOMATION.md` §5).

## Bukti uji (31 Des 2026)

- Venv uji `%TEMP%\opencode\capcut_mcp_venv` (`--system-site-packages`) + `mcp 1.30.0` (sebelum instal;
  sekarang `mcp 1.30.0` sudah terpasang juga di Python utama — lihat *Status instalasi*).
- `import server` OK → `asyncio.run(server.mcp.list_tools())` = **12 tool** (nama + deskripsi tampil benar).
- `drafts.list_projects()` → **21 draft**; `read_project` untuk 21 draft → **21 OK, 0 gagal**.
- Cek filesystem: 17/21 draft punya `Timelines/`; `%LOCALAPPDATA%\CapCut\Apps\CapCut.exe` ada (launcher
  10.1.0.4336), proses berjalan di `Apps\10.1.0.4336\CapCut.exe`; CapCut sedang aktif saat pengecekan.
- **Live test tool UI (31 Des 2026)**: berhasil membuat project `1231` dari nol — Create project (klik
  tombol di Home), Import → From device (file dialog "Select a media resource" 1200x720, `type_text`
  multi-path 3 klip + `hotkey enter`), `drag` 3 klip ke timeline, tambah Default text + `type_text`
  "CAPCUT MCP DEMO", `read_project` → 27,57 dtk / video 3 segmen / text 1 segmen. Lalu `click` Export
  (tombol teal di (1789,17) jendela editor 1920x1080) → dialog `Export-1231` → `click` (588,634) → MP4
  `...\CapCut\Videos\1231.mp4` 30,2 MB + Close (669,604). Setelah draft di-rebuild (lihat README "Demo
  MCP `1231`"), draft dibuka ulang via double-click kartu Home dan diekspor lagi lewat MCP.
  `click_image`/`save_button` belum dipakai live (template `buttons/` kosong).
- Temuan multi-monitor di atas terkonfirmasi live: saat editor terbuka di monitor atas (y negatif),
  `see_screen` hitam total; setelah jendela dipindah ke monitor utama (0,0,1920,1080) semua tool jalan.
  Catatan: klik teal Export meleset 5 px (1806 vs ujung kanan tombol 1801) → dialog tidak muncul; posisi
  benar (1789,17) di jendela 1920x1080 (cari ulang dengan scan piksel teal di area (1700..1900, 0..45)).
