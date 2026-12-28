import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SHEETS = Path(r"C:\Project Fata\Capcut Creator\assets_bank\_local_footage_sheets")
FRAMES = Path(r"C:\Users\asus_\AppData\Local\Temp\opencode\local-footage-frames")
OUT = Path(r"C:\Project Fata\Capcut Creator\evidence\10_local_footage_picks_shortlist.jpg")
idx_map = json.loads((SHEETS / "index_map.json").read_text(encoding="utf-8"))

PICKS = {
    "ND-B Weekend (NYC)": [(0, 638), (1, 639), (2, 493), (3, 512), (4, 738), (5, 498), (6, 637), (7, 500), (8, 494), (9, 495)],
    "ND-C Coming Soon": [(0, 147), (1, 481), (2, 150), (3, 152), (4, 151), (5, 490)],
    "ND-E Recap": [(0, 730), (1, 510), (2, 784), (3, 761), (4, 535), (5, 731), (6, 717), (7, 500), (8, 507), (9, 773), (10, 783), (11, 547)],
    "D-A JJ Loop": [(0, 195), (1, 500)],
    "D-B Quotes": [(0, 494), (1, 513), (2, 479)],
    "D-D JJ Motor": [(0, 169), (1, 483), (2, 485), (3, 489), (4, 171), (5, 174), (6, 490)],
}
NEED = {
    "ND-B Weekend (NYC)": [2.0, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5, 2.0, 2.0],
    "ND-C Coming Soon": [1.5, 1.5, 5.0, 5.0, 4.0, 3.0],
    "ND-E Recap": [2.0] + [2.0] * 10 + [2.0],
    "D-A JJ Loop": [1.8, 0.5],
    "D-B Quotes": [4.0, 4.0, 4.0],
    "D-D JJ Motor": [2.0, 2.0, 2.0, 2.0, 0.5, 0.5, 3.0],
}

problems = []
for pat, items in PICKS.items():
    for k, (slot, idx) in enumerate(items):
        m = idx_map[str(idx)]
        need = NEED[pat][k]
        ok = m["dur"] >= need + 0.05
        if not ok:
            problems.append(f"{pat} slot {slot} idx {idx}: dur {m['dur']} < need {need}")
        print(f"{pat:<22} slot {slot:>2} -> #{idx:<3} {m['name']}  {m['res']}  {m['dur']}s (need {need}s) {'OK' if ok else 'SHORT'}")
print("PROBLEMS:", problems or "none")

cols, cw, ch = 6, 180, 320
all_items = [(pat, slot, idx) for pat, items in PICKS.items() for slot, idx in items]
rows = (len(all_items) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * ch), (12, 12, 16))
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)
for n, (pat, slot, idx) in enumerate(all_items):
    x, y = (n % cols) * cw, (n // cols) * ch
    fp = FRAMES / f"{idx:04d}.jpg"
    if fp.is_file():
        sheet.paste(Image.open(fp).convert("RGB").resize((cw, ch)), (x, y))
    label = f"#{idx} {pat.split()[0]}-{slot}"
    tw = draw.textlength(label, font=font)
    draw.rectangle((x, y, x + tw + 8, y + 22), fill=(0, 0, 0))
    draw.text((x + 4, y + 1), label, font=font, fill=(255, 255, 90))
sheet.save(OUT, "JPEG", quality=85)
print("sheet:", OUT)
