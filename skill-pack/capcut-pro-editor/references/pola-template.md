# Jabaran Detail Style Editing Kreator Creator Lab for CapCutte CapCut: Domestik vs Non-Domestik

Tanggal: 27 Desember 2026. Disusun dari laporan riset kreator (`laporan.md`), laporan 3 video komunitas (`~/workspace/video-capcut-drive/laporan.md`), dan riset publik tambahan soal teknik editing CapCut, font, musik, dan pyCapCut.

Cara membaca dokumen ini:

- **Fakta teramati**: disebut/ditampilkan di video komunitas atau laporan riset, misalnya durasi, jumlah slot, hashtag, nama sound effect berkode.
- **Pola umum (perkiraan)**: rekonstruksi timeline yang lazim untuk pola tersebut berdasarkan pengamatan komunitas dan tutorial publik. Detail persis tiap akun tidak terlihat publik tanpa membuka templatenya di aplikasi, jadi angka detik, skala keyframe, dan pengaturan warna di sini adalah patokan produksi yang realistis, bukan klaim isi file akun tertentu.
- Semua timeline ditulis untuk **30 fps**. 1 detik = 30 frame. Transisi 0,3 detik = 9 frame, 0,5 detik = 15 frame.
- Ukuran teks ditulis relatif terhadap lebar layar 1080 px (9:16, 1080x1920). Di CapCut, slider ukuran font tidak sama antar versi, jadi patokannya persen lebar layar dan perkiraan px tinggi huruf.

---

## 0. Prinsip bersama semua pola

1. **Rasio 9:16, 1080x1920.** Semua contoh di video dan riset memakai vertikal penuh. Material minimal 720p, idealnya 1080p, tidak kabur, tidak goyang, tanpa watermark, tanpa logo brand, tanpa figur publik (syarat Pro Creator Lab for CapCutte).
2. **Struktur tiga babak selalu ada**, walau domestik lebih longgar: opening (hook teks), isi (slot pengguna), penutup (teks emosional/CTA). Dokumen komunitas menegaskan tema harus punya skenario jelas: opening, teks, kelanjutan transisi/efek, penutup. Tidak asal edit.
3. **Durasi minimal 15 detik** untuk non-domestik (aturan komunitas). Domestik mengikuti potongan sound viral, sering 7-15 detik.
4. **Efek dan transisi dibatasi**: non-domestik maksimal 2 efek dan 2-3 jenis transisi. Domestik justru menumpuk efek, tapi polanya berulang mengikuti beat.
5. **Cover menentukan klik**: frame terbaik + judul besar kontras, bukan hitam polos. Maksimal 3 jenis font dalam satu template.
6. **Judul template = kata kunci pencarian.** Judul harus persis tema, tanpa typo, karena sistem rekomendasi dan pencarian CapCut membaca judul.
7. **Slot sedikit lebih ramah pengguna.** Contoh teramati: COMING SOON Galang17 4 slot 26 detik, Hello We Are Open 5 slot 16 detik, ARE YOU READY? 7-14 slot. DAILY VLOG aminohara92 59 slot 24 detik adalah pengecualian ekstrem untuk pengguna yang punya banyak klip pendek; untuk pemula 4-10 slot adalah sweet spot.

---

## 1. Pola Non-Domestik A: Daily Vlog Cinematic

Acuan: aminohara92 DAILY VLOG (422.2K uses, 24 detik, 59 slot, teks "MOMENTS IN LIFE", hashtag #protrend #protemplatefestival #vlog #aesthetic #cinema), srm.template (ROUTINE / FLOW / DAILY LIFE, LIFE IN MAY), justcreate_1 (ARCHIVED BY YOURNAME), hypexsync, cinematicspace, yanchenoz.

Versi produksi realistis di bawah ini memakai 8 slot, 21 detik. Varian 59 slot pada dasarnya pola yang sama dengan klip 0,3-0,5 detik per slot di bagian isi.

### 1.1 Timeline detik per detik (21 detik, 8 slot)

| Waktu | Segmen | Visual | Teks | Gerakan/efek |
|---|---|---|---|---|
| 0,00-0,40 | Opening hook | Klip kota/kereta bergerak cepat, speed 1,5-2x | Belum ada | Zoom punch: skala 115% ke 100% dalam 12 frame, easing ease-out |
| 0,40-2,40 | Opening judul | Klip melambat ke speed normal 0,8-1x | "DAILY VLOG" besar tengah, di bawahnya kecil "moments in life" | Teks masuk animasi fade + naik 20 px selama 0,4 detik, tahan, keluar fade 0,3 detik di 2,10 |
| 2,40-4,90 | Slot 1 pagi | Kopi dituang / sarapan dekat jendela | Kecil kiri bawah: "07:12 am" | Ken Burns pelan: skala 100% ke 106% selama klip, pan kanan 15 px |
| 4,90-7,40 | Slot 2 berangkat | Jalan kaki / stasiun / kereta lewat | Kecil: "on my way" lowercase | Whip transition 0,3 detik di awal slot, arah mengikuti gerakan subjek |
| 7,40-9,90 | Slot 3 aktivitas | Kerja di laptop / jalan kota siang | Tanpa teks | Speed ramp: 1x, turun 0,5x di tengah 0,6 detik, kembali 1x |
| 9,90-12,40 | Slot 4 detail | Tangan pegang kopi, buku, jendela hujan | Kecil: "little things" | Light leak overlay 0,5 detik di sambungan, opacity 40-60% |
| 12,40-14,90 | Slot 5 sore | Jalanan golden hour, bayangan panjang | Tanpa teks | Zoom out pelan 108% ke 100% |
| 14,90-17,40 | Slot 6 senja | Langit oranye, lampu kota mulai menyala | Kecil: "golden hour" | Film grain efek video sepanjang segmen isi, intensitas rendah 15-25% |
| 17,40-19,40 | Slot 7 malam | Lampu kota, kereta malam, refleksi jalan basah | Tanpa teks | Transisi film burn 0,4 detik masuk penutup |
| 19,40-21,00 | Penutup | Klip jalan pulang / sunset terakhir, speed 0,7x | "thank you for everything" tengah, kecil di bawah "see you tomorrow" | Teks fade in 0,5 detik, tahan sampai akhir, video fade to black 0,4 detik terakhir |

Catatan varian 59 slot (aminohara92): opening dan penutup sama, bagian isi dipecah jadi potongan 0,3-0,5 detik mengikuti beat musik box/instrumental cepat, tiap potongan satu momen. Pengguna mengisi 59 foto/klip pendek. Pola ini menghasilkan uses besar karena hasil akhirnya terasa "dump" kehidupan, tapi beban pengguna tinggi.

### 1.2 Musik

- **Sumber lazim**: library commercial CapCut (instrumental cinematic, piano lembut, musik box), atau sound luar negeri dari TikTok yang sedang tren di AS/Eropa. Video komunitas: "sound luar negeri, bukan sound Indonesia", dan musik harus lolos copyright check saat posting.
- **Karakter**: BPM 70-95 untuk piano/instrumental lembut, atau 100-120 untuk pop Inggris ringan. Struktur musik dipotong mengambil bagian reff/hook paling dikenal, bukan intro panjang.
- **Edit musik**:
  - Mulai tepat di awal frasa musik, tanpa hening di depan. Kalau intro musik panjang, potong ke detik hook lalu fade in 0,3-0,5 detik.
  - Beat marker (menu Irama/Beats, buat otomatis lalu koreksi manual) di tiap ketukan utama; potongan klip ditempel ke titik beat terdekat, bukan dipaksa semua beat. Di pola ini beat sync halus: potong tiap 2 atau 4 beat, bukan tiap beat.
  - Fade out 0,8-1,5 detik di penutup, mulai saat teks penutup muncul.
  - Volume musik 100% bila tanpa voice over. Bila ada suara asli klip yang ingin dipertahankan (suara kereta, kopi), volume klip 10-20%, musik 80-90%.
  - Speed musik tidak diubah pada jalur aman. Video komunitas menyebut trik speed 1,1/0,9 + efek audio untuk mengakali copyright; itu berisiko dan tidak disarankan. Jalur aman: library commercial CapCut dan pastikan "Copyright verification passed" saat posting.
- **Sound effect pendukung** (dari dokumen komunitas, kode teramati):
  - Camera burst mode shutter sound 14 shorts (1144135): opening foto berdurasi pendek bertumpuk.
  - Sonny camera auto-focus: transisi cahaya/film burn.
  - Paper turning pages magazine #1 (182350): transisi balik halaman.
  - Ratchet spinning slowly (1084919), dipercepat 3x: teks/foto berubah cepat.

### 1.3 Font dan teks

- **Judul opening**: sans bold kondensasi atau serif elegan. Padanan yang lazim dicari di library font CapCut: Bebas Neue / Anton / Oswald untuk judul tegas; Playfair Display / Cormorant Garamond untuk cinematic elegan. Ketersediaan font berbeda per platform, region, dan status Pro, jadi cari namanya di aplikasi sebelum mengunci desain.
- **Ukuran judul**: lebar teks 70-85% lebar layar, tinggi huruf sekitar 90-140 px pada 1080x1920, huruf kapital semua, letter spacing lebar 5-15%.
- **Teks kecil pendukung**: sans bersih lowercase (Montserrat/Poppins/Inter padanannya), tinggi huruf 28-40 px, posisi kiri bawah atau tengah bawah di atas zona aman caption TikTok (hindari 15% terbawah layar).
- **Warna**: putih atau krem (#FFFFFF / #F5EFE6), shadow lembut hitam opacity 40%, blur 8-15, offset Y 2-4. Tanpa stroke tebal. Bila latar terang, tambah background teks hitam transparan 25-35% atau gradient gelap bawah.
- **Animasi teks**: masuk fade + geser naik (rise) 0,3-0,5 detik, keluar fade 0,3 detik. Hindari animasi memantul untuk pola cinematic.
- **Isi teks contoh**: opening "DAILY VLOG" / "MOMENTS IN LIFE" / "LIFE IN MAY"; isi "07:12 am", "on my way", "little things", "golden hour"; penutup "thank you for everything", "see you in the next chapter".
- **Judul template**: DAILY VLOG. **Caption**: satu kalimat Inggris pendek. **Hashtag**: #dailyvlog #vlog #aesthetic #cinematic #protemplate, 4-6 saja, relevan.

### 1.4 Visual dan grading

- Mentahan Pexels vertikal HD, kata kunci kota luar: "new york street", "train window", "coffee morning", "city sunset", subjek dan suasana universal, tanpa logo brand terbaca.
- Grading film selaras antar klip: kontras +10 sampai +25, saturasi -5 sampai -15, suhu +5 sampai +15 untuk golden hour atau -5 untuk city light teal, highlight -15, shadow +10, vignette +15 sampai +30, grain halus. Filter retro/cinematic CapCut dipakai sebagai dasar lalu diturunkan intensitasnya 50-70% agar tidak norak.
- Overlay: light leak dan film burn hanya di 1-2 sambungan, bukan tiap klip. Sticker hampir tidak dipakai; bila ada, elemen garis/timestamp kecil.
- Mask/blur background hanya bila klip pengguna landscape: background blur versi klip yang sama, skala 130%, blur kuat, klip utama di tengah.

### 1.5 Cover

Frame opening terbaik (kota/kereta golden hour), judul "DAILY VLOG" besar tengah atau kiri atas, subjudul kecil "moments in life", kontras tinggi, HD. Bukan hitam polos.

---

## 2. Pola Non-Domestik B: Weekend Story / Travel

Acuan: pendri_1703 WEEKEND STORY (cinematic kota NYC, London, SF), okihamzah, japaedit, void·line, yanchenoz CINEVLOG.

### 2.1 Timeline (24 detik, 9 slot)

| Waktu | Segmen | Visual | Teks | Gerakan/efek |
|---|---|---|---|---|
| 0,00-2,00 | Opening | Pesawat/kereta/skyline kota tujuan, speed 1,2x | "WEEKEND STORY" besar, kecil "new york city" | Zoom in 100% ke 112% ease-out, teks fade naik |
| 2,00-4,50 | Slot 1 tiba | Bandara/stasiun, koper, papan petunjuk | "day one" kecil kiri bawah | Whip transition 0,3 detik |
| 4,50-7,00 | Slot 2 jalan kota | Penyeberangan, gedung, orang lalu lalang speed 0,8x | Tanpa teks | Pan mengikuti arah jalan, skala tetap 105% |
| 7,00-9,50 | Slot 3 kafe | Kopi, croissant, jendela kafe | "slow morning" | Light leak 0,4 detik |
| 9,50-12,00 | Slot 4 landmark | Jembatan/menara/sungai kota | Nama kota kecil: "brooklyn bridge" | Speed ramp turun 0,5x saat subjek utama lewat |
| 12,00-14,50 | Slot 5 detail | Tiket, peta, sepatu jalan, foto polaroid | Tanpa teks | Match cut gerakan tangan |
| 14,50-17,00 | Slot 6 sore | Taman, sepeda, sunset di antara gedung | "golden hour in the city" | Zoom out 110% ke 100% |
| 17,00-19,50 | Slot 7 malam | Lampu kota, neon, jalan basah | "city lights" | Film burn masuk segmen malam |
| 19,50-22,00 | Slot 8 pulang | Jendela kereta/pesawat, awan | Tanpa teks | Slow motion 0,6x |
| 22,00-24,00 | Penutup | Skyline menjauh | "see you monday" atau "until next time" | Fade out musik dan video 1 detik |

### 2.2 Musik

Instrumental travel/piano atau indie pop Inggris BPM 90-115 dari library commercial atau sound luar. Potong mulai di hook, beat sync tiap pergantian slot (2,5 detik kira-kira 4 beat pada 96 BPM). Fade in 0,3 detik, fade out 1,2 detik. Sound effect kamera shutter (1144135) di slot detail foto, volume 30-50%.

### 2.3 Font dan teks

Judul serif elegan atau sans kondensasi kapital, teks kecil lowercase sans. Contoh isi: "WEEKEND STORY", "day one", "slow morning", "golden hour in the city", "city lights", penutup "see you monday". Judul template: WEEKEND STORY. Hashtag: #weekend #travel #vlog #cinematic #citylife.

### 2.4 Visual dan cover

Mentahan Pexels kota luar vertikal HD, satu kota satu template agar tone selaras, jangan campur NYC dan desa dalam satu template. Grading sama seperti Daily Vlog, suhu sedikit hangat siang, teal malam. Cover skyline + "WEEKEND STORY".

---

## 3. Pola Non-Domestik C: Coming Soon / Trailer / Intro

Acuan: Galang17 COMING SOON (127K uses, 26 detik, 4 slot), ARE YOU READY? (60K uses, 17 detik, 7 slot), It's Tyyoo JETSET/epic transition.

Karakter pola ini: slot sedikit, tiap klip panjang, teks besar dramatis, musik trailer/riser, dipakai kreator, usaha, dan pengumuman.

### 3.1 Timeline (20 detik, 4 slot)

| Waktu | Segmen | Visual | Teks | Gerakan/efek |
|---|---|---|---|---|
| 0,00-1,50 | Teaser gelap | Klip gelap cinematic, subjek belum jelas, speed 0,7x | "ARE YOU" muncul kata per kata | Teks pop skala 90% ke 100% tiap kata, shake sangat tipis |
| 1,50-3,00 | Teaser 2 | Klip kedua, cahaya menyapu | "READY?" besar penuh lebar | Light hit/flash 6-10 frame di beat drop |
| 3,00-8,00 | Slot 1 hero | Klip utama pengguna, slow motion 0,5-0,8x | Tanpa teks atau nama brand kecil | Zoom in lambat 100% ke 115% |
| 8,00-13,00 | Slot 2 detail | Detail produk/tempat/wajah dari samping | Tanggal kecil: "07 . 07 . 2026" | Whip/zoom transition 0,3 detik, skala sambungan 120% ke 100% |
| 13,00-17,00 | Slot 3 klimaks | Klip paling kuat, gerakan puncak | "COMING SOON" besar tengah | Epic transition: cut di puncak gerakan, transisi 8-20 frame, light leak |
| 17,00-20,00 | Penutup | Klip hero membeku/melambat, gelap vignette | "stay tuned" kecil, logo/nama di bawah | Fade to black 0,6 detik, musik berhenti di hit terakhir |

### 3.2 Musik

Trailer cinematic: riser, hit, drum besar, string, dari library commercial kata kunci "trailer", "cinematic intro", "epic". Edit: riser di 0-3 detik, drop tepat di "READY?" atau "COMING SOON", hit terakhir sejajar fade to black. Volume 100%, tanpa fade out panjang, berhenti tegas di hit. Sound effect whoosh dan impact dari library efek CapCut di tiap transisi besar, volume 50-70%.

### 3.3 Font dan teks

Sans kondensasi sangat bold kapital (Bebas Neue/Anton padanannya), letter spacing lebar, putih dengan shadow kuat, atau outline tipis. Judul memenuhi 80-95% lebar layar. Teks tanggal kecil sans bersih. Contoh: "ARE YOU READY?", "COMING SOON", "stay tuned", "something big is coming". Judul template: COMING SOON. Hashtag: #comingsoon #trailer #teaser #intro #cinematic.

### 3.4 Visual dan cover

Klip gelap kontras tinggi: brightness -10, kontras +25, saturasi -15, vignette +35, grain. Cover frame hero gelap + "COMING SOON" besar, terbaca sebagai thumbnail kecil.

---

## 4. Pola Non-Domestik D: Birthday / Recap Aesthetic

Acuan: hhlldkptr_ birthday aesthetic Pro, capcutofa_ January Recap Pro, Galang17 recap tahunan, the.mauland versi domestiknya dibahas di pola domestik.

### 4.1 Timeline Birthday (18 detik, 6 slot foto/video)

| Waktu | Segmen | Visual | Teks | Gerakan/efek |
|---|---|---|---|---|
| 0,00-2,50 | Opening | Foto terbaik, frame bersih pastel/putih | "happy birthday" script besar, nama kecil di bawah | Zoom in 100% ke 107%, sparkle halus |
| 2,50-5,00 | Slot 1 | Foto 2 | "another year" kecil | Dissolve lembut 0,4 detik |
| 5,00-7,50 | Slot 2 | Foto 3 | Tanpa teks | Pan kanan pelan |
| 7,50-10,00 | Slot 3 | Foto 4, confetti/balon bila ada | "make a wish" | Light leak pastel |
| 10,00-12,50 | Slot 4 | Foto 5 | Tanggal lahir kecil | Zoom out 108% ke 100% |
| 12,50-15,00 | Slot 5 | Foto 6 bersama teman/keluarga | Tanpa teks | Dissolve |
| 15,00-18,00 | Penutup | Foto opening kembali atau kue lilin | "happy birthday to you" + nama | Fade out lembut, musik box fade 1,5 detik |

### 4.2 Timeline Recap bulanan (24 detik, 10 slot)

Opening 0-2 detik teks "JANUARY RECAP" di atas klip kota/momen terbaik. Isi 10 klip masing-masing sekitar 2 detik, tiap klip label tanggal kecil "jan 03", "jan 11", dan seterusnya, potongan beat sync halus, 2 transisi bergantian whip dan dissolve. Penutup 22-24 detik teks "thank you, january" lalu "hello, february". Pola ini musiman berulang tiap bulan dan tiap akhir tahun (2025 RECAP, GOODBYE 2025, WELCOME 2026 seperti contoh Galang17).

### 4.3 Musik, font, visual

Musik: musik box lembut, piano birthday, instrumental akustik dari library commercial; untuk recap, pop Inggris ringan atau instrumental nostalgic. Font birthday: script elegan untuk "happy birthday" (padanan Caveat/Pacifico/script library CapCut) dipasangkan sans bersih untuk nama dan tanggal; maksimal 2 font. Warna pastel, brightness +5, saturasi -5, kontras +5, filter soft/dreamy intensitas 40-60%, overlay sparkle/confetti tipis. Cover foto terbaik + "HAPPY BIRTHDAY" atau "JANUARY RECAP". Hashtag: #birthday #happybirthday #aesthetic #recap #monthlyrecap.

---

## 5. Pola Domestik A: Jedag-Jedug Foto (JJ)

Acuan: Ilman Nafian, Zainzzdtx, NandaEditz, pola JJ LOOP dan NO MIRROR TREND dengan uses jutaan di halaman tren CapCut. Karakter: 1-4 foto pengguna, beat DJ/breakbeat/phonk menghentak, zoom goyang, mirror/no mirror, glitch, flash, ganti warna mengikuti bass.

### 5.1 Timeline contoh (12 detik, 2 foto, beat sekitar 0,45 detik)

Struktur JJ bukan babak cerita, melainkan pengulangan siklus beat. Contoh pola umum:

| Waktu | Segmen | Visual | Gerakan/efek |
|---|---|---|---|
| 0,00-1,80 | Intro | Foto 1 diam, lirik/teks muncul | Zoom in lambat 100% ke 110%, teks fade |
| 1,80-2,25 | Beat 1 | Foto 1 | Punch zoom 100% ke 118% dalam 3 frame, kembali 108% |
| 2,25-2,70 | Beat 2 | Foto 1 mirror | Geser posisi X +30 px, rotate +2 derajat, flash putih 2 frame |
| 2,70-3,15 | Beat 3 | Foto 2 | Punch zoom 120%, glitch RGB split 4 frame |
| 3,15-3,60 | Beat 4 | Foto 2 no mirror | Geser X -30 px, rotate -2 derajat, shake |
| 3,60-7,20 | Siklus ulang | Foto 1 dan 2 bergantian tiap beat | Pola zoom/mirror/flash diulang, warna berganti tiap 2 beat: normal, kontras tinggi, saturasi naik, hitam putih sesaat |
| 7,20-10,80 | Drop | Pergantian foto lebih cepat, tiap 0,22 detik (setengah beat) | Animasi combo Zoom 1/Zoom 2/Wobble/Distort, efek Nightclub black flash/white flash di beat |
| 10,80-12,00 | Penutup loop | Kembali foto 1 posisi awal persis | Zoom kembali 100%, agar video bisa loop mulus |

### 5.2 Keyframe JJ tipis (rumus pemula dari komunitas)

Untuk satu klip 0,6 detik mengikuti beat ringan:

| Waktu relatif | Skala | Posisi | Keterangan |
|---|---|---|---|
| 0,0 detik | 100% | Tengah | Awal klip |
| 0,2 detik | 103% | Geser sedikit kanan | Jedag pertama |
| 0,4 detik | 103% | Geser kiri bawah | Jedag kedua |
| 0,6 detik | 100% | Tengah | Kembali normal |

Versi JJ keras: skala punch 115-130%, rotate 2-5 derajat bolak-balik, posisi geser 20-60 px, keyframe rapat 2-4 frame dari titik beat, grafik/graph easing dibuat tajam di awal lalu melandai (ease-out kuat) supaya hentakan terasa. Animasi combo bawaan CapCut yang lazim: Zoom 1, Zoom 2, Wobble, Distort Right, durasi animasi masuk/keluar 0,3-0,5 detik. Efek video Nightclub: Black Flash, White Flash; shake intensitas 10-20% untuk JJ tipis, lebih tinggi untuk JJ keras.

Teknik beat: tandai beat lewat menu Irama/Beats, buat otomatis Irama 1 (ketukan utama) atau Irama 2 (lebih rapat), koreksi manual di dentuman bass, lalu potong klip menempel titik kuning beat. Ini inti JJ: pergantian visual tepat di bass, bukan di antara beat.

### 5.3 Musik

- **Sumber**: sound viral TikTok lokal, DJ remix, breakbeat, phonk, lagu galau Indonesia yang sedang tren. Sering diekstrak dari video TikTok lain atau diambil dari library sound CapCut kategori tren Indonesia.
- **Edit**: potong bagian drop/beat paling dikenal, biasanya 7-15 detik. Beat marker rapat. Volume 100%. Tidak ada fade out halus; akhir dipotong agar loop.
- **Risiko**: musik copyright dan sound tren lokal adalah alasan pola ini sulit jadi Pro Creator Lab for CapCutte dan reward per ekspor kecil menurut komunitas. Untuk template monetisasi, pola JJ dengan sound viral tidak lolos copyright check.

### 5.4 Font dan teks

Teks lirik/quotes besar tengah, font dekoratif/bold, warna mencolok (putih outline hitam, kuning, merah), stroke tebal, shadow keras. Contoh judul template: JJ LOOP, NO MIRROR TREND, JJ MELODY. Hashtag Indonesia: #jedagjedug #jj #capcuttemplate #fyp. Cover foto orang + teks slang besar.

### 5.5 Visual

Foto pengguna apa adanya, kontras dan saturasi tinggi, filter HD/sharpen, ganti warna per beat, mirror/kaleidoskop, glitch. Tidak ada tuntutan tone selaras seperti non-domestik.

---

## 6. Pola Domestik B: Quotes / POV Galau

Acuan: pola quotes, kata-kata, curhat kehidupan, POV relate yang dominan di pasar domestik.

### 6.1 Timeline (15 detik, 3 klip latar)

| Waktu | Segmen | Visual | Teks | Gerakan/efek |
|---|---|---|---|---|
| 0,00-3,00 | Hook | Latar hujan/jendela/jalan malam, gelap | Baris 1 quotes muncul kata per kata: "kadang yang paling capek..." | Teks typewriter/fade per kata 0,25 detik, zoom latar 100% ke 105% |
| 3,00-7,00 | Isi 1 | Latar berganti dissolve | Baris 2: "...bukan badannya, tapi pikirannya." | Highlight kata kunci warna kuning |
| 7,00-11,00 | Isi 2 | Latar ketiga, lebih gelap | Baris 3 POV: "POV: kamu tetap senyum di depan semua orang" | Teks naik perlahan |
| 11,00-15,00 | Penutup | Latar pertama kembali, vignette kuat | Penutup: "semangat ya, kamu nggak sendiri." + username kecil | Fade out musik dan teks |

### 6.2 Musik, font, visual

Musik lagu galau Indonesia atau piano sedih sound TikTok lokal, potong reff paling emosional, fade in 0,5 detik, fade out 1,5 detik, volume 90-100%, kadang ditambah suara hujan overlay volume 15-25%. Font serif/italic atau handwriting untuk quotes, sans bold untuk POV; teks tengah, putih, shadow lembut, kata kunci kuning/oranye. Latar mentahan hujan, senja, jalan malam, kopi, dari Pexels/Pinterest, grading gelap: brightness -15, kontras +15, saturasi -20, vignette +35. Cover latar gelap + potongan quotes paling relate. Judul: kata-kata hari ini, quotes galau, POV capek. Hashtag: #katakata #quotes #galau #pov #fyp.

Risiko sama seperti JJ: lagu galau copyright, sulit Pro Creator Lab for CapCutte, umur tren pendek, tapi produksi sangat cepat dan bahan cukup 3 klip latar.

---

## 7. Pola Domestik C: Birthday Aesthetic / JJ Motor Cinematic

Dua subpola domestik yang lebih dekat ke non-domestik:

### 7.1 Birthday aesthetic domestik (the.mauland)

Struktur mirip Birthday non-domestik di bab 4, bedanya teks campuran Indonesia-Inggris ("selamat ulang tahun", "happy birthday to you"), foto frame cute, sticker balon/kue/confetti lebih ramai, musik lagu ulang tahun atau pop Indonesia, font script + sans, warna pastel atau pink. Durasi 15-20 detik, 5-8 foto, dissolve dan zoom pelan, cover foto + "HAPPY BIRTHDAY". Evergreen karena ulang tahun ada tiap hari.

### 7.2 JJ motor cinematic (cihuy_project)

Timeline contoh 15 detik, 6 klip motor:

| Waktu | Segmen | Visual | Gerakan/efek |
|---|---|---|
| 0,00-2,00 | Opening | Motor diam, detail lampu/velg, teks "CINEMATIC MOTOR" | Zoom in 100% ke 112%, speed 0,7x |
| 2,00-8,00 | Isi jalan | Motor jalan, tikungan, touring, speed ramp 1x ke 0,4x di momen bagus | Whip transition mengikuti arah motor, beat sync sedang |
| 8,00-12,00 | Drop JJ | Potongan cepat detail motor tiap beat | Punch zoom 115%, flash, shake tipis, ganti warna |
| 12,00-15,00 | Penutup | Motor menjauh sunset | Teks kecil username/komunitas, fade out |

Musik DJ/breakbeat lokal atau phonk, font bold kondensasi, grading kontras tinggi teal-orange, cover motor + judul besar. Hashtag: #cinematicmotor #jj #motor #fyp. Pasar domestik kuat karena budaya motor/touring, tapi musik dan material motor berlogo membuat peluang Pro Creator Lab for CapCutte kecil.

---

## 8. Musik: ringkasan sumber, edit, dan risiko

| Aspek | Non-domestik | Domestik |
|---|---|---|
| Sumber utama | Library commercial CapCut, sound luar negeri tren AS/Eropa | Sound viral TikTok lokal, DJ remix, breakbeat, lagu Indonesia |
| Genre | Instrumental cinematic, piano, musik box, indie/pop Inggris, trailer | DJ, breakbeat, phonk, galau, lagu tren |
| BPM lazim | 70-120, beat sync halus tiap 2-4 beat | 120-160 efektif, potong tiap beat/setengah beat |
| Potongan | Hook/reff, fade in 0,3-0,5 detik, fade out 0,8-1,5 detik | Drop, tanpa fade, loop |
| Volume | Musik 80-100%, suara klip 10-20% bila dipertahankan | Musik 100% |
| Sound effect | Shutter kamera, whoosh, paper, ratchet berkode dari dokumen | Flash/shake visual, sound mengikuti beat |
| Copyright | Harus lolos copyright check, library commercial jalur aman | Sering copyright, sulit monetisasi Pro |
| Trik speed 1,1/0,9 | Disebut video komunitas untuk mengakali copyright, berisiko, tidak disarankan | Sama, berisiko |

Catatan lisensi penting: library Sounds biasa CapCut pada dasarnya untuk penggunaan personal non-komersial; Commercial Sounds berlisensi untuk CapCut, TikTok, dan TikTok for Business, bukan otomatis untuk YouTube/Instagram/monetisasi di luar ekosistem itu. Untuk template CapCut yang dimonetisasi di dalam CapCut, ikuti hasil copyright check saat posting dan label commercial pada track. Jangan menganggap semua musik di aplikasi bebas copyright.

Cara memilih musik yang benar untuk pola non-domestik:
1. Buka library audio CapCut, filter commercial, cari kata kunci tema: "cinematic piano", "daily vlog", "travel acoustic", "birthday music box", "trailer epic".
2. Dengarkan 5 detik pertama dan bagian hook; pilih yang hook-nya masuk cepat.
3. Tandai beat, sesuaikan potongan klip ke beat, bukan sebaliknya.
4. Posting dan pastikan copyright verification passed. Bila gagal, ganti track, jangan diakali.

---

## 9. Font dan teks: ringkasan

| Peran teks | Non-domestik | Domestik |
|---|---|---|
| Judul opening | Bebas Neue/Anton/Oswald padanan, atau Playfair/Cormorant untuk elegan, kapital, spacing lebar | Bold dekoratif, slang, stroke tebal |
| Teks pendukung | Montserrat/Poppins/Inter padanan, lowercase kecil | Lirik/quotes besar tengah |
| Script aksen | Caveat/Pacifico/script library untuk birthday dan penutup | Handwriting galau, font cute birthday |
| Jumlah font | Maksimal 3, idealnya 2 | Sering 1-2, tapi dekoratif |
| Warna | Putih/krem, shadow lembut, kontras | Putih outline hitam, kuning, merah, mencolok |
| Posisi | Tengah untuk judul, kiri bawah/tengah bawah untuk caption kecil, hindari zona caption TikTok | Tengah layar dominan |
| Animasi | Fade + rise 0,3-0,5 detik | Pop, typewriter, shake, highlight kata |
| Bahasa | Inggris penuh: judul, teks, caption, hashtag | Indonesia/slang |
| Judul template | Kata kunci Inggris: DAILY VLOG, COMING SOON, JANUARY RECAP | JJ LOOP, kata-kata hari ini, cinematic motor |

Ketersediaan nama font di CapCut berbeda per platform, region, versi, dan Pro. Anggap nama di atas sebagai kata kunci pencarian di library font, bukan jaminan tersedia. Pasangan aman: judul kondensasi + sans bersih; serif elegan + sans bersih; script + sans bersih.

---

## 10. Visual, grading, cover: ringkasan

| Aspek | Non-domestik | Domestik |
|---|---|---|
| Rasio/resolusi | 9:16, 1080x1920, material minimal 720/1080p | 9:16, kualitas bervariasi |
| Mentahan | Pexels vertikal HD kota luar, daily life universal, Unsplash/Dupe/Vecteezy/Pixabay | Foto pengguna, wajah lokal, motor, latar hujan/senja |
| Tone | Selaras antar klip, satu tema satu tone | Bebas, ganti warna per beat |
| Grading | Film: kontras +10-25, saturasi -5-15, vignette +15-30, grain halus | Kontras/saturasi tinggi, filter HD, flash |
| Transisi | 2-3 jenis halus: whip, zoom, light leak, film burn, dissolve, match cut, durasi 8-20 frame | Glitch, mirror, kaleidoskop, flash, zoom goyang |
| Efek | Maksimal 2: grain, retro, light leak, sparkle tipis | Banyak: shake, flash, glitch, mirror, distort |
| Overlay/sticker | Minimal, timestamp/garis kecil | Sticker, frame cute, teks besar |
| Cover | Frame terbaik HD + judul Inggris besar kontras | Foto orang/motor + teks slang besar |

---

## 11. Produksi massal dengan pyCapCut

pyCapCut (GuanYixuan/pyCapCut, terinstall lokal v0.0.4) membuat file draft CapCut dari script Python. Draft hanya dibuka di CapCut desktop, lalu bisa di-upload ke Cloud Space untuk lanjut di HP. Export dan upload template tetap manual.

### Bisa diotomatiskan di draft

- Susunan timeline pola: urutan slot, durasi tiap klip/foto, titik potong mengikuti grid beat yang sudah ditentukan.
- Teks opening, caption kecil, penutup: isi, posisi, ukuran, warna, animasi masuk/keluar dasar.
- Keyframe zoom/pan/rotate per klip dengan nilai skala dan easing yang ditulis di script.
- Transisi dan efek yang tersedia di enum pyCapCut, filter, mask, sticker dasar.
- Audio file lokal: potongan, fade in/out, volume keyframe, efek audio dasar.
- Variasi massal: satu pola menghasilkan banyak draft dengan mengganti tema klip, teks, urutan, dan judul. Contoh: pola Daily Vlog 8 slot dibuat varian kota, kafe, hujan, pagi, malam dalam sekali jalan script.

### Harus manual di CapCut

- Memilih musik dari library commercial CapCut dan memastikan copyright check lolos. Musik library tidak bisa dimasukkan dari script.
- Memeriksa font yang benar-benar tersedia di akun/region dan mengganti padanan bila tidak ada.
- Menilai tone warna antar klip secara visual, menyesuaikan grading per klip.
- Memilih cover frame terbaik.
- Review akhir, monetisasi ON, judul, hashtag, upload sebagai template, dan cek status Buddy/Partner di Creator Center.

### Alur produksi realistis

1. Siapkan bank mentahan Pexels vertikal HD per tema, beri nama rapi per tema dan tone.
2. Script pyCapCut menghasilkan draft varian pola hari itu.
3. Buka draft di CapCut desktop, pasang musik library commercial, sesuaikan beat marker bila perlu.
4. Cek font, grading, cover, teks tidak typo.
5. Upload template dengan monetisasi aktif, judul kata kunci Inggris, hashtag relevan.
6. Catat performa ekspor per template untuk misi Buddy: target 5 template masing-masing 50 ekspor dalam sebulan.
7. Ritme: mulai 1 template per hari pola sama beda tema, naik ke 2-3 per hari hanya bila sanggup, minimal 5 template per bulan untuk mempertahankan status.

---

## 12. Tabel perbandingan lengkap domestik vs non-domestik

| Aspek | Domestik | Non-domestik |
|---|---|---|
| Audiens | Indonesia | AS/Eropa/global |
| Bahasa | Indonesia/slang | Inggris penuh |
| Pola utama | JJ foto, quotes/POV galau, birthday cute, JJ motor | Daily vlog cinematic, weekend/travel, coming soon/trailer, birthday/recap aesthetic |
| Durasi | 7-15 detik ikut sound viral | 15-33 detik, minimal 15 detik |
| Slot | 1-4 foto, birthday 5-8 foto | 4-10 slot pemula, contoh ekstrem 59 slot |
| Struktur | Siklus beat berulang, loop | Opening judul, isi montage, penutup emosional |
| Beat sync | Tiap beat/setengah beat, menghentak | Tiap 2-4 beat, halus |
| Keyframe | Punch zoom 103-130%, rotate, geser, shake | Ken Burns 100-112%, pan pelan, zoom punch opening |
| Transisi | Glitch, mirror, flash, kaleidoskop | Whip, zoom, light leak, film burn, dissolve, match cut |
| Efek | Banyak dan ramai | Maksimal 2, halus |
| Musik | DJ/breakbeat/phonk/lagu lokal viral | Library commercial, instrumental, sound luar |
| Font | Dekoratif bold, stroke tebal, warna mencolok | Kondensasi/serif elegan + sans bersih, putih krem |
| Teks | Lirik/quotes besar tengah | Judul besar + caption kecil lowercase + penutup |
| Mentahan | Foto pengguna, wajah lokal, motor | Pexels kota luar, daily life universal |
| Grading | Kontras/saturasi tinggi, ganti warna | Film selaras, golden hour/teal, grain, vignette |
| Cover | Foto orang + teks slang | Frame HD + judul Inggris |
| Judul/hashtag | Indonesia, #fyp | Kata kunci Inggris relevan |
| Kecepatan viral | Cepat, umur tren pendek | Lambat, evergreen/musiman berulang |
| Reward | Kecil per ekspor menurut komunitas | Lebih besar, peluang Pro Creator Lab for CapCutte |
| Copyright | Sering bermasalah | Didesain lolos copyright check |
| Produksi massal | Cepat, bahan foto sendiri | Butuh bank mentahan dan disiplin pola |

---

## 13. Checklist eksekusi satu template dari nol sampai upload

### Persiapan

- [ ] Tentukan pola dan pasar: non-domestik Daily Vlog/Weekend/Coming Soon/Birthday/Recap, atau domestik JJ/Quotes/Birthday/Motor.
- [ ] Tentukan judul kata kunci sebelum edit, tanpa typo.
- [ ] Siapkan 4-10 mentahan vertikal HD satu tema satu tone, tanpa logo brand, figur publik, watermark, objek terlarang.
- [ ] Siapkan teks opening, caption kecil, penutup. Non-domestik bahasa Inggris penuh.
- [ ] Pilih musik library commercial CapCut sesuai tema, dengarkan hook-nya.

### Editing

- [ ] Buat proyek 9:16, susun slot sesuai timeline pola.
- [ ] Tandai beat musik, potong klip menempel beat yang dipilih.
- [ ] Pasang keyframe zoom/pan tiap klip, jangan ada klip foto diam total.
- [ ] Pasang maksimal 2-3 jenis transisi dan maksimal 2 efek untuk non-domestik.
- [ ] Pasang teks maksimal 3 font, kontras, posisi aman dari zona caption.
- [ ] Grading selaras antar klip, cek di layar HP ukuran kecil.
- [ ] Fade in/out musik, volume seimbang, sound effect secukupnya.
- [ ] Durasi minimal 15 detik untuk non-domestik.

### Upload

- [ ] Cover frame terbaik + judul besar terbaca sebagai thumbnail.
- [ ] Judul template kata kunci, caption pendek, hashtag 4-6 relevan.
- [ ] Monetisasi template ON di Creator Center/pengaturan upload.
- [ ] Pastikan copyright verification passed. Bila gagal, ganti musik.
- [ ] Upload, lalu catat tanggal, pola, judul, dan pantau ekspor untuk misi Buddy.
- [ ] Jaga ritme minimal 5 template per bulan, target awal 1 per hari.

---

## 14. Batasan dan hal tidak terverifikasi

- Detail frame per frame akun tertentu tidak bisa diverifikasi dari web publik tanpa membuka template di aplikasi CapCut. Timeline di dokumen ini adalah rekonstruksi pola umum dari contoh teramati, dokumen komunitas, dan tutorial publik, ditandai sebagai perkiraan produksi.
- Angka uses/pengikut dari CPTBoost/Creator Lab for CapCutteCut adalah pihak ketiga. Klaim penghasilan kreator di Threads tidak terverifikasi.
- Nama sound effect berkode berasal dari dokumen komunitas di video: ratchet 1084919, camera burst 1144135, paper turning pages 182350. Nama efek modifikasi musik di video tidak jelas dan trik speed copyright tidak disarankan.
- Syarat program Buddy/Partner dan Pro Creator Lab for CapCutte berbasis dokumen 2025, cek ulang di Creator Center aplikasi versi terbaru sebelum eksekusi.
- Ketersediaan font, musik commercial, dan fitur auto-publish berbeda per akun, region, versi, dan status kreator terpilih.

---

## 15. Pola Non-Domestik F: Recap Kredit Film (bedah video 27 Des 2026)

Dua rasa dari satu pola (contoh Video 1 & 3: 28,8 dtk dan 36,4 dtk, ekspor 720x1280). Detail lengkap:
`references/bedah-video-recap-dump.md`.

- **Babak 1 (0–8 dtk)**: 1 klip hero vertikal bergerak pelan (kereta/jembatan/jalan), kamera statis, subjek
  diam. Varian **energik**: penghitung kecil "16 / 365" naik ke "365 / 365" + angka tahun raksasa berubah
  tiap ±0,5 dtk → "GOODBYE" + "2026" raksasa → digit terakhir flip/roll jadi "2027" → "WELCOME / A NEW
  BEGINNING". Varian **reflektif**: teks serif kata demi kata "AND WITH THAT, The [tahun] SEASON COMES TO
  AN END" (+ aksen script "The") → "[Good Night!]" 2–3 dtk; voiceover opsional satu kalimat.
- **Babak 2 aksen (±0,5–2,5 dtk)**: kartu strobo hitam ↔ krem menampilkan digit tahun satu per satu
  (±0,5–0,6 dtk/ganti), atau satu flash film burn/light leak di perbatasan babak.
- **Babak 3 montage (15–26 dtk)**: 25–40 foto satu tone sunset, potong **0,45–0,65 dtk** mengikuti beat
  (rata-rata ±0,55 dtk; potongan lurus, tanpa punch zoom; Ken Burns sangat tipis 100–105% atau diam).
- **Kredit bergulir**: satu blok teks panjang kolom kanan ±35% lebar layar, bergulir ke atas kontinu selama
  montage: judul kuning kapital (mis. "THE END OF 2026"), isi putih sans kecil (Directed by @Your Name,
  Written & Conceptualized by, Cinematography, Edited & Produced by, Original Score & Sound Design,
  POST-PRODUCTION TEAM, Color Grading, VFX Supervisor, Sound Mixing & Mastering, Film Editor, Archive
  Footage Restoration, STORY & MESSAGE + paragraf refleksi), placeholder "@Your Name"; gradien gelap
  vertikal sisi kanan di belakang kredit; kredit berakhir di atas zona caption 15% terbawah.
- **Tipografi**: energik = sans tebal kondensasi kapital (padanan Anton/Bebas Neue) 3 tingkat (raksasa, label
  kecil berjarak lebar, kredit); reflektif = serif elegan (padanan Playfair Display) + script aksen.
- **Musik**: instrumental library commercial, fade in 0,3–0,5 dtk, pelan di hook lalu naik saat montage,
  fade out 1 dtk. Potongan montage menempel setengah/satu beat track pilihan.

## 16. Pola Non-Domestik G: Travel Dump Grid (bedah video 27 Des 2026)

Contoh Video 2 (17,6 dtk, ekspor 720x1280). Detail lengkap: `references/bedah-video-recap-dump.md`.

- **Babak 1 (0–6,5 dtk)**: latar hitam; judul tengah "TRAVEL" sans ekstra tebal kapital + "DUMP" sans tipis
  kapital berjarak lebar di bawahnya, putih, muncul sejak frame pertama. Ubin foto grid 3 kolom muncul satu
  per satu tiap ±0,5 dtk mengelilingi judul sampai penuh; foto besar terakhir menimpa area judul lalu judul
  pindah ke atas foto (kolase selesai ±6,5 dtk).
- **Babak 2 (6,5–17,6 dtk)**: 15–18 foto full-screen berurutan, potong **0,65–1,0 dtk**, tanpa teks sama
  sekali, satu tone hangat (video contoh paling jenuh & cerah dibanding recap).
- **Musik**: instrumental membangun — pelan di babak grid (−18 s/d −21 dB), naik ke penuh di babak
  full-screen (−11 s/d −13 dB); contoh estimasi ±66/132 BPM.
- **Cover/hook**: grid terisi bertahap = hook tanpa voiceover & tanpa teks tambahan; frame pertama langsung
  ada 1 ubin + judul.

**Checklist QA recap/dump**: hook teks < 0,5 dtk; hitungan/flip tahun benar; kredit terbaca di thumbnail
kecil & tidak masuk 15% terbawah; semua foto satu tone; potongan menempel beat; tanpa logo brand/figur
publik; placeholder teks jelas untuk diganti pengguna ("@Your Name", "You"); tanpa watermark CapCut.
