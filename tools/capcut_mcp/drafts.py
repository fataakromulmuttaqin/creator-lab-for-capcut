"""Tool membaca dan mengubah file proyek (draft)."""
import json
import os
import shutil
import time

import psutil

ROOT = os.environ.get("CAPCUT_DRAFTS", os.path.expandvars(
    r"%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft"))


def _file(project: str) -> str:
    return os.path.join(ROOT, os.path.basename(project), "draft_content.json")


def _load(project: str) -> dict:
    try:
        with open(_file(project), encoding="utf-8") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise RuntimeError("Draft tidak bisa dibaca (kemungkinan terenkripsi). Pakai tool UI.")


def list_projects() -> list:
    """Daftar proyek CapCut."""
    if not os.path.isdir(ROOT):
        return [f"Folder draft tidak ada: {ROOT}. Atur env CAPCUT_DRAFTS."]
    return [p for p in os.listdir(ROOT) if os.path.exists(_file(p))]


def read_project(project: str) -> dict:
    """Ringkasan proyek: durasi, track, dan semua teks."""
    d = _load(project)
    texts = [{"id": t.get("id"), "content": t.get("content")}
             for t in d.get("materials", {}).get("texts", [])]
    return {
        "duration_sec": d.get("duration", 0) / 1_000_000,
        "tracks": [{"type": t.get("type"), "segments": len(t.get("segments", []))}
                   for t in d.get("tracks", [])],
        "texts": texts,
    }


def replace_text(project: str, text_id: str, new_text: str) -> str:
    """Ganti isi sebuah teks. CapCut harus ditutup. File asli dicadangkan dulu."""
    if any((p.info["name"] or "").lower() == "capcut.exe" for p in psutil.process_iter(["name"])):
        return "Tutup CapCut dulu agar perubahan tidak tertimpa."
    d = _load(project)
    for t in d.get("materials", {}).get("texts", []):
        if t.get("id") != text_id:
            continue
        try:
            content = json.loads(t["content"])
            content["text"] = new_text
            for style in content.get("styles", [])[:1]:
                style["range"] = [0, len(new_text)]
                content["styles"] = [style]
            t["content"] = json.dumps(content, ensure_ascii=False)
        except (json.JSONDecodeError, KeyError, TypeError):
            return "Format teks versi ini belum didukung."
        shutil.copy2(_file(project), _file(project) + f".{int(time.time())}.bak")
        with open(_file(project), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False)
        return "Teks diganti, backup dibuat."
    return "text_id tidak ditemukan."


ALL = [list_projects, read_project, replace_text]
