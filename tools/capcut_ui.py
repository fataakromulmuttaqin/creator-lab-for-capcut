"""Tiny helper to drive the CapCut desktop window during compatibility tests."""
import ctypes
import time
from pathlib import Path

import uiautomation as auto
from PIL import ImageGrab

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

OUT = Path(r"C:\Users\asus_\AppData\Local\Temp\opencode\capcut-shots")
OUT.mkdir(parents=True, exist_ok=True)

user32 = ctypes.windll.user32

VK = {
    "alt": 0x12, "f4": 0x73, "esc": 0x1B, "enter": 0x0D, "tab": 0x09,
    "ctrl": 0x11, "shift": 0x10, "space": 0x20, "backspace": 0x08,
    "delete": 0x2E, "home": 0x24, "end": 0x23, "left": 0x25, "up": 0x26,
    "right": 0x27, "down": 0x28,
}


def find_window(timeout=5.0):
    auto.SetGlobalSearchTimeout(timeout)
    # main CapCut window: class contains MainWindow and name CapCut (or process CapCut.exe)
    cond = lambda c, d: d == 1 and "MainWindow_QMLTYPE" in (c.ClassName or "")
    win = auto.WindowControl(searchDepth=1, Compare=cond)
    if win.Exists(timeout):
        return win
    # fallbacks: dialogs / child windows belonging to CapCut process
    return None


def all_capcut_windows():
    auto.SetGlobalSearchTimeout(1)
    root = auto.GetRootControl()
    out = []
    for c in root.GetChildren():
        try:
            if "capcut" in (c.ClassName or "").lower() or c.Name in ("CapCut",):
                out.append(c)
        except Exception:
            pass
    return out


def focus(timeout=5.0):
    """Bring the current CapCut window to the foreground (Alt trick bypasses the foreground lock)."""
    win = find_any_window(timeout)
    if win is None:
        return None
    h = win.NativeWindowHandle
    user32.keybd_event(0x12, 0, 0, 0)
    user32.SetForegroundWindow(h)
    user32.keybd_event(0x12, 0, 2, 0)
    time.sleep(0.5)
    return win


def bring_front(timeout=5.0):
    """Robust foreground: AttachThreadInput + SetForegroundWindow, fallback to Alt trick."""
    win = find_any_window(timeout)
    if win is None:
        return None
    h = win.NativeWindowHandle
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    fg = user32.GetForegroundWindow()
    if fg != h:
        fg_tid = user32.GetWindowThreadProcessId(fg, None)
        cur_tid = kernel32.GetCurrentThreadId()
        user32.AttachThreadInput(cur_tid, fg_tid, True)
        user32.BringWindowToTop(h)
        user32.SetForegroundWindow(h)
        user32.SetFocus(h)
        user32.AttachThreadInput(cur_tid, fg_tid, False)
        time.sleep(0.3)
    if user32.GetForegroundWindow() != h:
        user32.keybd_event(0x12, 0, 0, 0)
        user32.SetForegroundWindow(h)
        user32.keybd_event(0x12, 0, 2, 0)
        time.sleep(0.3)
    time.sleep(0.3)
    return win


def activate():
    win = bring_front()
    if win is None:
        return None
    try:
        win.SetTopmost(False)
    except Exception as e:
        print("activate err", e)
    time.sleep(0.3)
    return win


def find_any_window(timeout=5.0):
    auto.SetGlobalSearchTimeout(timeout)
    for cls in ("MainWindow_QMLTYPE", "HomePageX_QMLTYPE", "HomePage"):
        win = auto.WindowControl(searchDepth=1, Compare=lambda c, d, cls=cls: cls in (c.ClassName or ""))
        if win.Exists(timeout if cls.startswith("Main") else 0.5):
            return win
    return None


def rect():
    win = find_any_window()
    if win is None:
        return None
    r = win.BoundingRectangle
    return (r.left, r.top, r.right, r.bottom)


def shot_any(name, margin=0):
    r = rect()
    if r is None:
        print("no window")
        return None
    im = ImageGrab.grab(bbox=(r[0] - margin, r[1] - margin, r[2] + margin, r[3] + margin), all_screens=True)
    p = OUT / f"{name}.png"
    im.save(p)
    print("saved", p, im.size)
    return p


def shot(name, window_only=True):
    if window_only:
        r = rect()
        if r is None:
            print("no window")
            return None
        im = ImageGrab.grab(bbox=r, all_screens=True)
    else:
        im = ImageGrab.grab(all_screens=True)
    p = OUT / f"{name}.png"
    im.save(p)
    print("saved", p, im.size)
    return p


def click(x, y, wait=0.5, double=False):
    r = rect()
    ax, ay = r[0] + x, r[1] + y
    user32.SetCursorPos(int(ax), int(ay))
    time.sleep(0.1)
    user32.mouse_event(2, 0, 0, 0, 0)  # left down
    user32.mouse_event(4, 0, 0, 0, 0)  # left up
    if double:
        time.sleep(0.08)
        user32.mouse_event(2, 0, 0, 0, 0)
        user32.mouse_event(4, 0, 0, 0, 0)
    time.sleep(wait)


def move(x, y):
    r = rect()
    user32.SetCursorPos(int(r[0] + x), int(r[1] + y))


def key(name, wait=0.4):
    vk = VK[name] if isinstance(name, str) else name
    user32.keybd_event(vk, 0, 0, 0)
    time.sleep(0.03)
    user32.keybd_event(vk, 0, 2, 0)
    time.sleep(wait)


def hotkey(mod, name, wait=0.6):
    m = VK[mod] if isinstance(mod, str) else mod
    vk = VK[name] if isinstance(name, str) else name
    user32.keybd_event(m, 0, 0, 0)
    time.sleep(0.03)
    user32.keybd_event(vk, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(vk, 0, 2, 0)
    time.sleep(0.03)
    user32.keybd_event(m, 0, 2, 0)
    time.sleep(wait)


if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "shot"
    if cmd == "shot":
        activate()
        shot(sys.argv[2] if len(sys.argv) > 2 else "shot")
    elif cmd == "click":
        activate()
        click(int(sys.argv[2]), int(sys.argv[3]), double=("--double" in sys.argv))
    elif cmd == "key":
        activate()
        key(sys.argv[2])
    elif cmd == "hotkey":
        activate()
        hotkey(sys.argv[2], sys.argv[3])
    elif cmd == "list":
        for w in all_capcut_windows():
            print(w.Name, w.ClassName, w.ProcessId, w.BoundingRectangle)
