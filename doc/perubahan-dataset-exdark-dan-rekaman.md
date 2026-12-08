# Perubahan Dataset: ExDark dan Rekaman Sendiri

Dibuat 8 Desember 2026, diperbarui malam hari yang sama ke **empat kelas dengan pilihan tengah**. Berisi semua kalimat di naskah yang berkaitan dengan sumber data, kalimat sekarang, dan usulan penggantinya, untuk dicek berulang. **Butir B3-1 sampai B3-8 sudah diterapkan ke Bab 3 (8 Desember 2026).** B3-9 tetap, B3-10 dan B3-11 tidak masuk naskah. **B1-1 ditunda sampai setelah ujian.**

## Skema yang diusulkan

| Peran | Sumber |
|---|---|
| Data latih (kedua pendekatan, dari nol) | ExDark (Loh & Chan, 2019), **empat kelas**, 2.542 citra terpilih |
| Kalibrasi kuantisasi INT8 | Subset dari 2.542 citra itu |
| Data validasi | Rekaman video indoor sendiri |
| Data uji (mAP dan masukan saat mengukur latensi dan daya) | Rekaman video indoor sendiri, adegan berbeda dari validasi |

**Kelas:** botol, kursi, cangkir, dan orang (dikunci sementara, boleh berubah setelah sidang). Pelatihan hanya memakai empat kelas itu, sehingga data latih dan data uji memakai kelas yang sama.

**Aturan pemilihan citra ExDark ("pilihan tengah")**
- Ambil semua citra **indoor** yang memuat minimal satu instance dari empat kelas (diperiksa dari file anotasi).
- Untuk citra **outdoor**, ambil hanya yang memuat botol, kursi, atau cangkir. Citra outdoor yang hanya berisi orang dibuang agar kelas orang tidak mendominasi.
- Hanya anotasi empat kelas yang dipakai.
- Hasil: 2.056 indoor + 486 outdoor = **2.542 citra**. Instance: botol 1.593, cangkir 1.656, kursi 2.377, orang 2.791 (rasio kelas 1,8).
- Hitungan diulang dengan `src/hitung_exdark_empat_kelas.py`.

**Yang masih terbuka**
- Berapa banyak frame rekaman yang realistis. Dengan empat kelas, puluhan instance per kelas pada data uji membuat AP per kelas berisik (aturan praktis, bukan dari sumber).
- Data latih kecil (2.542 citra, sekitar setengah dari 5.154 milik Zheng). Dicatat saja di `catatan-pertimbangan.md`, tidak dimasukkan ke batasan naskah.
- Lisensi ExDark: anotasi dan label boleh dipakai untuk riset akademik nonkomersial, foto aslinya milik pihak ketiga dan tidak ikut dilisensikan (DATASET_TERMS.md, berlaku 1 Oktober 2026).
- Tidak ada bagian ExDark untuk validasi atau uji, dan tidak ada uji akal terhadap Zheng (angkanya 12 kelas). Opsi cadangan: satu pelatihan 12 kelas hanya untuk uji akal.
- Entri daftar pustaka Loh & Chan (2019) sudah ada. Zheng et al. (2026) sudah ada.

Status di bawah: `[ ]` belum diterapkan, `[x]` sudah.

---

## Bab 1

### B1-1. Batasan nomor 4 (baris 28)

- **DITUNDA (8 Desember 2026):** tidak diterapkan sebelum ujian. Dibawa ke ujian apa adanya, ditinjau ulang setelah ujian.
- **Risiko yang diterima:** batasan 4 masih menyebut dataset kustom untuk pelatihan dan evaluasi, sedangkan Bab 3 sudah memakai ExDark untuk latih. Jika penguji menyadarinya, jawabannya: data latih diambil dari ExDark, data validasi dan uji dari rekaman sendiri, dan batasan 4 akan diselaraskan setelah ujian.
- [ ] **Sekarang:**
  > 4. Dataset yang digunakan untuk pelatihan dan evaluasi model merupakan dataset kustom yang diperoleh melalui akuisisi data di dalam ruangan tertutup.
- **Masalah:** pelatihan tidak lagi memakai dataset kustom.
- **Usulan:**
  > 4. Data latih berasal dari dataset publik ExDark pada empat kelas, sedangkan data validasi dan uji berupa dataset kustom yang diperoleh melalui akuisisi data di dalam ruangan tertutup.

### B1-2. Pembuka batasan (baris 23)

- **Sekarang:** "Penelitian ini dibatasi pada satu perangkat, satu dataset pelatihan, dan sejumlah kecil konfigurasi, ..."
- **Tetap.** "Satu dataset pelatihan" sesuai (ExDark).

### B1-3. Tujuan (baris 34)

- **Sekarang:** "...pada deteksi objek di dalam ruangan berpencahayaan terkontrol dengan Raspberry Pi 5, ..."
- **Tetap.** Pengujian memang indoor. Ini bagian dari strategi sempro (narasi dibiarkan), jadi tidak diubah.

### B1-4. Bagian 1.6 Metodologi

- Dibiarkan sesuai keputusan (parkir, dihapus saat submit). Masih menyebut "YOLO11n dilatih sekali pada ExDark", yang kini sejalan dengan skema ini.

---

## Bab 3

### B3-1. Tabel bahan (baris 41 dan 42)

- [x] **Sekarang:**
  > | 1 | Data latih rekaman sendiri berupa objek botol, kursi, cangkir, dan orang | Melatih atau menyesuaikan model dan mengkalibrasi kuantisasi |
  > | 2 | Video uji low-light di dalam ruangan | Data evaluasi akhir, direkam dan dianotasi sendiri dengan objek di dalam ruangan |
- **Usulan:**
  > | 1 | Dataset ExDark dengan kelas botol, kursi, cangkir, dan orang | Melatih model dan mengkalibrasi kuantisasi |
  > | 2 | Rekaman video low-light di dalam ruangan | Data validasi dan uji, direkam dan dianotasi sendiri dengan kelas yang sama |

### B3-2. Tabel alat, Roboflow (baris 34)

- [x] **Sekarang:**
  > | 9 | Roboflow | Anotasi citra uji dan pembagian dataset menjadi data latih, validasi, dan uji |
- **Usulan:**
  > | 9 | Roboflow | Anotasi rekaman sendiri dan pembagiannya menjadi data validasi dan uji |

### B3-3. Paragraf laptop (baris 44)

- **Sekarang (potongan):** "...menyiapkan dataset, melatih model, ... anotasi citra uji dan pembagian dataset dilakukan melalui Roboflow."
- [x] **Usulan:** "...anotasi rekaman dan pembagiannya menjadi data validasi dan uji dilakukan melalui Roboflow." (sisanya tetap)
- Kalimat lux meter di akhir paragraf ("sehingga kondisi pencahayaan rendah dapat dikendalikan dan diulang") tetap, karena rekaman memang di dalam ruangan.

### B3-4. Tabel tahapan, baris 4 (baris 57)

- [x] **Sekarang:**
  > | 4 | Pengambilan Dataset | Menghasilkan data latih dan data uji berupa rekaman di ruangan indoor beserta anotasinya, dengan adegan latih dan uji yang dipisahkan<br>Menghasilkan prosedur perekaman dengan konfigurasi kamera yang dikunci. |
- **Usulan:**
  > | 4 | Pengambilan Dataset | Menghasilkan subset ExDark empat kelas untuk data latih<br>Menghasilkan data validasi dan uji berupa rekaman di ruangan indoor beserta anotasinya, dengan adegan validasi dan uji yang dipisahkan<br>Menghasilkan prosedur perekaman dengan konfigurasi kamera yang dikunci. |

### B3-5. Kebutuhan sistem, baris 1 dan paragraf analisis (baris 75 dan 86)

- **Baris 75:** "...pada data uji yang sama..." **Tetap.**
- **Baris 86:** "Kamera dan Lux Sensor hanya dipakai pada tahap perekaman data latih dan uji di ruangan indoor..."
- [x] **Usulan:** "...hanya dipakai pada tahap perekaman data **validasi dan uji** di ruangan indoor..."

### B3-6. Rancangan data 3.5.2, paragraf pertama (baris 106)

- [x] **Sekarang:**
  > Data yang akan digunakan dalam proses pelatihan dan pengujian berupa rekaman video objek di ruangan indoor yang dibagi menjadi data latih, data validasi, dan data uji. Perekaman dilakukan dengan konfigurasi kamera yang ditetapkan, ...
- **Usulan (dipilih Abyan, 8 Desember 2026):**
  > Data latih yang akan digunakan berasal dari dataset ExDark (Loh & Chan, 2019), yaitu kumpulan citra low-light dengan 12 kelas objek, dan diambil empat kelas berupa botol, kursi, cangkir, dan orang. Pengambilan data mengutamakan citra dalam ruangan agar kondisi data latih mendekati kondisi data validasi dan uji. Data validasi dan uji berupa rekaman video objek di ruangan indoor yang direkam sendiri. Perekaman dilakukan dengan konfigurasi kamera yang ditetapkan, ... (sisanya tetap)
- **Sengaja dibuat umum:** aturan pemilihan rinci ("pilihan tengah") dan angka 2.542 citra tidak masuk naskah. Keduanya ada di `catatan-pertimbangan.md` bagian C. Kata "mengutamakan" cocok untuk pilihan tengah (2.542 citra) maupun indoor saja (2.056 citra).
- Versi Abyan sebelumnya ("Seluruh data yang diambil ... indoor") tidak dipakai, karena hanya benar untuk pilihan indoor saja.
- Kalimat "Objek direkam dari beberapa sudut ... pada data saat pengujian berlangsung" tetap. Kalimat codec tetap, dan kini hanya berlaku untuk rekaman sendiri (ExDark berupa citra, bukan video).

### B3-7. Rancangan data 3.5.2, paragraf kedua (baris 108)

- [x] **Sekarang:**
  > Frame diambil dari video pada interval 15 frame (sekitar 0.5 detik pada 30 FPS) untuk mengurangi kemiripan antar-frame, lalu dianotasi dan dibagi ke dalam data latih, validasi, dan uji menggunakan Roboflow. Pembagian dilakukan berdasarkan adegan, bukan acak per frame, sehingga adegan pada data uji tidak muncul pada data latih. Anotasi berupa kotak pembatas dengan kelas botol, kursi, cangkir, dan orang. Pra-pemrosesan ...
- **Usulan:**
  > Frame diambil dari video pada interval 15 frame (sekitar 0.5 detik pada 30 FPS) untuk mengurangi kemiripan antar-frame, lalu dianotasi dan dibagi ke dalam data validasi dan uji menggunakan Roboflow. Pembagian dilakukan per adegan, sehingga frame dari adegan yang sama tidak terbagi ke data validasi dan data uji. Anotasi berupa kotak pembatas dengan kelas botol, kursi, cangkir, dan orang, sedangkan pada citra ExDark hanya anotasi keempat kelas ini yang dipakai. Pra-pemrosesan ... (sisanya tetap)

### B3-8. Rancangan model 3.5.3, pelatihan (baris 112)

- [x] **Sekarang:**
  > Kedua pendekatan dilatih dari nol tanpa bobot awal pada data latih yang sama dengan kebijakan pelatihan yang sama, ... Pada pipeline dua tahap, enhancer dilatih terlebih dahulu pada citra data latih tanpa citra pasangan, kemudian detektor dilatih pada citra hasil enhancer, ...
- **Usulan:**
  > Kedua pendekatan dilatih dari nol tanpa bobot awal pada data latih ExDark yang sama dengan kebijakan pelatihan yang sama, ... Pada pipeline dua tahap, enhancer dilatih terlebih dahulu pada citra data latih ExDark tanpa citra pasangan, kemudian detektor dilatih pada citra hasil enhancer, ... (sisanya tetap)

### B3-9. Rancangan model 3.5.3, kalibrasi (baris 116)

- **Sekarang:** "...dikuantisasi INT8 dengan metode post-training statis, dengan kalibrasi dari subset data latih."
- **Tetap.** Data latih kini ExDark, jadi kalimat ini sudah benar.

### B3-10. Pengujian akurasi 3.6.3 (baris 153)

- **Tidak diubah di naskah** (keputusan 8 Desember 2026). Usulan kalimat soal pemilihan *checkpoint* dari validasi rekaman sendiri dipindah ke `catatan-pertimbangan.md` bagian C, untuk menghindari pertanyaan penguji yang tidak perlu.
- Kalimat 3.6.3 yang sekarang tetap:
  > Pengujian akurasi dilakukan dengan menjalankan model terkuantisasi dari kedua pendekatan pada data uji yang sama dan menyimpan kotak pembatas keluarannya. Hasil tersebut dibandingkan dengan anotasi data uji menggunakan skrip evaluasi yang sama untuk kedua pendekatan di laptop, sehingga mAP@0.5 dihitung dengan cara yang identik. Karena model, data uji, dan skrip evaluasi bersifat tetap, mAP tidak memerlukan ulangan seperti pengukuran kinerja.

### B3-11. Batasan data latih kecil

- **Tidak dimasukkan ke naskah** (keputusan 8 Desember 2026): tidak mau mempersempit ruang gerak penelitian secara prematur. Calon kalimat dicatat di `catatan-pertimbangan.md` bagian C.

### B3-12. Yang tidak perlu diubah

- Baris 136, 147, 157: "data uji yang sama" tetap benar.
- Tabel 3.7 baris 6 (baris 168): "Keluaran deteksi dan anotasi data uji" tetap benar.
- Baris 23 dan 24 (kamera dan BH1750): tetap, karena rekaman validasi dan uji masih direkam sendiri.
- Baris 83 ("kamera dilepas"): tetap.

---

## Daftar pustaka

- Loh & Chan (2019): sudah ada di `daftar-pustaka-masuk-document-saat-ini.md`.
- Zheng et al. (2026): sudah ada.
- Ketentuan lisensi ExDark tidak perlu masuk daftar pustaka. Cukup dicatat di batasan atau lampiran jika diminta.

## Hal yang perlu dicek berulang

- [ ] Jumlah frame rekaman yang berhasil dikumpulkan dan jumlah instance per kelas di data validasi dan uji.
- [ ] Apakah pelatihan dari nol pada 2.542 citra cukup stabil untuk kedua pendekatan.
- [ ] Apakah perlu uji akal terhadap Zheng (satu pelatihan 12 kelas, YOLO11n 64,81% dan TinyDark 67,20%).
- [ ] Apakah angka 2.542 citra tetap setelah skrip dijalankan ulang dengan berkas anotasi resmi (`src/hitung_exdark_empat_kelas.py`).
- [ ] Apakah penguji meminta outdoor (rencana cadangan: ganti narasi atau ganti dataset, lihat `catatan-pertimbangan.md` bagian C).
