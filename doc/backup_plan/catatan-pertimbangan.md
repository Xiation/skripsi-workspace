# Catatan Pertimbangan (belum masuk dokumen proposal)

Dicatat 8 Desember 2026. Semua butir di sini masih dipertimbangkan Abyan, belum diterapkan ke naskah.

## A. Calon batasan penelitian (kandidat untuk 1.3)

1. **Satu model per pendekatan.** Kesimpulan berlaku untuk model yang diuji, bukan untuk seluruh kategori.
2. **Sensitivitas AIFI terhadap INT8 statis.** AIFI adalah transformer encoder, sedangkan dokumentasi ONNX Runtime menganjurkan kuantisasi dinamis untuk transformer dan statis untuk CNN. Penjelasan outlier aktivasi belum bersumber.
3. **Pelatihan dari nol pada dataset kecil empat kelas.** TinyDark-YOLO (lebih banyak parameter, ada transformer) mungkin lebih dirugikan data kecil.

## B. Inferensi dari video rekaman vs real-time

- **Rencana saat ini (dipakai untuk sidang proposal):** inferensi pada frame dari video rekaman.
- **Kelebihan video:** data uji identik untuk kedua pendekatan, bisa diulang, dan kamera tidak ikut menarik daya.
- **Kekurangan video:** kualitas citra bergantung pada codec dan kompresi. Mitigasi sudah ada di Bab 3 (3.5.2: kompresi serendah mungkin, codec dan bitrate dicatat). Codec yang sama berlaku untuk kedua pendekatan.
- **Dipertimbangkan nanti:** pengujian real-time dari kamera.
- Catatan istilah: daya yang terukur adalah daya seluruh papan, bukan daya model saja. Daya dinamis (selisih terhadap idle) yang mendekati tambahan akibat model.

## C. Dataset indoor vs outdoor

- **Saat ini:** indoor berpencahayaan terkontrol (Bab 1 rumusan, batasan, tujuan, dan Bab 3).
- **Pertimbangan:** karena pengukuran dari video (bukan real-time), dataset outdoor juga memungkinkan.
- Jika pindah ke outdoor, kalimat "pencahayaan terkontrol" di Bab 1 dan Bab 3 perlu disesuaikan.
- **Motivasi 1.1 (keselamatan jalan) vs data indoor:** opsi yang disarankan adalah mempertahankan pembuka dan menambah kalimat jembatan (indoor sebagai testbed terkontrol). Alasannya, beban komputasi CNN pada masukan berukuran tetap hampir tidak bergantung isi citra, sehingga hasil efisiensi lebih mudah dipindahkan, sedangkan mAP hanya berlaku untuk data yang diuji.

### Keputusan 8 Desember 2026: dataset outdoor (DIGANTIKAN oleh strategi sempro di bawah)

- Kalimat jembatan indoor sebagai testbed **tidak dipakai** (berpotensi menjadi pertanyaan penguji).
- Data diambil outdoor, sejalan dengan motivasi keselamatan jalan.
- Belum diputuskan: kelas objek, rekam sendiri atau dataset publik (mis. ExDark, dipakai Zheng, Wang, Ren), dan privasi saat merekam di ruang publik.
- Kalimat yang perlu disesuaikan (belum diterapkan): Bab 1 batasan 4 (baris 28) dan tujuan (baris 34); Bab 3 baris 23, 24, 41, 42, 44, 57, 86, 106, 108.
- "Suhu ruangan" di Bab 3 baris 147 dan 149 tetap, karena pengukuran Raspberry Pi tetap di dalam ruangan.

### Strategi untuk sidang proposal (diputuskan 8 Desember 2026, menggantikan keputusan outdoor)

**Tujuan:** cepat ke sidang proposal (sempro). Waktu setelah sempro hanya lima bulan sampai seminar hasil, termasuk perangkat, data, dan software.

**Strategi:**
1. **Narasi dibiarkan apa adanya.** Motivasi 1.1 tetap keselamatan jalan malam hari, pengujian tetap indoor. Tidak ada kalimat jembatan (sudah ditolak).
2. **Kesenjangan itu sengaja dibiarkan** sebagai bahan pertanyaan penguji. Jika ditanya, dijawab di tempat.
3. **Jika penguji meminta outdoor:** akui kelemahannya, lalu ganti narasi atau ganti dataset. Biayanya terbatas: perangkat keras, program inferensi, dan protokol ukur tidak bergantung dataset. Yang berganti hanya pelatihan dan mAP.
4. Teks Bab 1 (batasan 4, tujuan) dan Bab 3 (daftar baris di atas) tetap **indoor**, jadi tidak perlu ditulis ulang untuk sidang.

**Jawaban yang disiapkan jika ditanya "kenapa motivasi jalan raya tapi uji di dalam ruangan":**
- Efisiensi (latensi, daya, energi) hampir tidak bergantung isi citra, karena beban komputasi CNN pada masukan berukuran tetap hampir sama. Indoor sah untuk membandingkan biaya komputasi.
- mAP hanya berlaku untuk data yang diuji dan tidak digeneralisasi ke kondisi jalan raya (mengakui batasan).
- Indoor bukan hal ganjil di literatur low-light: ExDark sendiri 38% indoor (2.822 dari 7.363 citra), dan paper-nya menyebut dataset lain yang berisi adegan dalam ruangan dengan pencahayaan terkontrol (Loh & Chan, 2019).
- Pengukuran dari video atau citra yang dimuat ke RAM membuat efisiensi terisolasi dari kamera.

**Dataset (pertimbangan):** ambil objek dari 12 kelas ExDark yang bisa dibuat di ruangan indoor sendiri atau ruangan kampus, supaya hasil bisa disandingkan dengan Zheng et al. (2026) dan data ExDark bisa dipakai untuk pelatihan.
- Kandidat kelas dan jumlah citra indoor di ExDark (dari `imageclasslist.txt`): bottle 438, chair 496, cup 486, table 402, cat 422, people 213. Kelas yang hampir seluruhnya outdoor di ExDark (car, motorbike, bus, boat, bicycle) tidak cocok untuk indoor.
- Kriteria kelas: mudah dibedakan dan dianotasi konsisten, ukuran cukup besar, banyak per frame, dan sebaiknya ada yang relevan dengan motivasi (people sebagai pejalan kaki).
- **Dikunci sementara (8 Desember 2026), untuk dibawa dan diuji di sidang: bottle, chair, cup, people.** Bottle mudah diperbanyak (variasi penempatan dan tempat), chair ada di kampus dan rumah, cup mudah diperbanyak, people relevan dengan motivasi pejalan kaki. Table dihindari (besar, sering terpotong, anotasi tidak konsisten). Bisa berubah setelah sidang.
- Belum diputuskan: sumber data latih (ExDark, rekaman sendiri, atau keduanya) dan sumber data uji.
- Skema: ExDark untuk pelatihan, rekaman indoor sendiri untuk pengujian. Risiko: jika hanya merekam ratusan frame lalu melatih dari nol dengan data sendiri, mAP rendah dan berisik.
- Lisensi ExDark (DATASET_TERMS.md, berlaku 1 Oktober 2026): anotasi, label, dan pembagian boleh dipakai untuk riset akademik nonkomersial. Foto aslinya berasal dari pihak ketiga dan tidak ikut dilisensikan, jadi jangan menyebarkan ulang citranya.
- Catatan: label Train/Val/Test di `imageclasslist.txt` adalah pembagian paper ExDark sendiri, bukan pembagian 7:1:2 seed 42 milik Zheng.

### Keputusan data latih ExDark (8 Desember 2026, malam)

**Skema akhir:** ExDark untuk **latih** dan kalibrasi INT8. Rekaman indoor sendiri untuk **validasi dan uji**. Pelatihan hanya **empat kelas** (bottle, chair, cup, people), bukan 12 kelas.

**Aturan pemilihan citra ExDark ("pilihan tengah"):**
- Ambil semua citra **indoor** yang memuat minimal satu instance dari empat kelas itu (diperiksa dari file anotasi, bukan dari folder kelas).
- Untuk citra **outdoor**, ambil hanya yang memuat botol, kursi, atau cangkir. Citra outdoor yang hanya berisi orang **dibuang** agar kelas orang tidak mendominasi.
- Pada citra yang diambil, hanya anotasi empat kelas yang dipakai.

**Hasil hitungan** (dari `imageclasslist.txt` dan file anotasi `ExDark_Annno`; jumlah instance people total 7.460, sama dengan paper ExDark):

| Pilihan | Citra | Botol | Cangkir | Kursi | Orang | Rasio kelas |
|---|---|---|---|---|---|---|
| Tanpa filter | 4.193 | 1.593 | 1.656 | 2.377 | 7.460 | 4,7 |
| Indoor saja | 2.056 | 1.339 | 1.527 | 1.672 | 2.272 | 1,7 |
| **Pilihan tengah (dipilih)** | **2.542** | 1.593 | 1.656 | 2.377 | 2.791 | 1,8 |

Pilihan tengah = 2.056 citra indoor + 486 citra outdoor yang memuat botol, kursi, atau cangkir. 1.651 citra outdoor yang hanya berisi orang dibuang.

**Alasan:** semua instance botol, cangkir, dan kursi dipertahankan, kelas seimbang (rasio 1,8 vs 4,7 tanpa filter), dan domain tetap condong ke indoor.

**Konsekuensi yang perlu diingat:**
- **Data latih kecil** (2.542 citra, sekitar setengah dari 5.154 milik Zheng). Pelatihan dari nol untuk dua detektor rawan hasil rendah dan tidak stabil, dan TinyDark-YOLO (parameter lebih banyak, ada transformer) mungkin lebih dirugikan. Ini ancaman terhadap kesimpulan dan harus diakui di batasan.
- **Uji akal terhadap Zheng hilang.** Angka Zheng (YOLO11n 64,81%, TinyDark 67,20%) adalah 12 kelas dan tidak dapat dibandingkan dengan empat kelas. Cadangan: satu pelatihan 12 kelas hanya untuk uji akal.
- **Tidak ada bagian ExDark untuk validasi atau uji**, karena seluruh citra terpilih dipakai untuk latih. Validasi dan uji dari rekaman sendiri.
- Objek kelas lain di citra ExDark (meja, kucing, dan seterusnya) menjadi latar tanpa label. Ini konsisten dengan rekamanmu yang juga hanya melabeli empat kelas.
- Ukuran model hampir sama dengan versi 12 kelas (hanya konvolusi 1×1 terakhir di kepala klasifikasi yang berbeda; dari kode Ultralytics, belum dihitung langsung).
- Label Train/Val/Test di `imageclasslist.txt` adalah pembagian paper ExDark, tidak dipakai di skema ini.
- Berkas anotasi (Google Drive, 4,2 MB) dan hitungannya ada di folder sementara, **belum di workspace**. Tautan resmi ada di `Groundtruth/README.md` repo ExDark. Hitungan perlu diulang bila mau dipakai ulang.

**Dampak ke naskah** (belum diterapkan, lihat `doc/backup_plan/perubahan-dataset-exdark-dan-rekaman.md`): butir B3-7 masih menulis "model dilatih pada seluruh 12 kelas ExDark, akurasi dihitung hanya pada empat kelas". Itu sudah tidak sesuai dan harus diganti menjadi empat kelas dengan aturan pemilihan di atas. Butir B3-10 juga menyebut "mAP@0.5 pada bagian uji ExDark dilaporkan sebagai pembanding terhadap Zheng", yang tidak berlaku lagi.

### Catatan yang sengaja tidak masuk naskah (8 Desember 2026)

Ketiganya dicatat saja supaya tidak memancing pertanyaan penguji atau mempersempit penelitian secara prematur. Bisa dimasukkan nanti jika diperlukan.

1. **Aturan pemilihan citra ExDark rinci ("pilihan tengah") dan angka 2.542.** Naskah (3.5.2) sengaja ditulis umum: empat kelas diambil dari ExDark dan citra indoor diutamakan, tanpa merujuk ke satu aturan. Aturan lengkapnya ada di bagian "Keputusan data latih ExDark" di atas. Catatan: kalau naskah menyebut "seluruh data indoor", itu hanya sesuai dengan pilihan "indoor saja" (2.056 citra), bukan pilihan tengah (2.542 citra, termasuk 486 citra outdoor).
2. **Prosedur pemilihan *checkpoint* pelatihan.** Calon kalimat untuk 3.6.3: "Pemilihan checkpoint pelatihan memakai data validasi rekaman sendiri dengan prosedur yang sama untuk kedua pendekatan." Alasan dicatat: validasi di domain target bisa dianggap menyetel ke data milikmu, jadi jawabannya disiapkan lisan (sah selama data uji terpisah dan perlakuannya sama untuk kedua pendekatan).
3. **Batasan data latih kecil.** Calon kalimat untuk 1.3: "Data latih berjumlah ribuan citra dan pelatihan dilakukan dari nol, sehingga akurasi absolut model dapat lebih rendah daripada penelitian terdahulu. Hasil berlaku untuk kondisi data tersebut." Tidak dimasukkan agar ruang gerak penelitian tidak menyempit sebelum hasil pelatihan terlihat.

**Belum dihitung:** citra malam BDD100K (butuh file label resmi). Tidak diperlukan jika memakai skema ExDark.

## D. Bagian 1.6 Bab 1

Masih dipertimbangkan untuk dipertahankan di markdown. Saat submit proposal, bagian ini dihapus dari dokumen. Jangan dihapus dari markdown dulu.
