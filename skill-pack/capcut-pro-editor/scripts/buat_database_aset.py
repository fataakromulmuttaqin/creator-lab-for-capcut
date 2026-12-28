#!/usr/bin/env python3
"""Bangun database aset CapCut dari metadata pyCapCut + VectCutAPI (capcut_*).

Output: aset.db (SQLite), aset.csv, aset.json, README.md di folder tujuan.
VectCutAPI dibaca statis via AST (tidak dieksekusi). Beri path clone-nya
dengan --vectcut; tanpa itu hanya pyCapCut.

Contoh:
  ~/workspace/pycapcut-venv/bin/python buat_database_aset.py \
      --vectcut /tmp/vectcut --output ~/workspace/capcut-aset-database
"""
import argparse
import ast
import csv
import json
import os
import re
import sqlite3

import pycapcut as cc

KATEGORI_PYCAPCUT = {
    "TransitionType": "transisi",
    "VideoSceneEffectType": "efek_video",
    "VideoCharacterEffectType": "efek_karakter",
    "FilterType": "filter",
    "FontType": "font",
    "IntroType": "animasi_masuk",
    "OutroType": "animasi_keluar",
    "GroupAnimationType": "animasi_grup",
    "TextIntro": "animasi_teks_masuk",
    "TextOutro": "animasi_teks_keluar",
    "TextLoopAnim": "animasi_teks_loop",
    "AudioSceneEffectType": "efek_audio",
    "ToneEffectType": "efek_suara",
    "MaskType": "mask",
    "MixModeType": "mix_mode",
}

# file VectCutAPI -> {kelas: kategori}; hanya katalog CapCut internasional
# plus filter/font bersama. Katalog Jianying murni dilewati (sudah di pyCapCut).
KATEGORI_VECTCUT = {
    "capcut_transition_meta.py": {"CapCut_Transition_type": "transisi"},
    "capcut_effect_meta.py": {
        "CapCut_Video_scene_effect_type": "efek_video",
        "CapCut_Video_character_effect_type": "efek_karakter",
    },
    "capcut_animation_meta.py": {
        "CapCut_Intro_type": "animasi_masuk",
        "CapCut_Outro_type": "animasi_keluar",
        "CapCut_Group_animation_type": "animasi_grup",
    },
    "capcut_text_animation_meta.py": {
        "CapCut_Text_intro": "animasi_teks_masuk",
        "CapCut_Text_outro": "animasi_teks_keluar",
        "CapCut_Text_loop_anim": "animasi_teks_loop",
    },
    "capcut_audio_effect_meta.py": {
        "CapCut_Voice_filters_effect_type": "efek_suara",
        "CapCut_Voice_characters_effect_type": "efek_suara_karakter",
        "CapCut_Speech_to_song_effect_type": "speech_to_song",
    },
    "capcut_mask_meta.py": {"CapCut_Mask_type": "mask"},
    "filter_meta.py": {"Filter_type": "filter"},
    "font_meta.py": {"Font_type": "font"},
}


def bahasa(nama):
    return "inggris" if re.fullmatch(r"[A-Za-z0-9 _\-'.!]+", nama or "") else "mandarin/campuran"


def baris(kategori, nama_enum, nama_tampil, is_vip, resource_id, effect_id, md5,
          durasi, sumber, params):
    return dict(kategori=kategori, nama_enum=nama_enum, nama_tampil=nama_tampil,
                bahasa=bahasa(nama_tampil), is_vip=bool(is_vip),
                resource_id=str(resource_id or ""), effect_id=str(effect_id or ""),
                md5=md5 or "", durasi_default_detik=durasi, sumber=sumber,
                status_uji="belum_diuji", params=params)


def dari_pycapcut():
    hasil = []
    for kelas, kategori in KATEGORI_PYCAPCUT.items():
        for anggota in getattr(cc, kelas):
            v = anggota.value
            params = [dict(nama=p.name, default=p.default_value,
                           min=p.min_value, max=p.max_value)
                      for p in getattr(v, "params", []) or []]
            durasi = None
            if hasattr(v, "default_duration"):
                durasi = v.default_duration / 1_000_000
            elif hasattr(v, "duration"):
                durasi = v.duration / 1_000_000
            hasil.append(baris(
                kategori, anggota.name,
                getattr(v, "name", None) or getattr(v, "title", anggota.name),
                getattr(v, "is_vip", False), getattr(v, "resource_id", ""),
                getattr(v, "effect_id", ""), getattr(v, "md5", ""),
                durasi, "pycapcut-0.0.4", params))
    return hasil


def literal(node):
    try:
        return ast.literal_eval(node)
    except Exception:
        return None


def dari_vectcut(root):
    hasil = []
    folder = os.path.join(root, "pyJianYingDraft", "metadata")
    for berkas, peta in KATEGORI_VECTCUT.items():
        path = os.path.join(folder, berkas)
        if not os.path.exists(path):
            continue
        tree = ast.parse(open(path, encoding="utf-8", errors="ignore").read())
        for node in tree.body:
            if not isinstance(node, ast.ClassDef) or node.name not in peta:
                continue
            for item in node.body:
                if not isinstance(item, ast.Assign) or not isinstance(item.value, ast.Call):
                    continue
                nama_enum = item.targets[0].id
                args = [literal(a) for a in item.value.args]
                params = []
                if len(args) > 5 and isinstance(item.value.args[5], ast.List):
                    for el in item.value.args[5].elts:
                        if isinstance(el, ast.Call):
                            pa = [literal(a) for a in el.args]
                            if len(pa) >= 4:
                                params.append(dict(nama=pa[0], default=pa[1], min=pa[2], max=pa[3]))
                # Animation_meta(nama, vip, durasi, resource, effect, md5)
                # Effect/Transition_meta(nama, vip, resource, effect, md5, ...)
                if isinstance(args[2] if len(args) > 2 else None, (int, float)):
                    nama, vip, durasi, res, eff, md5 = (args + [None] * 6)[:6]
                else:
                    nama, vip, res, eff, md5 = (args + [None] * 5)[:5]
                    durasi = args[5] if len(args) > 5 and isinstance(args[5], (int, float)) else None
                hasil.append(baris(peta[node.name], nama_enum, nama, vip, res, eff,
                                   md5, durasi, "vectcutapi-capcut", params))
    return hasil


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--vectcut", default="", help="path clone VectCutAPI (opsional)")
    ap.add_argument("--output", default=os.path.expanduser("~/workspace/capcut-aset-database"))
    args = ap.parse_args()
    os.makedirs(args.output, exist_ok=True)

    data = dari_pycapcut()
    if args.vectcut:
        data += dari_vectcut(args.vectcut)
    # dedupe persis; ID beda sumber tetap disimpan terpisah
    unik, terlihat = [], set()
    for d in data:
        kunci = (d["sumber"], d["kategori"], d["nama_enum"], d["resource_id"])
        if kunci not in terlihat:
            terlihat.add(kunci)
            unik.append(d)
    data = sorted(unik, key=lambda d: (d["kategori"], d["sumber"], d["nama_tampil"].lower()))

    with open(os.path.join(args.output, "aset.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    kolom = [k for k in data[0] if k != "params"] + ["jumlah_param"]
    with open(os.path.join(args.output, "aset.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=kolom)
        w.writeheader()
        for d in data:
            w.writerow({**{k: d[k] for k in kolom if k in d}, "jumlah_param": len(d["params"])})

    db = os.path.join(args.output, "aset.db")
    if os.path.exists(db):
        os.remove(db)
    con = sqlite3.connect(db)
    con.executescript("""
        CREATE TABLE aset (
            id INTEGER PRIMARY KEY, kategori TEXT, nama_enum TEXT, nama_tampil TEXT,
            bahasa TEXT, is_vip INTEGER, resource_id TEXT, effect_id TEXT, md5 TEXT,
            durasi_default_detik REAL, sumber TEXT, status_uji TEXT, catatan TEXT);
        CREATE TABLE param_aset (
            aset_id INTEGER REFERENCES aset(id), nama TEXT,
            nilai_default REAL, nilai_min REAL, nilai_max REAL);
        CREATE INDEX idx_aset_kategori ON aset(kategori, sumber);
        CREATE INDEX idx_aset_nama ON aset(nama_tampil);
    """)
    for d in data:
        cur = con.execute(
            "INSERT INTO aset(kategori,nama_enum,nama_tampil,bahasa,is_vip,resource_id,"
            "effect_id,md5,durasi_default_detik,sumber,status_uji) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (d["kategori"], d["nama_enum"], d["nama_tampil"], d["bahasa"], int(d["is_vip"]),
             d["resource_id"], d["effect_id"], d["md5"], d["durasi_default_detik"],
             d["sumber"], d["status_uji"]))
        for p in d["params"]:
            con.execute("INSERT INTO param_aset VALUES (?,?,?,?,?)",
                        (cur.lastrowid, p["nama"], p["default"], p["min"], p["max"]))
    con.commit()

    ringkas = con.execute(
        "SELECT kategori, sumber, COUNT(*), SUM(bahasa='inggris'), SUM(is_vip) "
        "FROM aset GROUP BY kategori, sumber ORDER BY kategori, sumber").fetchall()
    total, inggris, vip = con.execute(
        "SELECT COUNT(*), SUM(bahasa='inggris'), SUM(is_vip) FROM aset").fetchone()
    con.close()

    baris_md = "\n".join(
        f"| {k} | {s} | {n} | {i} | {v} |" for k, s, n, i, v in ringkas)
    readme = f"""# Database Aset CapCut

Total **{total} aset** ({inggris} bernama Inggris, {vip} ditandai VIP/Pro di metadata).
Sumber: metadata pyCapCut v0.0.4 (mayoritas katalog Jianying) dan katalog
`capcut_*` VectCutAPI (CapCut internasional). ID aset bisa berbeda antar
sumber untuk nama yang sama, jadi baris disimpan per sumber dan
`status_uji` awalnya `belum_diuji` sampai terbukti tampil di CapCut PC pemilik.

| Kategori | Sumber | Jumlah | Inggris | VIP |
|---|---|---:|---:|---:|
{baris_md}

## Berkas
- `aset.db` SQLite: tabel `aset` + `param_aset` (parameter efek: nama, default, min, max).
- `aset.csv` untuk spreadsheet. `aset.json` lengkap termasuk params.

## Contoh query
```sql
SELECT nama_tampil, resource_id FROM aset
WHERE kategori='transisi' AND sumber='vectcutapi-capcut' AND is_vip=0;
UPDATE aset SET status_uji='jalan' WHERE id=123;  -- setelah uji di CapCut PC
```

## Yang tidak ada di database ini
Musik library commercial, stiker, dan text template CapCut tidak punya katalog
publik; ketiganya hanya bisa diambil dari panel aplikasi atau draft acuan manual.
"""
    open(os.path.join(args.output, "README.md"), "w", encoding="utf-8").write(readme)
    print(f"OK total={total} inggris={inggris} vip={vip} output={args.output}")


if __name__ == "__main__":
    main()
