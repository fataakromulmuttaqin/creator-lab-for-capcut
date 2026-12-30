"""Deteksi dan fokus jendela CapCut, plus konversi koordinat."""
import ctypes
import time

# Harus dipanggil sebelum pyautogui diimpor agar koordinat akurat pada skala 125%/150%
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    pass

import psutil
import pyautogui
import pygetwindow as gw

pyautogui.PAUSE = 0.3
pyautogui.FAILSAFE = True  # geser mouse ke pojok kiri atas untuk menghentikan


def _is_capcut(win) -> bool:
    pid = ctypes.c_ulong()
    ctypes.windll.user32.GetWindowThreadProcessId(win._hWnd, ctypes.byref(pid))
    try:
        return psutil.Process(pid.value).name().lower() == "capcut.exe"
    except psutil.Error:
        return False


def focus():
    """Fokuskan CapCut. Error jika gagal, supaya klik tidak nyasar ke aplikasi lain."""
    active = gw.getActiveWindow()
    if active and _is_capcut(active):
        return active  # termasuk dialog milik CapCut
    wins = [w for w in gw.getAllWindows() if w.title and _is_capcut(w)]
    if not wins:
        raise RuntimeError("CapCut belum berjalan.")
    win = max(wins, key=lambda w: w.width * w.height)
    if win.isMinimized:
        win.restore()
    try:
        win.activate()
    except Exception:
        pass
    time.sleep(0.5)
    active = gw.getActiveWindow()
    if not active or not _is_capcut(active):
        raise RuntimeError("Gagal memfokuskan CapCut. Klik jendelanya sekali, lalu ulangi.")
    return active


def to_screen(x: int, y: int):
    """Ubah koordinat relatif jendela menjadi koordinat layar."""
    win = focus()
    if not (0 <= x < win.width and 0 <= y < win.height):
        raise ValueError(f"({x},{y}) di luar jendela CapCut {win.width}x{win.height}")
    return win.left + x, win.top + y
