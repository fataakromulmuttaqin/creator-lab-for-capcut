"""Creator Lab for CapCut local web UI (T3) — server stdlib `http.server` + API JSON (tanpa dependensi tambahan).

Jalankan:  python -m creator_lab ui   (atau: python -m creator_lab.web.server --port 8765)
Endpoint :  GET /api/state · POST /api/pick-folder · POST /api/plan · POST /api/build
"""
from __future__ import annotations

import ctypes
import json
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from creator_lab.core.build import build_from_plan, capcut_running, load_theme_assets  # noqa: E402
from creator_lab.core.plan import build_plan, list_themes  # noqa: E402

HERE = Path(__file__).resolve().parent
INDEX = HERE / "index.html"
BUILD_LOCK = threading.Lock()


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
            "contoh_teks": a.get("contoh_teks", []),
            "font": {k: v.get("nama") for k, v in (a.get("font") or {}).items()},
            "transisi": [x["nama"] for x in a.get("transisi", [])][:3],
            "filter": [x["nama"] for x in a.get("filter", [])][:2],
            "efek": [x["nama"] for x in a.get("efek_video", [])][:2],
            "musik": a.get("musik_saran", {}),
            "text_title": (t.get("text") or {}).get("title", ""),
        })
    return out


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


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # noqa: D401
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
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

    def do_GET(self):  # noqa: N802
        if self.path in ("/", "/index.html"):
            self._send(200, INDEX.read_bytes(), "text/html; charset=utf-8")
            return
        if self.path == "/api/state":
            self._json({"ok": True, "themes": _themes_payload(), "capcut_running": capcut_running() > 0,
                        "version": "0.1-t3"})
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
            if path == "/api/build":
                theme = body.get("theme")
                plan = body.get("plan")
                name = (body.get("name") or "").strip() or None
                with_music = bool(body.get("with_music", True))
                close_first = bool(body.get("close_capcut", False))
                l1 = (body.get("line1") or "").strip() or None
                l2 = body.get("line2")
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
                                          title_line1=l1, title_line2=l2)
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
