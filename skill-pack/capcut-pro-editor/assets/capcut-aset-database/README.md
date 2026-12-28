# Database Aset CapCut

Total **6725 aset** (1792 bernama Inggris, 4206 ditandai VIP/Pro di metadata).
Sumber: metadata pyCapCut v0.0.4 (mayoritas katalog Jianying) dan katalog
`capcut_*` VectCutAPI (CapCut internasional). ID aset bisa berbeda antar
sumber untuk nama yang sama, jadi baris disimpan per sumber dan
`status_uji` awalnya `belum_diuji` sampai terbukti tampil di CapCut PC pemilik.

| Kategori | Sumber | Jumlah | Inggris | VIP |
|---|---|---:|---:|---:|
| animasi_grup | pycapcut-0.0.4 | 108 | 0 | 37 |
| animasi_grup | vectcutapi-capcut | 108 | 102 | 0 |
| animasi_keluar | pycapcut-0.0.4 | 219 | 22 | 197 |
| animasi_keluar | vectcutapi-capcut | 23 | 23 | 0 |
| animasi_masuk | pycapcut-0.0.4 | 251 | 16 | 208 |
| animasi_masuk | vectcutapi-capcut | 43 | 43 | 0 |
| animasi_teks_keluar | pycapcut-0.0.4 | 100 | 1 | 65 |
| animasi_teks_keluar | vectcutapi-capcut | 68 | 68 | 0 |
| animasi_teks_loop | pycapcut-0.0.4 | 81 | 0 | 58 |
| animasi_teks_loop | vectcutapi-capcut | 53 | 52 | 0 |
| animasi_teks_masuk | pycapcut-0.0.4 | 182 | 5 | 120 |
| animasi_teks_masuk | vectcutapi-capcut | 76 | 76 | 0 |
| efek_audio | pycapcut-0.0.4 | 213 | 124 | 175 |
| efek_karakter | pycapcut-0.0.4 | 254 | 6 | 131 |
| efek_karakter | vectcutapi-capcut | 95 | 95 | 0 |
| efek_suara | pycapcut-0.0.4 | 11 | 5 | 6 |
| efek_suara | vectcutapi-capcut | 15 | 15 | 0 |
| efek_suara_karakter | vectcutapi-capcut | 13 | 13 | 0 |
| efek_video | pycapcut-0.0.4 | 1583 | 88 | 1269 |
| efek_video | vectcutapi-capcut | 345 | 342 | 0 |
| filter | pycapcut-0.0.4 | 454 | 77 | 342 |
| filter | vectcutapi-capcut | 468 | 13 | 300 |
| font | pycapcut-0.0.4 | 348 | 303 | 188 |
| font | vectcutapi-capcut | 335 | 121 | 116 |
| mask | pycapcut-0.0.4 | 6 | 0 | 0 |
| mask | vectcutapi-capcut | 9 | 9 | 9 |
| mix_mode | pycapcut-0.0.4 | 10 | 0 | 0 |
| speech_to_song | vectcutapi-capcut | 1 | 1 | 0 |
| transisi | pycapcut-0.0.4 | 1137 | 57 | 985 |
| transisi | vectcutapi-capcut | 116 | 115 | 0 |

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
