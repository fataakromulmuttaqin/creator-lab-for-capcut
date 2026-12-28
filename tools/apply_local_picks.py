"""Copy hand-picked clips from the local Telegram footage folder into assets_bank themes."""
import json
import shutil
from pathlib import Path

SRC = Path(r"C:\Project Fata\telegram-download-ps-agency\telegram-download-ps-agency\video-ps-agency")
BANK = Path(r"C:\Project Fata\Capcut Creator\assets_bank")
INDEX = json.loads((BANK / "_local_footage_sheets" / "index_map.json").read_text(encoding="utf-8"))

PICKS = {
    "nd_weekend_newyork": {
        "slots": [638, 639, 493, 512, 738, 498, 637, 500, 494, 495],
        "notes": ["OPENING skyline", "DAY ONE times square", "CITY WALK street", "CAFE coffee flatlay", "BRIDGE brooklyn",
                  "DETAILS bike lane sign", "GOLDEN HOUR chrysler skyline", "CITY LIGHTS night street", "GOING HOME evening street", "SEE YOU crosswalk"],
    },
    "nd_coming_soon": {
        "slots": [147, 481, 150, 152, 151, 490],
        "notes": ["TEASER dark garage", "TEASER 2 bmw dark", "HERO lamborghini", "DETAIL rear", "CLIMAX supercar side", "CLOSING bmw sunset road"],
    },
    "nd_recap": {
        "slots": [730, 510, 784, 761, 535, 731, 717, 500, 507, 773, 783, 547],
        "notes": ["OPENING tram", "jan 03 coffee art", "jan 07 golden trees", "jan 11 dad & kid autumn", "jan 15 turquoise bay",
                  "jan 19 nyc street", "jan 23 boat wake", "jan 26 night street", "jan 29 window sunset", "jan 30 toddler autumn",
                  "jan 31 autumn park", "CLOSING beach sunset"],
    },
    "d_jj_foto": {
        "slots": [195, 500],
        "notes": ["FOTO 1 yellow lamborghini", "FOTO 2 nyc street"],
    },
    "d_quotes_galau": {
        "slots": [494, 513, 479],
        "notes": ["HUJAN evening street", "JALAN MALAM dusk palm street", "KAMAR GELAP classic car interior night"],
    },
    "d_jj_motor": {
        "slots": [169, 483, 485, 489, 171, 174, 490],
        "notes": ["OPENING bmw headlight", "ROAD 1 mountain road", "ROAD 2 coastal road", "DETAIL sunset rear",
                  "DROP A garage rear", "DROP B tail light", "SUNSET driving away"],
    },
}

for theme, cfg in PICKS.items():
    outdir = BANK / theme
    outdir.mkdir(parents=True, exist_ok=True)
    sources = []
    for i, (idx, note) in enumerate(zip(cfg["slots"], cfg["notes"])):
        meta = INDEX[str(idx)]
        src = SRC / meta["name"]
        if not src.is_file():
            raise FileNotFoundError(src)
        dst = outdir / f"slot_{i:02d}.mp4"
        shutil.copy2(src, dst)
        sources.append({"slot": i, "note": note, "index": idx, "source_file": meta["name"],
                        "resolution": meta["res"], "duration": meta["dur"]})
        print(f"{theme}/slot_{i:02d}.mp4 <- #{idx} {meta['name']} ({meta['res']}, {meta['dur']}s)")
    (outdir / "sources.json").write_text(json.dumps(sources, indent=2, ensure_ascii=False), encoding="utf-8")
print("done")
