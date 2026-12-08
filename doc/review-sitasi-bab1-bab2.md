# Review Sitasi Bab 1 dan Bab 2

Dibuat 30 November 2026. Berkas yang dicek: `doc/main/bab1-latar-belakang.md`, `doc/main/bab2-tinjauan-pustaka.md`, dan `doc/main/daftar-pustaka-masuk-document-saat-ini.md`.

Belum ada yang diterapkan. Centang kotak setelah dicek, lalu tulis keputusan di baris **Keputusan**.

## Ringkasan

| No | Masalah | Lokasi | Perlu konfirmasi |
|---|---|---|---|
| 1 | "Li et al., 2026" seharusnya Jia et al., 2026 | Bab 1 (1.1), Bab 2 (2.1) | Ya, jika yang dimaksud bukan LL-YOLO |
| 2 | Tahun Wu: 2025 menjadi 2026 | Bab 1 (1.1), Bab 2 (2.1, Tabel 2.1) | Tidak |
| 3 | Hummel (1977) belum ada di daftar pustaka | Bab 1 (1.1) | Ya, tambah entri atau hapus sitasi |
| 4 | Koma hilang setelah "et al." | Bab 1 (1.1) | Tidak |
| 5 | Typo "RXT" dan klaim FP32 tanpa sumber | Bab 1 (1.1) | Tidak |
| 6 | "Li et al., 2021" menjadi 2022 | Bab 2 (2.2.2.1, 8 tempat) | Tidak |
| 7 | "Guo et al. (2024)" menjadi 2025 | Bab 2 (2.1) | Ya, pastikan paper yang benar |
| 8 | Zhuo et al. (2025) belum ada di daftar pustaka | Bab 2 (2.1, Tabel 2.1) | Ya, DOI |
| 9 | Woo et al. (2018) belum ada di daftar pustaka | Bab 2 (2.2.2.2) | Tidak |

---

## Poin 1. "Li et al., 2026" seharusnya Jia et al., 2026

- [ ] Dicek

**Lokasi A: Bab 1, 1.1 (kalimat tentang aplikasi deteksi low-light)**

Kalimat sekarang:
> Aplikasinya meluas, meliputi sistem bantuan pengemudi (Advanced Driver Assistance Systems) untuk membuat objek di jalan tetap terdeteksi (Wu et al., 2025), pengembangan deteksi objek dari drone-view (Weng & Niu, 2025), hingga inspeksi perkerasan jalan pada kondisi minim cahaya (**Li et al., 2026**).

Usulan:
> ...hingga inspeksi perkerasan jalan pada kondisi minim cahaya (Jia et al., 2026).

**Lokasi B: Bab 2, 2.1 paragraf pertama**

Kalimat sekarang:
> Pendekatan tersebut digunakan dan dikaji pada penelitian milik Zheng et al (2026), Zhuo et al (2025), dan **Li et al (2026)**.

Usulan (jika yang dimaksud LL-YOLO):
> Pendekatan tersebut digunakan dan dikaji pada penelitian milik Zheng et al (2026), Zhuo et al (2025), dan Jia et al (2026).

**Alasan:** paper inspeksi perkerasan jalan minim cahaya di daftar pustaka adalah LL-YOLO, karya Jia, Yang, dan Gao (2026) di *Measurement*. Bab 1 sendiri menyitirnya dengan benar di kalimat lain: "serta LL-YOLO yang dirancang khusus untuk deteksi penyakit perkerasan jalan pada kondisi minim cahaya (Jia et al., 2026)". Tidak ada entri Li et al. 2026 di daftar pustaka.

**Keputusan:**

---

## Poin 2. Tahun Wu: 2025 menjadi 2026

- [ ] Dicek

**Lokasi A: Bab 1, 1.1** (kalimat yang sama dengan Poin 1A)
> ...untuk membuat objek di jalan tetap terdeteksi (**Wu et al., 2025**)...

Usulan: "(Wu et al., 2026)".

**Lokasi B: Bab 2, 2.1 paragraf ketiga**
> Hanya sedikit penelitian yang menguji pada perangkat edge: Ren et al. (2023) pada Jetson Xavier NX, **Wu et al. (2025)** pada Jetson AGX Orin dengan 30,4 FPS, ...

> Selain itu, pengukuran pada perangkat edge oleh Ren et al. (2023) dan **Wu et al. (2025)** berhenti pada FPS atau latensi tanpa melaporkan konsumsi daya maupun efisiensi energi per frame

**Lokasi C: Bab 2, Tabel 2.1**, baris "Wu et al. (2025)".

Usulan: ketiganya menjadi "Wu et al. (2026)". Di 2.2.1 Bab 2 sudah tertulis 2026.

**Alasan:** daftar pustaka mencantumkan WTEFNet versi jurnal *IEEE Transactions on Instrumentation and Measurement*, vol. 75, 2026. Tahun 2025 adalah versi arXiv (30 Mei 2025). Sitasi harus mengikuti entri.

**Keputusan:**

---

## Poin 3. Hummel (1977) belum ada di daftar pustaka

- [ ] Dicek

**Lokasi: Bab 1, 1.1**

Kalimat sekarang:
> Penanganan sederhana yang umum digunakan adalah histogram equalization (HE) (**Hummel, 1977**) dan contrast limited adaptive histogram equalization (CLAHE) (Zuiderveld, 1994).

**Alasan:** sitasinya sah, karena Megalingam et al. (2026) menyitir Hummel (1977) untuk HE di kalimat yang hampir sama. Yang kurang hanya entrinya.

Entri usulan (dari daftar rujukan Megalingam; DOI belum diverifikasi):
> Hummel, R. (1977). Image enhancement by histogram transformation. *Computer Graphics and Image Processing, 6*(2), 184–195.

Opsi: tambahkan entri ini (saran), atau hapus sitasi Hummel dari kalimat.

**Keputusan:**

---

## Poin 4. Koma hilang setelah "et al."

- [ ] Dicek

**Lokasi: Bab 1, 1.1**

Kalimat sekarang:
> Pipeline mencapai 8,35 FPS pada Raspberry Pi 5 dengan kuantisasi INT8 (**Megalingam et al. 2026**).

Usulan:
> Pipeline mencapai 8,35 FPS pada Raspberry Pi 5 dengan kuantisasi INT8 (Megalingam et al., 2026).

**Keputusan:**

---

## Poin 5. Typo "RXT" dan klaim FP32 tanpa sumber

- [ ] Dicek

**Lokasi A: Bab 1, 1.1**

Kalimat sekarang:
> Pendekatan ini dinyatakan ringan karena mengeliminasi overhead pra-pemrosesan citra penuh, dan TinyDark-YOLO dilaporkan dapat mencapai 415 FPS pada GPU **RXT** 5060 (Zheng et al., 2026).

Usulan:
> ...dapat mencapai 415 FPS pada GPU RTX 5060 (Zheng et al., 2026).

**Lokasi B: Bab 1, 1.1**

Kalimat sekarang:
> Angka pertama diukur pada CPU perangkat edge dengan kuantisasi INT8, sedangkan angka kedua diukur pada GPU desktop RTX 5060 **dengan presisi FP32 dan dataset ExDark dan DarkFace**.

Usulan:
> Angka pertama diukur pada CPU perangkat edge dengan kuantisasi INT8, sedangkan angka kedua diukur pada GPU desktop RTX 5060 dengan PyTorch pada masukan 640 × 640.

**Alasan:** paper Zheng tidak menyebut presisi FP32. Pengaturan uji FPS-nya hanya ditulis "under the unified test setting of RTX5060, 640 × 640 input and PyTorch framework" (bagian sebelum Tabel 7). ExDark dan DarkFace adalah dataset evaluasi akurasi, sedangkan tabel FPS tidak dikaitkan dengan dataset tertentu. Klaim FP32 ini juga sudah dibuang dari Bab 2.

**Keputusan:**

---

## Poin 6. "Li et al., 2021" menjadi 2022

- [ ] Dicek

**Lokasi: Bab 2, 2.2.2.1**, delapan tempat:

1. > ...dan cara peta parameter dipakai ulang (Guo et al., 2020; **Li et al., 2021**).
2. Legenda Persamaan (2.1): > ...jumlah iterasi kurva pada zero-DCE adalah 8 (**Li et al., 2021**)
3. > ...yaitu tiga kanal warna untuk masing-masing delapan iterasi (Guo et al., 2020; **Li et al., 2021**).
4. > ...Zero-DCE++ menerapkan tiga efisiensi (**Li et al., 2021**):
5. Butir efisiensi kedua: > ...untuk menyeimbangkan kualitas peningkatan citra dan biaya komputasi (**Li et al., 2021**)...
6. > Dengan perubahan tersebut, kompleksitas teoretis Zero-DCE++ sebesar 0,115 GFLOPs pada citra 1200 × 900 (**Li et al., 2021**).
7. Keterangan gambar: > Arsitektur DCE-Net pada Zero-DCE++ (**Li et al., 2021**)
8. > ...digabungkan secara terbobot sebagai berikut (Guo et al., 2020; **Li et al., 2021**):

Usulan: semuanya menjadi "Li et al., 2022".

**Alasan:** daftar pustaka mencantumkan Li, Guo, dan Loy di *IEEE TPAMI* 44(8) dengan tahun 2022, dan 2.2.5 sudah menyitirnya sebagai "(Li et al., 2022)". Satu paper tidak boleh muncul dengan dua tahun. APA memakai tahun terbitan pada nomor jurnalnya.

**Keputusan:**

---

## Poin 7. "Guo et al. (2024)" menjadi 2025

- [ ] Dicek

**Lokasi: Bab 2, 2.1 paragraf keempat**

Kalimat sekarang:
> Di luar domain low-light, **Guo et al. (2024)** mengganti backbone YOLOv5s dengan MobileNetV3 yang menurunkan GFLOPs dari 15.8 menjadi 6.1 GFLOPs dan parameter dari 7.02 juta menjadi 3.53 juta.

Usulan:
> Di luar domain low-light, Guo et al. (2025) mengganti backbone YOLOv5s dengan MobileNetV3...

**Alasan:** satu-satunya entri yang cocok di daftar pustaka adalah Guo, Zhao, Liu, dan Zhang, "Lightweighting of deep learning models with application in object detection", ICIEA **2025**. Tidak ada Guo 2024.

**Perlu dicek manual:** PDF paper ini tidak ada di folder, jadi angka YOLOv5s dan MobileNetV3 (15,8 menjadi 6,1 GFLOPs, 7,02 menjadi 3,53 juta parameter, 77,51 menjadi 73,52 FPS) belum diverifikasi. Pastikan angka itu memang dari paper ICIEA 2025.

**Keputusan:**

---

## Poin 8. Zhuo et al. (2025) belum ada di daftar pustaka

- [ ] Dicek

**Lokasi: Bab 2, 2.1** (paragraf pertama, kedua, ketiga) dan **Tabel 2.1**. Contoh:
> SCL-YOLOv11 (**Zhuo et al., 2025**) mencapai mAP 64.5 tanpa distilasi dan 67.6 dengan distilasi dari model guru YOLOv8, sehingga akurasinya juga bergantung pada teknik pelatihan.

**Alasan:** sitasinya sah (Zheng et al. juga menyitirnya sebagai rujukan nomor 21), yang kurang hanya entrinya.

Entri usulan. Penulis dari [dblp](https://dblp.org/rec/journals/access/ZhuoBJZDMZ25), volume dan halaman cocok dengan daftar rujukan Zheng:
> Zhuo, S., Bai, H., Jiang, L., Zhou, X., Duan, X., Ma, Y., & Zhou, Z. (2025). SCL-YOLOv11: A lightweight object detection network for low-illumination environments. *IEEE Access, 13*, 47653–47662. `[ISI: DOI dari IEEE Xplore]`

**Perlu dicek manual:**
- DOI tidak ditemukan di pencarian, ambil dari IEEE Xplore.
- Jangan tertukar dengan paper lain bernama mirip di [IJRES](https://ijres.iaescore.com/index.php/IJRES/article/view/21741) karya Sri Vijaya dkk.
- Angka mAP 64,50, 4,7 GFLOPs, dan 1,6 juta parameter cocok dengan Tabel 6 Zheng. Angka 67,6 dengan distilasi dan 111 FPS pada RTX 3090 belum diverifikasi ke paper Zhuo.

**Keputusan:**

---

## Poin 9. Woo et al. (2018) belum ada di daftar pustaka

- [ ] Dicek

**Lokasi: Bab 2, 2.2.2.2**

Kalimat sekarang:
> Rancangan atensi kanal dengan dua jalur pooling ini serupa dengan modul atensi kanal pada CBAM (**Woo et al., 2018**).

**Alasan:** CBAM memang karya Woo et al. (2018), tetapi entrinya belum ada.

Entri usulan (format preprint seperti entri Vaswani; penulis dan tanggal dicek dari halaman arXiv, 17 Juli 2018):
> Woo, S., Park, J., Lee, J.-Y., & Kweon, I. S. (2018). *CBAM: Convolutional block attention module* (arXiv:1807.06521). arXiv. https://doi.org/10.48550/arXiv.1807.06521

**Keputusan:**

---

## Di luar poin 1 sampai 9 (dicatat saja)

- Bab 1, 1.6 Metodologi masih menyebut pelatihan dan kalibrasi pada **ExDark**, padahal Bab 3 dan Batasan 1.3 memakai dataset kustom.
- Bab 1, 1.6 masih menghitung energi per frame dari **daya dinamis**, padahal keputusan terbaru memakai daya *loaded* (Jabbar et al., 2026; Kong et al., 2026).
- Bab 1, 1.6 masih menyebut "kedua pipeline dua tahap (dan acuan)", sisa rencana lama.
- Bab 1, 1.1: "0,4%" untuk kenaikan mAP EnlightenGAN lebih tepat ditulis "0,4 poin persentase" (angka 67,1 menjadi 67,5 dan 71,5 menjadi 71,9 sudah cocok dengan Wang et al., 2023).
- Bab 1 masih berformat hasil konversi (banyak cetak tebal, heading menyatu dengan paragraf, tabel 1.6 rusak).
