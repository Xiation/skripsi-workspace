# Pertimbangan: Pengukuran Daya dengan PMIC Raspberry Pi 5 (menggantikan INA219)

Dibuat 10 Desember 2026, untuk dibaca ulang. **Belum ada yang diterapkan ke naskah.** Isinya: (1) pertimbangan lengkap, (2) pilihan, (3) daftar kalimat naskah yang terdampak beserta usulan penggantinya.

Latar: Abyan mengusulkan mengukur daya dari pengukuran internal Raspberry Pi 5 (PMIC), bukan lewat INA219. Abyan sudah menyadari bahwa ini mengubah metodologi (tidak ada lagi verifikasi multimeter dan koreksi galat INA219), menerima trade-off-nya, dan ingin menempatkannya sebagai batasan penelitian. Prototipe pembacanya sudah ada di `src/measurement/pmic_read.py`.

Penanda status fakta di dokumen ini: **[terverifikasi]** dari sumber yang kubaca langsung, **[penalaran]** kesimpulanku sendiri, **[belum dicek]** belum bisa kupastikan.

---

## 1. Ringkasan

- **Penilaian:** pindah ke PMIC masuk akal untuk pertanyaan penelitianmu, karena yang dibandingkan adalah dua pendekatan pada papan yang sama, bukan watt mutlak. Syaratnya: klaim dibatasi ke "relatif", dan batasannya ditulis jelas.
- **Preseden ada.** Jabbar et al. (2026), sumber definisi daya idle, daya dinamis, dan mAP per Joule di naskahmu, mengukur daya dengan pemantau yang terpasang pada papan (INA3221 pada Jetson Nano). Kong et al. (2026) memakai pengukur USB eksternal. Jadi kedua cara ada di literatur yang kamu pakai (bagian 3).
- **Risiko terbesar bukan di validitas, tetapi di nilai instrumentasi.** Catatan stress test-mu sendiri menyebut kontribusi terkuat untuk Elektronika dan Instrumentasi adalah protokol pengukuran dengan INA219. Tanpa INA219, bagian perancangan alat ukur dan kalibrasinya hilang (bagian 4, R1).
- **Bias PMIC belum diketahui besarnya.** Itu yang membuat "batasan" masih terbuka. Percobaan sekitar setengah jam dengan INA219 yang sudah kamu punya bisa menjawabnya sebelum kamu memutuskan (bagian 6).
- **Dampak ke naskah:** Bab 1 satu batasan baru, Bab 2 tiga kalimat, Bab 3 sekitar 20 titik di sepuluh sub-bab, dua gambar, dan satu entri daftar pustaka diganti (bagian 7).

Keputusan yang perlu diambil: (1) pilihan A, B, atau tetap INA219 (bagian 5), (2) apakah percobaan di bagian 6 dijalankan dulu, (3) kapan Mas Lukman diberi tahu, karena metodologi yang sudah ia baca berubah.

---

## 2. Apa yang sebenarnya diukur PMIC

Sumber: panduan Arm *Measure llama.cpp energy per token on a Raspberry Pi 5* (halaman *Read power from the PMIC*, *Log rail power to a CSV file*, dan *Measure joules per token*), dibaca 10 Desember 2026. Ini panduan praktisi, bukan paper.

**Yang diukur [terverifikasi]:**
- `vcgencmd pmic_read_adc` mengeluarkan satu pembacaan arus (`_A`) dan satu pembacaan tegangan (`_V`) untuk tiap rel. Ada 12 rel yang punya arus dan tegangan: `3V7_WL_SW`, `3V3_SYS`, `1V8_SYS`, `DDR_VDD2`, `DDR_VDDQ`, `1V1_SYS`, `0V8_SW`, `VDD_CORE`, `3V3_DAC`, `3V3_ADC`, `0V8_AON`, `HDMI`.
- `EXT5V_V` (tegangan masukan 5 V) dan `BATT_V` hanya punya tegangan.
- Daya total yang dihitung panduan itu dan `pmic_read.py` adalah jumlah arus × tegangan di 12 rel tersebut.

**Yang tidak diukur [terverifikasi, kutipan Arm]:**
- "It isn't the power at the wall or at the USB-C input"
- "The losses in the PMIC regulators, the fan, and USB devices powered from the 5 V input aren't included"
- "There's no input current reading, so the total input power isn't available" (tentang `EXT5V_V`)
- Kedua rel DDR disebut sebagai batas bawah daya memori.

**Cara pakai yang dianjurkan Arm [terverifikasi]:**
- "Use the rail sum to compare settings on the same board"
- "If you need the absolute input power, measure it with a USB-C power meter"

**Pencuplikan [terverifikasi]:**
- Satu pembacaan penuh sekitar 25 ms, jadi sekitar 40 sampel per detik. Membaca satu kanal sekitar 4 ms.
- Tiap sampel memulai satu proses `vcgencmd`, dan pencatat berjalan pada empat inti yang sama dengan beban yang diukur. Arm tidak memberi angka overhead-nya.

**Protokol energi per token Arm [terverifikasi]:** jendela idle sebelum pengujian, daya rata-rata di jendela × lama jendela, versi dengan dan tanpa daya idle, `get_throttled` diperiksa sebelum dan sesudah (hasil tidak sah jika tidak `0x0`), minimal 50 sampel per jendela. Pola ini hampir sama dengan protokolmu.

**Tentang `pmic_read.py` milikmu [terverifikasi terhadap format Arm]:**
- Regex cocok dengan format keluaran, dan penjumlahan hanya mengambil rel yang punya arus dan tegangan, jadi EXT5V dan BATT otomatis terbuang.
- Faktor `watt * 1.15` ("overhead PMIC") adalah tebakan, belum bersumber.
- Dua proses `vcgencmd` per sampel (daya dan suhu). Suhu bisa dibaca dari berkas sysfs tanpa memulai proses [belum dicek di Pi-mu: `/sys/class/thermal/thermal_zone0/temp`].
- Siklus 1 Hz di skrip itu untuk uji coba, bukan untuk pengukuran.

---

## 3. Cara literatur yang kamu pakai mengukur daya

Dibaca langsung dari PDF di `LLE OBJECT DETECTION/`.

| Sumber | Alat ukur daya | Kutipan |
|---|---|---|
| Kong et al. (2026), RV1106, RK3568, RK3588 | **Pengukur USB eksternal** | "Power was recorded using an external USB power meter under steady-state conditions. Energy per inference (mJ/frame) was obtained as: E = P × t" |
| Jabbar et al. (2026), Jetson Nano | **Pemantau on-board (INA3221)** | "the power consumption is sampled at 100ms intervals and the mean power consumption along with the standard deviation is calculated per trial and averaged across all 5 trials using the power monitoring component (INA3221) integrated on the Jetson Nano" |
| Megalingam et al. (2026), Raspberry Pi 5 | Tidak dijelaskan | "power consumption remained within the 4.8 W" (tanpa alat ukur, tanpa energi per inferensi) |

Implikasi:
- **Koreksi atas jawabanku sebelumnya.** Aku sempat menulis bahwa kamu menyimpang dari Kong et al. yang memakai alat eksternal. Itu benar untuk Kong, tetapi Jabbar et al. justru memakai pemantau on-board. Jadi pengukuran internal punya preseden pada sumber yang paling sering kamu kutip.
- **Preseden itu tidak identik.** Pemantau on-board di Jetson Nano adalah INA3221, sedangkan di Raspberry Pi 5 adalah PMIC yang mengukur rel keluaran. Rel mana yang diukur INA3221 di Jetson tidak kuperiksa [belum dicek], jadi jangan menulis bahwa keduanya setara.
- Pembanding terdekat adalah Megalingam et al. (2026), yang justru tidak menjelaskan alatnya. Kamu tetap lebih terbuka daripada paper yang mengukur Raspberry Pi 5 sebelum ini.

---

## 4. Pertimbangan

### 4.1 Keuntungan

- **B1. Risiko undervoltage dari INA219 hilang.** Resistor shunt menjatuhkan tegangan, dan itu yang membuat catu daya harus disetel dan tegangan sisi beban dipantau di naskah sekarang. Dengan PMIC tidak ada komponen seri di jalur daya.
- **B2. Tidak ada kabel seri, catu daya yang disetel, dan multimeter.** Rancangan perangkat keras, pengujian awal, dan Gambar 3.1 jadi jauh lebih sederhana.
- **B3. Mudah direplikasi.** Siapa pun yang punya Raspberry Pi 5 bisa mengulang pengukuran tanpa merakit apa pun.
- **B4. Kipas tidak ikut terukur [terverifikasi, Arm].** Daya kipas berubah menurut suhu. Pada pengukuran INA219 yang menangkap daya total, variasi itu ikut terbaca dan bisa mengacaukan perbandingan dua model. Pada PMIC variasi itu tidak ada. [penalaran: dampaknya pada hasilmu belum diukur]
- **B5. Tegangan masukan masih bisa dipantau.** `EXT5V_V` ada di keluaran yang sama, jadi pemeriksaan "tegangan di sisi beban dipantau" di 3.6.1 dan 3.6.2 bisa dipertahankan dengan sumber lain. Status undervoltage juga tetap terbaca lewat `vcgencmd get_throttled`.

### 4.2 Kerugian dan risiko

- **R1. Nilai instrumentasi turun.** `doc/stress-test-formulasi-masalah.md` (bagian 2) menulis: "Kontribusi terkuat untuk Elektronika dan Instrumentasi adalah protokol pengukurannya: daya dengan INA219, energi per inferensi, dan latensi per tahap." Dengan PMIC, yang hilang adalah perancangan rangkaian pengukur, verifikasi terhadap alat acuan, dan penetapan galat. Penguji dari instrumentasi bisa bertanya "di mana instrumentasinya?". [penalaran] Penangkalnya: protokol (daya idle, interleaving, throttling, evaluasi overhead pencatat) tetap ada, dan pilihan B di bawah menambahkan karakterisasi alat ukur.
- **R2. Besar bias tidak diketahui.** Faktor 1,15 di skripmu tebakan. Satu proyek komunitas ([jfikar/RPi5-power](https://github.com/jfikar/RPi5-power)) melaporkan fit linear `daya_nyata = 1,1451 × daya_PMIC + 0,5879 W` pada papan dan pengukurnya sendiri. Dua hal yang bisa dipetik: bentuknya gradien ditambah offset, bukan faktor tunggal, dan itu satu papan, jadi bukan angka umum. [terverifikasi sebagai klaim sumber itu, bukan sebagai kebenaran umum]
- **R3. Urutan hasil bisa goyah jika selisihnya kecil.** E = P × t. Latensi t diukur timer CPU, tidak terpengaruh pengukur daya. Bias daya yang hampir proporsional tidak mengubah urutan, kecuali selisih energi kedua pendekatan kecil. [penalaran, belum diuji]
- **R4. Daya mutlak tidak sebanding dengan paper lain.** Angka watt di naskahmu lebih rendah dari daya di port USB-C, jadi jangan dibandingkan langsung dengan Megalingam (4,8 W) atau Kong.
- **R5. Overhead pencatat lebih berat.** Tiap sampel memulai proses baru dan berjalan di inti yang sama dengan inferensi (Arm). Kriteria "laju cuplik tidak membebani CPU" di 3.5.3 dan 3.6.1 jadi lebih penting dan perlu diukur. Pencuplikan maksimal sekitar 40 Hz, cukup untuk daya rata-rata sesi, tidak cukup untuk daya per frame. Persamaan (3.5) memakai daya rata-rata, jadi ini tidak masalah.
- **R6. Rel yang tidak terukur.** Rugi regulator, kipas, dan USB tidak masuk. Rel lain seperti HDMI ikut terukur [terverifikasi, ada di 12 rel], jadi menjalankan Pi dengan monitor tetap mengubah angkanya.
- **R7. Reproduksibilitas bergantung firmware.** Format keluaran `vcgencmd` bisa berbeda antar versi firmware [belum dicek]. Catat `vcgencmd version` dan versi kernel di tiap sesi.
- **R8. Sumber sitasi lemah.** Untuk metode PMIC baru ada panduan Arm (praktisi) dan proyek komunitas, belum ada paper. Dokumentasi resmi Raspberry Pi untuk `vcgencmd pmic_read_adc` belum kuperiksa [belum dicek].
- **R9. Perubahan metodologi.** Pembimbing sudah membaca metodologi dengan INA219. Perubahan ini perlu dikabarkan, bukan dimunculkan di sidang.

---

## 5. Pilihan

| | Tetap INA219 (status quo) | **A.** PMIC saja | **B1.** PMIC + karakterisasi sekali dengan INA219 | **B2.** PMIC + karakterisasi sekali dengan pengukur USB-C |
|---|---|---|---|---|
| Alat pengukur utama | INA219 | PMIC | PMIC | PMIC |
| Referensi eksternal | Multimeter | Tidak ada | INA219 (+ multimeter bila INA219 mau dipercaya sebagai acuan) | Pengukur USB-C eksternal |
| Hasil kalibrasi | Galat INA219 | Tidak ada | Bias PMIC (gradien dan offset) | Bias PMIC (gradien dan offset) |
| Nilai instrumentasi | Paling tinggi | Paling rendah | Sedang-tinggi | Sedang-tinggi |
| Beban perancangan | Rangkaian seri, catu daya disetel | Hampir nol | Hanya di pengujian awal | Hanya di pengujian awal, perlu membeli alat |
| Daya yang terukur | Daya masukan DC | Rel keluaran PMIC | Rel PMIC (+ koreksi ke daya masukan) | Rel PMIC (+ koreksi ke daya masukan) |
| Batasan di naskah | Daya mutlak | Bias tidak diketahui | Bias diketahui | Bias diketahui |

Pengukur USB-C eksternal (B2) adalah alat yang sama dengan yang disarankan Arm dan dipakai Kong et al. [terverifikasi]. INA219 sebagai acuan (B1) punya kekurangan: ia sendiri perlu diverifikasi dengan multimeter agar bisa dipercaya sebagai acuan, jadi rantai verifikasinya tetap ada, hanya pindah ke pengujian awal.

**Rekomendasi [penalaran]:** B (salah satunya), dengan percobaan di bagian 6 sebagai langkah pertama. Alasannya: (1) INA219 sudah ada, (2) mengubah "batasan: bias tidak diketahui" menjadi "bias terukur", (3) menyelamatkan unsur kalibrasi alat ukur untuk Elektronika dan Instrumentasi. A tetap sah, dan sesuai pilihanmu sekarang, dengan risiko R1 dan R2 ditanggung di sidang.

Usulan kalimat di bagian 7 ditulis untuk **pilihan A**. Selisih untuk **pilihan B** ditandai `[B]`.

---

## 6. Percobaan kecil sebelum memutuskan

Tujuan: mengetahui besar dan bentuk bias PMIC pada papanmu, dengan perangkat yang sudah ada.

1. Pasang INA219 seri di jalur 5 V seperti rencana lama. Catat `vcgencmd version` dan versi kernel.
2. Jalankan pencatat PMIC dan pembaca INA219 bersamaan, tiap kondisi 2 sampai 3 menit: idle, lalu `stress-ng` pada beban CPU kira-kira 25%, 50%, 75%, 100%. Jeda beberapa menit di tiap kondisi agar suhu stabil.
3. Hitung rata-rata daya tiap kondisi dari kedua pengukur, buat plot daya INA219 terhadap daya PMIC, dan lihat bentuknya.
4. Ukur juga: waktu satu pembacaan PMIC di papanmu, dan pengaruh pencatat pada latensi inferensi (jalankan inferensi dengan dan tanpa pencatat).
5. Baca hasilnya:
   - Hubungan hampir lurus dengan sisa kecil: bias bisa dikarakterisasi, pilihan B layak, dan koreksi bisa dilaporkan.
   - Sisa besar atau tidak lurus: PMIC kurang cocok sebagai pengukur utama. Pertimbangkan tetap INA219.
   - Dalam semua kasus, bandingkan besar bias dengan selisih daya yang kamu harapkan antara kedua pendekatan. Jika bias jauh lebih kecil dari selisih itu, urutan hasil aman.

Percobaan ini tidak mengubah naskah dan tidak mengikat pilihan.

---

## 7. Dampak ke naskah: kalimat yang diganti

Nomor baris mengacu ke `doc/main/*.md` per 10 Desember 2026. Usulan memakai gaya naskahmu (tanpa "apabila" dan "di mana", sitasi dalam kurung memakai "&").

### 7.1 Bab 1

Hanya bagian 1.3 yang perlu bertambah. Butir 5 di 1.6 (baris 62: "Daya diukur dengan sensor INA219 pada jalur catu daya Raspberry Pi 5 ...") ikut berubah, tetapi 1.6 tidak disunting di markdown (dihapus dari Word saat submit).

- [ ] **P1-1. Batasan baru, butir 7 di 1.3** (setelah butir 6)
  - Sekarang: tidak ada.
  - Usulan [A]: "7. Daya diukur dari rel keluaran PMIC Raspberry Pi 5, sehingga tidak mencakup rugi konversi regulator, kipas pendingin, dan perangkat USB yang diberi daya dari masukan 5 V. Nilai daya dan energi karenanya bersifat relatif dan hanya dibandingkan antar-pendekatan pada papan yang sama, bukan sebagai daya masukan mutlak."
  - [B]: tambahkan di akhir: "Bias pembacaan terhadap pembanding eksternal dikarakterisasi pada pengujian awal dan dilaporkan bersama hasil."

### 7.2 Bab 2 (2.2.6)

- [ ] **P2-1. Baris 146**
  - Sekarang: "Daya listrik searah yang ditarik perangkat adalah hasil kali tegangan dan arus pada jalur catu dayanya:"
  - Usulan: "Daya listrik searah adalah hasil kali tegangan dan arus:"
- [ ] **P2-2. Baris 155** (hanya kalimat pertama berubah)
  - Sekarang: "Daya yang terbaca pada jalur catu daya mencakup seluruh perangkat, tidak hanya inferensi berlangsung. Karena itu, daya diukur pada dua kondisi, ..."
  - Usulan: "Daya yang terbaca mencakup seluruh beban pada titik pengukuran, tidak hanya inferensi. Karena itu, daya diukur pada dua kondisi, ..." *(sisanya tetap)*
- [ ] **P2-3. Baris 163** (kalimat kedua)
  - Sekarang: "Daya rata-rata itu dapat diukur dengan alat ukur eksternal pada jalur catu daya selama inferensi berkelanjutan (Kong et al., 2026)."
  - Usulan: "Daya rata-rata itu dapat diukur dengan alat ukur eksternal pada jalur catu daya selama inferensi berkelanjutan (Kong et al., 2026) atau dengan pemantau daya yang terpasang pada papan (Jabbar et al., 2026)."
  - Dasar: Kong memakai pengukur USB eksternal, Jabbar memakai INA3221 pada papan (bagian 3).

### 7.3 Bab 3

**3.1 Deskripsi Sistem**
- [ ] **P3-1. Baris 5**
  - Sekarang: "...Perangkat keras utama terdiri atas Raspberry Pi 5 sebagai unit yang diuji, sensor INA219 untuk mengukur tegangan dan arus pada jalur catu daya 5 V, serta sensor suhu internal Pi. ..."
  - Usulan: "...Perangkat keras utama terdiri atas Raspberry Pi 5 sebagai unit yang diuji, dengan pemantau daya internal (PMIC) untuk mengukur daya pada rel keluarannya serta sensor suhu internal. ..." *(sisanya tetap)*

**3.2 Alat dan Bahan: Tabel alat (baris 18, 19, 21, 35) dan paragraf laptop (baris 44)**
- [ ] **P3-2. Tabel alat, perangkat keras**
  - Baris 3 sekarang: `| 3 | Catu Daya DC 5 V | Sumber daya Raspberry Pi 5 dengan INA219 dipasang seri pada jalurnya |`
    Usulan: `| 3 | Catu Daya | Sumber daya Raspberry Pi 5 |`
  - Baris 4 sekarang: `| 4 | Modul Sensor INA219 | Mengukur tegangan bus, arus, dan daya pada jalur catu 5 V Raspberry Pi 5 menggunakan resistor shunt, lalu mengirim datanya melalui antarmuka I2C untuk menghitung daya dan energi per inferensi |`
    Usulan [A]: hapus baris. [B1]: `| 4 | Modul Sensor INA219 | Pembanding eksternal satu kali pada pengujian awal untuk mengkarakterisasi bias pembacaan PMIC |`
  - Baris 6 sekarang: `| 6 | Multimeter | Alat ukur pembanding untuk memverifikasi pembacaan tegangan dan arus INA219 dan menentukan batas galat pengukuran |`
    Usulan [A]: hapus baris. [B1]: tetap, dengan kegunaan "...memverifikasi pembacaan INA219 sebagai pembanding". [B2]: ganti menjadi `| 6 | Pengukur Daya USB-C | Pembanding eksternal satu kali pada pengujian awal untuk mengkarakterisasi bias pembacaan PMIC |`
  - Nomor baris sesudahnya bergeser.
- [ ] **P3-3. Tabel alat, perangkat lunak (baris 35)**
  - Sekarang: `| 10 | Library akses sensor INA219 melalui I2C | Membaca tegangan, arus, dan daya dari INA219 pada Raspberry Pi 5 |`
  - Usulan: `| 10 | Perintah vcgencmd | Membaca arus dan tegangan tiap rel PMIC serta suhu CPU pada Raspberry Pi 5 |`
  - [B1]: tambahkan baris library INA219 (tetap, hanya untuk pengujian awal).
- [ ] **P3-4. Paragraf laptop (baris 44)**
  - Sekarang (bagian 1): "...penanda waktu setiap tahap pemrosesan, pembacaan sensor INA219, dan perhitungan metrik."
    Usulan: "...penanda waktu setiap tahap pemrosesan, pembacaan daya PMIC dan suhu, dan perhitungan metrik."
  - Sekarang (bagian 2): "Multimeter digunakan untuk memverifikasi pembacaan tegangan dan arus INA219."
    Usulan [A]: hapus kalimat. [B]: "Pembanding eksternal digunakan satu kali pada pengujian awal untuk mengkarakterisasi bias pembacaan daya PMIC."

**3.3 Tahapan penelitian (baris 56 dan 59)**
- [ ] **P3-5. Tahap 3**
  - Sekarang: `| 3 | Perancangan Perangkat Keras | Menghasilkan skema rangkaian yang menghubungkan catu daya, INA219, dan Raspberry Pi 5 sekaligus dengan pendingin yang terpasang pada Raspberry Pi 5. |`
  - Usulan: `| 3 | Persiapan Perangkat Keras | Menghasilkan konfigurasi unit uji, yaitu Raspberry Pi 5 dengan catu daya dan pendingin aktif yang dijalankan melalui SSH tanpa monitor dan perangkat masukan. |`
  - Catatan: tahap ini jadi tipis. Alternatif: gabungkan ke tahap 2 dan renumber.
- [ ] **P3-6. Tahap 6**
  - Sekarang: `| 6 | Kalibrasi dan Pengujian Sistem | Menghasilkan data verifikasi INA219 terhadap multimeter beserta batas galat pengukuran.<br>Menghasilkan nilai waktu pemanasan, jeda pendinginan, jumlah ulangan dari pengujian awal. |`
  - Usulan [A]: `| 6 | Pengujian Awal | Menghasilkan pembacaan daya PMIC pada kondisi idle dan beban penuh yang stabil dan sesuai beban.<br>Menghasilkan nilai waktu pemanasan, jeda pendinginan, jumlah ulangan dari pengujian awal. |`
  - [B]: `| 6 | Karakterisasi dan Pengujian Sistem | Menghasilkan hubungan antara pembacaan daya PMIC dan pembanding eksternal beserta bias pengukuran.<br>Menghasilkan nilai ... |`

**3.4 Analisis Sistem (baris 67, 69, 71)**
- [ ] **P3-7. Baris 67**
  - Sekarang: "...mencatat tegangan, arus, daya, dan suhu selama inferensi berlangsung, ..."
  - Usulan: "...mencatat daya dan suhu selama inferensi berlangsung, ..." *(sisanya tetap)*
- [ ] **P3-8. Baris 69, paragraf "tiga bagian" diganti seluruhnya**
  - Sekarang: "Sistem terdiri atas tiga bagian ... Kedua, jalur daya, yaitu catu daya DC 5 V yang melewati INA219 sebelum masuk ke Raspberry Pi 5, sehingga tegangan dan arus dapat diukur di sisi DC. INA219 dihubungkan ke pencatat daya dan suhu pada Raspberry Pi melalui antarmuka I2C, dan pembacaannya diverifikasi dengan multimeter. Ketiga, laptop ... Kamera dan instrumen ukur lux hanya dipakai ..."
  - Usulan [A]: "Sistem terdiri atas dua bagian yang dipisahkan agar pencatatan tidak mengganggu inferensi yang diukur, seperti ditunjukkan pada Gambar 3.1. Pertama, unit uji, yaitu Raspberry Pi 5 yang menjalankan program inferensi pada data uji tersimpan, mencatat waktu setiap tahap, dan membaca daya dari PMIC internal serta suhu CPU. Kedua, laptop yang mengakses Raspberry Pi melalui SSH, mengambil log, dan mengolahnya menjadi tabel metrik. Kamera dan instrumen ukur lux hanya dipakai pada tahap perekaman data validasi dan uji di ruangan indoor, sehingga tidak terhubung ke Raspberry Pi saat pengukuran."
  - [B]: tambahkan satu kalimat sebelum "Kamera dan instrumen ukur lux": "Pada pengujian awal, pembacaan PMIC dibandingkan satu kali dengan pembanding eksternal pada jalur catu daya."
- [ ] **P3-9. Baris 71, paragraf "Permasalahan utama" diganti seluruhnya**
  - Sekarang: "Permasalahan utama ... Penjatuhan tegangan pada resistor shunt INA219 dapat memicu undervoltage, suhu yang berbeda antar-sesi dapat memicu throttling, dan pencatat ... Perangkat tambahan yang tersambung ke Raspberry Pi juga ikut menarik daya yang terbaca oleh INA219. ... antara lain melalui catu daya yang disetel agar tidak terjadi undervoltage, pendingin aktif dan pemeriksaan status throttling, jeda pendinginan antar-ulangan, verifikasi pembacaan INA219 dengan multimeter, serta pengoperasian Raspberry Pi melalui SSH tanpa perangkat tambahan. Penyimpangan ..."
  - Usulan [A]: "Permasalahan utama dalam sistem ini adalah kondisi pengukuran yang tidak seragam. Suhu yang berbeda antar-sesi dapat memicu throttling, catu daya yang kurang memadai dapat memicu undervoltage, dan pencatat yang berjalan pada Raspberry Pi yang sama dapat menambah beban CPU. Perangkat tambahan yang tersambung ke Raspberry Pi juga dapat mengubah daya yang terbaca. Selain itu, daya yang dibaca dari PMIC hanya mencakup rel keluarannya, sehingga nilainya dipakai untuk perbandingan relatif. Kondisi tersebut membuat selisih antar-pendekatan tidak dapat dipastikan berasal dari pendekatannya sendiri. Karena itu, kondisi pengukuran dikendalikan dan dipantau selama penelitian, antara lain melalui catu daya yang memadai dengan pemantauan tegangan masukan dan status throttling, pendingin aktif, jeda pendinginan antar-ulangan, serta pengoperasian Raspberry Pi melalui SSH tanpa perangkat tambahan. Penyimpangan yang terjadi dicatat dan dilaporkan bersama hasil pengukuran."
  - [B]: ganti "hanya mencakup rel keluarannya, sehingga nilainya dipakai untuk perbandingan relatif" menjadi "hanya mencakup rel keluarannya, sehingga selisihnya terhadap daya masukan dikarakterisasi pada pengujian awal", dan tambahkan "karakterisasi pembacaan PMIC terhadap pembanding eksternal" ke daftar pengendalian.

**3.5 Rancangan Sistem**
- [ ] **P3-10. 3.5.1, baris 81 dan 83 diganti seluruhnya** (judul sub-bab tetap)
  - Sekarang (baris 81): "Daya diukur dengan INA219, yaitu sensor pemantau arus dan daya berantarmuka I2C yang membaca tegangan jatuh pada resistor shunt dan tegangan bus pada sisi beban, lalu mengubahnya menjadi nilai arus dan daya melalui ADC internal 12 bit (Texas Instruments, 2015). Arus tidak dibaca langsung, tetapi diperoleh dari tegangan jatuh pada resistor shunt yang dipasang seri dengan beban, sesuai hukum Ohm. Sensor ini mendukung tegangan bus 0 sampai 26 V (Texas Instruments, 2015)."
  - Sekarang (baris 83): "Raspberry Pi 5 disambungkan dengan catu daya DC 5V melalui pin 5V pada GPIO, dengan sensor INA219 dipasang seri pada jalur +5V ... Multimeter dipakai untuk memverifikasi pembacaan tegangan dan arus INA219 sebelum pengukuran. Raspberry Pi 5 juga dipasangi pendingin aktif untuk mencegah throttling selama inferensi berkelanjutan, dan dijalankan tanpa monitor serta perangkat masukan melalui akses SSH dari laptop."
  - Usulan [A], paragraf 1: "Daya diukur dari PMIC (power management integrated circuit) Raspberry Pi 5, yang membaca arus dan tegangan pada tiap rel keluarannya dan dapat dibaca melalui perintah vcgencmd pmic_read_adc (Arm Limited, n.d.). Daya tiap rel dihitung dari hasil kali arus dan tegangannya, dan daya total adalah jumlah daya seluruh rel. Nilai ini adalah daya pada sisi keluaran PMIC, sehingga tidak mencakup rugi konversi regulator, kipas pendingin, dan perangkat USB yang diberi daya dari masukan 5 V (Arm Limited, n.d.). Karena itu, daya dan energi dalam penelitian ini dipakai untuk perbandingan relatif antar-pendekatan pada papan yang sama."
  - Usulan [A], paragraf 2: "Raspberry Pi 5 disambungkan ke catu daya melalui port USB-C, dipasangi pendingin aktif untuk mencegah throttling selama inferensi berkelanjutan, dan dijalankan tanpa monitor serta perangkat masukan melalui akses SSH dari laptop. Tegangan masukan dipantau melalui pembacaan EXT5V_V pada PMIC agar tidak mendekati ambang undervoltage."
  - [B]: tambahkan di akhir paragraf 2: "Pada pengujian awal, pembacaan PMIC dibandingkan dengan pembanding eksternal pada jalur catu daya untuk mengkarakterisasi bias pembacaannya (3.6.1)."
- [ ] **P3-11. Caption Gambar 3.2 (baris 85)** dan gambarnya: lihat bagian 7.4.
- [ ] **P3-12. 3.5.3, baris 101**
  - Sekarang: "Bagian kedua adalah pencatat daya dan suhu, yaitu proses terpisah yang membaca INA219 melalui I2C dan suhu CPU pada laju cuplik yang tidak membebani CPU."
  - Usulan: "Bagian kedua adalah pencatat daya dan suhu, yaitu proses terpisah yang membaca PMIC melalui perintah vcgencmd dan suhu CPU pada laju cuplik yang tidak membebani CPU."

**3.6 Rancangan Pengujian Sistem**
- [ ] **P3-13. 3.6.1, baris 111 (kegiatan pertama)**
  - Sekarang: "**Verifikasi INA219.** Tegangan dan arus pada jalur 5V diukur secara bersamaan dengan INA219 dan multimeter pada beberapa kondisi beban Raspberry Pi 5, yaitu idle dan beban CPU penuh yang dihasilkan dengan stress-ng. Selisih kedua pembacaan dihitung sebagai batas galat pengukuran daya"
  - Usulan [A]: "**Pemeriksaan pembacaan daya.** Daya PMIC dibaca pada kondisi idle dan beban CPU penuh yang dihasilkan dengan stress-ng, untuk memastikan pembacaan stabil dan naik sesuai beban."
  - Usulan [B]: "**Karakterisasi pembacaan PMIC.** Daya PMIC dan daya dari pembanding eksternal dicatat bersamaan pada beberapa kondisi beban Raspberry Pi 5, yaitu idle dan beban CPU yang dihasilkan dengan stress-ng. Hubungan kedua pembacaan dinyatakan sebagai persamaan linear, dan selisihnya dilaporkan sebagai bias pembacaan PMIC."
- [ ] **P3-14. 3.6.1, baris 113 (kegiatan kedua)**
  - Sekarang: "**Pemeriksaan jalur daya dan suhu.** Selama beban CPU penuh, tegangan di sisi beban dipantau melalui bus voltage INA219 dan status vcgencmd get_throttled diperiksa. Tegangan catu daya disetel hingga tidak ada undervoltage maupun throttling"
  - Usulan: "**Pemeriksaan catu daya dan suhu.** Selama beban CPU penuh, tegangan masukan dipantau melalui pembacaan EXT5V_V pada PMIC dan status vcgencmd get_throttled diperiksa. Catu daya dan pendingin dipastikan memadai hingga tidak ada undervoltage maupun throttling"
- [ ] **P3-15. 3.6.1, baris 109 (pembuka)**
  - Sekarang: "...dengan tujuan memastikan alat ukur dapat dipercaya serta menetapkan nilai parameter pengukuran."
  - Usulan [A]: "...dengan tujuan memastikan pembacaan daya wajar serta menetapkan nilai parameter pengukuran." [B]: tetap.
- [ ] **P3-16. 3.6.2, Tabel rancangan pengujian, baris 2 (baris 126)**
  - Sekarang: "...| INA219 membaca tegangan dan arus selama sesi, daya idle dicatat sebelum pemanasan | Daya inferensi dan daya dinamis (W), energi per inferensi (mJ) | Galat INA219 diverifikasi (3.6.1), tegangan di sisi beban dipantau |"
  - Usulan [A]: "...| PMIC dibaca selama sesi (arus dan tegangan tiap rel), daya idle dicatat sebelum pemanasan | Daya inferensi dan daya dinamis (W), energi per inferensi (mJ) | Pembacaan daya diperiksa (3.6.1), tegangan masukan dipantau |"
  - [B]: kolom terakhir "Bias pembacaan PMIC dikarakterisasi (3.6.1), tegangan masukan dipantau".
- [ ] **P3-17. 3.6.2, baris 130**
  - Sekarang: "...serta kamera dilepas agar tidak ada perangkat tambahan yang menarik daya."
  - Usulan: "...serta kamera dilepas agar tidak ada perangkat tambahan yang menambah beban pada papan."
  - Alasan: USB tidak terukur PMIC, tetapi perangkat lain bisa ikut mengubah daya rel dan beban CPU.
- [ ] **P3-18. 3.6.2, baris 132 (kegiatan pertama)**
  - Sekarang: "...daya idle dicatat selama durasi yang cukup untuk memperoleh rata-rata yang stabil, yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model."
  - Usulan: "...daya idle dicatat selama durasi yang cukup untuk memperoleh rata-rata yang stabil, yaitu daya dasar pada rel PMIC saat Raspberry Pi 5 menyala tanpa menjalankan model."

**3.7 Parameter Evaluasi (baris 147, 169, 173, 177)**
- [ ] **P3-19. Tabel parameter evaluasi, baris 2 (baris 147)**
  - Sekarang: `| 2 | Daya inferensi dan daya dinamis | W | Pembacaan INA219 | (Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026) |`
  - Usulan: `| 2 | Daya inferensi dan daya dinamis | W | Pembacaan PMIC | (Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026; Arm Limited, n.d.) |`
- [ ] **P3-20. 3.7.2, baris 169 dan Persamaan (3.3)**
  - Sekarang: "Daya dihitung dari tegangan bus dan arus yang dibaca INA219, seperti pada Persamaan (3.3)." dan `$$P = V\,I \tag{3.3}$$`
  - Usulan: "Daya tiap rel dihitung dari arus dan tegangan yang dibaca dari PMIC, dan daya total adalah jumlah daya seluruh rel, seperti pada Persamaan (3.3)." dan `$$P = \sum_{k} V_k\,I_k \tag{3.3}$$` dengan keterangan "dengan $V_k$ dan $I_k$ adalah tegangan dan arus pada rel ke-$k$."
- [ ] **P3-21. 3.7.2, baris 173**
  - Sekarang: "Daya inferensi ($P_{loaded}$) adalah rata-rata daya total yang ditarik Raspberry Pi 5 selama inferensi berlangsung, ..."
  - Usulan: "Daya inferensi ($P_{loaded}$) adalah rata-rata daya total pada rel PMIC selama inferensi berlangsung, ..." *(sisanya tetap)*
- [ ] **P3-22. 3.7.2, setelah Persamaan (3.5) (baris 177 dan keterangan sesudahnya)**
  - Usulan: tambahkan satu kalimat di akhir paragraf: "Energi ini adalah energi pada rel PMIC, sehingga dipakai untuk perbandingan relatif antar-pendekatan."

### 7.4 Gambar

- [ ] **G-1. Gambar 3.1** (`doc/main/images/gambar-3-1-diagram-sistem*.png`, dibuat oleh `src/draw/gambar_3_1.py`): bingkai "Jalur daya" (Catu daya DC 5 V, Sensor INA219, Multimeter) dan panah "I2C", "daya 5 V", "5 V", "verifikasi" dihapus. Di dalam bingkai Raspberry Pi 5 ditambahkan kotak "PMIC (arus dan tegangan tiap rel)" yang menyuplai "Pencatat daya dan suhu". Item "jalur daya 5 V" di legenda dihapus. Gambar bisa dibuat ulang dalam beberapa menit setelah pilihan diputuskan.
- [ ] **G-2. Gambar 3.2** ("Diagram perangkat keras yang meliputi kamera, INA219, 5v power source, dan raspberry pi 5"): isinya adalah skema pengawatan INA219, jadi tidak berlaku lagi. Usulan: hapus gambar dan rujukannya (baris 83), lalu Gambar 3.3 menjadi 3.2. Alternatif: gambar ulang sebagai "konfigurasi unit uji" (Raspberry Pi 5 dengan pendingin aktif, catu daya USB-C, dan akses SSH dari laptop).

### 7.5 Daftar pustaka

- [ ] **L-1. Texas Instruments (2015)** (baris 73 di `daftar-pustaka-masuk-document-saat-ini.md`) dihapus. Hanya dipakai di 3.5.1 (baris 81). [B1]: tetap, tetapi hanya dikutip di 3.6.1.
- [ ] **L-2. Entri baru** (draf, nama penulis dan tahun belum dicek): "Arm Limited. (n.d.). *Measure llama.cpp energy per token on a Raspberry Pi 5* [Learning path]. Arm Learning Paths. https://learn.arm.com/learning-paths/cross-platform/rpi5-energy-per-token/" Dokumentasi resmi Raspberry Pi untuk `vcgencmd pmic_read_adc` perlu dicari sebagai sumber yang lebih kuat.

### 7.6 Dokumen kerja lain

- [ ] `doc/stress-test-formulasi-masalah.md` baris 27: kalimat "Kontribusi terkuat untuk Elektronika dan Instrumentasi adalah protokol pengukurannya: daya dengan INA219 ..." perlu ditulis ulang agar sesuai pilihan.
- [ ] `.claude/todo.md`, `context_handoff.md` (sudah di `doc/dump/`, tidak diperbarui) dan memori sesi: perbarui setelah keputusan.
- Dokumen review lama (`perubahan-*.md`) adalah riwayat, jangan disunting.

---

## 8. Jawaban lisan jika ditanya penguji

- **"Mengapa pakai PMIC, bukan alat ukur eksternal?"** Karena yang dibandingkan adalah dua pendekatan pada papan yang sama, jadi perbandingan relatif cukup. Jabbar et al. (2026), sumber definisi energi dan mAP per Joule, juga memakai pemantau yang terpasang pada papan. Panduan Arm menganjurkan jumlah rel PMIC untuk membandingkan pengaturan di papan yang sama.
- **"Seberapa akurat?"** [A] Tidak diketahui secara mutlak, dan itu tertulis sebagai batasan. Hasil dipakai relatif. [B] Dikarakterisasi terhadap pembanding eksternal pada pengujian awal, bias dilaporkan.
- **"Apa yang tidak terukur?"** Rugi regulator PMIC, kipas, dan perangkat USB. Kipas yang tidak terukur justru mencegah variasi daya kipas mengacaukan perbandingan dua model.
- **"Di mana instrumentasinya?"** Protokol pengukuran: daya idle, pemanasan, interleaving, pemeriksaan throttling, pengukuran overhead pencatat, dan [B] karakterisasi alat ukur.
- **"Apakah urutan hasil bisa berubah karena bias?"** Energi = daya × latensi, dan latensi diukur dari timer CPU yang tidak terkait pengukur daya. Bias yang hampir proporsional tidak mengubah urutan, kecuali selisih kedua pendekatan kecil. [penalaran]

---

## 9. Yang belum terverifikasi

- Dokumentasi resmi Raspberry Pi untuk `vcgencmd pmic_read_adc` dan ketersediaannya di semua versi firmware.
- Rel mana yang diukur INA3221 di Jetson Nano pada Jabbar et al. (2026).
- Besar bias PMIC pada papanmu (percobaan bagian 6).
- Apakah kamera yang dipakai (USB atau CSI) memengaruhi rel yang terukur.
- Waktu satu pembacaan PMIC dan overhead pencatat pada Raspberry Pi 5 16 GB milikmu (Arm melaporkan sekitar 25 ms, bukan di papanmu).
- Penulis dan tahun panduan Arm untuk sitasi.
- Bahwa pembimbing menerima perubahan ini.
