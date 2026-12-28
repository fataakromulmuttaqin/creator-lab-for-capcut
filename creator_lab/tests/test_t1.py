"""Fixture test T1 — auto-pick Level 1 (unittest, tanpa pytest).

Jalankan dari folder Capcut Creator:  python -m unittest creator_lab.tests.test_t1 -v
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from creator_lab.core import assign, l1  # noqa: E402
from creator_lab.core.plan import build_plan  # noqa: E402


def make_photo(path: Path, c1, c2, seed: int = 0, size=(1080, 1920), blur: int = 0, dark: bool = False):
    w, h = size
    rng = np.random.default_rng(seed)
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    a = np.array(c1, np.float32)[None, None, :]
    b = np.array(c2, np.float32)[None, None, :]
    arr = a * (1 - y) + b * y
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for _ in range(14):
        x0 = int(rng.integers(0, w - 240))
        y0 = int(rng.integers(0, h - 240))
        r = int(rng.integers(80, 240))
        col = tuple(int(v) for v in rng.integers(0, 256, 3))
        d.ellipse([x0, y0, x0 + r, y0 + r], fill=col)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    arr = np.asarray(im).astype(np.float32)
    arr = arr + rng.integers(-16, 17, (h, w, 3)).astype(np.float32)
    if dark:
        arr = arr * 0.07
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(path, quality=93)


def make_video(path: Path, src: str, dur: float = 4.0, size: str = "720x1280", rate: int = 12):
    if src.startswith("color"):
        lavfi = f"color=c=black:s={size}:r={rate}:d={dur}"
    else:
        lavfi = f"{src}=size={size}:rate={rate}:duration={dur}"
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", lavfi,
           "-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "ultrafast", str(path)]
    subprocess.run(cmd, check=True)


class T1Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="creator_lab_t1_"))
        os.environ["CREATORLAB_CACHE"] = str(cls.tmp / "cache")
        a = cls.tmp / "photos"
        a.mkdir()
        make_photo(a / "img_a.jpg", (255, 90, 40), (255, 200, 60), seed=1)      # hangat
        make_photo(a / "img_b.jpg", (30, 160, 250), (20, 60, 200), seed=2)      # biru
        make_photo(a / "img_c.jpg", (250, 60, 140), (120, 20, 200), seed=3)     # pink/ungu
        make_photo(a / "img_d.jpg", (40, 220, 120), (240, 240, 80), seed=4)     # hijau/kuning
        make_photo(a / "img_blur.jpg", (255, 90, 40), (255, 200, 60), seed=1, blur=28)
        make_photo(a / "img_dark.jpg", (255, 90, 40), (255, 200, 60), seed=1, dark=True)
        make_photo(a / "img_lowres.jpg", (255, 90, 40), (255, 200, 60), seed=5, size=(320, 480))
        shutil.copy2(a / "img_a.jpg", a / "img_dup.jpg")
        cls.photo_dir = a

        b = cls.tmp / "mix"
        b.mkdir()
        make_photo(b / "p1.jpg", (255, 90, 40), (255, 200, 60), seed=11)
        make_photo(b / "p2.jpg", (30, 160, 250), (20, 60, 200), seed=12)
        make_video(b / "v_good1.mp4", "testsrc2", 4.0)
        make_video(b / "v_good2.mp4", "testsrc2", 5.0, rate=12)
        make_video(b / "v_black.mp4", "color=c=black", 4.0)
        make_video(b / "v_short.mp4", "testsrc2", 0.4)
        cls.mix_dir = b

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)


class TestPhotos(T1Base):
    def test_plan_minimal_picks_sharp_and_is_deterministic(self):
        p1 = build_plan("minimal_aesthetic", self.photo_dir, seed=42, use_cache=False)
        self.assertEqual(p1["ringkasan"]["slot_terisi"], 4)
        chosen = {s["file"] for s in p1["slots"]}
        self.assertEqual(chosen, {"img_a.jpg", "img_b.jpg", "img_c.jpg", "img_d.jpg"})
        self.assertTrue(any(x["file"] == "img_dup.jpg" and "duplikat" in x["alasan"] for x in p1["skip"]))
        # semua skor masuk akal
        for s in p1["slots"]:
            self.assertGreaterEqual(s["skor"]["final"], 0)
            self.assertLessEqual(s["skor"]["final"], 101)
            for k in ("sharpness", "exposure", "colorfulness", "warmth", "motion"):
                self.assertGreaterEqual(s["metrik"][k], 0.0)
                self.assertLessEqual(s["metrik"][k], 1.0)
        # determinisme seed sama
        p2 = build_plan("minimal_aesthetic", self.photo_dir, seed=42, use_cache=False)
        self.assertEqual([s["file"] for s in p1["slots"]], [s["file"] for s in p2["slots"]])
        # seed beda tetap valid & 4 slot terisi
        p3 = build_plan("minimal_aesthetic", self.photo_dir, seed=7, use_cache=False)
        self.assertEqual(p3["ringkasan"]["slot_terisi"], 4)

    def test_blur_and_dark_score_lower_than_sharp(self):
        p = build_plan("note_to_myself", self.photo_dir, seed=42, use_cache=False)  # 4 slot
        self.assertEqual(p["ringkasan"]["slot_terisi"], 4)
        chosen = {s["file"] for s in p["slots"]}
        self.assertNotIn("img_blur.jpg", chosen)
        self.assertNotIn("img_dark.jpg", chosen)
        self.assertNotIn("img_lowres.jpg", chosen)   # normal pool cukup -> low_res tidak dipakai

    def test_shortage_uses_lowres_and_warns(self):
        # tema butuh 14 slot (travel_dump) tapi foto hanya 7 kandidat -> kurang -> warnings
        p = build_plan("travel_dump", self.photo_dir, seed=42, use_cache=False)
        self.assertEqual(p["ringkasan"]["slot_terisi"], 7)   # 7 kandidat (tanpa dup)
        self.assertTrue(any("kekurangan" in w or "resolusi rendah" in w for w in p["warnings"]))
        self.assertTrue(any(s.get("pool") == "lowres" for s in p["slots"]))


class TestVideo(T1Base):
    def test_video_filters_and_windows(self):
        p = build_plan("daily_vlog", self.mix_dir, seed=42, use_cache=False)  # 9 slot
        rej = {d["file"]: d["alasan"] for d in p["ditolak"]}
        self.assertIn("v_black.mp4", rej)
        self.assertIn("gelap", rej["v_black.mp4"])
        self.assertIn("v_short.mp4", rej)
        self.assertIn("< 1 dtk", rej["v_short.mp4"])
        chosen = [s for s in p["slots"] if s["tipe"] == "video"]
        self.assertGreaterEqual(len(chosen), 1)
        for s in chosen:
            self.assertIn("best_window", s)
            bw = s["best_window"]
            self.assertLess(bw["start"], bw["end"])
        self.assertTrue(any(w.startswith("slot") for w in p["warnings"]))  # 9 slot < 4 kandidat lolos

    def test_metrics_video_motion_positive(self):
        # tes fungsi analyze langsung: video bergerak -> motion > 0
        from creator_lab.core import ingest
        mf = ingest.load_media(self.mix_dir / "v_good1.mp4", "video", with_frames=True)
        self.assertGreater(len(mf.frames), 1)
        m = l1.analyze(mf.frames, "video")
        self.assertGreater(m["motion"], 0.05)
        self.assertGreater(m["sharpness"], 0.1)
        mfb = ingest.load_media(self.mix_dir / "v_black.mp4", "video", with_frames=True)
        mb = l1.analyze(mfb.frames, "video")
        self.assertLess(mb["mean_luma"], 0.08)
        self.assertLess(mb["motion_raw"], 0.01)


class TestOrdering(unittest.TestCase):
    def _ent(self, name, captured, energy):
        m = {"motion": energy, "colorfulness": 0.0, "warmth": 0.0, "hue_mean_deg": 0.0}
        return {"asset": {"mf": type("X", (), {"captured_at": captured, "name": name})(), "m": m}}

    def test_chronology(self):
        es = [self._ent("b.jpg", "2026-01-02T00:00:00", 0), self._ent("a.jpg", "2026-01-01T00:00:00", 0),
              self._ent("c.jpg", None, 0)]
        out = assign.order_entries(es, "chronology")
        self.assertEqual([e["asset"]["mf"].name for e in out], ["a.jpg", "b.jpg", "c.jpg"])

    def test_energy_arc_mountain(self):
        es = [self._ent(f"{i}.jpg", None, v) for i, v in enumerate([0.1, 0.9, 0.5, 0.3, 0.7])]
        out = assign.order_entries(es, "energy_arc")
        vals = [e["asset"]["m"]["motion"] for e in out]
        self.assertEqual(vals, [0.1, 0.3, 0.5, 0.9, 0.7])  # naik lalu turun (sisa dibalik)

    def test_warm_to_cool(self):
        es = [{"asset": {"mf": type("X", (), {"captured_at": None, "name": f"{w}.jpg"})(), "m": {"warmth": w}}} for w in (0.2, 0.8, 0.5)]
        out = assign.order_entries(es, "warm_to_cool")
        self.assertEqual([e["asset"]["m"]["warmth"] for e in out], [0.8, 0.5, 0.2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
