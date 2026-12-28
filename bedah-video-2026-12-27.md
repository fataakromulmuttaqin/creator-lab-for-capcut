# Bedah Video Creator Lab for CapCutte CapCut — 27 Desember 2026

Dataset bedah per frame dari 3 video yang diunggah pemilik. Metode: ffprobe, ekstraksi frame tiap 0,5 detik (58 + 35 + 73 frame), deteksi scene cut ffmpeg ambang 0,3, pembacaan visual frame, transkripsi faster-whisper small, analisis loudness RMS per detik dan estimasi tempo autokorelasi onset. Yang bertanda **[teramati]** terlihat langsung di frame/data; **[perkiraan]** rekonstruksi produksi yang tidak bisa dipastikan dari hasil akhir.

## 1. Ringkasan tiap video

| | Video 1 | Video 2 | Video 3 |
|---|---|---|---|
| File | `73a145f2...mp4` | `a26008e8...mp4` | `3ae2f99f...mp4` |
| Durasi | 28,79 dtk | 17,60 dtk | 36,40 dtk |
| Format | 720x1280, HEVC, 29 fps, AAC 44,1 kHz stereo | 720x1280, HEVC, 30 fps | 720x1280, H.264, 30 fps |
| Tema | Recap akhir tahun: GOODBYE 2026 → WELCOME 2027, kredit film "THE END OF 2026" | TRAVEL DUMP: kolase foto perjalanan mengisi grid | Recap akhir tahun: "AND WITH THAT, THE 2026 SEASON COMES TO AN END" → "Good Night!", kredit "THE FINAL CUT" |
| Pasar | Non-domestik, Inggris penuh | Non-domestik, Inggris | Non-domestik, Inggris penuh |
| Struktur | 3 babak: hitungan hari + judul (0-11 dtk), kartu tahun strobo (11-13,5 dtk), montage kredit bergulir (13,5-28,8 dtk) | 2 babak: grid kolase terisi bertahap + judul (0-6,5 dtk), foto full-screen berurutan (6,5-17,6 dtk) | 3 babak: judul serif + voiceover (0-7,2 dtk), "Good Night!" + flash kuning (7,2-10,3 dtk), montage kredit bergulir (10,3-36,4 dtk) |
| Slot visual | 1 klip hero kereta + ±31 foto montage | ±9 foto grid + 17 foto full-screen | 1 klip hero jembatan + ±40 foto montage |
| Watermark | Logo CapCut kiri bawah sepanjang video | Logo CapCut | Logo CapCut + "CapCut ID:chocholvte" kiri bawah |

Pelajaran format: ketiganya ekspor 720x1280, bukan 1080x1920. Creator Lab for CapCutte laris tidak wajib resolusi penuh; komposisi dan ritme lebih menentukan. **[teramati]**

## 2. Timeline per video

### Video 1 — GOODBYE 2026 / WELCOME 2027 (28,79 dtk)

Babak 1: satu klip hero stasiun, perempuan membelakangi kamera, kereta lewat. Kamera statis, subjek diam, gerakan datang dari kereta. **[teramati]**

| Waktu | Visual | Teks | Gerakan/efek |
|---|---|---|---|
| 0,0-3,0 | Stasiun gelap, kereta belum masuk | — | Fade in dari hitam |
| 3,0-5,5 | Kereta mulai lewat di belakang subjek | Penghitung hari kecil kiri atas naik cepat: "16 / 365", "85 / 365", "169 / 365", "238 / 365", "321 / 365", "365 / 365"; angka raksasa di bawahnya berubah 8 → 6 → 20 → 26 → 206 → 2027 | Angka berganti tiap ±0,5 dtk mengikuti hitungan; teks putih sans tebal |
| 5,5-7,5 | Kereta merah lewat | "365 / 365" + "GOODBYE" kecil di atas "2026" raksasa | Judul terkunci, subjek tetap siluet |
| 7,5-8,5 | Kereta terus lewat | Digit terakhir "2026" berputar/berubah jadi "2027" (frame tangkapan menunjukkan digit miring di tengah animasi) | Animasi digit flip/roll **[teramati]** |
| 8,5-11,0 | Kereta selesai lewat, peron terang | "WELCOME" kecil di atas "2027" raksasa, "A NEW BEGINNING" sangat kecil di bawahnya | Teks fade out di ±11,0 |
| 11,0-13,5 | Kartu strobo: "2" hitam, "20" krem, "202" hitam, "2026" krem | Angka tahun muncul digit demi digit, latar berganti hitam ↔ krem tiap ±0,5-0,6 dtk | Strobo hitam-krem = aksen beat sebelum montage |
| 13,5-28,8 | Montage ±31 foto: pasangan sunset, siluet, kereta, pantai, bianglala, sayap pesawat, garis pantai, jalan pegunungan, gunung salju, pemain ski, rumah malam, jembatan Golden Gate, kapal, gadis pink, stasiun Grand Central, sunset laut, ubur-ubur, skyline Dubai, jalan malam, toko buku, tangga, piano, balon udara, kucing di kapal, mesin pesawat sunset | Blok kredit film di sisi kanan, bergulir ke atas terus-menerus: judul kuning "THE END OF 2026", lalu Directed by @Your Name, Written & Conceptualized by, Cinematography, Edited & Produced by, Original Score & Sound Design, POST-PRODUCTION TEAM, Color Grading, VFX Supervisor, Sound Mixing & Mastering, Film Editor, Archive Footage Restoration, STORY & MESSAGE + paragraf refleksi | Potong foto tiap ±0,48-1,0 dtk (scene cut terdeteksi 9,34; 9,90; 10,34; 10,86; 11,48; 12,0; 12,52; 13,03; 13,55; 14,03; 15,10; 16,10; 16,59; 17,14; 18,17; 18,66; 19,17; 19,69; 20,21; 20,72; 21,28; 21,76; 23,31; 24,31; 24,86; 25,34; 27,38; 27,93; 28,41). Gradien gelap di tepi kanan agar kredit terbaca |

Statistik babak montage: durasi slot rata-rata ±0,55 dtk, min ±0,45, maks ±1,55 (foto ubur-ubur dan balon udara ditahan lebih lama). Ritme cepat tapi tidak JJ: potongan lurus tanpa punch zoom terlihat. **[teramati]**

### Video 2 — TRAVEL DUMP (17,60 dtk)

Babak 1 adalah hook-nya: grid kolase di atas latar hitam terisi foto satu per satu mengelilingi judul tetap di tengah.

| Waktu | Visual | Teks | Gerakan/efek |
|---|---|---|---|
| 0,0-1,0 | 1 foto kecil kiri atas (siluet nelayan sunset), lalu foto jalan kota muncul di sebelahnya | "TRAVEL" tebal + "DUMP" tipis di bawahnya, putih, tengah layar, muncul sejak frame pertama | Foto masuk sebagai ubin grid, bukan full-screen |
| 1,0-2,5 | Ubin bertambah: kota bukit, orang duduk, berulang sebagai pola 3 kolom di baris atas | Judul tetap | Ubin muncul bergantian tiap ±0,5 dtk |
| 2,5-3,5 | Baris bawah mulai terisi: rumput, sunset pantai, dermaga | Judul tetap | Grid hampir penuh |
| 3,5-6,5 | Foto langit awan sunset mengisi baris atas lebar, foto perahu sunset di tengah bawah menimpa area judul | "TRAVEL DUMP" kini di atas foto | Kolase selesai, judul berpindah dari latar hitam ke atas foto |
| 6,5-17,6 | Foto full-screen berurutan: kaki di gunung awan, jalan kota warna-warni, siluet gelembung pantai, kota dari bukit, perempuan menatap sunset, tangga kayu ke pantai, sunset orang di pantai, kafe kelapa di atas pantai, siluet duduk sunset, perahu senja, sawah kanal, jalan gunung, sepatu digantung, kereta jembatan kota, selfie dengan anjing, camping hutan | Tanpa teks sama sekali | Potong tiap ±0,9-1,0 dtk (scene cut 2,97; 3,87; 4,77; 5,73; 6,67; 6,80; 6,93; 7,27; 7,57; 8,47; 9,43; 11,23; 12,17; 13,07; 14,27; 14,57; 15,80; 16,70). Foto ditahan diam, gerakan sangat pelan/tidak terlihat **[perkiraan: Ken Burns sangat tipis atau diam]** |

Statistik: babak full-screen 17 foto dalam 11,1 dtk, rata-rata ±0,65 dtk/foto, pola berpasangan: banyak foto tampil 2 frame sampel (1,0 dtk) lalu potong. Judul hanya hidup di 6,5 dtk pertama, sisanya murni visual. **[teramati]**

### Video 3 — THE FINAL CUT (36,40 dtk)

| Waktu | Visual | Teks/audio | Gerakan/efek |
|---|---|---|---|
| 0,0-2,5 | Jembatan di atas air senja, matahari kecil di cakrawala, kamera sangat pelan | Teks serif putih muncul kata demi kata di tengah atas: "AND WITH THAT," lalu "The" script kecil, angka "20" lalu "2027" sesaat lalu terkoreksi "2026 SEASON" | Voiceover perempuan Inggris: "And with that, the 2026 season comes to an end" (transkrip whisper, probabilitas bahasa 0,95) |
| 2,5-7,2 | Klip jembatan yang sama | "AND WITH THAT, The 2026 SEASON COMES TO AN END" lengkap, serif elegan, "The" aksen script | Teks bertahan, fade |
| 7,2-10,3 | Jembatan sama, lebih gelap | "Good Night!" serif di tengah | Penutup babak judul; di 10,0-10,3 flash kuning penuh satu frame sampel = transisi film burn/light leak ke montage **[teramati]** |
| 10,3-36,4 | Montage ±40 foto: pantai palem, jalan palem, sunset laut, salju neon, hutan danau, kota malam, balon udara Cappadocia, jalan tebing, sunset palem, pantai sepeda, balon, Burj Khalifa, kapal, pantai tebing, kota pesisir, pantai sunset, palem ungu, jalan hutan, pantai, gunung salju danau, dermaga, palem, gunung es, jendela sunset, danau gunung, menara di air turkuois, gurun pohon mati, kapal pesiar | Blok kredit bergulir sisi kanan: judul kuning "THE FINAL CUT", "An unforgettable story", Protagonist: You—brave and resilient, Creative Director: Your own life, Screenwriters, Video, Editing, Music: The one that got away, Special Effects, Next chapter: 2027, Scene, Main Character, Plot, End Credits, deretan afirmasi, ditutup "Thank you, 2026; welcome, 2027!" | Potong tiap ±0,43-1,33 dtk (scene cut mulai 7,20; 7,27; 7,67; 8,57; 9,03; 9,47; 9,90; 10,37; 10,80; 12,17; 13,50; 13,93; 14,40; 14,83; 15,73; 16,20; 16,63; 17,97; 18,43; 18,87; 19,30; 19,77; 20,20; 21,10; 22,0; 22,90; 23,37; 25,60; 26,03; 26,93; 27,37; 27,80; 28,27; 29,17; 29,60; 30,07; 30,50; 30,97; 31,83; 32,30; 33,63; 34,10; 35,0). Gradien gelap kanan sama seperti Video 1 |

Statistik montage: rata-rata ±0,65 dtk/foto. Kredit bergulir kontinu satu blok teks panjang, bukan teks per foto. **[teramati]**

## 3. Bedah musik, font/teks, warna, cover/hook

### Musik
- Video 1: instrumental tanpa lirik terdeteksi (whisper tidak menemukan ucapan). Loudness stabil -9,1 s/d -12,2 dB RMS/detik, sedikit turun di 8-10 dtk (transisi babak judul ke strobo) lalu naik lagi saat montage. Estimasi tempo ±58 BPM atau kelipatannya ±116 BPM **[perkiraan, autokorelasi onset]**. Potongan foto ±0,52 dtk ≈ setengah beat pada 116 BPM, jadi montage dipotong tiap setengah beat. **[perkiraan]**
- Video 2: instrumental tanpa lirik. Awal lebih pelan (-18 s/d -21 dB di 0-2 dtk saat grid terisi), naik bertahap ke -11 s/d -13 dB di babak full-screen. Musik dibangun mengikuti babak: pelan saat hook kolase, penuh saat foto jalan. Estimasi ±66/132 BPM **[perkiraan]**.
- Video 3: voiceover satu kalimat di awal di atas musik instrumental, lalu musik saja. Loudness -8,8 s/d -12,7 dB, naik setelah 7 dtk (babak "Good Night!"/montage). Estimasi ±133 BPM **[perkiraan]**; potongan ±0,45 dtk mendekati satu beat 133 BPM (0,45 dtk/beat), jadi montage dipotong tiap beat. **[perkiraan]**
- Judul lagu tidak bisa dipastikan dari file; jangan mengarang. Untuk reproduksi pakai musik library commercial CapCut bertempo mirip dan potong slot mengikuti beat track pilihan, bukan angka BPM video ini.

### Font dan teks
- Video 1: sans tebal kondensasi kapital untuk angka tahun raksasa (padanan Anton/Bebas Neue), label kecil kapital berjarak huruf lebar ("GOODBYE", "WELCOME"), kredit sans bersih kecil putih dengan judul kuning kapital. Tiga tingkat tipografi: raksasa, label, kredit. **[teramati]**
- Video 2: dua tingkat saja, "TRAVEL" sans ekstra tebal kapital, "DUMP" sans tipis kapital berjarak lebar di bawahnya. Kontras tebal-tipis dalam satu judul. **[teramati]**
- Video 3: serif elegan (padanan Playfair Display) untuk judul, aksen script pada kata "The", kredit sans kecil putih + judul kuning. Serif + script = kesan film/akhir musim. **[teramati]**
- Kredit kedua video recap memakai placeholder "@Your Name" dan afirmasi generik: teks memang dirancang diganti pengguna, ciri template monetisasi. Judul kredit selalu kuning, isi putih, rata tengah di kolom kanan ±35% lebar layar, di atas gradien gelap. **[teramati]**
- Tidak ada teks di 15% terbawah selain watermark CapCut; kredit berakhir di atas zona caption. **[teramati]**

### Warna dan grading
- Ketiganya didominasi foto sunset/senja: oranye, emas, biru senja, siluet gelap. Satu tema warna konsisten sepanjang video, bukan campuran acak. **[teramati]**
- Kontras tinggi, hitam pekat, saturasi hangat. Video 2 paling jenuh dan cerah (travel siang-sunset), Video 1 dan 3 lebih gelap sinematik. **[teramati]**
- Gradien gelap vertikal di sisi kanan khusus menopang kredit; tanpa itu teks kecil tidak terbaca di atas foto terang. **[teramati]**
- Vignette halus di foto montage; grain tidak terlihat jelas pada 720p. **[perkiraan]**

### Cover dan hook
- Video 1: hook bukan judul, tapi penghitung hari yang berlari 16→365 dengan angka raksasa berubah. Rasa penasaran "sampai mana hitungannya" menahan 5 detik pertama sebelum judul GOODBYE 2026 muncul. **[teramati]**
- Video 2: hook grid yang terisi satu per satu mengelilingi judul tetap. Gerakan munculnya ubin tiap 0,5 dtk memberi alasan menonton sampai kolase penuh, baru foto full-screen. **[teramati]**
- Video 3: hook voiceover + teks serif muncul kata demi kata, angka tahun sempat salah 2027 lalu terkoreksi 2026. Koreksi angka itu pola yang sama dengan flip digit Video 1: tahun lama berubah jadi tahun baru di depan mata. **[teramati]**
- Frame pertama ketiganya langsung visual kuat + teks sebelum 0,5 dtk, sesuai prinsip hook skill. Tidak ada layar hitam kosong. **[teramati]**

## 4. Pola bersama dan perbedaan

**Bersama:**
1. Non-domestik Inggris penuh, tema universal musiman/perjalanan, tanpa wajah figur publik menonjol.
2. Tiga babak jelas: hook berjudul, aksen transisi (strobo/flash/kolase penuh), montage foto cepat.
3. Foto montage dipotong 0,45-1,0 dtk, jauh lebih cepat dari resep slot 2-2,5 dtk di pola daily vlog. Ini pola recap/dump: kuantitas foto adalah nilainya, pengguna memasukkan banyak foto sekaligus.
4. Sunset/senja sebagai benang warna; satu tone sepanjang video.
5. Teks besar hanya di babak awal; babak montage teksnya kecil bergulir atau tidak ada. Foto tidak ditimpa caption per slot.
6. Watermark CapCut dibiarkan; ekspor 720x1280.
7. Musik instrumental membangun: pelan di hook, penuh di montage.

**Beda:**
- Video 1 dan 3 saudara kandung: recap tahun + kredit film bergulir kolom kanan + judul kredit kuning. Bedanya Video 1 hook penghitung hari + sans tebal, Video 3 hook voiceover + serif elegan. Dua rasa dari satu pola: energik vs reflektif.
- Video 2 tanpa kredit, tanpa voiceover, hook-nya konstruksi grid. Paling sederhana ditiru dan paling sedikit slot teks yang harus diganti pengguna.
- Durasi: travel dump paling pendek 17,6 dtk; recap reflektif paling panjang 36,4 dtk. Semakin emosional, semakin panjang babak judulnya.

## 5. Resep reproduksi untuk agent

### Pola A: Recap Kredit Film (dari Video 1 dan 3)
- Canvas 720x1280 atau 1080x1920, 30 fps.
- Babak 1 (0-8 dtk): 1 klip hero vertikal bergerak pelan (kereta, jembatan, jalan). Varian energik: penghitung "1 / 365" naik ke "365 / 365" tiap 0,5 dtk + angka tahun raksasa, label "GOODBYE" lalu flip digit ke tahun baru + "WELCOME / A NEW BEGINNING". Varian reflektif: teks serif muncul kata demi kata "AND WITH THAT, The [tahun] SEASON COMES TO AN END", lalu "[Good Night!]" 2-3 dtk. Voiceover opsional satu kalimat sama dengan teks.
- Babak 2 aksen (0,5-2,5 dtk): strobo kartu hitam/krem digit tahun muncul satu-satu, atau flash film burn satu frame.
- Babak 3 montage (15-26 dtk): 25-40 foto pengguna satu tone sunset, potong 0,45-0,65 dtk mengikuti beat musik pilihan, potongan lurus, tanpa transisi antar foto kecuali flash sesekali. Ken Burns sangat tipis 100-105% **[perkiraan]**.
- Kredit: satu blok teks panjang kolom kanan 35% lebar, judul kuning kapital, isi putih sans kecil, placeholder "@Your Name", bergulir ke atas kontinu selama montage, gradien gelap kanan di bawah teks.
- Musik: instrumental library commercial, fade in 0,3-0,5 dtk, naik saat montage, fade out 1 dtk.

### Pola B: Travel Dump Grid (dari Video 2)
- Babak 1 (0-6,5 dtk): latar hitam, judul tengah "TRAVEL" tebal + "DUMP" tipis, ubin foto grid 3 kolom muncul satu per satu tiap 0,5 dtk mengelilingi judul sampai penuh, foto terakhir menimpa area judul.
- Babak 2 (6,5-17,6 dtk): 15-18 foto full-screen, potong 0,65-1,0 dtk, tanpa teks, satu tone hangat.
- Musik instrumental membangun dari pelan ke penuh mengikuti babak.

### Pembagian pyCapCut vs manual
- pyCapCut: susunan slot foto dan durasi per slot, teks judul/label/kredit dan posisinya, keyframe zoom tipis, kartu strobo, gradien overlay bila aset tersedia, audio lokal. Cek enum transisi/efek di database aset `~/workspace/capcut-aset-database/` dan whitelist `status_uji` sebelum memakai; potongan lurus montage tidak butuh transisi.
- Manual CapCut desktop: musik library commercial + copyright check, font persis yang tersedia, voiceover, cover, upload template, monetisasi.
- Checklist QA: hook teks muncul <0,5 dtk; hitungan/flip tahun benar; kredit terbaca di thumbnail kecil dan tidak masuk 15% terbawah; semua foto satu tone; potongan menempel beat; tidak ada logo brand/figur publik; placeholder teks jelas untuk diganti pengguna.

## 6. Aturan untuk diajarkan ke agent

Teramati langsung:
1. Recap/dump memakai slot foto 0,45-1,0 dtk dan 17-40 foto; jangan pakai durasi slot daily vlog 2-2,5 dtk untuk pola ini.
2. Hook recap tahun: angka yang bergerak (penghitung hari, flip digit, koreksi tahun) menahan penonton sebelum judul muncul.
3. Kredit film bergulir kolom kanan + judul kuning + gradien gelap adalah pola siap pakai; teks placeholder "@Your Name" menandakan slot ganti pengguna.
4. Grid kolase terisi bertahap mengelilingi judul tetap adalah hook tanpa voiceover dan tanpa teks tambahan.
5. Teks besar hanya di babak awal; montage bersih dari caption per foto.
6. Satu tone warna sunset/senja mengikat puluhan foto berbeda jadi satu template.
7. Ekspor 720x1280 cukup untuk template laris; jangan jadikan 1080p syarat mutlak.
8. Musik dibangun mengikuti babak: pelan di hook, penuh di montage, terukur dari loudness per detik.

Perkiraan produksi:
9. Potongan montage menempel setengah beat/satu beat musik; hitung dari tempo track pilihan, bukan meniru BPM video contoh.
10. Ken Burns montage sangat tipis atau diam; gerakan datang dari kecepatan potong, bukan zoom tiap foto.
11. Strobo hitam-krem dan flash kuning adalah aksen satu kali di perbatasan babak, bukan efek berulang.

## 7. Batas analisis

- Nama font persis, nama efek/transisi CapCut, dan judul lagu tidak terlihat dari hasil akhir; yang dicatat padanannya.
- Nilai keyframe persis dan kurva easing tidak terbaca; gerakan dinilai dari frame 0,5 dtk.
- Apakah foto montage adalah slot pengguna atau stok kreator tidak bisa dipastikan; placeholder kredit menunjukkan template memang untuk diisi pengguna.
- Angka uses/ekspor dan status Pro Creator Lab for CapCutte ketiga video tidak diketahui dari file.
- Estimasi BPM dari autokorelasi onset bisa meleset kelipatan dua; dipakai hanya untuk membaca pola potong terhadap beat.
