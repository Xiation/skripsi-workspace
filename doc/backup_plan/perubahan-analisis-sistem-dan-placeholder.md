# Perubahan Bab 3: Analisis Sistem (3.4) dan Placeholder

Dibuat 8 Desember 2026. Berisi kalimat sekarang dan usulan pengganti, untuk dicek sebelum ditulis ke dokumen. **Semua butir B3.4-1 sampai B3.4-8 dan B3.P-1 sampai B3.P-4 sudah diterapkan ke `bab3-metodologi-penelitian.md` pada 8 Desember 2026** (cadangan sebelum diterapkan: scratchpad `hum/bab3-sebelum-analisis-sistem.md`). Status: `[ ]` belum, `[x]` sudah.

## Keputusan yang mendasari

1. **Tabel kebutuhan sistem (3.4) dihapus**, supaya penelitian tidak terikat pada kebutuhan yang harus dibuktikan terpenuhi. Analisis sistem tidak dihilangkan, melainkan disusun ulang dengan tiga bagian:
   - fungsi sistem (ditulis sebagai kemampuan, bukan syarat),
   - bagian sistem (tiga bagian yang sudah ada),
   - faktor yang mengganggu keterbandingan dan cara mengendalikannya (ditulis sebagai upaya, dengan penyimpangan **dicatat dan dilaporkan**, bukan membatalkan penelitian).
2. **Komitmen yang sama harus ikut dilonggarkan** di semua tempat yang merujuk ke tabel itu atau memuat "kriteria sesi sah" (butir B3.4-2 sampai B3.4-7), kalau tidak, naskah tetap mengikat meskipun tabelnya hilang.
3. **Placeholder angka dihapus dan kalimatnya dibuat umum**, tetapi **cara menetapkannya tetap tertulis** (di 3.6.1 "Penetapan parameter"). Alasannya: tidak ada acuan angka yang pasti untuk Raspberry Pi, dan angka yang ditulis bisa dikritik penguji. Tanpa angka dan tanpa cara penetapan, naskah terbaca tidak punya protokol.
4. Pengecualian: `[n]` di tabel kebutuhan (3.4) hilang bersama tabelnya.

**Acuan untuk jawaban lisan jika ditanya "berapa?"** (dari PDF, bukan untuk ditulis di naskah):
- Kong et al. (2026): 100 inferensi per model, 10 pertama dibuang sebagai pemanasan, simpangan baku latensi di bawah 1% dari rata-rata.
- Jabbar et al. (2026): 1.000 iterasi setelah 50 iterasi pemanasan, daya dicuplik tiap 100 ms.
- Hoefler & Belli (2015): acuan jumlah ulangan dan pelaporan.
- Catatan: acuan Kong dan Jabbar adalah jumlah inferensi per sesi pada Jetson dan SoC Rockchip, bukan ulangan sesi di Pi dengan jeda pendinginan. Jadi tidak otomatis berlaku. Jawaban yang aman: nilai akhir ditetapkan dari pengujian awal.

---

## B3.4-1. Bagian 3.4 Analisis Sistem

- [x] **Sekarang** (ringkas):
  - Pembuka: "Keberhasilan penelitian ini ditentukan oleh validitas pengukuran, ... Perbandingan dinyatakan sah apabila sistem pengujian memenuhi kebutuhan sistem pada Tabel [XX]."
  - Satu blok kode berisi catatan pribadi ("kayaknya tabel kebutuhan sistem ga perlu, ...").
  - **Tabel [XX] Kebutuhan Sistem** (10 baris, termasuk `[n ditetapkan]`).
  - Paragraf "Sistem terdiri atas tiga bagian ...".
  - Paragraf "Permasalahan utama ..." yang berakhir "..., sehingga kebutuhan 6 sampai 9 ditetapkan untuk membatasinya."
  - Baris catatan "Gambar [XX] gambar diagram hubungan antara perangkat lunak, perangkat keras, dan skenario pengujian, yang ada di doc/main/images".
- **Usulan** (seluruh 3.4):

  > Keberhasilan penelitian ini ditentukan oleh validitas pengukuran, bukan oleh pencapaian target kinerja tertentu, karena penelitian membandingkan dua pendekatan dan hasil apa pun tetap menjawab rumusan masalah. Karena itu, analisis sistem difokuskan pada bagian sistem yang diukur dan faktor yang dapat memengaruhi keterbandingan hasil.
  >
  > Sistem pengukuran berfungsi menjalankan inferensi kedua pendekatan pada data uji yang sama, mencatat waktu setiap tahap pemrosesan, mencatat tegangan, arus, daya, dan suhu selama inferensi berlangsung, lalu mengolah log menjadi latensi end-to-end, energi per inferensi, penggunaan sumber daya, dan mAP@0.5.
  >
  > Sistem terdiri atas tiga bagian yang dipisahkan agar pencatatan tidak mengganggu inferensi yang diukur, seperti ditunjukkan pada Gambar [XX]. *(isi paragraf tetap seperti sekarang: unit uji, jalur daya, laptop; hanya kalimat terakhir yang berubah menjadi:)* Kamera dan instrumen ukur lux hanya dipakai pada tahap perekaman data validasi dan uji di ruangan indoor, sehingga tidak terhubung ke Raspberry Pi saat pengukuran.
  >
  > Permasalahan utama dalam sistem ini adalah kondisi pengukuran yang tidak seragam. Penjatuhan tegangan pada resistor shunt INA219 dapat memicu undervoltage, suhu yang berbeda antar-sesi dapat memicu throttling, dan pencatat yang berjalan pada Raspberry Pi yang sama dapat menambah beban CPU. Perangkat tambahan yang tersambung ke Raspberry Pi juga ikut menarik daya yang terbaca oleh INA219. Kondisi tersebut membuat selisih antar-pendekatan tidak dapat dipastikan berasal dari pendekatannya sendiri. Karena itu, kondisi pengukuran dikendalikan dan dipantau selama penelitian, antara lain melalui catu daya yang disetel agar tidak terjadi undervoltage, pendingin aktif dan pemeriksaan status throttling, jeda pendinginan antar-ulangan, verifikasi pembacaan INA219 dengan multimeter, serta pengoperasian Raspberry Pi melalui SSH tanpa perangkat tambahan. Penyimpangan yang terjadi dicatat dan dilaporkan bersama hasil pengukuran.

- Yang dihapus: kalimat "Perbandingan dinyatakan sah apabila ...", blok catatan pribadi, seluruh Tabel Kebutuhan Sistem, dan kalimat "kebutuhan 6 sampai 9 ditetapkan untuk membatasinya".
- Baris catatan "Gambar [XX] gambar diagram ..." tetap sampai gambarnya dimasukkan.
- Efek samping: nomor `Tabel [XX]` sesudahnya bergeser satu (Tabel Kebutuhan Sistem hilang).

## B3.4-2. Tabel tahapan penelitian, baris 2 (baris 55)

- [x] **Sekarang:**
  > | 2 | Analisis dan Perancangan Sistem | Menghasilkan kebutuhan perangkat keras dan perangkat lunak, serta syarat validitas pengukuran<br>Menghasilkan diagram blok ...
- **Usulan:**
  > | 2 | Analisis dan Perancangan Sistem | Menghasilkan kebutuhan perangkat keras dan perangkat lunak, serta faktor yang memengaruhi validitas pengukuran<br>Menghasilkan diagram blok ...

## B3.4-3. Pembuka 3.5 (baris 94)

- [x] **Sekarang:**
  > ...agar pengukuran daya serta waktu tidak mengganggu inferensi yang diukur, **sesuai kebutuhan sistem pada Tabel [XX]**.
- **Usulan:**
  > ...agar pengukuran daya serta waktu tidak mengganggu inferensi yang diukur.

## B3.4-4. Pembuka 3.6 (baris 122)

- [x] **Sekarang:**
  > ...Seluruh pengujian dijalankan pada Raspberry Pi 5 dengan konfigurasi yang sama untuk kedua pendekatan, **sesuai syarat validitas pada Tabel [XX]**.
- **Usulan:**
  > ...Seluruh pengujian dijalankan pada Raspberry Pi 5 dengan konfigurasi yang sama untuk kedua pendekatan.

## B3.4-5. 3.6.2 paragraf pembuka (baris 136)

- [x] **Sekarang:**
  > ...Keluaran pengujian adalah nilai ukur setiap parameter untuk masing-masing pendekatan, **dan sebuah sesi pengukuran hanya diterima apabila memenuhi kriteria sesi sah pada Tabel [XX]**.
- **Usulan:**
  > ...Keluaran pengujian adalah nilai ukur setiap parameter untuk masing-masing pendekatan, dan kondisi yang dijaga pada setiap aspek ditunjukkan pada Tabel [XX].

## B3.4-6. 3.6.2 tabel rancangan pengujian kinerja (baris 140 sampai 145)

- [x] **Kolom "Kriteria sesi sah" menjadi "Kondisi yang dijaga"**, dengan isi:

| No | Sekarang | Usulan |
|---|---|---|
| 1 | Frame pemanasan tidak dihitung, tidak ada throttling | Frame pemanasan tidak dihitung, status throttling dipantau |
| 2 | Galat INA219 diketahui (3.6.1), tidak ada undervoltage | Galat INA219 diverifikasi (3.6.1), tegangan di sisi beban dipantau |
| 3 | Status throttling bersih | Status throttling dicatat |
| 4 | Suhu awal tiap sesi seragam | Suhu awal sesi dijaga seragam melalui jeda pendinginan |

- [x] **Baris 4, kolom "Cara pengujian":**
  - Sekarang: "Sesi diulang [n] kali dengan urutan pendekatan yang diselang-seling dan jeda pendinginan"
  - Usulan: "Sesi diulang beberapa kali dengan urutan pendekatan yang diselang-seling dan jeda pendinginan"
- Kolom "Keluaran (pertimbangin perlu dimasukin atau ga ini)": catatan pribadimu di judul kolom belum kuubah.

## B3.4-7. 3.6.2 paragraf "Pengujian dilakukan pada kondisi yang sama..." (baris 147)

- [x] **Sekarang:**
  > Pengujian dilakukan pada kondisi yang sama untuk kedua pendekatan, **sesuai kebutuhan nomor 5 sampai 9 pada Sub-bab 3.4**. Raspberry Pi 5 dijalankan tanpa monitor ...
- **Usulan:**
  > Pengujian dilakukan pada kondisi yang sama untuk kedua pendekatan. Raspberry Pi 5 dijalankan tanpa monitor ... *(sisanya tetap)*

## B3.4-8. "Lux Sensor" menjadi "instrumen ukur lux" (tiga tempat di Bab 3)

Alasan: alat ini hanya dipakai mencatat kondisi cahaya saat perekaman, jadi tidak perlu terikat pada satu jenis alat.

- [x] **Baris 24, tabel bahan, baris 9:**
  - Sekarang: `| 9 | BH1750 Lux Sensor | Mencatat intensitas cahaya ruangan pada setiap sesi perekaman |`
  - Usulan: `| 9 | Instrumen ukur lux | Mencatat intensitas cahaya ruangan pada setiap sesi perekaman |`
  - Nama BH1750 ikut kuhapus supaya tidak terikat pada satu alat. Kalau mau tetap ditulis: `Instrumen ukur lux (BH1750)`.
- [x] **Baris 44, paragraf laptop, kalimat terakhir:**
  - Sekarang: "Sementara itu, **lux meter** digunakan untuk mencatat intensitas cahaya ruangan saat citra uji direkam, ..."
  - Usulan: "Sementara itu, **instrumen ukur lux** digunakan untuk mencatat intensitas cahaya ruangan saat citra uji direkam, ..."
  - Disamakan supaya satu istilah dipakai di seluruh naskah.
- [x] **Baris 86, paragraf "Sistem terdiri atas tiga bagian":** sudah tercantum di B3.4-1 (kalimat terakhir), jadi ikut diterapkan bersama B3.4-1, tidak perlu dua kali.
- Dokumen `perubahan-dataset-exdark-dan-rekaman.md` baris 84 dan 96 ("lux meter", "Lux Sensor") hanya mengutip teks lama yang sudah diterapkan, jadi tidak kuubah.

---

## B3.P-1. 3.6.1 "Penetapan parameter" (baris 132)

- [x] **Sekarang:**
  > **Penetapan parameter.** Dari pengujian awal ditetapkan jumlah frame warm-up [n], jeda pendinginan antar-ulangan [detik atau suhu target], jumlah thread [n], laju cuplik pencatat [Hz], dan jumlah ulangan pengukuran [n]. Jumlah ulangan ditentukan dari variasi latensi antar-ulangan sehingga cukup untuk membedakan kedua pendekatan.
- **Usulan:**
  > **Penetapan parameter.** Dari pengujian awal ditetapkan jumlah frame pemanasan, durasi pencatatan daya idle, jeda pendinginan antar-ulangan, jumlah thread, laju cuplik pencatat, dan jumlah ulangan pengukuran. Jumlah frame pemanasan ditentukan dari titik saat latensi per frame tidak lagi menurun, durasi pencatatan daya idle dari titik saat rata-rata daya stabil, dan jeda pendinginan dari waktu yang dibutuhkan suhu CPU untuk kembali mendekati suhu awal sesi. Jumlah thread ditetapkan sama untuk kedua pendekatan, laju cuplik dipilih agar sampel daya cukup tanpa menambah beban CPU yang berarti, dan jumlah ulangan ditentukan dari variasi latensi antar-ulangan sehingga cukup untuk membedakan kedua pendekatan.
- Kata "stabil", "cukup", dan "berarti" masih bisa dikejar penguji. Jawabannya: ambangnya ditetapkan dari pengujian awal.

## B3.P-2. 3.6.2 kelima kegiatan per ulangan (baris 149)

- [x] **Sekarang** (bagian yang berubah ditebalkan):
  > Pertama, daya idle dicatat selama **[t detik]**, yaitu daya dasar ... Kedua, **[n] frame pertama** dijalankan sebagai fase pemanasan (warm-up) dan tidak dihitung dalam data latensi, karena frame awal **cenderung** lebih lambat akibat inisialisasi graph runtime serta mekanisme penyesuaian frekuensi CPU (Jabbar et al., 2026; Kong et al., 2026). ... Keempat, status throttling sistem diperiksa, **di mana ulangan yang mengalami kondisi undervoltage atau thermal throttling dibuang dan diulang** untuk menghindari artefak pembengkakan latensi non-model (Jabbar et al., 2026). Kelima, Raspberry Pi 5 didiamkan selama interval pendinginan sampai suhu CPU kembali ke **[nilai awal]** agar ... (Hoefler **dan** Belli, 2015).
- **Usulan:**
  > Pertama, daya idle dicatat selama durasi yang cukup untuk memperoleh rata-rata yang stabil, yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model. ... Kedua, beberapa frame pertama dijalankan sebagai fase pemanasan (warm-up) dan tidak dihitung dalam data latensi, karena frame awal **dapat** lebih lambat akibat inisialisasi graph runtime serta mekanisme penyesuaian frekuensi CPU (Jabbar et al., 2026; Kong et al., 2026). ... Keempat, status throttling sistem diperiksa, dan ulangan yang mengalami kondisi undervoltage atau thermal throttling dibuang dan diulang untuk menghindari artefak pembengkakan latensi non-model (Jabbar et al., 2026). Kelima, Raspberry Pi 5 didiamkan selama interval pendinginan sampai suhu CPU kembali mendekati suhu awal sesi agar ... (Hoefler & Belli, 2015).
- "di mana" sebagai kata sambung dan "dan" di dalam kurung ikut kuperbaiki (aturan gayamu), karena kalimatnya memang diubah.
- "cenderung" menjadi "dapat" di kalimat warm-up (kegiatan kedua): penyebab di Pi CPU-only belum terbukti, dan Jabbar serta Kong memakai Jetson dan SoC Rockchip, jadi sitasinya mendukung praktik warm-up, bukan mekanismenya di Pi. Besarnya efek diperiksa dari log 50 sampai 100 frame pertama di pengujian awal.

## B3.P-3. 3.5.3 pencatat daya dan suhu (baris 118)

- [x] **Sekarang:**
  > ...membaca INA219 melalui I2C dan suhu CPU **pada laju cuplik rendah [Hz] (perlu diperiksa lagi via literatur)**. Hasil kedua log ...
- **Usulan:**
  > ...membaca INA219 melalui I2C dan suhu CPU pada laju cuplik yang tidak membebani CPU. Hasil kedua log ...
- Catatan: Jabbar et al. (2026) mencuplik daya tiap 100 ms. Itu jawaban lisan jika ditanya, bukan untuk ditulis.

## B3.P-4. 3.7.7 Penyajian hasil (baris 236)

- [x] **Sekarang:**
  > Pengukuran kinerja diulang sebanyak [n] kali (3.6.2), sehingga ... mAP@0.5 dihitung satu kali karena model dan data uji bersifat tetap
- **Usulan:**
  > Pengukuran kinerja diulang beberapa kali (3.6.2), sehingga ... mAP@0.5 dihitung satu kali karena model dan data uji bersifat tetap.
- Titik di akhir ikut ditambahkan. Judul "3.7.7 Penyajian Hasil (ga perlu detail)" belum kuubah.

---

## Yang tidak diubah

- Catatan pribadi lain di naskah (judul kolom "pertimbangin ...", judul 3.7.7, batasan 5 Bab 1) sengaja tidak kusentuh, sesuai keputusan menunda.
- Nomor `Tabel [XX]` dan `Gambar [XX]` lain tetap placeholder.
- `[ISI: alat penghitung GFLOPs]` di 3.7.5 tetap, karena itu keputusan alat, bukan angka.

## Hal yang perlu dicek berulang

- [ ] Apakah Tabel Kebutuhan Sistem benar-benar tidak dibutuhkan formatnya oleh prodi (analisis sistem biasanya memuat kebutuhan). Jika pembimbing menanyakannya, jawabannya ada di paragraf "Sistem pengukuran berfungsi ...".
- [ ] Apakah "kondisi yang dijaga" di tabel 3.6.2 terasa cukup, atau kolomnya sebaiknya dihapus sama sekali.
- [ ] Jawaban lisan jika ditanya "berapa frame pemanasan, berapa ulangan": dari pengujian awal, mengacu Kong, Jabbar, dan Hoefler & Belli.
