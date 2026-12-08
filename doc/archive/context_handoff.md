# Handoff Konteks: Skripsi Abyan (dibuat 18 Nov 2026, malam)

Dokumen ini untuk memulai sesi baru yang khusus mengerjakan skripsi. Baca seluruhnya sebelum menjawab apa pun. Bagian 1 paling penting: sebagian dokumen di Project "SKRIPSI ABY" sudah usang dan akan menyesatkan jika dipercaya begitu saja.

---

## 1. PERINGATAN: dokumen yang usang

| Dokumen | Tanggal | Masalah |
|---|---|---|
| `claude/status_progress_skripsi.md` (dan `Status&progress_skripsi`) | 8 Okt | Masih desain lama: Raspberry Pi 5 + **Hailo NPU**, tiga filosofi (preprocessing klasik, terintegrasi, dua tahap), MobileNet-SSD, Squeeze-EnGAN sebagai enhancer. **Sudah tidak berlaku.** |
| `claude/catatan_lisan_bimbingan.md` | 8-9 Okt | Naskah bimbingan 9 Okt untuk desain lama yang sama (Hailo, H1 sampai H4, empat kondisi A sampai D). **Tidak berlaku.** |
| `claude/lowlight_edge_deployment_strategy_comparison.md` | 8 Okt | Eksplorasi strategi untuk desain lama. Berguna hanya sebagai sejarah. |
| `claude/tabel_semua_paper_skripsi.md` | 8 Okt | Klasifikasi 24 paper. Masih berguna sebagai bahan, tetapi verdict "kandidat metode" mengikuti desain lama. |
| Bab 1 versi unggahan (`bab1_lengkap_11_sampai_17`, 8 Nov) | 8 Nov | Memuat hipotesis H1 sampai H5, dataset ExDark, dan "detektor baseline" sebagai acuan. Bab 3 terbaru **tidak** memakai hipotesis dan memakai rekaman sendiri. Kemungkinan Bab 1 belum sinkron. Versi Bab 1 terbaru kemungkinan ada di Claude Docs bernama "Bab 1": **cek dulu, jangan edit tanpa izin Abyan.** |

Yang berlaku adalah isi dokumen ini, ditambah file draf yang disebut di bagian 8.

Aturan keras: **jangan menyunting dokumen Project dan Claude Docs "Bab 1" tanpa persetujuan eksplisit Abyan.** Selalu tawarkan dulu.

---

## 2. Tentang Abyan dan cara bekerja dengannya

- Abyan Raditya Raka Pasha, mahasiswa tingkat akhir S1 Elektronika dan Instrumentasi, FMIPA UGM. Dosen pembimbing disebut "Mas Lukman". **Ujian proposal bulan November 2026** (tanggal pastinya belum kuketahui, tanyakan).
- Bahasa: Indonesia, santai ("wkwk", "coy", "bro"). Ia suka jawaban langsung dan tidak suka ditebak-tebak. Ia juga takut pada bagian ujian yang menanyakan teori metrik ("bagian K.O"), jadi bantu ia benar-benar paham, bukan sekadar menyalin.
- Ia memverifikasi klaim lewat NotebookLM dan membaca paper sendiri. Jika ia menunjuk kekeliruan ("mana E_0 nya cik"), itu benar-benar kekeliruan: periksa, akui, perbaiki.
- Pola kerja yang berjalan baik: ia menempel paragrafnya, aku mengkritik dan menawarkan versi, ia memilih, lalu aku menerapkan langsung ke file draf dan mengirim ulang file. **Diskusikan perubahan struktural dulu sebelum menerapkan.**
- Ia sering meminta dua hal sekaligus: koreksi isi dan penyesuaian gaya. Pisahkan keduanya di balasan.

---

## 3. Penelitian: desain TERKINI

**Judul kerja:** Analisis Kinerja Model Deteksi Objek Low-Light di Single Board Computer.

**Inti:** membandingkan dua pendekatan deteksi objek low-light pada Raspberry Pi 5 (16 GB), **CPU saja, tanpa akselerator**.
1. **Pipeline dua tahap:** CA-Zero-DCE++ (Zero-DCE++ dengan *channel attention*, Megalingam et al., 2026) lalu YOLO11n.
2. **Model terintegrasi:** TinyDark-YOLO (Zheng et al., 2026).

**Yang dibandingkan:** akurasi (mAP@0,5) dan efisiensi (latensi per tahap dan end-to-end, daya aktif, energi per frame, suhu, utilisasi CPU dan RAM, jumlah parameter dan GFLOPs, mAP per Joule).

**Keputusan teknis yang sudah diambil:**
- Runtime: ONNX Runtime pada CPU. Kuantisasi INT8 post-training statis (kalibrasi dari subset data latih). Presisi CA-Zero-DCE++ (INT8 atau lebih tinggi) ditentukan saat pengujian awal.
- Batch 1, resolusi masukan `[640×640]`, jumlah thread sama untuk kedua pendekatan.
- Kedua pendekatan **dilatih dari nol** (inisialisasi He normal, tanpa bobot awal), pada laptop, dengan kebijakan pelatihan yang sama. Kebijakan mengacu ke Zheng et al.: SGD, laju belajar 0,01, 200 epoch, batch 32 (ditetapkan di pengujian awal).
- Data: **rekaman sendiri** di ruangan indoor berpencahayaan rendah, kamera dikunci konfigurasinya, lux meter tiap sesi, frame diambil dengan interval `[N]`, dianotasi dan dibagi di Roboflow **berdasarkan adegan, bukan acak per frame**. Kelas `[daftar kelas]` (barang; kandidat lama: botol, kursi, cangkir, meja).
- Daya: INA219 dipasang seri di jalur +5 V antara catu daya dan Pi 5 (daya seluruh papan), diverifikasi dengan multimeter. Pendingin aktif dipasang. Kamera dilepas saat pengukuran.
- Desain pengukuran: frame uji dimuat ke memori dulu; baseline idle lalu daya aktif = daya inferensi dikurangi idle; warm-up; jeda pendinginan antar-ulangan; urutan pendekatan diselang-seling (A, B, A, B) antar-ulangan; status `vcgencmd get_throttled` diperiksa, sesi yang throttling dibuang dan diulang; latensi dilaporkan median, rentang antar-ulangan, dan p95.
- **Tanpa uji hipotesis statistik.** Selisih disajikan sebagai nilai absolut dan keterbatasannya dibahas di Bab 4.
- Tidak mengusulkan arsitektur baru. Klaim terbatas pada efisiensi di perangkat.
- Model pengganti jika TinyDark-YOLO gagal ekspor ONNX, kuantisasi, atau jalan di Pi 5: SCL-YOLOv11 (Zhuo et al., 2025; sekitar 1,6 juta parameter, 4,7 GFLOPs). Latensi atau akurasi rendah **bukan** alasan mengganti.
- "Ringan" dalam penelitian ini diartikan **empiris** (latensi dan energi per frame di perangkat), bukan parameter atau GFLOPs. GFLOPs diperlakukan sebagai ukuran teoretis yang diuji.

**Struktur Bab 3 terkini** (draf gabungan `bab3_lengkap_draf`, ditambah revisi bimbingan 6 Nov): 3.1 Deskripsi Sistem; 3.2 Alat dan Bahan; 3.3 Tahapan Penelitian; 3.4 Analisis Sistem; 3.5 Rancangan Sistem (3.5.1 perangkat keras, 3.5.2 data, 3.5.3 model [3.5.3.1 dua tahap, 3.5.3.2 terintegrasi, 3.5.3.3 perbandingan dan kebijakan pelatihan], 3.5.4 perangkat lunak); 3.6 Prosedur Pengujian (3.6.1 awal, 3.6.2 kinerja, 3.6.3 akurasi); 3.7 Parameter Evaluasi (3.7.1 latensi, 3.7.2 daya aktif dan energi per frame, 3.7.3 suhu dan sumber daya, 3.7.4 mAP@0,5, 3.7.5 ukuran model, 3.7.6 mAP per Joule, 3.7.7 penyajian hasil).

---

## 4. Status per bab (per 18 Nov)

| Bagian | Status |
|---|---|
| Bab 1 | Ada versi unggahan 8 Nov (belum tentu terkini, lihat bagian 1). Versi terkini kemungkinan di Claude Docs "Bab 1". Sinkronkan dengan keputusan terbaru. |
| 2.1 Penelitian Terdahulu | `bab2_21_penelitian_terdahulu_draf3`. Belum kutinjau ulang di sesi ini. |
| **2.2 Landasan Teori** | **`bab2_22_landasan_teori_draf3.md` (file kerja utama).** 2.2.1 sampai 2.2.3 sudah Abyan tulis ulang atau setujui dengan gayanya. 2.2.4 sampai 2.2.8 masih draf gaya Abyan buatanku, **belum ia parafrase**. |
| Bab 3 | Draf gabungan ada. Revisi bimbingan 6 Nov: 3.6.2 ditulis ulang sebagai rancangan evaluasi, **tiap parameter evaluasi di 3.7 diberi sitasi**. Ia sedang menahan (hold) Bab 3 untuk sementara. |
| Diagram blok sistem | **Belum diperbaiki**: panah miring harus dihapus, panah daya merah masih mengarah ke kotak data. Perlu digambar ulang di draw.io. |

**Struktur 2.2:** 2.2.1 citra low-light dan dua pendekatan; 2.2.2 Zero-DCE++ (2.2.2.1) dan CA-Zero-DCE++ (2.2.2.2); 2.2.3 YOLO11n; 2.2.4 TinyDark-YOLO; 2.2.5 Raspberry Pi 5, ONNX Runtime, INT8; 2.2.6 kompleksitas (parameter, GFLOPs, DWConv); 2.2.7 pengukuran daya INA219; 2.2.8 dasar pengukuran (latensi, IoU, mAP, mAP per Joule, ulangan). Di awal file ada "Peta gambar" (10 gambar). Gambar 2.4 (arsitektur CA-Zero-DCE++) akan **ditempel apa adanya dari Megalingam et al. (2026)**, sudah memuat alur modul CA.

---

## 5. Aturan gaya penulisan Abyan (WAJIB diikuti)

1. **Definisi:** "X adalah ..., yaitu/sehingga/dengan cara ...". Kata "yang artinya" **sudah dibuang** karena terasa janggal. "merupakan" boleh, tetapi "adalah" lebih dominan di drafnya.
2. **Sitasi: argumen dulu, sitasi di akhir** dalam bentuk (Penulis, tahun). **Jangan membuka kalimat dengan nama penulis** ("Megalingam et al. (2026) menunjukkan ..." dilarang). Pengecualian: keterangan gambar ("Diadaptasi dari ...", "Sumber: ...").
3. Format sitasi: "&" di dalam kurung, "dan" di kalimat berjalan, "et al." untuk tiga penulis atau lebih, "(n.d.)" untuk sumber tanpa tahun. Dua sitasi dipisah titik koma.
4. **Persamaan:** pengantar "dapat dirumuskan sebagai berikut:", lalu rumus bernomor, lalu daftar "di mana:" berisi simbol. "di mana" ditulis terpisah.
5. Pola penjelasan: definisi, lalu cara kerja ("mula-mula ... kemudian ..."), lalu sitasi.
6. Hindari pola tulisan-AI: triplet berderet, "bukan X, melainkan Y" di ujung kalimat, kalimat penutup berbentuk punchline, pembuka "Perhatikan bahwa", personifikasi benda mati, kalimat penanda arah tanpa isi. **Nol em dash** di badan prosa. Konjungsi syarat: "jika".
7. Istilah asing dimiringkan dan diberi padanan pada kemunculan pertama. Hindari singkatan "MAC" (bentrok antara *multiply-accumulate* dan *Memory Access Cost*).
8. **Jangan** menulis "kode atau bobot tersedia" dan **jangan** menyebut overhead logger. Itu permintaan eksplisit Abyan.
9. Klaim yang belum kuperiksa ke sumber ditandai `[VERIFIKASI: ...]`, kebutuhan sumber `[SITASI: ...]`, data kosong `[ISI]`. Jangan menghapus penanda itu sebelum Abyan memeriksanya.
10. Jangan mengarang angka, nama penulis, atau detail pendukung supaya terdengar kredibel.

---

## 6. Fakta kunci dan status verifikasinya

**Terverifikasi (metadata kucocokkan ke halaman penerbit, atau Abyan baca dari paper):**
- Guo et al. (2020), Zero-DCE, CVPR, hal. 1780-1789; arXiv 2001.06826.
- **Li, Guo & Loy (2022)**, Zero-DCE++, *IEEE TPAMI* 44(8), 4225-4238; arXiv 2103.00860. **Tahun 2022, bukan 2021.** Teks Abyan masih menulis 2021 di beberapa tempat (Bab 2 dan Bab 3): tawarkan cari-ganti.
- Woo et al. (2018) CBAM, ECCV, hal. 3-19; Vaswani et al. (2017); Hoefler & Belli (2015, SC'15, artikel 73).
- Zero-DCE: kurva E_n = E_(n-1) + α_n·E_(n-1)·(1 − E_(n-1)), E_0 = citra masukan, α ∈ [−1, 1], N = 8, DCE-Net 7 lapisan konv 3×3, sekitar 79 ribu parameter, sekitar 85 GFLOPs pada 1200×900.
- Zero-DCE++: DWConv, downsample faktor 12 (*default*), satu peta 3 kanal dipakai ulang di semua iterasi, sekitar 10 ribu parameter, **0,115 GFLOPs pada 1200×900** (angka ini dari paper, **bukan** 0,05 pada 640×640). Empat fungsi rugi: L_spa, L_exp (wilayah 16×16, E = 0,6), L_col (W_col = 0,5), L_tvA (W_tvA = 20).
- CA-Zero-DCE++ (Megalingam et al., 2026, *Transp. Res. Interdiscip. Perspect.* 37, 102001; **Abyan verifikasi ke paper via NotebookLM**): CA setelah ReLU di enam lapisan konv pertama, lapisan ketujuh ber-Tanh tanpa CA; GAP + GMP, shared MLP dua lapis, jumlah, sigmoid, perkalian elemen; iterasi 8 menjadi 4 (MSE teoretis 0,2653 vs 0,3234 pada *conceptual error model*); E dari 0,6 menjadi 0,5; W_tvA dari 20 menjadi 300 (dicoba 200 sampai 400); secara analitis variansi peta lebih kecil.
- Khanam & Hussain (2024), arXiv 2410.17725: C3k2, SPPF, C2PSA (perhatian spasial) pada backbone; neck memakai C3k2. **Hanya kubaca lewat ringkasan alat fetch**, belum dibaca penuh. Paper itu menyebut skor *objectness* pada head, yang bertentangan dengan head anchor-free YOLO11, jadi **jangan** dipakai untuk sitasi head.

**Belum terverifikasi (jangan dikutip sebagai fakta):**
- Detail TinyDark-YOLO (Zheng, Chen & Zhang 2026, *Sci Rep* 16, 25712): AGE (γ ∈ [0,01; 0,99], bentuk I^γ), AIFI, LEHead (dua group-conv per skala), mAP@0,5 67,20 vs **64,81 (model pembanding belum diketahui)**, 3,10 juta parameter, 5,8 GFLOPs, 415 FPS di GPU RTX 5060 FP32 (hanya GPU, tidak ada data CPU/edge). Sumbernya file verifikasi Abyan dan Bab 3, belum dicek ke paper.
- **Angka YOLO11n tidak konsisten:** 2.2.3 memuat 2.616.248 parameter dan 6,5 GFLOPs (dokumentasi Ultralytics, model terfusi, 80 kelas COCO), Bab 3 memuat 2,58 juta dan 6,3. Putuskan satu sumber. (6,3 kebetulan sama dengan Tabel VII-VIII Jegham et al.)
- Daya Pi 5: 2,7 W idle dan sekitar 7 W saat beban penuh dari Tom's Hardware (sumber sekunder; ganti dengan dokumentasi resmi atau ukuran sendiri); Megalingam melaporkan sekitar 4,8 W (cakupan belum dicek). Waktu 119,7 ms Megalingam: cakupannya (termasuk enhancer atau tidak) belum jelas.
- INA219: galat 0,5% varian INA219B hanya dari halaman depan datasheet SBOS448G.
- Sambungan lompat simetris pada DCE-Net: Gambar 2.4 (dari Megalingam) tidak menggambarkannya; kalimat di 2.2.2.1 masih menyitir Megalingam untuk itu. Cek teks paper.
- Lisensi gambar Megalingam (untuk ditempel apa adanya).
- Pernyataan di paragraf 3.6.2 Abyan yang menyitir Jabbar, Kong, dan Megalingam (warm-up, pendinginan): sumber langkahnya belum kubuktikan. Pendinginan, idle, warm-up adalah **keputusan desain**, bukan klaim dari paper. Hoefler & Belli hanya mendukung pengulangan selang-seling.

---

## 7. Daftar kerja terbuka (urut prioritas yang kusarankan)

**A. Isi tulisan**
1. Abyan memparafrase 2.2.4 sampai 2.2.8 (draf buatanku) ke gayanya; aku mengoreksi isi dan gaya, lalu menerapkan ke draf berikutnya.
2. Putuskan sumber angka YOLO11n dan samakan Bab 2.2 dan Bab 3.5.3.1.
3. Ganti "Li et al., 2021" menjadi 2022 di Bab 2 dan Bab 3 (dengan persetujuan).
4. Paragraf IoU di 2.2.8 sekarang mengulang 2.2.3: pendekkan jadi satu kalimat rujukan.
5. Persamaan (2.10) sampai (2.12) menduplikasi (3.3)/(3.5) di Bab 3: putuskan biarkan atau ubah Bab 3 merujuk ke Bab 2. Tumpang tindih 3.5.3 dengan 2.2: pangkas hanya jika Abyan setuju.
6. Tiga sitasi opsional untuk 2.2.3 (FPN: Lin et al., 2017; PAN: Liu et al., 2018; DFL: Li et al., 2020 Generalized Focal Loss), belum ada di daftar pustaka.
7. Verifikasi ke paper: AGE/AIFI/LEHead dan baseline 64,81; hal-hal di bagian 6.
8. Sinkronkan Bab 1 (hipotesis, ExDark, baseline) dengan Bab 3 terkini.
9. Terapkan revisi bimbingan 6 Nov: 3.6.2 sebagai rancangan evaluasi; tiap parameter di 3.7 bersitasi.

**B. Placeholder Bab 3 yang masih kosong:** `[n]` ulangan, `[t detik]` idle, `[nilai awal]` suhu pendinginan, jumlah dan nilai thread, `[N frame]`, `[daftar kelas]`, resolusi masukan, arus minimal catu daya, pustaka penghitung mAP dan interpolasi AP, nomor tabel dan gambar (`[XX]`), arti "target" di 3.6.2.

**C. Daftar pustaka:** entri `[ISI]` yang belum ada datanya: Bakshi & Aggarwal (2024), Loh & Chan (2019, ExDark), Ren et al. (2023), Wang et al. (2023), Weng & Niu (2025), Wu et al. (2026). Banyak entri lain bertanda `[VERIFIKASI]`. File: `dafpus_bab2_sementara.md`.

**D. Gambar:** Gambar 2.2, 2.7, 2.9, 2.10 bisa kubuatkan; 2.3, 2.5, 2.6 butuh gambar sumber dari Abyan (YOLO11n, TinyDark-YOLO, DCE-Net Zero-DCE++). Diagram blok sistem dan alur dua pendekatan digambar ulang di draw.io tanpa panah miring.

**E. Tanyakan ke Mas Lukman (tidak bisa kuputuskan):** apakah boleh bobot awal (*pretrained*) atau harus dari nol, pedoman umur referensi (prodi: "Panduan Penulisan Tugas Akhir", dcse.fmipa.ugm.ac.id; ingatan Abyan: kajian metodologi sekitar 5 tahun terakhir, metodologi pengukuran boleh lebih lama, **belum diverifikasi**), apakah idle diukur per ulangan, dan tiga pertanyaan lain di `latihan_pertanyaan_metrik.md`.

---

## 8. Berkas dan di mana adanya

Berkas yang kubuat ada di ruang kerja sesi lama dan **tidak otomatis ada di sesi baru**. **Lampirkan lagi** berkas berikut saat memulai (kukirim sebagai kartu file di percakapan ini):

- `bab2_22_landasan_teori_draf3.md` (utama)
- `dafpus_bab2_sementara.md`
- `bab3_revisi_bimbingan_6nov.md` (revisi 3.6.2 dan 3.7)
- `latihan_pertanyaan_metrik.md` (38 soal latihan metrik untuk persiapan ujian)

Berkas unggahan Abyan (Bab 1, 2.1, Bab 3 gabungan, diagram) ia pegang sendiri. Mintalah ia melampirkan versi terbaru yang relevan. Project "SKRIPSI ABY" berisi enam dokumen (lihat bagian 1) dan sumber GitHub `imbad0202/academic-research-skills` (kerangka penulisan akademik).

---

## 9. Kesalahan yang sudah pernah terjadi (jangan diulang)

- **Paper "Rasim et al." (Zero-DCE + YOLOv7) kemungkinan fabrikasi.** Jangan dikutip. Angka mAP-nya sama persis dengan skripsi S1 UPI (Farhan Nurzaman, 2023), detail lain dikarang.
- Ringkasan otomatis (NotebookLM dan alat fetch) bisa **melebih-lebihkan**: contoh "terbukti meminimalkan MSE", gaya CBAM yang diatribusikan ke Megalingam, trade-off komputasi dengan logika parameter yang salah. Jadikan ringkasan sebagai petunjuk, bukan bukti.
- GFLOPs vs FPS: 0,05 GFLOPs di 640×640 yang pernah kuatribusikan ke Li et al. adalah perkiraanku sendiri. Angka paper 0,115 pada 1200×900.
- Memindah Tanh/7 lapisan dari Zero-DCE++ ke Zero-DCE: paper Zero-DCE++ tidak menyebutnya.
- Persamaan (2.1) pernah tanpa E_0.
- Tautan arXiv yang sama terkirim dua kali (2103.00860 itu Zero-DCE++; Zero-DCE asli 2001.06826).
- Alat web sering diblokir allowlist (arXiv abs, MDPI, halaman Ultralytics, dokumentasi Raspberry Pi). Laporkan jika gagal, jangan mengakali dengan cara lain.

---

## 10. Pesan pembuka yang disarankan untuk sesi baru

> Baca dokumen handoff ini dan `bab2_22_landasan_teori_draf3.md`. Fokus sesi: [isi: misalnya "lanjut parafrase 2.2.4 sampai 2.2.8"]. Ikuti aturan gaya di bagian 5. Jangan menyunting dokumen Project tanpa izin. Mulai dengan merangkum pemahamanmu tentang desain penelitian dan status terkini dalam lima kalimat, supaya aku bisa memastikan kamu tidak memakai desain lama.
