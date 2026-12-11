# TODO

Diperbarui 8 Desember 2026 (malam). File kerja ada di `doc/main/`.

## Lingkungan pengembangan (11 Desember 2026)

- [x] uv, ruff, dan pyright siap (`pyproject.toml`, `ruff.toml`, `uv.lock`, `.python-version` 3.12). Grup: `dev` (bawaan), `train` (laptop), `pi`, `analysis`; `train` dan `pi` sengaja tidak boleh dipasang bersamaan (konflik OpenCV). Perintah: `uv sync`, `uv run ruff check`, `uv run pyright`, `uv run pytest`.
- [x] Kode yang ada dirapikan: ruff dan pyright bersih, 9 tes lulus, Gambar 3.1 (empat varian) identik piksel demi piksel.
- [x] Kerangka CA-Zero-DCE++ di `src/lowlight/enhancer/` (ditulis sendiri dari deskripsi paper dan Li et al., 2022), 23 tes.
- [x] Skrip data ExDark ke format YOLO: `src/lowlight/data/exdark.py` (`uv run python -m lowlight.data.exdark --help`). Instance aturan pilihan-tengah: bottle 1.593, chair 2.377, cup 1.656, people 2.791 (rasio 1,8). Konversi dengan citra nyata belum dijalankan (citra ExDark belum diunduh).

## Ditunda sampai setelah ujian proposal (diputuskan 8 Desember 2026)

Abyan membawa naskah ke ujian apa adanya, lalu meninjau butir berikut setelahnya:
- [ ] **B1-1:** batasan nomor 4 Bab 1 (baris 28) masih "dataset kustom untuk pelatihan dan evaluasi", bertentangan dengan Bab 3 (data latih dari ExDark). Usulan kalimat ada di `doc/backup_plan/perubahan-dataset-exdark-dan-rekaman.md`.
- [ ] Catatan pribadi yang masih menempel di naskah: batasan 5 "(kayaknya ini ga perlu)", dan catatan di 1.6, tabel 3.6.2, 3.5.3, dan judul 3.7.7.
- [ ] Tiga hal yang sengaja tidak masuk naskah (aturan pilihan tengah ExDark, prosedur pemilihan checkpoint, batasan data latih kecil): lihat `doc/backup_plan/catatan-pertimbangan.md` bagian C.
- [x] Placeholder angka Bab 3 ([n], [t detik], [Hz], [nilai awal]) dihapus dan tabel kebutuhan sistem 3.4 dihapus (8 Desember 2026, lihat `doc/backup_plan/perubahan-analisis-sistem-dan-placeholder.md`).
- [ ] Periksa log 50 sampai 100 frame pertama di pengujian awal untuk memutuskan jumlah frame pemanasan (kalimat warm-up di 3.6.2 sudah memakai "dapat lebih lambat").

## Sisa penyesuaian sebelum ujian (dicatat 8 Desember 2026, malam)

Sudah diterapkan hari ini:
- [x] Desimal diseragamkan: koma untuk nilai, titik untuk nama metrik "mAP@0.5" (Bab 2 baris 7, 11, 13, 130; Bab 3 baris 91).
- [x] "apabila" menjadi "jika" (Bab 3, 3.7.4); "di mana" di Bab 2 baris 7 menjadi "bahkan"; "Weng dan Niu" menjadi "Weng & Niu"; "analisis kebutuhan sistem" menjadi "analisis sistem" (Bab 1 baris 72); "et al" menjadi "et al." (Bab 2).
- [x] Nomor gambar terisi: Bab 2 Gambar 2.1 sampai 2.5 (rujukan lama 2.5 dan 2.7 diubah menjadi 2.3 dan 2.5), Bab 3 Gambar 3.1 sampai 3.3. Gambar 3.3 belum punya caption.

Menunggu keputusan Abyan, semuanya ada di `doc/backup_plan/perubahan-sisa-pra-ujian.md` (belum diterapkan):
- [ ] **R1:** "di mana" menjadi "dengan" di Bab 2 (baris 45, 67, 83, 94, 150, 163, 169), plus ",," di baris 49.
- [ ] **R2:** kalimat rujukan untuk Gambar 2.1 dan 2.4 (belum disebut di teks).
- [ ] **R3:** nomor tabel Bab 3 (Tabel 3.1 sampai 3.5) dan opsi judul tabel.
- [x] **R4, kalimat 3.7.5:** usulan A diterapkan, `[ISI: alat penghitung GFLOPs]` dihapus (8 Desember 2026). Alat ditulis di laporan akhir.
- [ ] **R5:** daftar keterangan Persamaan (2.1) dirapikan (tanda baca, $E_0$ ganda, $N$ belum dijelaskan, $n$ indeks vs jumlah) dan Persamaan (2.5) opsional.
- [ ] **R4, tabel:** "Model terkuantisasi" menjadi "Model terlatih" di Tabel parameter evaluasi baris 7 (belum diterapkan).

Di luar naskah markdown:
- [ ] Sinkronisasi naskah ke Word: salin langsung dari repo (GitHub main), diputuskan Abyan 11 Desember 2026. Jangan ikut menyalin catatan pribadi: Bab 1 batasan 5 dan catatan di 1.6, Bab 3 catatan di bawah 3.4 ("yang ada di doc/main/images"), judul kolom "Keluaran (pertimbangin ...)", dan judul 3.7.7 "(ga perlu detail)". Seluruh 1.6 tidak disalin.
- [x] Daftar pustaka markdown digabung jadi satu daftar urut abjad, 33 entri (11 Desember 2026): Jacob (2017) dan ONNX Runtime developers (n.d.-a, n.d.-b) dibuang karena tidak dikutip. Tinggal ditempel ke Word (indentasi menggantung diatur di Word).
- [ ] Caption Gambar 2.1: Word lama menulis "Li et al., 2021", markdown "Li et al., 2022". Pastikan tahun yang benar.
- [ ] Gambar 3.1 direvisi (8 Desember 2026): `doc/main/images/gambar-3-1-diagram-sistem.png`, dibuat oleh `src/draw/gambar_3_1.py` (opsi `-o` jalur keluaran, `--skala`, `--tema berwarna|cetak`, `--transparan`; tema ada di `src/draw/tema_*.toml`, versi cetak hitam-putih: `doc/main/images/gambar-3-1-diagram-sistem-cetak.png`), yang memakai pustaka umum `src/draw/diagram_blok.py` (bisa dipakai untuk diagram lain, cara pakai di docstring-nya). Menunggu Abyan cek isi dan tata letaknya, lalu ganti gambar lama (`diagram_blok_sistem(1).png`) di Word. Catatan di naskah baris 73 belum diubah.
- [ ] Gambar 3.2 (diagram perangkat keras) dan Gambar 3.3 (alur program inferensi): gambar dan caption belum ada.

## Ditunda ke tengah penelitian: pengukuran daya PMIC menggantikan INA219 (diputuskan Abyan 10 Desember 2026)

Naskah proposal tetap memakai INA219. Peralihan ke PMIC (`vcgencmd pmic_read_adc`, prototipe `src/measurement/pmic_read.py`) dipertimbangkan lagi di tengah penelitian, bila INA219 bermasalah. Rencana cadangan sudah siap di `doc/backup_plan/pertimbangan-pengukuran-daya-pmic.md` (pilihan A/B, percobaan kecil, 22 titik naskah yang terdampak dengan usulan kalimat). Jangan menerapkannya ke naskah sebelum Abyan meminta.
- [ ] Bila jadi beralih: putuskan A (PMIC saja) atau B (PMIC + karakterisasi sekali), kabari Mas Lukman, terapkan P1-1 sampai P3-22, ganti Gambar 3.1 dan 3.2, ganti entri daftar pustaka (hapus Texas Instruments, tambah Arm), ubah `doc/stress-test-formulasi-masalah.md` baris 27.

## Penyelarasan setelah revisi rumusan 1.2 (1 Desember 2026)

Rumusan 1.2, tambahan paragraf akhir 1.1, dan tujuan 1.4 sudah direvisi. Keputusan: GFLOPs **tidak** lagi menjadi pertanyaan penelitian. GFLOPs hanya jadi motivasi di 1.1 (bukan prediktor kecepatan, Ma et al. 2018), dan bagian GFLOPs di tujuan 1.4 dihapus.

- PARKIR: seluruh 1.6 Bab 1 (Metodologi): JANGAN dihapus dari markdown. Dihapus dari dokumen saat submit proposal (8 Desember 2026). Jangan disunting dulu (masih memuat ExDark, daya dinamis, energi per frame, analisis GFLOPs, dan Pareto).
- [x] Bab 3, 3.7.5 (GFLOPs): B1 diterapkan (1 Desember 2026).
- [x] Istilah diseragamkan menjadi "energi per inferensi" di Bab 1 (kecuali 1.6), Bab 2, dan Bab 3 (1 Desember 2026). Simbol $E_{frame}$ di Persamaan (3.5) dan (3.11) belum diubah.
- [x] Presisi: dikunci INT8 untuk semua model di proposal (C1, C3 diterapkan 1 Desember 2026). Risiko enhancer dicatat di `doc/backup_plan/catatan-kuantisasi-ca-zero-dce.md`.
- [ ] Hitung GFLOPs CA-Zero-DCE++ pada 640 × 640 hanya jika tetap dilaporkan di Bab 3 (perkiraan jauh di bawah 0,1, belum dihitung).

## Parkir: analisis Pareto (jangan dikerjakan sebelum Abyan minta)

- Analisis Pareto hanya bermakna untuk banyak konfigurasi (Jabbar et al. 2026 memakai 15 titik: 5 detektor × 3 presisi). Dengan dua model, hasilnya hanya "satu mendominasi" atau "keduanya trade-off", tanpa kurva yang bisa dibaca.
- [ ] Bab 1, 1.6 langkah 7: ganti "mAP per Joule dan Pareto frontier" dengan misalnya "mAP per Joule dan analisis dominansi akurasi terhadap efisiensi".
- [ ] Cek dokumen proposal Bab 3 apakah ada "pemetaan Pareto". Di `doc/main/bab3-metodologi-penelitian.md` per 1 Desember tidak ditemukan kata "Pareto", jadi kemungkinan hanya ada di versi Word.
- Pengganti untuk dua model: uji dominansi (dengan memperhatikan rentang antar-ulangan), harga trade-off ("kenaikan X poin mAP dibayar Y mJ per inferensi"), dan mAP per Joule.
- Opsi perluasan (keputusan Abyan): ukur tiap model dalam FP32 dan INT8 sehingga ada empat titik. Pareto jadi lebih bermakna, sekaligus menjawab sensitivitas AIFI terhadap kuantisasi.

## Dari stress test formulasi masalah (`doc/stress-test-formulasi-masalah.md`, bagian 8)

**Wajib sebelum seminar**
- [x] Revisi rumusan 1.2 (1 Desember 2026), dengan Zheng dan Megalingam.
- [x] Perbandingan Zero-DCE + YOLO11n dari Tabel 6 Zheng masuk ke teks 2.1 (1 Desember 2026). Tabel 2.1 baru (tabulasi) belum menyebut pembanding ini di baris Zheng.
- [x] Kalimat akhir 1.1 "pola yang sama" diganti tambahan paragraf (Zheng, sumber biaya berbeda, GFLOPs bukan prediktor) (1 Desember 2026).

**Penyelarasan antarbab**
- [ ] 1.6 Bab 1: hapus ExDark dari pelatihan dan kalibrasi, ganti dataset kustom dalam ruangan.
- [ ] 1.6 Bab 1: energi dari daya loaded, bukan daya dinamis.
- [ ] 1.6 Bab 1: hapus sisa rencana lama "kedua pipeline dua tahap (dan acuan)".
- [x] Presisi: rumusan 1.2 baru tidak menyebut presisi, batasan 1.3 nomor 6 (ditetapkan pada pengujian awal) dipertahankan (1 Desember 2026).
- [x] Istilah: "energi per inferensi" dipakai di Bab 1 sampai 3, kecuali 1.6 (1 Desember 2026).
- [ ] Pembuka 1.1: bingkai ulang motivasi keselamatan jalan, atau jelaskan dataset dalam ruangan sebagai testbed terkontrol.

**Dicatat sebagai batasan atau risiko**
- [ ] Satu model per pendekatan: kesimpulan berlaku untuk model yang diuji. (dipertimbangkan, lihat `doc/backup_plan/catatan-pertimbangan.md`)
- [ ] Sensitivitas AIFI (transformer) terhadap kuantisasi statis. Penjelasan outlier aktivasi belum bersumber. (dipertimbangkan, lihat `doc/backup_plan/catatan-pertimbangan.md`)
- [ ] Pelatihan dari nol pada dataset kecil empat kelas. (dipertimbangkan, lihat `doc/backup_plan/catatan-pertimbangan.md`)
- [ ] Tanpa acuan YOLO11n polos: analisis GFLOPs vs latensi bertumpu pada urutan dua model dan latensi per tahap.

**Kelayakan**
- [x] Cek kode CA-Zero-DCE++ (Megalingam et al., 2026), 11 Desember 2026: **tidak ditemukan**. Paper hanya menulis "Data will be made available on request" (tanpa pernyataan kode), dan pencarian web dan GitHub tidak menemukan repositori. **Keputusan Abyan:** tulis sendiri dari deskripsi paper (naskah akademik mewajibkan kode dilampirkan, jadi kode sendiri lebih aman). Dasar algoritma: Li et al. (2022); kode resmi Li-Chongyi/Zero-DCE_extension tidak mencantumkan lisensi, jadi hanya dibaca sebagai acuan, jangan ditempel ke naskah atau repo. Rasio reduksi MLP channel attention tidak disebut paper: catat sebagai pilihan desain.
- [ ] Lisensi kode: repo `Xiation/skripsi-workspace` publik. Ultralytics berlisensi AGPL-3.0; kode turunan yang dipublikasikan perlu mengikuti. Kode TinyDark-YOLO tersedia di Zenodo (doi 10.5281/zenodo.20618962), lisensi record belum dicek. `src/TinyDarkYOLO/` (belum di-git) memuat `yolo11n.pt` 5,6 MB: jangan di-commit.

## Bab 3: kalimat yang perlu disesuaikan (dicatat 1 Desember 2026, Abyan cek dulu sebelum diterapkan)

File: `doc/main/bab3-metodologi-penelitian.md`. Nomor baris per 1 Desember 2026, bisa bergeser jika file disunting.

### A. Energi dihitung dari daya loaded, bukan daya aktif (sesuai Bab 2, 2.2.6: Jabbar et al., 2026; Kong et al., 2026)

**Keputusan istilah (1 Desember 2026):** jangan pakai "daya aktif" atau "daya aktif (loaded)". Alasannya: (1) di teori daya listrik AC, "daya aktif" berarti *active power* (lawan daya reaktif), istilah yang akan dibaca penguji EI dengan arti itu; (2) di draf lama Bab 3, "daya aktif" berarti selisih terhadap idle, jadi maknanya akan terbalik. Ikuti istilah Bab 2 (2.2.6):
- **daya diam** (*idle power*, $P_{idle}$)
- **daya berbeban** (*loaded power*, $P_{loaded}$), yaitu daya total yang ditarik perangkat selama inferensi berlangsung; padanan Inggris dan simbol pada kemunculan pertama, lalu "daya berbeban" seterusnya
- **daya dinamis** ($P_{dinamis} = P_{loaded} - P_{idle}$)

Diputuskan "daya berbeban" (pasangan istilah teknik elektro: tanpa beban, berbeban, beban penuh). Jangan pakai "daya tanpa beban" untuk *idle*, karena saat idle Raspberry Pi tetap menjalankan sistem operasi.

Butir A1 sampai A9 sudah diterapkan ke Bab 3 (1 Desember 2026). Saat itu, setiap "daya loaded" di kolom "Menjadi" di bawah diganti "daya berbeban".

- [x] Istilah diganti (8 Desember 2026): **"daya inferensi"** (*loaded power*, $P_{loaded}$) menggantikan "daya berbeban" di Bab 2 dan Bab 3. Keputusan "daya berbeban" di atas tidak berlaku lagi. Definisikan sebagai daya total selama inferensi, supaya tidak tertukar dengan daya dinamis.
- [x] Istilah "daya idle" dipakai di Bab 2 dan Bab 3 (8 Desember 2026).

- [x] **A1. Baris 134, Tabel 3.6.2 baris 2**
  - Sekarang: `| 2 | Daya aktif dan energi per inferensi | Berapa daya dan energi tambahan akibat inferensi? | INA219 membaca tegangan dan arus selama sesi, daya idle dicatat sebelum pemanasan | Daya aktif (W), energi per inferensi (mJ) | Galat INA219 diketahui (3.6.1), tidak ada undervoltage |`
  - Menjadi: `| 2 | Daya dan energi per inferensi | Berapa daya yang ditarik selama inferensi dan energi yang dibutuhkan untuk satu inferensi? | INA219 membaca tegangan dan arus selama sesi, daya idle dicatat sebelum pemanasan | Daya berbeban dan daya dinamis (W), energi per inferensi (mJ) | Galat INA219 diketahui (3.6.1), tidak ada undervoltage |`

- [x] **A2. Baris 140, 3.6.2 kegiatan pertama**
  - Sekarang: "Pertama, daya idle dicatat selama [t detik], yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model. Nilai ini dikurangkan dari daya saat inferensi agar daya aktif yang terukur murni mencerminkan beban komputasi model (Jabbar et al., 2026)."
  - Menjadi: "Pertama, daya idle dicatat selama [t detik], yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model. Nilai ini menjadi garis dasar untuk menghitung daya dinamis, yaitu selisih daya saat inferensi terhadap daya idle (Jabbar et al., 2026)."

- [x] **A3. Baris 140, 3.6.2 kegiatan ketiga**
  - Sekarang: "...sambil mencatat waktu setiap tahap, daya aktif, dan suhu CPU (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026)."
  - Menjadi: "...sambil mencatat waktu setiap tahap, daya, dan suhu CPU (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026)."

- [x] **A4. Baris 155, Tabel 3.7 baris 2**
  - Sekarang: `| 2 | Daya aktif | W | Pembacaan INA219 | (Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026) |`
  - Menjadi: `| 2 | Daya berbeban dan daya dinamis | W | Pembacaan INA219 | (Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026) |`

- [x] **A5. Baris 156, Tabel 3.7 baris 3**
  - Sekarang: `| 3 | Energi per inferensi | mJ/inferensi | Daya aktif dan durasi sesi | (Kong et al., 2026; Jabbar et al., 2026) |`
  - Menjadi: `| 3 | Energi per inferensi | mJ/inferensi | Daya berbeban dan latensi per inferensi | (Kong et al., 2026; Jabbar et al., 2026) |`

- [x] **A6. Baris 175, judul 3.7.2**
  - Sekarang: "### 3.7.2 Daya Aktif dan Energi per Inferensi"
  - Menjadi: "### 3.7.2 Daya dan Energi per Inferensi"

- [x] **A7. Baris 181 sampai 183, 3.7.2 dan Persamaan (3.4)**
  - Sekarang: "Daya aktif adalah selisih rata-rata daya selama inferensi dan rata-rata daya idle pada sesi yang sama, seperti pada Persamaan (3.4). Pengurangan ini menyisihkan daya dasar Raspberry Pi 5 sehingga yang dibandingkan adalah daya tambahan akibat inferensi." dan `$$P_{aktif} = P_{inferensi} - P_{idle} \tag{3.4}$$`
  - Menjadi: "Daya berbeban ($P_{loaded}$) adalah rata-rata daya selama inferensi berlangsung, dan daya dinamis adalah selisih daya berbeban terhadap rata-rata daya idle pada sesi yang sama, seperti pada Persamaan (3.4) (Jabbar et al., 2026). Daya dinamis dilaporkan sebagai pelengkap untuk menunjukkan daya tambahan akibat inferensi." dan `$$P_{dinamis} = P_{loaded} - P_{idle} \tag{3.4}$$`

- [x] **A8. Baris 185 sampai 189, Persamaan (3.5) dan keterangannya**
  - Sekarang: "Energi per inferensi dihitung dengan Persamaan (3.5)." lalu `$$E_{frame} = \frac{P_{aktif}\,T_{sesi}}{N_{frame}} \tag{3.5}$$` lalu "Dengan $T_{sesi}$ adalah durasi pengukuran dan $N_{frame}$ adalah jumlah frame yang diproses selama durasi tersebut. Karena frame diproses berurutan tanpa jeda, persamaan ini sama dengan daya aktif dikalikan rata-rata latensi per frame."
  - Menjadi: "Energi per inferensi dihitung dari daya berbeban dan latensi satu inferensi, seperti pada Persamaan (3.5) (Jabbar et al., 2026; Kong et al., 2026)." lalu `$$E_{inf} = P_{loaded}\,t_{inf} \tag{3.5}$$` lalu "Dengan $t_{inf}$ adalah latensi rata-rata satu inferensi dalam detik, sehingga $E_{inf}$ dalam joule. Nilai ini dilaporkan dalam milijoule dengan mengalikannya dengan 1000."

- [x] **A9. Baris 221 sampai 223, 3.7.6 dan Persamaan (3.11)**
  - Sekarang: "Untuk menilai keseimbangan akurasi dan efisiensi, mAP@0.5 dibagi dengan energi per inferensi seperti pada Persamaan (3.11)." dan `$$\text{mAP per Joule} = \frac{\text{mAP@0.5}}{E_{frame}} \tag{3.11}$$`
  - Menjadi: "Untuk menilai keseimbangan akurasi dan efisiensi, mAP@0.5 dibagi dengan energi per inferensi dalam joule seperti pada Persamaan (3.11), mengikuti definisi Jabbar et al. (2026)." dan `$$\text{mAP per Joule} = \frac{\text{mAP@0.5}}{E_{inf}} \tag{3.11}$$`

### B. GFLOPs bukan lagi pertanyaan penelitian

- [x] **B1. Baris 217, 3.7.5 kalimat terakhir**
  - Sekarang: "Kedua nilai ini adalah ukuran teoretis dan dipakai untuk dibandingkan dengan latensi hasil pengukuran, sehingga terlihat apakah selisih ukuran teoretis sejalan dengan selisih latensi."
  - Menjadi: "Kedua nilai ini adalah ukuran teoretis yang dilaporkan sebagai karakteristik model, dan dihitung dengan alat dan konvensi yang sama untuk kedua pendekatan `[ISI: alat penghitung GFLOPs]`."

### C. Presisi enhancer bisa tetap FP32

- [x] **C1. Baris 107, 3.5.3** (diputuskan 1 Desember 2026: cukup nyatakan model dikuantisasi INT8, tanpa menyebut FP32 untuk enhancer; presisi bisa diubah saat penelitian)
  - Sekarang: "Setelah dilatih, setiap model diekspor ke format ONNX dan dikuantisasi INT8 dengan metode post-training statis. Kalibrasi kuantisasi memakai subset data latih."
  - Menjadi: "Setelah dilatih, setiap model diekspor ke format ONNX dan dikuantisasi INT8 dengan metode post-training statis, dengan kalibrasi dari subset data latih."
  - Catatan: "setiap model" mencakup enhancer, padahal risiko kuantisasi enhancer belum diuji (lihat `doc/backup_plan/catatan-kuantisasi-ca-zero-dce.md`). Alternatif yang tidak mengunci enhancer tanpa menyebut FP32: "Setelah dilatih, setiap model diekspor ke format ONNX, dan detektor pada kedua pendekatan dikuantisasi INT8 dengan metode post-training statis, dengan kalibrasi dari subset data latih."

- [x] **C2. Baris 123, 3.6.1 Penetapan parameter**: dibatalkan. Kalimat 3.6.1 tidak diubah.

- [x] **C3. Bab 1, batasan 1.3 nomor 6**
  - Sekarang: "Kondisi pengujian disamakan untuk semua konfigurasi, yaitu data, runtime inferensi, resolusi masukan, dan protokol pengukuran. Presisi numerik ditetapkan pada pengujian awal dan dilaporkan untuk setiap konfigurasi."
  - Masalah: bertentangan dengan C1 yang sudah menetapkan INT8.
  - Usulan: "Kondisi pengujian disamakan untuk semua konfigurasi, yaitu data, runtime inferensi, resolusi masukan, protokol pengukuran, dan presisi INT8."

### D. Lainnya (belum ada usulan kalimat)

- [x] 3.5.1: paragraf INA219 dimasukkan tanpa persamaan shunt dan tanpa varian (8 Desember 2026). Gambar skema masih perlu dibuat. Semula: masukkan paragraf INA219, persamaan shunt, dan Gambar skema dari `doc/archive/simpanan-bab3-rancangan-sistem.md`, plus entri Texas Instruments (2015) di daftar pustaka.
- [x] 3.5.3: alasan YOLO11n dicek, klaim kecepatan kini dari FPS terukur Zheng (8 Desember 2026).
- [x] Everingham dan Padilla tidak dipakai lagi: Tabel 3.7 baris 6 kini mengacu Zheng et al. (2026) dan Jabbar et al. (2026) (8 Desember 2026).
- [x] Placeholder [n], [t detik], [Hz], [nilai awal] dihapus (8 Desember 2026). Sisanya: nomor tabel dan `[ISI: alat penghitung GFLOPs]`, lihat bagian "Sisa penyesuaian sebelum ujian" di atas.

## Selesai

- [x] Stress test topik dan fokus skripsi (30 November 2026), hasil di `doc/stress-test-formulasi-masalah.md`.
- [x] Review sitasi Bab 1 dan Bab 2, sembilan poin diterapkan (30 November 2026), catatan di `doc/review-sitasi-bab1-bab2.md`.
- [x] Perbaikan 2.2.6 dan restrukturisasi 2.2.7 (mAP per Joule masuk ke pengukuran daya, 2.2.8 tidak masuk proposal) (29 November 2026).
- [x] Format markdown Bab 1, Bab 2, Bab 3, dan daftar pustaka APA 7.
