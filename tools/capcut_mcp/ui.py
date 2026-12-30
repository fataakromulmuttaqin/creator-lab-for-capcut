"""Tool otomatisasi layar."""
import io
import os
import subprocess
import time

from window import focus, to_screen, pyautogui
import pyperclip
from mcp.server.fastmcp import Image

BASE = os.path.dirname(os.path.abspath(__file__))
BUTTONS = os.path.join(BASE, "buttons")
CAPCUT_EXE = os.environ.get(
    "CAPCUT_EXE", os.path.expandvars(r"%LOCALAPPDATA%\CapCut\Apps\CapCut.exe"))


def open_capcut() -> str:
    """Buka CapCut bila belum berjalan, lalu fokuskan."""
    try:
        focus()
        return "CapCut sudah aktif."
    except RuntimeError:
        if not os.path.exists(CAPCUT_EXE):
            return f"CapCut.exe tidak ada di {CAPCUT_EXE}. Atur env CAPCUT_EXE."
        subprocess.Popen([CAPCUT_EXE])
        time.sleep(10)
        focus()
        return "CapCut dibuka."


def see_screen():
    """Screenshot jendela CapCut. Koordinat piksel gambar = koordinat untuk click/drag."""
    w = focus()
    img = pyautogui.screenshot(region=(w.left, w.top, w.width, w.height))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return [f"Ukuran jendela: {w.width}x{w.height}", Image(data=buf.getvalue(), format="png")]


def click(x: int, y: int, button: str = "left", clicks: int = 1) -> str:
    """Klik pada koordinat jendela. button: left/right/middle, clicks=2 untuk dobel klik."""
    pyautogui.click(*to_screen(x, y), clicks=clicks, button=button, interval=0.1)
    return "OK"


def drag(x1: int, y1: int, x2: int, y2: int, duration: float = 0.8) -> str:
    """Geser mouse, mis. memindahkan klip ke timeline atau memotong durasi."""
    start, end = to_screen(x1, y1), to_screen(x2, y2)
    pyautogui.moveTo(*start)
    pyautogui.dragTo(*end, duration=duration, button="left")
    return "OK"


def scroll(x: int, y: int, amount: int, ctrl: bool = False) -> str:
    """Scroll di posisi tertentu (positif = atas). ctrl=True untuk zoom timeline."""
    pyautogui.moveTo(*to_screen(x, y))
    if ctrl:
        pyautogui.keyDown("ctrl")
    try:
        pyautogui.scroll(amount)
    finally:
        if ctrl:
            pyautogui.keyUp("ctrl")
    return "OK"


def type_text(text: str, replace: bool = False) -> str:
    """Tempel teks (mendukung Unicode/emoji) ke kolom aktif. replace=True menimpa isi."""
    focus()
    pyperclip.copy(text)
    if replace:
        pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "v")
    return "OK"


def hotkey(keys: str) -> str:
    """Tekan shortcut, mis. 'ctrl+b', 'ctrl+z', 'space', 'delete'."""
    parts = [k.strip().lower() for k in keys.split("+")]
    if "win" in parts or parts in (["alt", "tab"], ["ctrl", "esc"]):
        return "Shortcut sistem diblokir."
    focus()
    pyautogui.hotkey(*parts)
    return "OK"


def click_image(name: str, timeout: float = 10, confidence: float = 0.85) -> str:
    """Klik tombol berdasarkan gambar referensi di folder buttons/."""
    path = os.path.join(BUTTONS, os.path.basename(name))
    if not os.path.exists(path):
        return f"Gambar tidak ada: {path}"
    end = time.time() + timeout
    while time.time() < end:
        focus()
        try:
            pos = pyautogui.locateCenterOnScreen(path, confidence=confidence)
        except pyautogui.ImageNotFoundException:
            pos = None
        if pos:
            pyautogui.click(pos)
            return "OK"
        time.sleep(0.5)
    return "Tidak ditemukan."


def save_button(name: str, x: int, y: int, width: int, height: int) -> str:
    """Simpan potongan jendela sebagai gambar referensi tombol."""
    sx, sy = to_screen(x, y)
    path = os.path.join(BUTTONS, os.path.basename(name))
    pyautogui.screenshot(region=(sx, sy, width, height)).save(path)
    return f"Disimpan: {path}"


ALL = [open_capcut, see_screen, click, drag, scroll, type_text, hotkey, click_image, save_button]
