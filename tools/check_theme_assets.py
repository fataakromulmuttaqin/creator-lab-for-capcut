import json, sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
root = r"C:\Project Fata\Capcut Creator"
db = root + r"\skill-pack\capcut-pro-editor\assets\capcut-aset-database\aset.db"
d = json.load(open(root + r"\produk\theme-assets.json", encoding="utf-8"))
con = sqlite3.connect(db)
ids_db = set()
for r in con.execute("SELECT resource_id FROM katalog_live WHERE resource_id<>'' UNION SELECT effect_id FROM katalog_live WHERE effect_id<>'' UNION SELECT resource_id FROM aset WHERE resource_id<>'' UNION SELECT effect_id FROM aset WHERE effect_id<>''"):
    ids_db.add(r[0])
con.close()

allids = []
bad = []
def walk(o):
    if isinstance(o, dict):
        if "id" in o and isinstance(o.get("id"), str):
            allids.append((o.get("nama"), o["id"]))
            if o["id"] not in ids_db or not o["id"]:
                bad.append(o)
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)
walk(d["tema"])
print("total referensi aset:", len(allids), "| unik:", len(set(i for _, i in allids)))
print("tidak ada di DB:", len(bad), bad[:5])
# kategori hitung unik per jenis via nama field path? quick: print sample theme
t = d["tema"]["minimal_aesthetic"]
print(json.dumps(t, ensure_ascii=False)[:1200])
print("keys tema:", list(d["tema"].keys()))
