"""Analisis musik untuk pemilihan lagu & editing beat-sync.

Pakai:
    python tools/music_analyze.py "<lagu.mp3>" [--beat "<file.beat>"] [--json out.json]
    python tools/music_analyze.py "<lagu.mp3>" --beat "<file.beat>" --grid half --limit 24

Yang dihasilkan:
- durasi, BPM (dari file .beat CapCut jika ada, atau estimasi onset-autokorelasi),
  regularitas beat, struktur bar (dari nilai beat), kurva energi (RMS per detik, dBFS),
  peta seksi (intro / build / puncak / outro), momen puncak & sepi,
  grid potongan (beat / half-beat / bar) siap dipakai untuk montage & penempatan transisi.

Sumber file .beat CapCut: setelah lagu library ditambahkan ke draft lewat UI CapCut, CapCut
meng-cache mp3 + <hash>.beat (+ path & beats_url tercatat di draft_content.json materials.beats).
Isi .beat: {"time":[ms...], "value":[1-4...], "energy":[...]} (200 beat pertama).
"""
import argparse
import json
import statistics
import subprocess
import sys
from pathlib import Path

import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def run(cmd):
    return subprocess.run(cmd, capture_output=True, check=True)


def ffprobe_duration(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1",
                        str(path)], capture_output=True, text=True, check=True)
    return float(p.stdout.strip())


def load_pcm(path, sr=22050):
    p = run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"])
    x = np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    return x, sr


def rms_db_per_second(x, sr, step=1.0):
    n = int(sr * step)
    out = []
    for i in range(0, len(x), n):
        chunk = x[i:i + n]
        if len(chunk) < n // 2:
            break
        rms = float(np.sqrt(np.mean(chunk * chunk) + 1e-12))
        out.append(round(20 * np.log10(rms + 1e-9), 1))
    return out


def onset_tempo(x, sr):
    """Estimasi BPM kasar dari autokorelasi onset envelope (tanpa .beat)."""
    hop = int(sr * 0.01)
    win = int(sr * 0.02)
    frames = max(0, (len(x) - win) // hop)
    if frames < 50:
        return None, []
    env = np.empty(frames, dtype=np.float32)
    for i in range(frames):
        c = x[i * hop:i * hop + win]
        env[i] = float(np.sqrt(np.mean(c * c) + 1e-12))
    onset = np.maximum(0, np.diff(env))
    onset = onset - onset.mean()
    if not np.any(onset):
        return None, []
    ac = np.correlate(onset, onset, mode="full")[len(onset) - 1:]
    # lag 0.30s..1.20s -> BPM 50..200
    lo = int(0.30 / 0.01)
    hi = min(len(ac) - 2, int(1.20 / 0.01))
    lag = lo + int(np.argmax(ac[lo:hi]))
    period = lag * 0.01
    bpm = 60.0 / period
    beats = [round(i * period, 3) for i in range(int(len(x) / sr / period) + 1)]
    return round(bpm, 1), beats


def load_beat(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    t = [v / 1000.0 for v in d.get("time", [])]
    val = d.get("value", [])
    en = d.get("energy", [])
    return t, val, en


def section_map(rms, dur):
    if not rms:
        return []
    mx = max(rms)
    med = statistics.median(rms)
    # smooth 3s
    sm = []
    for i in range(len(rms)):
        w = rms[max(0, i - 1):i + 2]
        sm.append(sum(w) / len(w))
    th_hi = mx - 3.0
    th_lo = max(mx - 10.0, med - 6.0)
    labels = []
    for v in sm:
        if v >= th_hi:
            labels.append("PUNCAK")
        elif v <= th_lo:
            labels.append("SEPI")
        else:
            labels.append("SEDANG")
    # compress runs
    runs = []
    start = 0
    for i in range(1, len(labels) + 1):
        if i == len(labels) or labels[i] != labels[start]:
            runs.append((start, i, labels[start]))
            start = i
    return [{"start": a, "end": b, "label": lab, "peak_db": max(rms[a:b]), "mean_db": round(sum(rms[a:b]) / (b - a), 1)}
            for a, b, lab in runs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--beat", default=None, help="file .beat CapCut (opsional)")
    ap.add_argument("--json", default=None)
    ap.add_argument("--grid", choices=["beat", "half", "bar"], default=None)
    ap.add_argument("--limit", type=int, default=24)
    ap.add_argument("--offset", type=float, default=0.0, help="mulai grid dari detik ini")
    args = ap.parse_args()

    path = Path(args.audio)
    dur = ffprobe_duration(path)
    x, sr = load_pcm(path)
    rms = rms_db_per_second(x, sr)
    info = {"file": str(path), "duration": round(dur, 2), "rms_db_per_sec": rms}

    # beats
    beats, values, energies = [], [], []
    if args.beat:
        beats, values, energies = load_beat(args.beat)
        info["beat_source"] = args.beat
    if len(beats) >= 4:
        diffs = [round(b - a, 4) for a, b in zip(beats, beats[1:])]
        med = statistics.median(diffs)
        info["bpm"] = round(60.0 / med, 2)
        info["beat_interval_sec"] = med
        info["beat_regularity_ms"] = round(statistics.pstdev(diffs) * 1000, 1)
        info["beats_count"] = len(beats)
        info["beats_first_last"] = [beats[0], beats[-1]]
        # bar inference: cari nilai yang muncul tiap 4 beat konsisten
        if values:
            from collections import Counter
            cnt = Counter(values[:64])
            info["beat_value_counts"] = dict(cnt)
            # posisi nilai paling "bass" (biasanya downbeat) -> nilai yg paling sering di indeks %4==0
            best_val, best_score = None, -1
            for v in set(values):
                scores = []
                for ph in range(4):
                    idx = [i for i in range(len(values)) if i % 4 == ph]
                    scores.append(sum(1 for i in idx if values[i] == v) / max(1, len(idx)))
                sc = max(scores)
                if sc > best_score:
                    best_score, best_val = sc, v
            info["downbeat_value_guess"] = best_val
            info["downbeat_phase_guess"] = int(np.argmax([
                sum(1 for i in range(len(values)) if i % 4 == ph and values[i] == best_val) for ph in range(4)]))
        # energy per value from .beat
        if energies and values:
            byval = {}
            for v, e in zip(values, energies):
                byval.setdefault(v, []).append(e)
            info["capcut_energy_by_value"] = {str(k): round(sum(vv) / len(vv), 1) for k, vv in sorted(byval.items())}
    else:
        bpm, beats = onset_tempo(x, sr)
        info["bpm"] = bpm
        info["beat_source"] = "onset-autocorrelation (estimasi)"
        info["beats_count"] = len(beats)
        med = (60.0 / bpm) if bpm else None
        info["beat_interval_sec"] = round(med, 4) if med else None
        diffs = []

    info["sections"] = section_map(rms, dur)
    # grid potongan
    if args.grid and beats:
        div = {"half": 2, "beat": 1, "bar": 4}[args.grid]
        step = (info.get("beat_interval_sec") or 0.5) / (2 if args.grid == "half" else 1) * (4 if args.grid == "bar" else 1)
        # pakai beat asli (dan titik tengah untuk half)
        grid = []
        if args.grid == "half":
            for a, b in zip(beats, beats[1:]):
                grid.extend([round(a, 3), round((a + b) / 2, 3)])
            grid.append(round(beats[-1], 3))
        elif args.grid == "beat":
            grid = [round(b, 3) for b in beats]
        else:  # bar: tiap 4 beat dari downbeat phase
            ph = info.get("downbeat_phase_guess", 0)
            grid = [round(beats[i], 3) for i in range(ph, len(beats), 4)]
        info["grid_type"] = args.grid
        info["grid"] = grid
        grid_show = [g for g in grid if g >= args.offset][:args.limit]
        info["grid_preview"] = grid_show

    # ---- print ringkas ----
    print(f"FILE      : {path.name}")
    print(f"Durasi    : {info['duration']} s")
    print(f"BPM       : {info['bpm']}  (interval beat {info.get('beat_interval_sec')} s; sumber: {info.get('beat_source')})")
    if beats:
        print(f"Beat      : {info['beats_count']} titik ({info.get('beats_first_last')}); regularitas σ={info.get('beat_regularity_ms', '?')} ms")
    if info.get("downbeat_value_guess") is not None:
        print(f"Bar 4/4   : dugaan downbeat value={info['downbeat_value_guess']} phase={info.get('downbeat_phase_guess')} | counts={info.get('beat_value_counts')} | capcut energy/value={info.get('capcut_energy_by_value')}")
    if info.get("sections"):
        print("Peta seksi (RMS per detik):")
        for s in info["sections"]:
            print(f"  {s['start']:>3}-{s['end']:<3}s  {s['label']:<7} mean {s['mean_db']} dB, max {s['peak_db']} dB")
    rms_line = " ".join(f"{v:.0f}" for v in rms[:60])
    print("RMS dB/dtk (60 dtk pertama):", rms_line)
    if "grid_preview" in info:
        print(f"Grid {args.grid} ({len(info['grid'])} titik total), preview {len(info['grid_preview'])}:")
        print("  " + ", ".join(f"{g:.2f}" for g in info["grid_preview"]))
    if args.json:
        Path(args.json).write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
        print("JSON:", args.json)


if __name__ == "__main__":
    main()
