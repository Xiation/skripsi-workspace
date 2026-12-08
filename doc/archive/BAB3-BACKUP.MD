# BAB III METODOLOGI PENELITIAN

## 3.1. Deskripsi Sistem

Sistem yang akan dikembangkan pada penelitian ini berfokus pada pengujian dan pengukuran kinerja yang membandingkan dua pendekatan deteksi objek low-light yaitu pipeline dua tahap dan model terintegrasi pada Single Board Computer. Perangkat keras utama terdiri atas Raspberry Pi 5 sebagai unit yang diuji, sensor INA219 untuk mengukur tegangan dan arus pada jalur catu daya 5 V, serta sensor suhu internal Pi. Selama pengujian berlangsung, Raspberry Pi 5 menjalankan inferensi pada citra uji secara berkelanjutan, sementara ketika inferensi berjalan, sistem mencatat waktu setiap tahap pemrosesan dan sistem pengukuran mencatat daya dan suhu. Data tersebut kemudian diolah menjadi latensi end-to-end, energi per inferensi dan penggunaan sumber daya, sedangkan mAP@0.5 dihitung dari keluaran deteksi terhadap anotasi. Rangkaian proses tersebut menghasilkan tabel metrik yang dapat dibandingkan antar-pendekatan pada kondisi pengujian yang sama.

## 3.2. Alat dan Bahan

Penelitian ini menggunakan perangkat keras dan perangkat lunak sebagaimana dijabarkan pada Tabel [x] serta bahan penelitian pada Tabel [z]. Alat dan bahan tersebut digunakan untuk merancang sistem pengujian, menjalankan skenario pengujian, dan menunjang keberhasilan penelitian.

**Tabel [x] alat-alat kebutuhan sistem**

| No | Nama | Kegunaan |
|---|---|---|
| | **Perangkat Keras** | |
| 1 | Laptop | Perangkat utama untuk mengembangkan sistem, menyiapkan data, melatih model, dan mengolah hasil pengukuran |
| 2 | Raspberry Pi 5 | Unit yang diuji; menjalankan inferensi kedua pendekatan serta pencatatan waktu dan suhu |
| 3 | Catu Daya DC 5 V | Sumber daya Raspberry Pi 5 dengan INA219 dipasang seri pada jalurnya |
| 4 | Modul Sensor INA219 | Mengukur tegangan bus, arus, dan daya pada jalur catu 5 V Raspberry Pi 5 menggunakan resistor shunt, lalu mengirim datanya melalui antarmuka I2C untuk menghitung daya dan energi per inferensi |
| 5 | Pendingin aktif (active cooler) Raspberry Pi 5 | Menjaga suhu CPU selama inferensi berkelanjutan agar tidak terjadi throttling |
| 6 | Multimeter | Alat ukur pembanding untuk memverifikasi pembacaan tegangan dan arus INA219 dan menentukan batas galat pengukuran |
| 7 | Kartu MicroSD | Menyimpan sistem operasi, program, model, dan citra uji |
| 8 | Kamera | Merekam citra uji di ruangan |
| 9 | BH1750 Lux Sensor | Mencatat intensitas cahaya ruangan pada setiap sesi perekaman |
| | **Perangkat Lunak** | |
| 1 | Zed Code Editor | Perangkat lunak dalam finalisasi dan deployment process ke Single Board Computer. |
| 2 | Google Colaboratory | lingkungan berbasis cloud notebook, sebagai media dalam pengembangan dan eksplorasi model. |
| 3 | Python | Sebagai bahasa pemrograman dalam pengembangan sistem. |
| 4 | Pytorch | Framework deep learning untuk melatih model dan mengekspornya ke format ONNX |
| 5 | OpenCV | Library yang berguna dalam pengolahan citra. |
| 6 | Matplotlib | Library python yang berguna visualisasi hasil pelatihan dan pengukuran |
| 7 | NumPy | Digunakan untuk operasi matriks dan manipulasi array gambar sebelum atau sesudah diproses model. |
| 8 | ONNX Runtime | Mesin inferensi (runtime) yang menjalankan model berformat ONNX pada CPU Raspberry Pi 5 |
| 9 | Roboflow | Anotasi rekaman sendiri dan pembagiannya menjadi data validasi dan uji |
| 10 | Library akses sensor INA219 melalui I2C | Membaca tegangan, arus, dan daya dari INA219 pada Raspberry Pi 5 |

**Tabel [z] Bahan yang Diperlukan**

| No | Bahan | Kegunaan |
|---|---|---|
| 1 | Dataset ExDark dengan kelas botol, kursi, cangkir, dan orang | Melatih model dan mengkalibrasi kuantisasi |
| 2 | Rekaman video low-light di dalam ruangan | Data validasi dan uji, direkam dan dianotasi sendiri dengan kelas yang sama |

Pada penelitian ini, laptop digunakan sebagai alat utama dalam menulis program inferensi dan pencatatan data, menyiapkan dataset, melatih model, serta mengolah dan memvisualisasikan hasil pengukuran. Laptop yang digunakan memiliki spesifikasi seperti berikut: unit pemrosesan sentral Intel I5-13450HX, video grafis RTX 3050 dengan VRAM 6 GB, memori RAM 12 GB, dan sistem operasi Ubuntu 24.04 LTS. Pada laptop terpasang Zed Code Editor yang digunakan untuk menulis program python berisi alur inferensi, penanda waktu setiap tahap pemrosesan, pembacaan sensor INA219, dan perhitungan metrik. Eksplorasi model dilakukan pada google Colaboratory berbasis jupyter notebook, sedangkan anotasi rekaman dan pembagiannya menjadi data validasi dan uji dilakukan melalui Roboflow. Program yang telah ditulis kemudian dijalankan pada Raspberry Pi 5 melalui akses terminal atau SSH, sehingga unit uji tidak memerlukan monitor atau perangkat masukan tambahan. Multimeter digunakan untuk memverifikasi pembacaan tegangan dan arus INA219. Sementara itu, lux meter digunakan untuk mencatat intensitas cahaya ruangan saat citra uji direkam, sehingga kondisi pencahayaan rendah dapat dikendalikan dan diulang.

## 3.3. Tahapan penelitian

Penelitian ini dilakukan melalui serangkaian tahapan yang terstruktur untuk memastikan perolehan hasil yang valid dan sesuai dengan tujuan penelitian. Rincian kegiatan serta indikator kerja penelitian dijabarkan pada Tabel [XX].

**Tabel [XX] Tahapan Penelitian**

| No | Kegiatan penelitian | Indikator Kerja Penelitian |
|---|---|---|
| 1 | Studi Literatur dan Perancangan Usulan | Terkumpulnya referensi yang relevan mengenai deteksi objek Low-light, pendekatan dua tahap berupa YOLO11n dengan Image Enhancer CA-Zero-DCE++ dan model terintegrasi yaitu TinyDark YOLO, serta pengukuran kinerja pada perangkat edge<br>Menghasilkan rumusan masalah, batasan, dan rancangan penelitian untuk membandingkan akurasi dan efisiensi kedua pendekatan |
| 2 | Analisis dan Perancangan Sistem | Menghasilkan kebutuhan perangkat keras dan perangkat lunak, serta syarat validitas pengukuran<br>Menghasilkan diagram blok sistem pengujian dan rancangan eksperimen (konfigurasi yang dibandingkan dan kondisi yang disamakan) |
| 3 | Perancangan Perangkat Keras | Menghasilkan skema rangkaian yang menghubungkan catu daya, INA219, dan Raspberry Pi 5 sekaligus dengan pendingin yang terpasang pada Raspberry Pi 5. |
| 4 | Pengambilan Dataset | Menghasilkan subset ExDark empat kelas untuk data latih<br>Menghasilkan data validasi dan uji berupa rekaman di ruangan indoor beserta anotasinya, dengan adegan validasi dan uji yang dipisahkan<br>Menghasilkan prosedur perekaman dengan konfigurasi kamera yang dikunci. |
| 5 | Perancangan Perangkat Lunak dan Persiapan Model | Menghasilkan program inferensi yang mencatat waktu setiap tahap pemrosesan, program pencatat daya dan suhu, serta skrip pengolahan metrik.<br>Menghasilkan model yang dipilih, terlatih, dan terkuantisasi, beserta runtime inferensi yang ditetapkan. |
| 6 | Kalibrasi dan Pengujian Sistem | Menghasilkan data verifikasi INA219 terhadap multimeter beserta batas galat pengukuran.<br>Menghasilkan nilai waktu pemanasan, jeda pendinginan, jumlah ulangan dari pengujian awal. |
| 7 | Pengukuran Kinerja | Menghasilkan data latensi, daya, suhu, dan mAP dari kedua pendekatan pada kondisi pengujian yang sama |
| 8 | Analisis Data dan Penyusunan Laporan | Menghasilkan perbandingan akurasi dan efisiensi kedua pendekatan<br>Menghasilkan laporan akhir yang memuat proses, hasil, dan kesimpulan penelitian |

## 3.4. Analisis Sistem

Keberhasilan penelitian ini ditentukan oleh validitas pengukuran, bukan oleh pencapaian target kinerja tertentu, karena penelitian membandingkan dua pendekatan dan hasil apa pun tetap menjawab rumusan masalah. Perbandingan dinyatakan sah apabila sistem pengujian memenuhi kebutuhan sistem pada Tabel [XX].

```
kayaknya tabel kebutuhan sistem ga perlu, kalau misalnya ga dipenuhi, ngatasinnya gimana? lebih ke 
```

**Tabel [XX] Kebutuhan Sistem**

| No | Kebutuhan | Dipenuhi Oleh |
|---|---|---|
| 1 | Menjalankan inferensi kedua pendekatan pada data uji yang sama melalui program inferensi yang sama | Program inferensi dan data uji tersimpan |
| 2 | Mencatat waktu setiap tahap pemrosesan | Program inferensi |
| 3 | Mencatat tegangan, arus, daya, dan suhu selama inferensi berlangsung | INA219, sensor suhu internal, pencatat daya dan suhu |
| 4 | Menghitung latensi end-to-end, energi per inferensi, penggunaan sumber daya, dan mAP@0.5 | Laptop (pengolahan data) |
| 5 | Kondisi yang sama untuk semua konfigurasi: data, runtime, resolusi input, dan jumlah thread | Rancangan eksperimen |
| 6 | Tidak ada undervoltage atau throttling selama sesi pengukuran | Catu daya, pendingin, pemeriksaan get_throttled |
| 7 | Suhu awal tiap sesi seragam | Jeda pendinginan |
| 8 | Galat pembacaan daya diketahui | Verifikasi INA219 terhadap multimeter |
| 9 | Tidak ada perangkat tambahan yang menarik daya dari Pi selama pengukuran | Pi dijalankan lewat SSH dan kamera dilepas |
| 10 | Jumlah ulangan cukup untuk membedakan kedua pendekatan | Pengujian awal [n ditetapkan] |

Sistem terdiri atas tiga bagian yang dipisahkan agar pencatatan tidak mengganggu inferensi yang diukur, seperti ditunjukkan pada Gambar [XX]. Pertama, unit uji, yaitu Raspberry Pi 5 yang menjalankan program inferensi pada data uji tersimpan dan mencatat waktu setiap tahap. Kedua, jalur daya, yaitu catu daya DC 5 V yang melewati INA219 sebelum masuk ke Raspberry Pi 5, sehingga tegangan dan arus dapat diukur di sisi DC. INA219 dihubungkan ke pencatat daya dan suhu pada Raspberry Pi melalui antarmuka I2C, dan pembacaannya diverifikasi dengan multimeter. Ketiga, laptop yang mengakses Raspberry Pi melalui SSH, mengambil log, dan mengolahnya menjadi tabel metrik. Kamera dan Lux Sensor hanya dipakai pada tahap perekaman data validasi dan uji di ruangan indoor, sehingga tidak terhubung ke Raspberry Pi saat pengukuran.

Permasalahan utama dalam sistem ini adalah kondisi pengukuran yang tidak seragam. Penjatuhan tegangan pada resistor shunt INA219 dapat memicu undervoltage, suhu yang berbeda antar-sesi dapat memicu throttling, dan pencatat yang berjalan pada Raspberry Pi yang sama dapat menambah beban CPU. Perangkat tambahan yang tersambung ke Raspberry Pi juga ikut menarik daya yang terbaca oleh INA219. Kondisi tersebut membuat selisih antar-pendekatan tidak dapat dipastikan berasal dari pendekatannya sendiri, sehingga kebutuhan 6 sampai 9 ditetapkan untuk membatasinya.

Gambar [XX] gambar diagram hubungan antara perangkat lunak, perangkat keras, dan skenario pengujian, yang ada di doc/main/images

## 3.5. Rancangan Sistem

Rancangan sistem terdiri atas rancangan perangkat keras, data, serta model dan perangkat lunak. Ketiganya dirancang agar kedua pendekatan diuji pada kondisi yang sama dan agar pengukuran daya serta waktu tidak mengganggu inferensi yang diukur, sesuai kebutuhan sistem pada Tabel [XX].

### 3.5.1 Rancangan Perangkat Keras

Daya diukur dengan INA219, yaitu sensor pemantau arus dan daya berantarmuka I2C yang membaca tegangan jatuh pada resistor shunt dan tegangan bus pada sisi beban, lalu mengubahnya menjadi nilai arus dan daya melalui ADC internal 12 bit (Texas Instruments, 2015). Arus tidak dibaca langsung, tetapi diperoleh dari tegangan jatuh pada resistor shunt yang dipasang seri dengan beban, sesuai hukum Ohm. Sensor ini mendukung tegangan bus 0 sampai 26 V (Texas Instruments, 2015).

Raspberry Pi 5 disambungkan dengan catu daya DC 5V melalui pin 5V pada GPIO, dengan sensor INA219 dipasang seri pada jalur +5V di antara catu daya dan Raspberry Pi 5, seperti ditunjukkan pada Gambar [XX]. Posisi ini membuat INA219 mengukur tegangan dan arus pada sisi DC, yaitu daya yang benar-benar masuk ke Raspberry Pi 5. INA219 dihubungkan ke pin I2C Raspberry Pi 5 (SDA dan SCL) sehingga data tersebut dapat dibaca dan dicatat oleh program. Karena resistor shunt pada INA219 menjatuhkan sebagian tegangan, catu daya disetel sedikit di atas 5 V, dan tegangan di sisi beban dipantau melalui pembacaan bus voltage INA219 agar tidak mendekati ambang undervoltage Raspberry Pi 5. Multimeter dipakai untuk memverifikasi pembacaan tegangan dan arus INA219 sebelum pengukuran. Raspberry Pi 5 juga dipasangi pendingin aktif untuk mencegah throttling selama inferensi berkelanjutan, dan dijalankan tanpa monitor serta perangkat masukan melalui akses SSH dari laptop.

Gambar [xx] Diagram perangkat keras yang meliputi kamera, INA219, 5v power source, dan raspberry pi 5

### 3.5.2 Rancangan Data

Data latih yang akan digunakan berasal dari dataset ExDark (Loh & Chan, 2019), yaitu kumpulan citra low-light dengan 12 kelas objek, dan diambil empat kelas berupa botol, kursi, cangkir, dan orang. Pengambilan data mengutamakan citra dalam ruangan agar kondisi data latih mendekati kondisi data validasi dan uji. Data validasi dan uji berupa rekaman video objek di ruangan indoor yang direkam sendiri. Perekaman dilakukan dengan konfigurasi kamera yang ditetapkan, seperti eksposur, gain, white balance, resolusi, dan laju frame 30 FPS, serta tingkat pencahayaan ruangan dicatat pada setiap sesi. Objek direkam dari beberapa sudut dan posisi yang berbeda sehingga dapat menghasilkan variasi tampilan objek pada data saat pengujian berlangsung. Video disimpan dengan kompresi serendah mungkin dan codec serta bitrate-nya dicatat, karena kompresi dapat mengubah karakteristik derau pada citra gelap

Frame diambil dari video pada interval 15 frame (sekitar 0.5 detik pada 30 FPS) untuk mengurangi kemiripan antar-frame, lalu dianotasi dan dibagi ke dalam data validasi dan uji menggunakan Roboflow. Pembagian dilakukan per adegan, sehingga frame dari adegan yang sama tidak terbagi ke data validasi dan data uji. Anotasi berupa kotak pembatas dengan kelas botol, kursi, cangkir, dan orang, sedangkan pada citra ExDark hanya anotasi keempat kelas ini yang dipakai. Pra-pemrosesan yang diterapkan sama untuk kedua pendekatan, yaitu penyesuaian ukuran citra ke resolusi masukan model 640x640 dengan mempertahankan rasio aspek dan normalisasi. Pada tahap pengukuran, frame data uji dimuat ke memori sebelum sesi dimulai, sehingga waktu pembacaan berkas dan decoding tidak ikut terhitung dalam latensi.

### 3.5.3 Rancangan Model dan Perangkat Lunak

Dua pendekatan yang dibandingkan adalah pipeline dua tahap, yaitu enhancer CA-Zero-DCE++ yang dijalankan sebelum detektor YOLO11n, dan model terintegrasi TinyDark-YOLO yang menanamkan penanganan low-light di dalam arsitektur detektor melalui tiga komponen, yaitu AGE, AIFI, dan LEHead, sehingga frame diproses melalui satu jaringan. Kedua pendekatan dilatih dari nol tanpa bobot awal pada data latih ExDark yang sama dengan kebijakan pelatihan yang sama, mulai dari optimizer, laju belajar awal, jumlah epoch, ukuran batch, dan pengaturan augmentasi, agar perbedaan hasil tidak berasal dari perbedaan perlakuan pelatihan. Pada pipeline dua tahap, enhancer dilatih terlebih dahulu pada citra data latih ExDark tanpa citra pasangan, kemudian detektor dilatih pada citra hasil enhancer, bukan pada citra asli, karena enhancer mengubah kontras lokal dan karakteristik derau citra.

Detektor pada pipeline dua tahap adalah YOLO11n, bukan YOLOv8n seperti pada pipeline sebelumnya (Megalingam et al., 2026), karena TinyDark-YOLO berbasis YOLO11n sehingga kedua pendekatan memiliki baseline detektor yang sama dan perbedaannya terletak pada cara penanganan cahaya rendah. Pada ExDark yang berisi 12 kelas, YOLO11n memiliki 2,58 juta parameter dan 6,3 GFLOPs, lebih rendah daripada YOLOv8n dengan 3,00 juta parameter dan 8,1 GFLOPs, serta lebih cepat pada GPU yang sama, yaitu 457,3 FPS dibandingkan 394,6 FPS (Zheng et al., 2026).

Setelah dilatih, setiap model diekspor ke format ONNX dan dikuantisasi INT8 dengan metode post-training statis, dengan kalibrasi dari subset data latih. Model yang telah terkuantisasi dijalankan pada Raspberry Pi 5 menggunakan ONNX Runtime pada CPU, dengan resolusi masukan, ukuran batch 1, dan jumlah thread yang sama untuk kedua pendekatan.

Perangkat lunak pengujian terdiri atas dua bagian yang berjalan pada Raspberry Pi 5. Bagian pertama adalah program inferensi, yaitu satu program yang dipakai oleh kedua pendekatan sehingga perbedaan hasil hanya berasal dari model yang dijalankan. Program ini memuat frame uji dari memori, menjalankan pra-pemrosesan, inferensi, dan pasca-pemrosesan termasuk NMS, serta mencatat waktu pada setiap batas tahap (Gambar [XX]). Pada pipeline dua tahap, waktu enhancer dan detektor dicatat terpisah. Bagian kedua adalah pencatat daya dan suhu, yaitu proses terpisah yang membaca INA219 melalui I2C dan suhu CPU pada laju cuplik rendah [Hz] (perlu diperiksa lagi via literatur). Hasil kedua log diambil oleh laptop melalui SSH dan diolah menjadi latensi end-to-end, energi per inferensi, penggunaan sumber daya, dan mAP@0.5.

## 3.6 Rancangan Pengujian Sistem

Pengujian dilakukan dalam tiga bagian, pertama-tama akan dilakukan pengujian awal untuk memverifikasi alat ukur dan menetapkan parameter pengukuran, pengujian kinerja untuk mengukur efisiensi kedua pendekatan, dan pengujian akurasi untuk menghitung mAP@0.5. Seluruh pengujian dijalankan pada Raspberry Pi 5 dengan konfigurasi yang sama untuk kedua pendekatan, sesuai syarat validitas pada Tabel [XX].

### 3.6.1 Pengujian Awal

Pengujian awal dilakukan sebelum pengukuran utama dengan tujuan memastikan alat ukur dapat dipercaya serta menetapkan nilai parameter pengukuran. Pengujian awal terdiri atas tiga kegiatan.

**Verifikasi INA219.** Tegangan dan arus pada jalur 5V diukur secara bersamaan dengan INA219 dan multimeter pada beberapa kondisi beban Raspberry Pi 5, yaitu idle dan beban CPU penuh yang dihasilkan dengan stress-ng. Selisih kedua pembacaan dihitung sebagai batas galat pengukuran daya

**Pemeriksaan jalur daya dan suhu.** Selama beban CPU penuh, tegangan di sisi beban dipantau melalui bus voltage INA219 dan status vcgencmd get_throttled diperiksa. Tegangan catu daya disetel hingga tidak ada undervoltage maupun throttling

**Penetapan parameter.** Dari pengujian awal ditetapkan jumlah frame warm-up [n], jeda pendinginan antar-ulangan [detik atau suhu target], jumlah thread [n], laju cuplik pencatat [Hz], dan jumlah ulangan pengukuran [n]. Jumlah ulangan ditentukan dari variasi latensi antar-ulangan sehingga cukup untuk membedakan kedua pendekatan.

### 3.6.2 Pengujian Kinerja

Pengujian kinerja mengevaluasi efisiensi kedua pendekatan pada Raspberry Pi 5 dengan menjalankan keduanya pada data uji yang sama, lalu mengukur latensi, daya, energi, suhu, serta penggunaan sumber daya. Penelitian ini tidak menetapkan target kinerja yang harus dicapai (3.4). Keluaran pengujian adalah nilai ukur setiap parameter untuk masing-masing pendekatan, dan sebuah sesi pengukuran hanya diterima apabila memenuhi kriteria sesi sah pada Tabel [XX].

**Tabel [XX] Rancangan pengujian kinerja**

| No | Aspek yang diuji | Pertanyaan yang dijawab | Cara pengujian | Keluaran (pertimbangin perlu dimasukin atau ga ini) | Kriteria sesi sah |
|---|---|---|---|---|---|
| 1 | Latensi end-to-end | Berapa waktu yang dibutuhkan untuk memproses satu frame, dan berapa bagian setiap tahap? | Seluruh frame uji diproses berurutan dengan ukuran batch 1, waktu dicatat dengan penghitung waktu resolusi tinggi pada batas tahap | Median dan p95 latensi per sesi, latensi per tahap | Frame pemanasan tidak dihitung, tidak ada throttling |
| 2 | Daya dan energi per inferensi | Berapa daya yang ditarik selama inferensi dan energi yang dibutuhkan untuk satu inferensi? | INA219 membaca tegangan dan arus selama sesi, daya idle dicatat sebelum pemanasan | Daya inferensi dan daya dinamis (W), energi per inferensi (mJ) | Galat INA219 diketahui (3.6.1), tidak ada undervoltage |
| 3 | Suhu dan sumber daya | Seberapa besar beban termal dan penggunaan CPU serta memori? | Suhu CPU, penggunaan CPU, dan memori proses inferensi dicatat selama sesi | Suhu rata-rata dan maksimum, CPU rata-rata (%), memori puncak (MB) | Status throttling bersih |
| 4 | Kestabilan hasil | Seberapa konsisten hasil antar-ulangan? | Sesi diulang [n] kali dengan urutan pendekatan yang diselang-seling dan jeda pendinginan | Median dan rentang antar-ulangan | Suhu awal tiap sesi seragam |

Pengujian dilakukan pada kondisi yang sama untuk kedua pendekatan, sesuai kebutuhan nomor 5 sampai 9 pada Sub-bab 3.4. Raspberry Pi 5 dijalankan tanpa monitor dan perangkat masukan melalui akses SSH dari laptop, serta kamera dilepas agar tidak ada perangkat tambahan yang menarik daya. Frame data uji dimuat ke memori RAM sebelum sesi dimulai, sehingga waktu pembacaan berkas (file I/O) dan decoding tidak ikut terhitung dalam latensi pemrosesan model (Jabbar et al., 2026; Kong et al., 2026). Suhu ruangan dicatat pada awal sesi sebagai kontrol kondisi lingkungan.

Setiap ulangan terdiri atas lima kegiatan berurutan. Pertama, daya idle dicatat selama [t detik], yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model. Nilai ini menjadi garis dasar untuk menghitung daya dinamis, yaitu selisih daya inferensi (*loaded power*) terhadap daya idle (Jabbar et al., 2026). Kedua, [n] frame pertama dijalankan sebagai fase pemanasan (warm-up) dan tidak dihitung dalam data latensi, karena frame awal cenderung lebih lambat akibat inisialisasi graph runtime serta mekanisme penyesuaian frekuensi CPU (Jabbar et al., 2026; Kong et al., 2026). Ketiga, seluruh frame uji diproses secara berurutan dengan ukuran batch 1 sambil mencatat waktu setiap tahap, daya, dan suhu CPU (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026). Keempat, status throttling sistem diperiksa, di mana ulangan yang mengalami kondisi undervoltage atau thermal throttling dibuang dan diulang untuk menghindari artefak pembengkakan latensi non-model (Jabbar et al., 2026). Kelima, Raspberry Pi 5 didiamkan selama interval pendinginan sampai suhu CPU kembali ke [nilai awal] agar ulangan berikutnya tidak dimulai dalam keadaan papan yang panas. Ulangan kedua pendekatan dijalankan secara bergantian (interleaving: A, B, A, B), sehingga fluktuasi suhu ruangan maupun akumulasi panas tidak menumpuk pada salah satu pendekatan saja (Hoefler dan Belli, 2015).

### 3.6.3 Pengujian Akurasi

Pengujian akurasi dilakukan dengan menjalankan model terkuantisasi dari kedua pendekatan pada data uji yang sama dan menyimpan kotak pembatas keluarannya. Hasil tersebut dibandingkan dengan anotasi data uji menggunakan skrip evaluasi yang sama untuk kedua pendekatan di laptop, sehingga mAP@0.5 dihitung dengan cara yang identik. Karena model, data uji, dan skrip evaluasi bersifat tetap, mAP tidak memerlukan ulangan seperti pengukuran kinerja.

## 3.7 Parameter Evaluasi

Kinerja kedua pendekatan dievaluasi dengan parameter pada Tabel [XX], yang terbagi atas efisiensi, akurasi, ukuran model, dan gabungan akurasi dengan efisiensi. Seluruh parameter dihitung dengan cara yang sama untuk kedua pendekatan pada data uji yang sama.

**Tabel [XX] Parameter evaluasi**

| No | Parameter | Satuan | Sumber data | Referensi Acuan |
|---|---|---|---|---|
| 1 | Latensi end-to-end | ms | Log waktu per tahap pada program inferensi | Megalingam et al., 2026; Kong et al., 2026; Ren et al., 2023; Jabbar et al., 2026 |
| 2 | Daya inferensi dan daya dinamis | W | Pembacaan INA219 | (Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026) |
| 3 | Energi per inferensi | mJ/inferensi | Daya inferensi dan latensi per inferensi | (Kong et al., 2026; Jabbar et al., 2026) |
| 4 | Suhu CPU | °C | Sensor suhu internal | (Megalingam et al., 2026; Jabbar et al., 2026) |
| 5 | Penggunaan CPU dan memori | % dan MB | Pemantauan proses inferensi | (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026) |
| 6 | mAP@0.5 | – | Keluaran deteksi dan anotasi data uji | Zheng et al. (2026); Jabbar et al. (2026) |
| 7 | Jumlah parameter dan GFLOPs | juta dan GFLOPs | Model terkuantisasi | Ma et al. (2018); Ren et al. (2023) |
| 8 | mAP per Joule | 1/J | Parameter 3 dan 6 | Jabbar et al. (2026) |

### 3.7.1 Latensi End-to-End

Latensi end-to-end adalah waktu yang dibutuhkan untuk memproses satu frame, dihitung dari frame tersedia di memori sampai kotak pembatas akhir diperoleh setelah NMS. Latensi satu frame dihitung dengan Persamaan (3.1).

$$L = t_{akhir} - t_{awal} \tag{3.1}$$

Dengan $t_{awal}$ adalah waktu saat frame mulai diproses dan $t_{akhir}$ adalah waktu saat keluaran akhir selesai dihitung, keduanya dicatat dengan penghitung waktu resolusi tinggi. Pada pipeline dua tahap, latensi merupakan jumlah waktu setiap tahap, sehingga pengukuran pipeline dua tahap akan menggunakan persamaan (3.2).

$$L = L_{pra} + L_{enhancer} + L_{detektor} + L_{pasca} \tag{3.2}$$

Dari seluruh frame dalam satu sesi dihitung median dan persentil ke-95 (p95). Median menggambarkan latensi tipikal, sedangkan p95 menggambarkan latensi pada frame yang lambat. Laju proses (FPS) dinyatakan sebagai kebalikan median latensi karena frame diproses satu per satu dengan ukuran batch 1.

### 3.7.2 Daya dan Energi per Inferensi

Daya dihitung dari tegangan bus dan arus yang dibaca INA219, seperti pada Persamaan (3.3).

$$P = V\,I \tag{3.3}$$

Daya inferensi ($P_{loaded}$) adalah rata-rata daya total yang ditarik Raspberry Pi 5 selama inferensi berlangsung, dan daya dinamis adalah selisih daya inferensi terhadap rata-rata daya idle pada sesi yang sama, seperti pada Persamaan (3.4) (Jabbar et al., 2026). Daya dinamis dilaporkan sebagai pelengkap untuk menunjukkan daya tambahan akibat inferensi.

$$P_{dinamis} = P_{loaded} - P_{idle} \tag{3.4}$$

Energi per inferensi dihitung dari daya inferensi dan latensi satu inferensi, seperti pada Persamaan (3.5) (Jabbar et al., 2026; Kong et al., 2026).

$$E_{inf} = P_{loaded}\,t_{inf} \tag{3.5}$$

Dengan $t_{inf}$ adalah latensi rata-rata satu inferensi dalam detik, sehingga $E_{inf}$ dalam joule. Nilai ini dilaporkan dalam milijoule dengan mengalikannya dengan 1000.

### 3.7.3 Suhu dan Penggunaan Sumber Daya

Suhu CPU dicatat selama sesi dan dilaporkan sebagai suhu rata-rata dan suhu maksimum. Penggunaan CPU dilaporkan sebagai persentase rata-rata pemakaian CPU oleh proses inferensi, dan penggunaan memori sebagai memori yang ditempati proses inferensi pada puncaknya. Status throttling pada setiap sesi juga dicatat untuk memastikan tidak ada sesi yang terdampak penurunan frekuensi.

### 3.7.4 Akurasi (mAP@0.5)

Akurasi dinyatakan dengan mean Average Precision pada ambang IoU 0,5 (mAP@0.5). Sebuah deteksi dianggap benar apabila kelasnya sesuai dan IoU antara kotak prediksi dan kotak anotasi bernilai minimal 0,5, seperti pada Persamaan (3.6).

$$\mathrm{IoU} = \frac{\mathrm{luas}(A \cap B)}{\mathrm{luas}(A \cup B)} \tag{3.6}$$

Dari jumlah deteksi benar (TP), salah (FP), dan objek yang terlewat (FN), dihitung presisi dan recall pada Persamaan (3.7) dan (3.8).

$$\mathrm{Precision} = \frac{TP}{TP + FP} \tag{3.7}$$

$$\mathrm{Recall} = \frac{TP}{TP + FN} \tag{3.8}$$

Average Precision (AP) suatu kelas adalah luas di bawah kurva presisi terhadap recall, dan mAP@0.5 adalah rata-rata AP seluruh kelas, seperti pada Persamaan (3.9) dan (3.10).

$$AP_c = \int_{0}^{1} \mathrm{Precision}(\mathrm{Recall})\, d(\mathrm{Recall}) \tag{3.9}$$

$$\mathrm{mAP} = \frac{1}{C}\sum_{c=1}^{C} AP_c \tag{3.10}$$

dengan $C$ adalah jumlah kelas.

### 3.7.5 Ukuran Model

Ukuran model dinyatakan dengan jumlah parameter dan GFLOPs, yaitu jumlah operasi floating point per inferensi untuk satu frame pada resolusi masukan yang sama. Pada pipeline dua tahap, nilainya adalah jumlah milik enhancer dan detektor. Kedua nilai ini adalah ukuran teoretis yang dilaporkan sebagai karakteristik model, dan dihitung dengan alat dan konvensi yang sama untuk kedua pendekatan `[ISI: alat penghitung GFLOPs]`.

### 3.7.6 mAP per Joule

Untuk menilai keseimbangan akurasi dan efisiensi, mAP@0.5 dibagi dengan energi per inferensi dalam joule seperti pada Persamaan (3.11), mengikuti definisi Jabbar et al. (2026). Nilai yang lebih besar berarti akurasi yang diperoleh per satuan energi lebih tinggi. Parameter ini dipakai sebagai ukuran pembanding tambahan, bukan sebagai kriteria utama.

$$\text{mAP per Joule} = \frac{\text{mAP@0.5}}{E_{inf}} \tag{3.11}$$

### 3.7.7 Penyajian Hasil (ga perlu detail)

Pengukuran kinerja diulang sebanyak [n] kali (3.6.2), sehingga setiap parameter efisiensi dilaporkan sebagai median dan rentang (nilai minimum dan maksimum) antar-ulangan. Selisih antar-pendekatan dinyatakan sebagai persentase terhadap pendekatan pembanding. mAP@0.5 dihitung satu kali karena model dan data uji bersifat tetap
