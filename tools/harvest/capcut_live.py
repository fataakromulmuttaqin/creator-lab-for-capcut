"""Helper untuk Fase 3 panen aset via UI CapCut Desktop."""
import ctypes, json, os, subprocess, sys, time
from PIL import ImageGrab

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
user32 = ctypes.windll.user32
EXE = r"C:\Users\asus_\AppData\Local\CapCut\Apps\10.1.0.4336\CapCut.exe"
DRAFTS = r"C:\Users\asus_\AppData\Local\CapCut\User Data\Projects\com.lveditor.draft"
LAB = os.path.join(DRAFTS, "TEMPLA LAB")
LAB_JSON = os.path.join(LAB, "draft_content.json")
SHOTS = r"C:\Users\asus_\AppData\Local\Temp\opencode\capcut-shots"
os.makedirs(SHOTS, exist_ok=True)


def windows():
    """Return list of (hwnd, title, class, rect) for visible top-level CapCut windows."""
    res = []
    EnumWindowsProc = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    pid = None
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout
    pids = set()
    for l in out.strip().splitlines():
        parts = l.split('","')
        if len(parts) >= 2 and "CapCut" in parts[0]:
            try: pids.add(int(parts[1].strip('"')))
            except Exception: pass
    def cb(hwnd, _):
        wpid = ctypes.c_ulong()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(wpid))
        if wpid.value in pids and user32.IsWindowVisible(hwnd):
            cls = ctypes.create_unicode_buffer(256); user32.GetClassNameW(hwnd, cls, 256)
            if "Qt622QWindow" in cls.value or "MainWindow" in cls.value:
                import ctypes.wintypes as wt
                rr = wt.RECT(); user32.GetWindowRect(hwnd, ctypes.byref(rr))
                res.append((hwnd, "", cls.value, (rr.left, rr.top, rr.right, rr.bottom)))
        return True
    user32.EnumWindows(EnumWindowsProc(cb), 0)
    return res


def procs():
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout
    return len([l for l in out.strip().splitlines() if "CapCut.exe" in l])


def click(x, y, wait=0.5, double=False, button="left"):
    user32.SetCursorPos(int(x), int(y)); time.sleep(0.15)
    down, up = (2, 4) if button == "left" else (8, 16)
    user32.mouse_event(down, 0, 0, 0, 0); time.sleep(0.03); user32.mouse_event(up, 0, 0, 0, 0)
    if double:
        time.sleep(0.08)
        user32.mouse_event(down, 0, 0, 0, 0); time.sleep(0.03); user32.mouse_event(up, 0, 0, 0, 0)
    time.sleep(wait)


def move(x, y, wait=0.2):
    user32.SetCursorPos(int(x), int(y)); time.sleep(wait)


def wheel(x, y, clicks, wait=0.4):
    """clicks negative = scroll down (content moves up)."""
    user32.SetCursorPos(int(x), int(y)); time.sleep(0.1)
    for _ in range(abs(clicks)):
        user32.mouse_event(0x0800, 0, 0, ctypes.c_uint(-120 * (1 if clicks < 0 else -1)).value, 0)
        time.sleep(0.08)
    time.sleep(wait)


def key(vk, wait=0.4):
    user32.keybd_event(vk, 0, 0, 0); time.sleep(0.03); user32.keybd_event(vk, 0, 2, 0); time.sleep(wait)


def hotkey(mod_vk, vk, wait=0.5):
    user32.keybd_event(mod_vk, 0, 0, 0); time.sleep(0.03)
    user32.keybd_event(vk, 0, 0, 0); time.sleep(0.05)
    user32.keybd_event(vk, 0, 2, 0); time.sleep(0.03)
    user32.keybd_event(mod_vk, 0, 2, 0); time.sleep(wait)


def fg(hwnd=None):
    if hwnd is None:
        hwnd = user32.GetForegroundWindow()
    user32.keybd_event(0x12, 0, 0, 0)
    user32.SetForegroundWindow(int(hwnd))
    user32.keybd_event(0x12, 0, 2, 0)
    time.sleep(0.35)
    return user32.GetForegroundWindow() == hwnd


def shot(name, rect=None, scale=1.0):
    if rect is None:
        rect = (0, 0, 1920, 1080)
    im = ImageGrab.grab(bbox=rect, all_screens=True)
    if scale != 1.0:
        im = im.resize((int(im.size[0] * scale), int(im.size[1] * scale)))
    p = os.path.join(SHOTS, name)
    im.save(p)
    return p


def editor_rect():
    ws = [w for w in windows() if "Qt622QWindowIcon" in w[2]]
    big = [w for w in ws if (w[3][2] - w[3][0]) > 900 and (w[3][3] - w[3][1]) > 500]
    if not big:
        return None, None
    w = max(big, key=lambda x: (x[3][2] - x[3][0]) * (x[3][3] - x[3][1]))
    r = w[3]
    # konten = rect + 8 (margin bayangan) saat maximized
    if r[0] <= -7 and r[1] <= -7:
        return w[0], (0, 0, 1920, 1032)
    return w[0], (r[0] + 8, r[1] + 8, r[0] + 8 + 1920, r[1] + 8 + 1032)


def open_lab():
    """Launch CapCut (if needed) and open the TEMPLA LAB draft (first card at Home)."""
    if procs() == 0:
        subprocess.Popen([EXE])
        time.sleep(17)
    ws = windows()
    print("windows:", [(w[0], w[2], w[3]) for w in ws])
    # click first card on Home
    home = [w for w in ws if "Qt622QWindowIcon" in w[2] and (w[3][2] - w[3][0]) > 900]
    if not home:
        print("no home/editor window"); return False
    h = max(home, key=lambda x: (x[3][2] - x[3][0]) * (x[3][3] - x[3][1]))
    r = h[3]; cw = r[2] - r[0]; ch = r[3] - r[1]
    if cw > 1500 and ch > 900 and r[0] < 0:
        # already editor? check if lab open
        print("big window already open at", r)
        return True
    fg(h[0])
    if cw > 1600:
        tx, ty = r[0] + 318, r[1] + 782
    else:
        tx, ty = r[0] + 284, r[1] + 765
    click(tx, ty, wait=0.3, double=True)
    time.sleep(30)
    ws = windows()
    print("after open:", [(w[0], w[2], w[3]) for w in ws])
    hwnd, rect = editor_rect()
    if hwnd is None:
        print("editor not found"); return False
    print("editor hwnd", hwnd, "rect", rect)
    if rect == (0, 0, 1920, 1032):
        fg(hwnd)
    return True


def read_lab():
    with open(LAB_JSON, encoding="utf-8") as f:
        return json.load(f)


def lab_summary(data=None):
    if data is None:
        data = read_lab()
    m = data.get("materials", {})
    tr = [(t.get("name"), t.get("resource_id"), t.get("effect_id"), t.get("duration")) for t in m.get("transitions", [])]
    ef = [(e.get("name"), e.get("resource_id"), e.get("effect_id"), e.get("type"), e.get("value")) for e in m.get("effects", [])]
    ve = [(e.get("name"), e.get("resource_id"), e.get("effect_id"), e.get("type")) for e in m.get("video_effects", [])]
    tx = [(t.get("font_name"), t.get("font_title"), t.get("font_id"), t.get("font_resource_id"), os.path.basename(str(t.get("font_path")))) for t in m.get("texts", [])]
    an = []
    for a in m.get("material_animations", []):
        for x in a.get("animations", []):
            an.append((x.get("name"), x.get("type"), x.get("resource_id"), x.get("duration")))
    return {"transitions": tr, "effects": ef, "video_effects": ve, "texts_font": tx, "anims": an}


if __name__ == "__main__":
    print("procs:", procs())
    for w in windows():
        print(w)
