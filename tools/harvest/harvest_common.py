"""Utilitas bersama panen: deteksi tombol '+' (lingkaran teal #00C1CD) di panel setelah kartu dipilih."""
from PIL import ImageGrab

TEAL_MIN_G, TEAL_MAX_G = 165, 235
TEAL_MIN_B, TEAL_MAX_B = 180, 245


def _teal_blobs(area=(0, 120, 670, 580)):
    im = ImageGrab.grab(bbox=area, all_screens=True).convert("RGB")
    px = im.load(); w, h = im.size
    mask = [[False] * w for _ in range(h)]
    for yy in range(h):
        for xx in range(w):
            r, g, b = px[xx, yy]
            if r < 90 and TEAL_MIN_G <= g <= TEAL_MAX_G and TEAL_MIN_B <= b <= TEAL_MAX_B and (g - r) > 90:
                mask[yy][xx] = True
    seen = [[False] * w for _ in range(h)]
    blobs = []
    for yy in range(h):
        for xx in range(w):
            if mask[yy][xx] and not seen[yy][xx]:
                st = [(xx, yy)]; seen[yy][xx] = True; pts = []
                while st:
                    cx, cy = st.pop(); pts.append((cx, cy))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and mask[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = True; st.append((nx, ny))
                xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
                if len(pts) >= 40 and 10 <= bw <= 44 and 10 <= bh <= 44:
                    ccx = (min(xs) + max(xs)) / 2 + area[0]
                    ccy = (min(ys) + max(ys)) / 2 + area[1]
                    blobs.append((ccx, ccy, len(pts), bw, bh))
    return blobs


def find_plus_near(x, y, area=(0, 120, 670, 580), max_dist=140):
    """Cari blob teal bulat (tombol '+') paling dekat ke titik (x,y) dalam area panel."""
    best = None
    for b in _teal_blobs(area):
        dist = ((b[0] - x) ** 2 + (b[1] - y) ** 2) ** 0.5
        if dist < max_dist and (best is None or dist < best[0]):
            best = (dist, b[0], b[1])
    if best:
        return (int(round(best[1])), int(round(best[2])), round(best[0], 1))
    return None


def find_plus_right(area=(540, 110, 672, 585)):
    """Tombol '+' di sisi kanan daftar audio (blob teal di area kanan)."""
    blobs = _teal_blobs(area)
    if not blobs:
        return None
    blobs.sort(key=lambda b: -b[2])
    b = blobs[0]
    return (int(round(b[0])), int(round(b[1])))
