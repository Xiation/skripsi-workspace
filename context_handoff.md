# Konteks Handoff: Proposal Skripsi Abyan

Dibuat 8 Desember 2026 untuk sesi Claude baru yang tidak punya riwayat percakapan. Baca file ini dulu, lalu `.claude/todo.md`, `doc/catatan-pertimbangan.md`, dan `BALES_SONNET.md`.

## 0. Mulai dari sini

`BALES_SONNET.md` **sudah dijawab** pada 8 Desember 2026 di sesi lama. Poin 1 sampai 8 di file itu (batasan, 1.6, placeholder ditunda, video vs real-time) sudah dicatat sebelumnya. Dua pertanyaan baru dijawab, **keputusannya belum diambil Abyan**. Pekerjaan pertama: tanyakan keputusan berikut.

### 0a. Dataset outdoor (menunggu keputusan)

Rencana Abyan: kelas car, motorcycle, people; latih dengan BDD100K ditambah 400 sampai 500 data rekaman sendiri, atau latih BDD100K dan uji video sendiri.

Jawaban yang sudah diberikan:
- Opsi "latih BDD100K, uji video sendiri": kamera **tetap dipakai** untuk merekam video uji, hanya tidak tersambung ke Pi saat pengukuran.
- 400 sampai 500 frame sendiri lebih bernilai sebagai **data uji** daripada ditambahkan ke data latih. Data uji wajib dianotasi, kalau tidak mAP tidak bisa dihitung.
- Saran susunan: latih pada subset malam BDD100K (3 kelas); mAP dilaporkan pada validasi malam BDD100K (utama) dan rekaman sendiri (tambahan); efisiensi cukup diukur pada satu set frame.
- Pertimbangan: kelas motor jarang di BDD100K (distribusi ekor panjang) padahal dominan di Indonesia; beda domain (dashcam Amerika vs Indonesia, siang vs malam berbeda signifikan menurut paper BDD100K); biaya latih dari nol dua detektor di RTX 3050 6 GB atau Colab; lisensi BDD100K perlu dicek di doc.bdd100k.com/license.html (sumber bertentangan: BSD-3 vs hanya riset/non-komersial); privasi wajah dan pelat; keselamatan merekam malam; detektor pipeline dilatih pada salinan citra hasil enhancer (butuh ruang simpan).
- Alternatif lebih ringan: **ExDark** (7.363 citra, 12 kelas termasuk car, motorbike, people; dipakai Zheng), tetapi bukan sudut pandang jalan sepenuhnya.
- Langkah penentu yang disarankan: unduh label BDD100K, hitung citra dan instance **malam** untuk car, motor, person, baru putuskan.

Fakta dari paper BDD100K (arXiv 1805.04687): 100 ribu video dibagi 70K/10K/20K, satu frame teranotasi per video untuk deteksi, 10 kategori, siang dan malam kira-kira seimbang, kesenjangan domain siang vs malam signifikan.

### 0b. Placeholder Bab 3 (SUDAH diterapkan, lihat 0e)

Saran teman Abyan (jelaskan tahapan penetapan, bukan angka) **disetujui**, asal tiap parameter punya kriteria penetapan. Usulan awal untuk 3.6.1 (versi final yang berlaku ada di Bab 3):

> Dari pengujian awal ditetapkan parameter pengukuran berikut. Jumlah frame pemanasan ditentukan dari titik saat latensi per frame tidak lagi menunjukkan tren turun. Durasi pencatatan daya idle ditetapkan sampai rata-rata daya idle stabil. Jeda pendinginan antar-ulangan ditentukan dari waktu yang dibutuhkan suhu CPU untuk kembali mendekati suhu awal sesi. Laju cuplik pencatat dipilih agar setiap sesi memperoleh cukup sampel daya tanpa menambah beban CPU yang berarti. Jumlah thread ditetapkan sama untuk kedua pendekatan, dan jumlah ulangan ditentukan dari variasi latensi antar-ulangan sehingga cukup untuk membedakan kedua pendekatan.

Placeholder [n], [t detik], [Hz], [nilai awal] di 3.4, 3.6.1, 3.6.2, 3.5.3, dan 3.7.7 sudah dihapus (lihat 0e).

### 0c. Update 8 Desember 2026 (sore): strategi sempro menggantikan keputusan outdoor

Keputusan outdoor di tabel bagian 4 **sudah tidak berlaku**. Strategi baru dicatat di `doc/catatan-pertimbangan.md` (bagian C): narasi dibiarkan (motivasi jalan malam, uji indoor), kesenjangan dijawab di sidang, dan jika penguji meminta outdoor, narasi atau dataset diganti. Teks Bab 1 dan 3 **tetap indoor**, tidak perlu diubah. Kelas **dikunci sementara: bottle, chair, cup, people** (dibawa ke sidang, bisa berubah). **Sumber data diputuskan:** ExDark untuk latih dan kalibrasi (empat kelas, 2.542 citra dengan aturan "pilihan tengah"), rekaman indoor sendiri untuk validasi dan uji. Detail dan angka di `doc/catatan-pertimbangan.md`. `doc/perubahan-dataset-exdark-dan-rekaman.md` **sudah** diperbarui ke empat kelas dan dihumanize (sudah diterapkan ke bab, lihat 0d). Naskah 3.5.2 sengaja umum (tanpa aturan pilihan tengah). Pemilihan checkpoint (3.6.3) dan batasan data kecil **tidak** dimasukkan ke naskah, hanya dicatat di `doc/catatan-pertimbangan.md`. Kelas topi/botol/wadah plastik/sepatu di Bab 3 (bahan Tabel [z] baris 1 dan 3.5.2 anotasi) sudah diganti menjadi botol, kursi, cangkir, dan orang (lihat 0d). Placeholder dan 0a (BDD100K) tidak lagi mendesak.

### 0d. Status menjelang ujian (8 Desember 2026, malam)

Abyan **membawa naskah ke ujian proposal apa adanya**. Perubahan dataset Bab 3 (B3-1 sampai B3-8) sudah diterapkan. **B1-1 (batasan 4 Bab 1) sengaja ditunda** sampai setelah ujian, sehingga Bab 1 dan Bab 3 sekarang sedikit tidak sinkron soal data latih. Daftar penundaan ada di `.claude/todo.md` bagian pertama. Jangan menerapkan B1-1 atau menyunting catatan pribadi di naskah sebelum Abyan meminta.

### 0e. Analisis sistem dan placeholder Bab 3 (8 Desember 2026, malam)

Diterapkan ke Bab 3 lewat `doc/perubahan-analisis-sistem-dan-placeholder.md` (semua butir B3.4-1 sampai B3.4-8 dan B3.P-1 sampai B3.P-4 dicentang; cadangan naskah sebelumnya ada di scratchpad sesi lama, mungkin sudah hilang). Keputusan Abyan:
- **Tabel Kebutuhan Sistem di 3.4 dihapus** supaya penelitian tidak terikat kebutuhan yang harus dibuktikan terpenuhi. 3.4 sekarang: pembuka, paragraf fungsi sistem, tiga bagian sistem, dan permasalahan utama yang berakhir dengan "kondisi pengukuran dikendalikan dan dipantau ... Penyimpangan yang terjadi dicatat dan dilaporkan".
- Semua rujukan ke tabel itu ("kriteria sesi sah", "syarat validitas", "kebutuhan nomor 5 sampai 9") dihapus. Kolom tabel 3.6.2 "Kriteria sesi sah" menjadi **"Kondisi yang dijaga"**.
- **Placeholder angka dihapus**, kalimat dibuat umum, tetapi cara menetapkannya tetap tertulis di 3.6.1 "Penetapan parameter". Acuan lisan jika ditanya "berapa": Kong et al. (100 inferensi, 10 pertama dibuang), Jabbar et al. (1.000 iterasi setelah 50 pemanasan, daya dicuplik tiap 100 ms), Hoefler & Belli (2015); nilai akhir dari pengujian awal.
- **"Lux Sensor" dan "lux meter" menjadi "instrumen ukur lux"** (alat hanya mencatat kondisi cahaya saat perekaman).
- Kalimat warm-up di 3.6.2: "cenderung lebih lambat" menjadi **"dapat lebih lambat"**, karena penyebab di Pi CPU-only belum terbukti (Jabbar dan Kong memakai Jetson dan SoC Rockchip). Besarnya efek warm-up dicek dari log 50 sampai 100 frame pertama di pengujian awal. Alasan CPU-side yang mungkin: alokasi buffer dan thread pool ONNX Runtime pada `Run()` pertama, kenaikan frekuensi CPU (cek governor), cache dingin.
- "Tabel [XX]" di kalimat penutup pembuka 3.6.2 merujuk ke tabel "Rancangan pengujian kinerja" tepat di bawahnya.
- Yang **tidak** diubah: catatan pribadi lain di naskah (judul kolom "Keluaran (pertimbangin ...)", judul 3.7.7, batasan 5 Bab 1), nomor Tabel/Gambar [XX], dan `[ISI: alat penghitung GFLOPs]` di 3.7.5.

## 1. Penelitian

- **Penulis:** Abyan, S1 Elektronika dan Instrumentasi, FMIPA UGM. Pembimbing: "Mas Lukman". Tahap: proposal (menuju sidang/seminar proposal).
- **Topik:** perbandingan dua pendekatan deteksi objek *low-light* pada Raspberry Pi 5 (CPU, tanpa akselerator):
  - pipeline dua tahap: CA-Zero-DCE++ lalu YOLO11n,
  - model terintegrasi: TinyDark-YOLO (berbasis YOLO11n: AGE, AIFI, LEHead).
- **Yang diukur:** latensi (end-to-end dan per tahap), daya (INA219), energi per inferensi, CPU, memori, suhu, mAP@0.5, mAP per Joule. GFLOPs dan parameter hanya dilaporkan sebagai karakteristik model.

## 2. File

| Path | Isi |
|---|---|
| `doc/main/bab1-latar-belakang.md` | Bab 1 (1.1 sampai 1.7) |
| `doc/main/bab2-tinjauan-pustaka.md` | Bab 2: 2.1 (dengan Tabel 2.1), 2.2.1 sampai 2.2.6 |
| `doc/main/bab3-metodologi-penelitian.md` | Bab 3 (3.1 sampai 3.7.7) |
| `doc/main/daftar-pustaka-masuk-document-saat-ini.md` | Daftar pustaka APA 7 (bagian utama dan "Tambahan") |
| `doc/stress-test-formulasi-masalah.md` | Hasil stress test rumusan masalah |
| `doc/review-sitasi-bab1-bab2.md` | Sembilan poin review sitasi (sudah diterapkan) |
| `doc/catatan-pertimbangan.md` | Hal yang masih dipertimbangkan, belum masuk naskah |
| `doc/catatan-kuantisasi-ca-zero-dce.md` | Risiko kuantisasi INT8 pada enhancer |
| `doc/perubahan-dataset-exdark-dan-rekaman.md` | Review perubahan dataset (B1-1 sampai B1-4, B3-1 sampai B3-12); B3-1 sampai B3-8 diterapkan, B1-1 ditunda |
| `doc/perubahan-analisis-sistem-dan-placeholder.md` | Review 3.4 dan placeholder (B3.4-1 sampai B3.4-8, B3.P-1 sampai B3.P-4); semua diterapkan |
| `.claude/todo.md` | Todo dan riwayat keputusan |
| `doc/archive/` | Draf lama, `PROPOSAL SKRIPSI_ABYAN.docx`, `simpanan-bab3-rancangan-sistem.md`, handoff lama |
| `../LLE OBJECT DETECTION/` | PDF paper (`DAFPUS/`, `from scopus/`) dan `Source Code Model/TinyDarkYOLO/` |
| `src/hitung_exdark_empat_kelas.py` | Penghitung citra ExDark untuk botol, kursi, cangkir, orang (`--anno`, `--daftar`, `--simpan`); hasil: pilihan tengah 2.542 citra |

Markdown di `doc/main/` adalah salinan kerja. Abyan menyalin sendiri ke dokumen proposal (Word). Workspace akan dijadikan repo GitHub (per 8 Desember belum berupa repo git).

## 3. Cara kerja dengan Abyan

- Bahasa Indonesia santai, sering lewat *voice note* (typo wajar). Sering minta jawaban cepat.
- **Tunjukkan kalimat sekarang dan usulannya dulu. Terapkan hanya setelah ia setuju.** Kadang ia minta dicatat di todo dulu.
- Ia menyunting file sendiri, jadi baca ulang sebelum mengubah.
- Verifikasi klaim dan angka ke PDF. Tandai yang belum terverifikasi. Tabel atau teks buatan model lain sudah dua kali memuat judul dan angka karangan.
- Jika ia memilih opsi yang berbeda dari saran, sampaikan risikonya sekali, lalu ikuti.
- Hook/plugin "caveman mode" aktif di sesinya (gaya jawaban ringkas). Dokumen dan naskah tetap ditulis normal.

### Gaya tulisan naskah
- Definisi: "X adalah ..., yaitu ...".
- Sitasi di akhir kalimat. Kalimat tidak dibuka nama penulis.
- "jika", bukan "bila" atau "apabila". Tanpa "yang mana". "di mana" hanya untuk legenda persamaan.
- Tanpa em dash. Istilah asing dimiringkan.
- Bab 2 tanpa rujukan nomor subbab. Landasan teori berisi teori dan rumus bersumber, keputusan desain masuk Bab 3.
- Rumusan masalah di prodinya berbentuk **pernyataan argumentatif**, bukan pertanyaan.
- Tidak mau kalimat atau narasi yang memancing pertanyaan penguji untuk hal yang tidak ia angkat.
- Daftar pustaka APA 7.

## 4. Keputusan yang berlaku

| Hal | Keputusan |
|---|---|
| Rumusan 1.2 | Sudah direvisi: menyebut Zheng (perbandingan hanya akurasi dan GFLOPs di GPU desktop) dan Megalingam (satu pipeline di Pi 5). "Masing-masing diwakili oleh satu model" |
| Kategori vs model | Rumusan tetap menyebut kategori, supaya model bisa diganti di tengah penelitian |
| GFLOPs | **Bukan** pertanyaan penelitian. Hanya motivasi di 1.1 dan karakteristik model |
| Acuan YOLO11n polos | Tidak ditambahkan |
| Presisi | INT8 statis untuk semua model di proposal (3.5.3 dan batasan 1.3 nomor 6). Bisa berubah saat penelitian |
| Energi | $E_{inf} = P_{loaded} \times t_{inf}$ (Jabbar, Kong). mAP per Joule = mAP@0.5 / E dalam **joule**. Daya dinamis = $P_{loaded} - P_{idle}$ hanya pelengkap |
| Istilah daya | "daya idle", **"daya inferensi"** (*loaded power*, daya total seluruh Pi), "daya dinamis". Jangan pakai "daya aktif" atau "daya berbeban" |
| Istilah energi | "energi per inferensi" |
| Penggunaan CPU | Total seluruh inti (0 sampai 100%) |
| Data uji | **Video rekaman** (bukan real-time) untuk proposal. Real-time dicatat sebagai pertimbangan |
| Lokasi data | **Outdoor** (diputuskan 8 Desember). Teks Bab 1 dan 3 **belum** diubah |
| Kalimat jembatan indoor | Ditolak |
| Subbab optimasi (ONNX, INT8) | Ditulis, tetapi tidak dimasukkan ke dokumen proposal |
| Bab 2 dasar pengukuran kinerja | Tidak dimasukkan |
| 1.6 Bab 1 | **Jangan dihapus dan jangan disunting** di markdown. Akan dihapus dari dokumen saat submit |
| Pareto | Diparkir. Dengan dua model tidak bermakna |
| Gambar TinyDark-YOLO | Dipakai apa adanya dengan sumber (lisensi CC BY-NC-ND 4.0) |
| Gambar DWConv | Dari Cui et al. (2024), CC BY 4.0 |
| Everingham, Padilla | Tidak dipakai. Tabel 3.7 mengacu Zheng dan Jabbar |

## 5. Progres

**Selesai**
- Bab 1, 2, 3 berformat markdown rapi. Daftar pustaka APA 7 dengan DOI.
- Bab 2: 2.2 diverifikasi ke sumber (YOLO11, TinyDark-YOLO, kompleksitas, daya), Tabel 2.1 baru (9 penelitian), perbandingan Zheng masuk ke 2.1.
- Bab 1: review sitasi, typo, rumusan 1.2, tambahan paragraf akhir 1.1, tujuan 1.4, batasan 6.
- Bab 3: energi dan daya disinkronkan dengan Bab 2, GFLOPs 3.7.5, paragraf INA219 di 3.5.1, alasan YOLO11n di 3.5.3 (klaim kecepatan dari FPS terukur).
- Stress test formulasi masalah.

**Belum**

1. Ambil keputusan dataset outdoor dan kalimat placeholder (lihat bagian 0).
2. Terapkan perubahan outdoor (belum disetujui kalimatnya). Terdampak per 8 Desember (nomor baris bisa bergeser):
   - Bab 1: batasan 4 (baris 28, "di dalam ruangan tertutup"), tujuan (baris 34, "di dalam ruangan berpencahayaan terkontrol").
   - Bab 3: baris 23 dan 24 (kamera, BH1750), 41 dan 42 (bahan), 44 (lux meter, "dapat dikendalikan dan diulang"), 57 (tahapan), 86 (analisis sistem), 106 dan 108 (rancangan data, kelas topi/botol/wadah/sepatu).
   - "Suhu ruangan" di 3.6.2 tetap, karena Pi diukur di dalam ruangan.
   - Cek juga "dataset kecil empat kelas" di catatan batasan.
3. Placeholder Bab 3: [x], [z], [XX], [n], [t detik], [Hz], [nilai awal], dan `[ISI: alat penghitung GFLOPs]` di 3.7.5. Abyan juga ingin merevisi arah kalimat Bab 3.
4. Gambar skema pengukuran daya untuk 3.5.1.
5. Keterangan "Gambar 2.x" di Bab 2 (enam tempat).
6. Catatan pribadi yang masih menempel di naskah: batasan 5 "(kayaknya ini ga perlu)", kutipan di 1.6, tabel 3.6.2 "(pertimbangin perlu dimasukin atau ga ini)", 3.5.3 "(perlu diperiksa lagi via literatur)", judul 3.7.7 "(ga perlu detail)".
7. Calon batasan (masih dipertimbangkan): satu model per pendekatan, sensitivitas AIFI terhadap INT8, latih dari nol pada dataset kecil.
8. **Kelayakan:** cek apakah kode CA-Zero-DCE++ (Megalingam) dirilis. Jika tidak, harus diimplementasikan sendiri.
9. Daftar pustaka: gabungkan bagian utama dan "Tambahan" secara alfabetis di dokumen proposal. Texas Instruments (2015) sekarang disitir Bab 3. ONNX Runtime dan Jacob hanya perlu jika subbab optimasi dimasukkan.

**Hal kecil yang belum dirapikan**
- Tabel 2.1: baris Zheng tidak menyebut pembanding Zero-DCE + YOLO11n.
- Tabel 2.1: modul Zhuo (StarNet, C3k2-Star, LSDECD, MPDIoU, T = 30) belum terverifikasi (PDF tidak ada). Data Guo juga belum (PDF tidak ada).
- Gaya 2.2.4: pernah dinilai terlalu mampat, perbaikannya tidak diterapkan (Abyan: biarkan).
- Bab 2 mencampur titik dan koma desimal.
- `.claude/todo.md` memuat butir usang: "Pembuka 1.1 / testbed" (sudah diputuskan: outdoor, pembuka tetap), catatan "Simbol E_frame belum diubah" (sudah diubah), catatan "batasan 1.3 nomor 6 dipertahankan" (sudah diubah ke INT8), butir "analisis GFLOPs vs latensi" (usang), dan keputusan "daya berbeban" (diganti "daya inferensi").

## 6. Fakta terverifikasi (tidak perlu dicek ulang)

- **Zheng et al. (2026), TinyDark-YOLO** (ExDark 12 kelas, 7:1:2, dilatih dari nol, RTX 5060, 640×640, PyTorch; tidak menyebut FP32):
  - TinyDark 67,20% mAP@0.5, 5,8 GFLOPs, 3,10 juta, 415,0 FPS.
  - YOLO11n 64,81%, 6,3, 2,58 juta, 457,3 FPS.
  - YOLOv8n 65,94%, 8,1, 3,00 juta, 394,6 FPS.
  - Zero-DCE + YOLO11n 63,90%, 73,7, 3,28 juta (FPS pipeline tidak diukur).
- **Megalingam et al. (2026):** CA-Zero-DCE++ + YOLOv8n; hanya YOLOv8n yang disebut dikuantisasi; INT8 dinamis di Pi 5 119,7 ms, 8,354 FPS, 4,8 W, 56,6 °C, CPU 79,46%, RAM sekitar 400 MB; static 191 ms (Tabel 12); cara ukur daya dan energi per inferensi tidak dilaporkan; datanya jalan raya (BDD100K dan data India), bukan pengukuran lapangan.
- **Ren et al. (2023):** CFEDet416 1,93 GFLOPs, 14,49 FPS (Xavier NX); dengan DS-PyLENet 2,66 GFLOPs, 2,60 FPS.
- **Jabbar et al. (2026):** Jetson Nano, TensorRT; $P_{dynamic} = P_{loaded} - P_{idle}$ (idle 1,2 W); Energy/Inf = $P_{loaded}$ × latensi; mAP/Joule = mAP@0.5 / energi (J); FLOPs dihitung 2× MAC; lima detektor × tiga presisi.
- **Kong et al. (2026):** E = P × t, P dari USB power meter eksternal; latensi lebih berkorelasi dengan mAP daripada FLOPs; SoC Rockchip.
- **Ma et al. (2018):** FLOPs = multiply-add; kecepatan juga dipengaruhi biaya akses memori, paralelisme, platform.
- **ONNX Runtime (dokumentasi):** statis dianjurkan untuk CNN, dinamis untuk RNN dan transformer.
- **Li et al. (2022), Zero-DCE++:** 79 ribu menjadi 10 ribu parameter, 85 menjadi 0,115 GFLOPs (1200×900), masukan diperkecil 12×.
- **Wang et al. (2023):** EnlightenGAN menaikkan mAP 67,1 ke 67,5 (YOLOv5s) dan 71,5 ke 71,9 (DK_YOLOv5), Mine_Exdark.
- **Weng & Niu (2025):** pruning rasio 4: 15,0 ke 3,7 GFLOPs, 274 ke 359 FPS, mAP 74,3 ke 62,4, RTX 4090.
- **Wu et al. (2026):** Jetson AGX Orin, 30,4 FPS, mAP 48,1.
- **Texas Instruments (2015), INA219:** bus 0 sampai 26 V, ADC 12 bit, I2C; galat atas suhu varian A 1%, varian B 0,5% (varian tidak disebut di naskah).

## 7. Catatan teknis untuk sesi baru

- `pdftotext -layout` tersedia untuk membaca PDF. Nama beberapa file PDF mengandung baris baru.
- Situs Nature dan halaman CVF menolak akses otomatis. Jangan ditembus. Pakai PDF lokal, arXiv, atau Crossref (`api.crossref.org`).
- Skill yang pernah dipakai: `anthropic-skills:humanizer-indonesia` (skrip `metrik.py`), `academic-research-skills:academic-paper` (citation-check, plan).
- Folder scratchpad bisa terhapus sewaktu-waktu. Jangan menyimpan hal penting di sana.
- Memori proyek: `~/.claude/projects/-home-abyan-Documents-buat-skripsi-shibal-skripsi-research-workspace/memory/`.
