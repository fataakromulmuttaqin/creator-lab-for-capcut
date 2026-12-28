"""Creator Lab for CapCut — local web UI server (stdlib `http.server`, tanpa dependensi).

Jalankan:  python -m creator_lab ui   (default http://127.0.0.1:8765)
Rute     :  GET  /                      → index.html
            GET  /api/state             → tema ringkas + status CapCut
            GET  /api/presets           → 8 preset editing lengkap (resep)
            GET  /api/library?tab=footage|music|assets[&q=&kategori=]
            GET  /api/thumb?path=...    → thumbnail footage (cache)
            GET  /api/preview-video/<f> → video pratinjau (Range)
            POST /api/pick-folder       → dialog folder tkinter
            POST /api/plan              → T1 auto-pick L1
            POST /api/preview           → render pratinjau MP4 (ffmpeg)
            POST /api/build             → T2 tulis draft CapCut
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PIL import Image, ImageOps  # noqa: E402

from creator_lab.core.assign import slot_seconds  # noqa: E402
from creator_lab.core.build import DB_PATH, build_from_plan, capcut_running, load_theme_assets  # noqa: E402
from creator_lab.core.plan import build_plan, list_themes  # noqa: E402

HERE = Path(__file__).resolve().parent
INDEX = HERE / "index.html"
BUILD_LOCK = threading.Lock()
ASSETS_BANK = ROOT / "assets_bank"
MUSIC_DIR = ASSETS_BANK / "_music"
THUMB_DIR = Path(os.environ.get("LOCALAPPDATA", "")) / "CreatorLab" / "thumbs"
PREVIEW_DIR = ROOT / "output" / "previews"
VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


# ------------------------------------------------------------------ helpers ---
def _themes_payload() -> list[dict]:
    ta = load_theme_assets()["tema"]
    out = []
    for t in list_themes():
        tid = t["id"]
        a = ta.get(tid, {})
        out.append({
            "id": tid, "nama": t.get("nama"), "vibe": a.get("vibe", ""), "showcase": a.get("showcase", ""),
            "ordering": t.get("ordering"), "mood": t.get("mood"),
            "bpm": t.get("bpm_default"), "slot_detik": t.get("slot_detik_default"),
            "slots_total": sum(int(s.get("count", 1)) for s in t.get("slots", [])),
            "slots": [{"role": s["role"], "count": s.get("count", 1)} for s in t.get("slots", [])],
            "slot_plan": [{"role": s["role"], "count": int(s.get("count", 1)),
                           "detik": round(float(slot_seconds(s, t)), 3)} for s in t.get("slots", [])],
            "captions": (a.get("top10") or {}).get("captions", []),
            "contoh_teks": a.get("contoh_teks", []),
            "font": {k: v.get("nama") for k, v in (a.get("font") or {}).items()},
            "transisi": [x["nama"] for x in a.get("transisi", [])][:3],
            "filter": [x["nama"] for x in a.get("filter", [])][:2],
            "efek": [x["nama"] for x in a.get("efek_video", [])][:2],
            "musik": a.get("musik_saran", {}),
            "text_title": (t.get("text") or {}).get("title", ""),
        })
    return out


def _presets_payload() -> list[dict]:
    ta = load_theme_assets()["tema"]
    out = []
    for t in list_themes():
        tid = t["id"]
        a = ta.get(tid, {})
        out.append({
            "id": tid, "nama": t.get("nama"), "vibe": a.get("vibe", ""), "showcase": a.get("showcase", ""),
            "ordering": t.get("ordering"), "mood": t.get("mood"), "bpm": t.get("bpm_default"),
            "slot_detik": t.get("slot_detik_default"),
            "slots": [{"role": s["role"], "count": s.get("count", 1)} for s in t.get("slots", [])],
            "slots_total": sum(int(s.get("count", 1)) for s in t.get("slots", [])),
            "contoh_teks": a.get("contoh_teks", []),
            "font": [{"peran": k, "nama": v.get("nama"), "file": v.get("file"), "id": v.get("id")}
                     for k, v in (a.get("font") or {}).items()],
            "transisi": [{"nama": x["nama"], "id": x["id"]} for x in a.get("transisi", [])],
            "filter": [{"nama": x["nama"], "intensity": x.get("intensity_saran"), "id": x.get("id")} for x in a.get("filter", [])],
            "efek_video": [{"nama": x["nama"], "id": x["id"]} for x in a.get("efek_video", [])],
            "animasi_teks": {k: [x["nama"] for x in v] for k, v in (a.get("animasi_teks") or {}).items()},
            "sfx": [{"nama": x["nama"], "pakai": x.get("pakai", "")} for x in a.get("sfx", [])],
            "musik": a.get("musik_saran", {}),
            "text_title": (t.get("text") or {}).get("title", ""),
        })
    return out


def _style_payload(theme_id: str | None = None) -> dict:
    """Pool aset CapCut Pro (katalog_live + aset jalan) untuk override gaya + default tema."""
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row

    def rows(kat: str) -> list[dict]:
        return [{"nama": r["nama"], "id": r["resource_id"] or r["effect_id"], "durasi": r["durasi_detik"]}
                for r in con.execute("SELECT nama, resource_id, effect_id, durasi_detik FROM katalog_live WHERE kategori=? ORDER BY nama COLLATE NOCASE", (kat,))]

    pools: dict = {"transisi": rows("transisi"), "filter": rows("filter"), "efek_video": rows("efek_video"),
                   "animasi_masuk": rows("animasi_teks_masuk"), "animasi_keluar": rows("animasi_teks_keluar"),
                   "animasi_loop": rows("animasi_teks_loop"), "sfx": rows("efek_suara"), "font": []}
    seen = set()
    for r in con.execute("SELECT nama, nama_file, resource_id FROM katalog_live WHERE kategori='font' AND resource_id<>'' ORDER BY urutan"):
        if r["resource_id"] not in seen:
            seen.add(r["resource_id"])
            pools["font"].append({"nama": r["nama"], "id": r["resource_id"], "file": r["nama_file"] or r["nama"]})
    for r in con.execute("SELECT nama_enum, nama_tampil, resource_id FROM aset WHERE kategori='font' AND status_uji='jalan' AND sumber<>'capcut_ui_live'"):
        rid = r["resource_id"]
        if rid and rid not in seen:
            seen.add(rid)
            pools["font"].append({"nama": r["nama_tampil"] or r["nama_enum"], "id": rid, "file": r["nama_enum"]})
    con.close()
    out: dict = {"ok": True, "pools": pools}
    if theme_id:
        ta = load_theme_assets()["tema"].get(theme_id, {})
        fonts = ta.get("font", {}) or {}
        f2 = fonts.get("script") or fonts.get("subjudul") or fonts.get("aksen") or fonts.get("judul") or {}
        out["default"] = {
            "transisi": [x["nama"] for x in ta.get("transisi", [])],
            "filter": (ta.get("filter") or [{}])[0],
            "efek_video": (ta.get("efek_video") or [{}])[0],
            "font_judul": fonts.get("judul") or {},
            "font_line2": f2,
            "animasi_teks": {k: [x["nama"] for x in v] for k, v in (ta.get("animasi_teks") or {}).items()},
            "sfx": [x["nama"] for x in ta.get("sfx", [])],
        }
    return out


def _footage_items() -> list[dict]:
    out: list[dict] = []
    if not ASSETS_BANK.is_dir():
        return out
    for d in sorted(ASSETS_BANK.iterdir()):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        for f in sorted(d.iterdir()):
            if not f.is_file():
                continue
            ext = f.suffix.lower()
            if ext in VIDEO_EXT:
                kind = "video"
            elif ext in PHOTO_EXT:
                kind = "photo"
            else:
                continue
            out.append({"path": f.relative_to(ROOT).as_posix(), "folder": d.name, "name": f.name,
                        "kind": kind, "size": f.stat().st_size})
    return out


def _music_items() -> list[dict]:
    out: list[dict] = []
    if not MUSIC_DIR.is_dir():
        return out
    for f in sorted(MUSIC_DIR.iterdir()):
        if not f.is_file() or f.suffix.lower() not in (".mp3", ".wav", ".m4a"):
            continue
        info: dict = {"file": f.name, "name": f.stem, "size": f.stat().st_size, "bpm": None, "duration": None}
        aj = MUSIC_DIR / "analysis" / (f.stem + ".json")
        if aj.exists():
            try:
                j = json.loads(aj.read_text(encoding="utf-8"))
                info["bpm"] = j.get("bpm")
                info["duration"] = j.get("duration")
            except Exception:
                pass
        if info["duration"] is None:
            try:
                o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                    "default=nw=1:nk=1", str(f)], capture_output=True, text=True).stdout.strip()
                info["duration"] = round(float(o), 2) if o else None
            except Exception:
                pass
        out.append(info)
    return out


def _asset_items(q: str | None = None, kategori: str | None = None) -> dict:
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    try:
        where = []
        args: list = []
        if kategori and kategori != "semua":
            where.append("kategori=?")
            args.append(kategori)
        if q:
            where.append("nama LIKE ?")
            args.append(f"%{q}%")
        w = (" WHERE " + " AND ".join(where)) if where else ""
        rows = con.execute(f"SELECT kategori, nama, resource_id, durasi_detik, pro FROM katalog_live{w} ORDER BY kategori, nama LIMIT 400", args).fetchall()
        cats = [dict(r) for r in con.execute("SELECT kategori, COUNT(*) AS n FROM katalog_live GROUP BY kategori ORDER BY n DESC").fetchall()]
        return {"items": [dict(r) for r in rows], "kategori": cats}
    finally:
        con.close()


def _thumb_for(rel_path: str) -> Path | None:
    try:
        p = (ROOT / rel_path).resolve()
        if not str(p).lower().startswith(str(ROOT.resolve()).lower()) or not p.is_file():
            return None
        THUMB_DIR.mkdir(parents=True, exist_ok=True)
        key = hashlib.sha1(f"{p}|{p.stat().st_mtime}".encode()).hexdigest()
        out = THUMB_DIR / (key + ".jpg")
        if out.exists():
            return out
        if p.suffix.lower() in VIDEO_EXT:
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "0.8", "-i", str(p),
                            "-frames:v", "1", "-vf", "scale=270:-2", "-q:v", "4", str(out)],
                           capture_output=True, timeout=30)
        else:
            with Image.open(p) as im:
                im = ImageOps.exif_transpose(im).convert("RGB")
                im.thumbnail((270, 480))
                im.save(out, "JPEG", quality=78)
        return out if out.exists() else None
    except Exception:
        return None


def _parse_range(header: str | None, size: int) -> tuple[int, int] | None:
    if not header or not header.startswith("bytes=") or size <= 0:
        return None
    try:
        a, b = header[6:].split("-")[0], header[6:].split("-")[1]
        start = int(a) if a else 0
        end = int(b) if b else size - 1
        start = max(0, min(start, size - 1))
        end = max(start, min(end, size - 1))
        return start, end
    except Exception:
        return None


def close_capcut() -> bool:
    """Tutup CapCut: WM_CLOSE ke jendela besar → tunggu → fallback taskkill."""
    try:
        user32 = ctypes.windll.user32
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe", "/FO", "CSV", "/NH"],
                             capture_output=True, text=True).stdout
        pids = set()
        for l in out.strip().splitlines():
            parts = l.split('","')
            if len(parts) >= 2 and "CapCut" in parts[0]:
                try:
                    pids.add(int(parts[1].strip('"')))
                except Exception:
                    pass
        if not pids:
            return True
        hwnds: list[int] = []
        Proc = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

        def cb(h, _):
            wp = ctypes.c_ulong()
            user32.GetWindowThreadProcessId(h, ctypes.byref(wp))
            if wp.value in pids and user32.IsWindowVisible(h):
                import ctypes.wintypes as wt
                r = wt.RECT()
                user32.GetWindowRect(h, ctypes.byref(r))
                if (r.right - r.left) > 700:
                    hwnds.append(h)
            return True

        user32.EnumWindows(Proc(cb), 0)
        for h in hwnds:
            user32.PostMessageW(h, 0x0010, 0, 0)
        time.sleep(4)
        if capcut_running():
            subprocess.run(["taskkill", "/F", "/IM", "CapCut.exe"], capture_output=True)
            time.sleep(2)
    except Exception:
        subprocess.run(["taskkill", "/F", "/IM", "CapCut.exe"], capture_output=True)
        time.sleep(2)
    return capcut_running() == 0


# ------------------------------------------------------------------ handler ---
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _send(self, code: int, body: bytes, ctype: str, extra: dict | None = None) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200) -> None:
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(n) if n else b"{}"
        try:
            return json.loads(raw.decode("utf-8") or "{}")
        except Exception:
            return {}

    def _serve_file(self, path: Path, ctype: str) -> None:
        size = path.stat().st_size
        rng = _parse_range(self.headers.get("Range"), size)
        start, end = rng if rng else (0, size - 1)
        length = end - start + 1
        self.send_response(206 if rng else 200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(length))
        if rng:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        with open(path, "rb") as f:
            f.seek(start)
            remain = length
            while remain > 0:
                chunk = f.read(min(65536, remain))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remain -= len(chunk)

    def do_GET(self):  # noqa: N802
        u = urllib.parse.urlparse(self.path)
        path = u.path
        qs = urllib.parse.parse_qs(u.query)
        if path in ("/", "/index.html"):
            self._send(200, INDEX.read_bytes(), "text/html; charset=utf-8")
            return
        if path == "/api/state":
            self._json({"ok": True, "themes": _themes_payload(), "capcut_running": capcut_running() > 0,
                        "version": "0.1-t4"})
            return
        if path == "/api/presets":
            self._json({"ok": True, "presets": _presets_payload()})
            return
        if path == "/api/style":
            self._json(_style_payload((qs.get("theme") or [None])[0]))
            return
        if path == "/api/library":
            tab = (qs.get("tab") or ["footage"])[0]
            if tab == "footage":
                self._json({"ok": True, "tab": "footage", "items": _footage_items()})
            elif tab == "music":
                self._json({"ok": True, "tab": "music", "items": _music_items()})
            else:
                res = _asset_items((qs.get("q") or [None])[0], (qs.get("kategori") or [None])[0])
                self._json({"ok": True, "tab": "assets", **res})
            return
        if path == "/api/thumb":
            rel = (qs.get("path") or [""])[0]
            th = _thumb_for(rel)
            if th is None:
                self._json({"ok": False, "error": "thumb tidak ada"}, 404)
                return
            self._send(200, th.read_bytes(), "image/jpeg")
            return
        if path.startswith("/api/preview-video/"):
            name = os.path.basename(path[len("/api/preview-video/"):])
            f = PREVIEW_DIR / name
            if not f.is_file():
                self._json({"ok": False, "error": "video tidak ada"}, 404)
                return
            self._serve_file(f, "video/mp4")
            return
        if path.startswith("/api/music/"):
            name = os.path.basename(path[len("/api/music/"):])
            f = MUSIC_DIR / name
            if not f.is_file() or f.suffix.lower() not in (".mp3", ".wav", ".m4a"):
                self._json({"ok": False, "error": "musik tidak ada"}, 404)
                return
            self._serve_file(f, "audio/mpeg" if f.suffix.lower() == ".mp3" else "audio/wav")
            return
        self._json({"ok": False, "error": "not found"}, 404)

    def do_POST(self):  # noqa: N802
        path = self.path.split("?")[0]
        body = self._body()
        try:
            if path == "/api/pick-folder":
                from tkinter import Tk, filedialog
                r = Tk()
                r.withdraw()
                r.attributes("-topmost", True)
                p = filedialog.askdirectory(title="Pilih folder footage")
                r.destroy()
                self._json({"ok": bool(p), "path": p or ""})
                return
            if path == "/api/plan":
                theme = body.get("theme")
                d = (body.get("dir") or "").strip()
                seed = int(body.get("seed", 42))
                if not theme or not d:
                    self._json({"ok": False, "error": "theme & dir wajib diisi"}, 400)
                    return
                plan = build_plan(theme, d, seed=seed)
                self._json({"ok": True, "plan": plan})
                return
            if path == "/api/preview":
                from creator_lab.core.preview import render_preview
                theme = body.get("theme")
                plan = body.get("plan")
                if not theme or not plan:
                    self._json({"ok": False, "error": "theme & plan wajib"}, 400)
                    return
                res = render_preview(theme, plan, line1=(body.get("line1") or None),
                                     line2=body.get("line2") if body.get("line2") is not None else None,
                                     music_file=(body.get("music_file") or None))
                self._json({"ok": True, "preview": res, "url": f"/api/preview-video/{res['name']}?v={int(time.time())}"})
                return
            if path == "/api/build":
                theme = body.get("theme")
                plan = body.get("plan")
                name = (body.get("name") or "").strip() or None
                with_music = bool(body.get("with_music", True))
                close_first = bool(body.get("close_capcut", False))
                l1 = (body.get("line1") or "").strip() or None
                l2 = body.get("line2")
                mfile = (body.get("music_file") or "").strip() or None
                style = body.get("style") if isinstance(body.get("style"), dict) else None
                if not theme or not plan:
                    self._json({"ok": False, "error": "theme & plan wajib"}, 400)
                    return
                with BUILD_LOCK:
                    if capcut_running():
                        if not close_first:
                            self._json({"ok": False, "need_close": True, "error": "CapCut sedang berjalan"})
                            return
                        if not close_capcut():
                            self._json({"ok": False, "error": "Gagal menutup CapCut — tutup manual lalu coba lagi"}, 500)
                            return
                    res = build_from_plan(theme, plan, draft_name=name, with_music=with_music,
                                          title_line1=l1, title_line2=l2, music_file=mfile, style=style)
                self._json({"ok": bool(res["qa"]["ok"]), "result": res})
                return
        except Exception as e:  # noqa: BLE001
            self._json({"ok": False, "error": str(e)}, 500)
            return
        self._json({"ok": False, "error": "not found"}, 404)


def serve(port: int = 8765, open_browser: bool = True) -> None:
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = f"http://127.0.0.1:{port}/"
    print("Creator Lab for CapCut UI berjalan di", url, "— Ctrl+C untuk berhenti")
    if open_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true")
    a = ap.parse_args()
    serve(a.port, open_browser=not a.no_open)
