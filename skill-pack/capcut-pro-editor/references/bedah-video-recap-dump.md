# Bedah Video Creator Lab for CapCutte CapCut — Recap Kredit Film & Travel Dump Grid (27 Des 2026)

Ringkasan pelajaran dari dokumen bedah pemilik (`bedah-video-2026-12-27.md`) atas **3 video template
non-domestik** (Inggris penuh) yang diunggah pemilik. Metode bedah: ffprobe, ekstraksi frame tiap 0,5 dtk
(58 + 35 + 73 frame), deteksi scene cut ffmpeg ambang 0,3, pembacaan visual frame, transkripsi
faster-whisper small, loudness RMS per detik, estimasi tempo autokorelasi onset.
Tanda **[teramati]** = terlihat langsung di data/frame; **[perkiraan]** = rekonstruksi produksi.

Sumber asli: `bedah-video-2026-12-27.md` (149 baris). Dokumen ini adalah versi ringkas siap pakai agent.

## 1. Tiga video yang dibedah

| | Video 1 | Video 2 | Video 3 |
|---|---|---|---|
| Durasi | 28,79 dtk | 17,60 dtk | 36,40 dtk |
| Format | 720x1280, HEVC, 29 fps, AAC 44,1 kHz stereo | 720x1280, HEVC, 30 fps | 720x1280, H.264, 30 fps |
| Tema | Recap akhir tahun: GOODBYE 2026 → WELCOME 2027, kredit film "THE END OF 2026" | TRAVEL DUMP: kolase foto perjalanan mengisi grid | Recap akhir tahun: "AND WITH THAT, THE 2026 SEASON COMES TO AN END" → "Good Night!", kredit "THE FINAL CUT" |
| Struktur | 3 babak: hitungan hari + judul (0–11 dtk), kartu tahun strobo (11–13,5), montage kredit bergulir (13,5–28,8) | 2 babak: grid kolase terisi bertahap + judul (0–6,5), foto full-screen berurutan (6,5–17,6) | 3 babak: judul serif + voiceover (0–7,2), "Good Night!" + flash kuning (7,2–10,3), montage kredit bergulir (10,3–36,4) |
| Slot visual | 1 klip hero kereta + ±31 foto montage | ±9 foto grid + 17 foto full-screen | 1 klip hero jembatan + ±40 foto montage |
| Watermark | Logo CapCut kiri bawah sepanjang video | Logo CapCut | Logo CapCut + "CapCut ID:chocholvte" kiri bawah |

**Pelajaran format [teramati]:** ketiganya ekspor **720x1280**, bukan 1080x1920. Creator Lab for CapCutte laris tidak
wajib resolusi penuh — komposisi dan ritme lebih menentukan.

## 2. Pola A — Recap Kredit Film (dari Video 1 & 3)

Dua rasa dari satu pola: **energik** (Video 1: hitungan hari + sans tebal) vs **reflektif** (Video 3: serif
elegan + voiceover).

### 2.1 Timeline Video 1 (28,79 dtk) [teramati]

| Waktu | Visual | Teks | Gerakan/efek |
|---|---|---|---|
| 0,0–3,0 | Stasiun gelap, kereta belum masuk; perempuan membelakangi kamera, kamera statis | — | Fade in dari hitam |
| 3,0–5,5 | Kereta mulai lewat di belakang subjek | Penghitung hari kecil kiri atas naik cepat "16/365 … 365/365"; angka raksasa bawah berubah 8 → 6 → 20 → 26 → 206 → 2027 tiap ±0,5 dtk | Teks putih sans tebal |
| 5,5–7,5 | Kereta merah lewat | "365 / 365" + "GOODBYE" kecil di atas "2026" raksasa | Judul terkunci, subjek siluet |
| 7,5–8,5 | Kereta terus lewat | Digit terakhir "2026" berputar/berubah jadi "2027" | Animasi digit flip/roll |
| 8,5–11,0 | Peron terang | "WELCOME" kecil di atas "2027" raksasa, "A NEW BEGINNING" sangat kecil | Teks fade out ±11,0 |
| 11,0–13,5 | Kartu strobo "2" hitam, "20" krem, "202" hitam, "2026" krem | Angka tahun muncul digit demi digit | Latar berganti hitam ↔ krem tiap ±0,5–0,6 dtk (aksen beat sebelum montage) |
| 13,5–28,8 | Montage ±31 foto (sunset, siluet, kereta, pantai, bianglala, pesawat, gunung, ski, rumah malam, Golden Gate, kapal, Grand Central, ubur-ubur, skyline Dubai, toko buku, piano, balon udara, kucing, mesin pesawat sunset) | Blok kredit film kolom kanan bergulir ke atas kontinu: judul kuning "THE END OF 2026", lalu Directed by @Your Name, Written & Conceptualized by, Cinematography, Edited & Produced by, Original Score & Sound Design, POST-PRODUCTION TEAM, Color Grading, VFX Supervisor, Sound Mixing & Mastering, Film Editor, Archive Footage Restoration, STORY & MESSAGE + paragraf refleksi | Potong tiap ±0,48–1,0 dtk (rata-rata ±0,55; min 0,45; maks 1,55 untuk ubur-ubur & balon udara); potongan lurus tanpa punch zoom; gradien gelap tepi kanan |

### 2.2 Timeline Video 3 (36,40 dtk) [teramati]

| Waktu | Visual | Teks/audio | Gerakan/efek |
|---|---|---|---|
| 0,0–2,5 | Jembatan di atas air senja, matahari kecil di cakrawala, kamera sangat pelan | Teks serif putih muncul kata demi kata: "AND WITH THAT," → "The" script kecil → "20" → "2027" sesaat → terkoreksi "2026 SEASON" | Voiceover perempuan Inggris: "And with that, the 2026 season comes to an end" |
| 2,5–7,2 | Klip jembatan sama | Teks lengkap "AND WITH THAT, The 2026 SEASON COMES TO AN END", serif elegan, "The" aksen script | Bertahan, fade |
| 7,2–10,3 | Jembatan sama, lebih gelap | "Good Night!" serif tengah | 10,0–10,3 flash kuning penuh = transisi film burn/light leak ke montage |
| 10,3–36,4 | Montage ±40 foto (pantai palem, jalan palem, sunset laut, salju neon, hutan danau, kota malam, balon Cappadocia, jalan tebing, pantai sepeda, Burj Khalifa, kapal, pantai tebing, kota pesisir, palem ungu, gunung salju danau, dermaga, gunung es, jendela sunset, menara air turkuois, gurun pohon mati, kapal pesiar) | Blok kredit kolom kanan: judul kuning "THE FINAL CUT", "An unforgettable story", Protagonist: You—brave and resilient, Creative Director: Your own life, Screenwriters, Video, Editing, Music: The one that got away, Special Effects, Next chapter: 2027, Scene, Main Character, Plot, End Credits, afirmasi, ditutup "Thank you, 2026; welcome, 2027!" | Potong tiap ±0,43–1,33 dtk (rata-rata ±0,65); gradien gelap kanan |

### 2.3 Resep reproduksi Pola A [dari dokumen + perkiraan produksi]

- Canvas 720x1280 atau 1080x1920, 30 fps.
- **Babak 1 (0–8 dtk)**: 1 klip hero vertikal bergerak pelan (kereta, jembatan, jalan; kamera statis, gerakan
  dari subjek).
  - Varian energik: penghitung "1 / 365" naik ke "365 / 365" tiap 0,5 dtk + angka tahun raksasa, label
    "GOODBYE" lalu flip digit ke tahun baru + "WELCOME / A NEW BEGINNING".
  - Varian reflektif: teks serif muncul kata demi kata "AND WITH THAT, The [tahun] SEASON COMES TO AN END",
    lalu "[Good Night!]" 2–3 dtk. Voiceover opsional satu kalimat sama dengan teks.
- **Babak 2 aksen (0,5–2,5 dtk)**: strobo kartu hitam/krem digit tahun satu-satu, atau flash film burn satu
  frame di perbatasan babak.
- **Babak 3 montage (15–26 dtk)**: 25–40 foto satu tone sunset, potong **0,45–0,65 dtk** mengikuti beat
  musik pilihan; potongan lurus, tanpa transisi antar foto kecuali flash sesekali; Ken Burns sangat tipis
  100–105% (atau diam).
- **Kredit**: satu blok teks panjang kolom kanan ±35% lebar layar, judul kuning kapital, isi putih sans
  kecil, placeholder "@Your Name", bergulir ke atas kontinu selama montage; gradien gelap kanan di bawah
  teks. Kredit berakhir di atas zona caption 15% terbawah.
- **Musik**: instrumental library commercial, fade in 0,3–0,5 dtk, naik saat montage, fade out 1 dtk.

## 3. Pola B — Travel Dump Grid (dari Video 2, 17,60 dtk) [teramati]

| Waktu | Visual | Teks | Gerakan/efek |
|---|---|---|---|
| 0,0–1,0 | 1 foto kecil kiri atas (siluet nelayan sunset), lalu foto jalan kota di sebelahnya | "TRAVEL" tebal + "DUMP" tipis di bawahnya, putih, tengah layar, muncul sejak frame pertama | Foto masuk sebagai ubin grid, bukan full-screen |
| 1,0–2,5 | Ubin bertambah: kota bukit, orang duduk, pola 3 kolom di baris atas | Judul tetap | Ubin muncul bergantian tiap ±0,5 dtk |
| 2,5–3,5 | Baris bawah mulai terisi: rumput, sunset pantai, dermaga | Judul tetap | Grid hampir penuh |
| 3,5–6,5 | Foto langit awan sunset mengisi baris atas lebar; perahu sunset tengah bawah menimpa area judul | "TRAVEL DUMP" kini di atas foto | Kolase selesai, judul berpindah dari latar hitam ke atas foto |
| 6,5–17,6 | 17 foto full-screen berurutan (kaki di gunung awan, jalan kota warna-warni, siluet gelembung pantai, kota dari bukit, perempuan menatap sunset, tangga kayu ke pantai, sunset orang di pantai, kafe kelapa, siluet duduk sunset, perahu senja, sawah kanal, jalan gunung, sepatu digantung, kereta jembatan, selfie dengan anjing, camping hutan) | Tanpa teks sama sekali | Potong tiap ±0,65–1,0 dtk (17 foto / 11,1 dtk); berpasangan 2 frame sampel lalu potong; foto ditahan diam/gerak sangat pelan |

Tipografi: dua tingkat — "TRAVEL" sans ekstra tebal kapital, "DUMP" sans tipis kapital berjarak lebar.
Kontras tebal-tipis dalam satu judul.

### 3.1 Resep reproduksi Pola B

- **Babak 1 (0–6,5 dtk)**: latar hitam, judul tengah "TRAVEL" tebal + "DUMP" tipis, ubin foto grid 3 kolom
  muncul satu per satu tiap ±0,5 dtk mengelilingi judul sampai penuh; foto terakhir menimpa area judul
  (judul pindah ke atas foto).
- **Babak 2 (6,5–17,6 dtk)**: 15–18 foto full-screen, potong 0,65–1,0 dtk, tanpa teks, satu tone hangat.
- **Musik**: instrumental membangun dari pelan ke penuh mengikuti babak.

## 4. Musik [teramati + perkiraan]

- Video 1: instrumental tanpa lirik; loudness stabil −9,1 s/d −12,2 dB RMS/detik, turun sedikit di 8–10 dtk
  (transisi judul → strobo) lalu naik saat montage. Estimasi ±58/116 BPM [perkiraan]. Potongan ±0,52 dtk ≈
  setengah beat 116 BPM.
- Video 2: instrumental; awal pelan −18 s/d −21 dB (0–2 dtk, grid terisi), naik bertahap ke −11 s/d −13 dB
  di babak full-screen. Estimasi ±66/132 BPM [perkiraan].
- Video 3: voiceover 1 kalimat di awal di atas instrumental, lalu musik saja. Loudness −8,8 s/d −12,7 dB,
  naik setelah 7 dtk. Estimasi ±133 BPM [perkiraan]; potongan ±0,45 dtk ≈ satu beat.
- **Jangan mengarang judul lagu.** Untuk reproduksi pakai musik library commercial CapCut bertempo mirip
  dan potong slot mengikuti beat track pilihan, bukan meniru angka BPM video contoh.

## 5. Font, warna, cover/hook

- **Font**: Video 1 sans tebal kondensasi kapital untuk angka tahun raksasa (padanan Anton/Bebas Neue), label
  kecil kapital berjarak lebar, kredit sans kecil + judul kuning kapital → 3 tingkat tipografi (raksasa, label,
  kredit). Video 2 dua tingkat (tebal + tipis). Video 3 serif elegan (padanan Playfair Display) + aksen
  script "The"; kredit sans kecil + judul kuning.
- **Kredit**: placeholder "@Your Name" + afirmasi generik = dirancang diganti pengguna (ciri template
  monetisasi). Judul kredit kuning, isi putih, rata tengah kolom kanan ±35% lebar, di atas gradien gelap.
- **Zona aman**: tidak ada teks di 15% terbawah selain watermark CapCut; kredit berakhir di atas zona caption.
- **Warna**: didominasi sunset/senja (oranye, emas, biru senja, siluet gelap). Satu tema warna konsisten
  sepanjang video. Kontras tinggi, hitam pekat, saturasi hangat. Video 2 paling jenuh/cerah; Video 1 & 3
  lebih gelap sinematik. Gradien gelap vertikal sisi kanan khusus untuk kredit. Vignette halus; grain tidak
  terlihat jelas di 720p.
- **Cover/hook**: Video 1 hook = penghitung hari 16→365 + angka raksasa berubah (rasa penasaran menahan 5
  dtk pertama). Video 2 hook = grid terisi satu per satu mengelilingi judul tetap (±0,5 dtk/ubin). Video 3
  hook = voiceover + teks serif kata demi kata, angka 2027 sesaat lalu terkoreksi 2026. Semua: frame pertama
  langsung visual kuat + teks sebelum 0,5 dtk, tidak ada layar hitam kosong.

## 6. Pola bersama & aturan untuk agent

**Bersama [teramati]:**
1. Non-domestik Inggris penuh, tema universal musiman/perjalanan, tanpa wajah figur publik menonjol.
2. Tiga babak jelas: hook berjudul → aksen transisi (strobo/flash/kolase penuh) → montage foto cepat.
3. Foto montage dipotong **0,45–1,0 dtk** (jauh lebih cepat dari resep slot 2–2,5 dtk pola daily vlog).
   Ini pola recap/dump: kuantitas foto adalah nilainya — pengguna memasukkan banyak foto sekaligus.
4. Sunset/senja sebagai benang warna; satu tone sepanjang video.
5. Teks besar hanya di babak awal; babak montage teksnya kecil bergulir atau tidak ada. Tidak ada caption
   per slot.
6. Musik instrumental membangun: pelan di hook, penuh di montage.
7. (Di video contoh watermark CapCut dibiarkan — **untuk template kita: WAJIB tanpa watermark**, lihat §8.)

**Aturan agent:**
1. Recap/dump memakai slot foto **0,45–1,0 dtk** dan **17–40 foto**; jangan pakai durasi slot daily vlog
   2–2,5 dtk untuk pola ini.
2. Hook recap tahun: angka yang bergerak (penghitung hari, flip digit, koreksi tahun) menahan penonton
   sebelum judul muncul.
3. Kredit film bergulir kolom kanan + judul kuning + gradien gelap adalah pola siap pakai; placeholder
   "@Your Name" menandakan slot ganti pengguna.
4. Grid kolase terisi bertahap mengelilingi judul tetap = hook tanpa voiceover & tanpa teks tambahan.
5. Teks besar hanya di babak awal; montage bersih dari caption per foto.
6. Satu tone warna sunset/senja mengikat puluhan foto berbeda jadi satu template.
7. Ekspor 720x1280 cukup untuk template laris; jangan jadikan 1080p syarat mutlak.
8. Musik dibangun mengikuti babak: pelan di hook, penuh di montage (terukur dari loudness per detik).
9. Potongan montage menempel setengah beat/satu beat musik; hitung dari tempo track pilihan, bukan meniru
   BPM video contoh.
10. Ken Burns montage sangat tipis atau diam; gerakan datang dari kecepatan potong, bukan zoom tiap foto.
11. Strobo hitam-krem dan flash kuning = aksen **satu kali** di perbatasan babak, bukan efek berulang.

**Checklist QA pola ini:**
- [ ] Hook teks muncul < 0,5 dtk; frame pertama bukan hitam kosong.
- [ ] Hitungan/flip tahun benar (tidak ada tahun salah terbaca, kecuali koreksi yang disengaja).
- [ ] Kredit terbaca di thumbnail kecil dan tidak masuk 15% terbawah layar.
- [ ] Semua foto satu tone (sunset/senja).
- [ ] Potongan menempel beat.
- [ ] Tidak ada logo brand / figur publik.
- [ ] Placeholder teks jelas untuk diganti pengguna ("@Your Name", "You").
- [ ] Tidak ada watermark CapCut (pojok kiri bawah & end-card).

## 7. Pembagian pyCapCut vs manual CapCut

- **pyCapCut**: susunan slot foto + durasi per slot (0,45–1,0 dtk), teks judul/label/kredit + posisinya,
  keyframe zoom tipis, kartu strobo (klip warna solid bergantian), gradien overlay bila aset tersedia,
  audio lokal. Potongan lurus montage tidak butuh transisi. Cek `aset.db` kolom `status_uji` sebelum pakai
  transisi/efek/font VectCutAPI (lihat `SKILL.md`).
- **Manual CapCut desktop**: musik library commercial + copyright check, font persis yang tersedia,
  voiceover, cover, upload template, monetisasi.
- **Catatan workspace**: pola factory yang ada (9 pola) memakai slot 2–2,5 dtk. Resep recap/dump ini butuh
  pola baru (slot foto 0,45–1,0 dtk, 17–40 foto, kredit bergulir) — kandidat berikutnya:
  `nd_recap_credits` (Pola A, varian energik/reflektif) dan `nd_travel_dump` (Pola B). Belum dibuat di
  `factory/patterns.py`.

## 8. Aturan watermark CapCut (wajib, instruksi pemilik 27 Des 2026)

> "Selalu buang watermark CapCut di akhir video."

- Setiap video final (ekspor MP4 / hasil akhir) **wajib bersih dari watermark CapCut**: logo CapCut pojok
  kiri bawah sepanjang video maupun end-card/logo di akhir video. Jangan pernah upload template dengan
  watermark.
- Di CapCut 10.1 akun Pro: dialog Export → pastikan **Remove watermark** aktif/ON; akun Pro saat ini
  (aktif s/d 01/2027) sudah terverifikasi ekspor tanpa watermark (`DAILY_VLOG_BEST.mp4` dicek: pojok kiri
  bawah & 2 dtk terakhir bersih).
- Selalu verifikasi hasil ekspor dengan `python tools/qa_mp4.py <file.mp4>` (membuat sheet: frame awal/
  tengah/akhir + potongan pojok kiri bawah + detik terakhir untuk cek watermark).
- Jika watermark masih muncul di hasil ekspor (mis. akun non-Pro / toggle lupa): ekspor ulang dengan Remove
  watermark aktif; alternatif cepat: zoom/crop 4–6% tepi (skala 104–106%) sehingga pojok kiri bawah keluar
  frame, atau `ffmpeg -vf "delogo=..."` pada kotak watermark (kurang rapi) — tapi utamakan ekspor ulang bersih.

## 9. Batas analisis (dari dokumen)

- Nama font persis, nama efek/transisi CapCut, dan judul lagu tidak terlihat dari hasil akhir; yang dicatat
  padanannya.
- Nilai keyframe persis dan kurva easing tidak terbaca; gerakan dinilai dari frame 0,5 dtk.
- Apakah foto montage adalah slot pengguna atau stok kreator tidak bisa dipastikan.
- Angka uses/ekspor dan status Pro Creator Lab for CapCutte ketiga video tidak diketahui dari file.
- Estimasi BPM dari autokorelasi onset bisa meleset kelipatan dua; dipakai hanya untuk membaca pola potong.
