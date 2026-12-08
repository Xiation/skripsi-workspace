# Stress Test Formulasi Masalah Penelitian

Dibuat 30 November 2026, dari diskusi tentang rumusan masalah (Bab 1, 1.2), paragraf akhir latar belakang (1.1), dan penelitian terdahulu (Bab 2, 2.1 dan Tabel 2.1).

Belum ada yang diterapkan ke file bab. Dokumen ini catatan keputusan dan bahan revisi.

---

## 1. Pertanyaan yang diuji

> Apakah boleh merumuskan masalah penelitian dari kasus yang belum diuji, yaitu belum diketahuinya perbandingan akurasi dan efisiensi secara terkontrol antara pipeline dua tahap dan model terintegrasi pada skenario yang sama?

**Alur berpikir penulis:** menelusuri metode deteksi low-light (Tabel 2.1), memilih yang layak dijalankan di SBC, menemukan TinyDark-YOLO dan pipeline Zero-DCE++ + YOLOv8n milik Megalingam et al. (2026), lalu mengganti detektornya dengan YOLO11n agar sama basisnya dengan TinyDark-YOLO. Keduanya tidak bisa dibandingkan langsung dari angka paper (perangkat, presisi, dan dataset berbeda), sehingga perlu skenario yang sama untuk perbandingan berdampingan.

## 2. Kesimpulan

**Boleh, dan cukup untuk penelitian S1.** Celah "belum pernah diuji" sah jika memenuhi dua syarat:

1. **Hasilnya tidak bisa ditebak dari yang sudah ada.** Terpenuhi. Bukti bahwa ukuran teoretis tidak memprediksi kecepatan:
   - TinyDark-YOLO punya GFLOPs lebih kecil dari YOLO11n (5,8 vs 6,3), tetapi lebih lambat di GPU yang sama (415,0 vs 457,3 FPS) (Zheng et al., 2026).
   - DS-PyLENet menaikkan GFLOPs 38%, tetapi FPS di Jetson Xavier NX turun 5,6 kali (Ren et al., 2023).
   - Pada SoC *edge*, latensi lebih berkorelasi dengan mAP daripada dengan FLOPs atau jumlah parameter (Kong et al., 2026).

   Karena itu, urutan efisiensi kedua pendekatan di CPU dengan INT8 tidak bisa disimpulkan dari GFLOPs.
2. **Jawabannya berguna.** Terpenuhi. Hasilnya menjadi dasar memilih pendekatan untuk SBC berbasis CPU.

**Kontribusi terkuat** untuk Elektronika dan Instrumentasi adalah protokol pengukurannya: daya dengan INA219, energi per inferensi, dan latensi per tahap. Megalingam et al. (2026) melaporkan daya 4,8 W tanpa menjelaskan alat ukur dan tanpa energi per inferensi.

## 3. Temuan penting: perbandingan Zheng et al. (2026)

Tabel 6 Zheng et al. (2026) sudah memuat pipeline dua tahap **Zero-DCE + YOLO11n** di samping TinyDark-YOLO (dataset ExDark, GPU RTX 5060):

| Model | mAP@0,5 | GFLOPs | Parameter |
|---|---|---|---|
| Zero-DCE + YOLO11n | 63,90% | 73,7 | 3,28 juta |
| TinyDark-YOLO | 67,20% | 5,8 | 3,10 juta |

Jadi perbandingan **akurasi dan ukuran teoretis** kedua pendekatan sudah ada. Yang belum ada:

- **Efisiensi empiris di SBC berbasis CPU.** Zheng hanya mengukur FPS untuk YOLOv8n, YOLO11n, YOLO12n, dan TinyDark-YOLO (tanpa pipeline), semuanya di RTX 5060.
- **Enhancer yang dirancang untuk perangkat *edge*.** Zheng memakai Zero-DCE (73,7 GFLOPs). CA-Zero-DCE++ memproses citra yang diperkecil faktor 12 dengan 4 iterasi, sehingga selisih GFLOPs-nya dengan TinyDark-YOLO kemungkinan jauh lebih kecil. Perbandingan Zheng tidak mewakili pipeline yang ringan.
- **Setelah kuantisasi INT8**, dan dengan **energi per inferensi**.

**Keputusan:** baris Zheng ini disebut di Bab 1 (rumusan masalah) dan Bab 2 (2.1 dan Tabel 2.1), agar celah penelitian terlihat berdasar. Pembeda penelitian ini bertumpu pada tiga poin di atas, bukan pada modifikasi *channel attention*.

## 4. Titik lemah dan keputusan penulis

| No | Titik lemah | Keputusan penulis | Catatan |
|---|---|---|---|
| 1 | Rumusan menyebut kategori ("pipeline dua tahap vs model terintegrasi"), padahal yang diuji satu model per kategori | **Dipertahankan umum, demi fleksibilitas.** Jika model yang diajukan gagal diimplementasikan, bisa diganti model lain di tengah penelitian | Agar tidak terbaca sebagai generalisasi kategori, tambahkan frasa "masing-masing diwakili oleh satu model" di rumusan. Nama modelnya cukup di batasan dan Bab 3, sehingga fleksibilitas tetap terjaga. Kesimpulan nantinya berlaku untuk model yang diuji, bukan untuk seluruh kategori |
| 2 | INT8 statis dan modul AIFI (*transformer*) pada TinyDark-YOLO | **Diingat.** Penulis sejak awal sudah memperhatikan sensitivitas AIFI terhadap kuantisasi | Lihat bagian 5. Pengukuran FP32 sebagai pembanding tetap opsi untuk memisahkan efek pendekatan dari efek kuantisasi |
| 3 | Tanpa acuan YOLO11n polos | **Tidak ditambahkan.** Pengujian fokus pada dua model yang dibandingkan | Konsekuensi: biaya tiap pendekatan tidak bisa dinyatakan sebagai selisih terhadap detektor polos, dan kecocokan GFLOPs dengan latensi hanya bisa dicek sebagai urutan dari dua titik. Pencatatan latensi per tahap pipeline (sudah ada di Bab 3) menambah data untuk analisis ini |
| 4 | Motivasi 1.1 (keselamatan jalan malam hari) tidak sejalan dengan data uji dalam ruangan | **Pengujian tetap di dalam ruangan. Rencana melatih dengan ExDark ditarik**, karena ExDark adalah data luar ruangan | Perlu menyelaraskan: (a) 1.6 Bab 1 masih menyebut ExDark untuk pelatihan dan kalibrasi; (b) pembuka 1.1 dibingkai ulang, atau dataset dalam ruangan dijelaskan sebagai *testbed* terkontrol untuk mengisolasi efek pendekatan |
| 5 | Kalimat akhir 1.1: "Pada SBC berbasis CPU, belum diketahui apakah pola yang sama terjadi dan seberapa besar pengaruhnya pada energi." "Pola yang sama" dan "pengaruhnya" kabur | **Ditulis eksplisit** | Usulan: "Pada SBC berbasis CPU, belum diketahui apakah urutan GFLOPs sejalan dengan urutan latensi dan energi yang terukur." |
| 6 | Dilatih dari nol pada dataset kecil empat kelas | **Diingat** | TinyDark-YOLO (lebih banyak parameter, ada *transformer*) mungkin lebih dirugikan data kecil. Akui di batasan. Kebijakan latih yang sama untuk kedua pendekatan sudah benar |

## 5. Kenapa AIFI lebih sensitif terhadap kuantisasi

Ya, alasannya karena AIFI adalah *transformer encoder*.

- **Terverifikasi:** dokumentasi ONNX Runtime menganjurkan kuantisasi dinamis untuk model RNN dan *transformer*, dan kuantisasi statis untuk CNN (ONNX Runtime developers, n.d.-b). Penelitian ini memakai kuantisasi statis untuk kedua pendekatan, sehingga bagian *transformer* pada TinyDark-YOLO berada di luar anjuran itu.
- **Penjelasan umum, belum diverifikasi ke sumber di sesi ini:** operasi pada *self-attention* (perkalian matriks Q dan K, softmax, LayerNorm, GELU) cenderung punya rentang aktivasi lebar dengan nilai ekstrem (*outlier*). Kuantisasi statis memakai satu skala tetap dari data kalibrasi, sehingga nilai ekstrem memaksa skala melebar dan nilai kecil kehilangan resolusi. CNN dengan aktivasi yang lebih terbatas tidak terlalu terdampak. Jika penjelasan ini dipakai di naskah, perlu dicarikan sumbernya.

## 6. Stress test rumusan masalah (1.2)

Rumusan sekarang:

> Berdasarkan penjabaran di atas, belum diketahui seberapa besar perbedaan akurasi dan efisiensi antara pipeline dua tahap dan model terintegrasi ketika keduanya dijalankan pada perangkat edge yang sama dan skenario yang sama. Paper terdekat (Megalingam et al., 2026) menguji satu pipeline dua tahap pada Raspberry Pi 5 tanpa menghadirkan pembanding dari kategori model terintegrasi. Penelitian ini membandingkan keduanya secara terkontrol pada Raspberry Pi 5, dengan detektor dasar, data, presisi INT8, runtime, dan protokol ukur yang sama. Latensi, energi per frame, penggunaan sumber daya, dan suhu diukur bersama mAP@0.5, lalu dihubungkan dengan GFLOPs. Pengujian dilakukan pada objek di dalam ruangan berpencahayaan terkontrol sebagai studi kasus. Kontribusinya berupa data terukur dan evaluasi kombinasi komponen yang sudah ada, bukan arsitektur jaringan baru.

Gaya rumusan di program studi berupa pernyataan argumentatif, bukan pertanyaan, jadi bentuk paragraf dipertahankan.

| Kalimat | Masalah | Tingkat |
|---|---|---|
| "belum diketahui seberapa besar perbedaan akurasi dan efisiensi... pada perangkat edge yang sama dan skenario yang sama" | Perbandingan akurasi sudah ada (Zheng et al., 2026, di GPU). Yang belum diketahui adalah akurasi setelah INT8 dan efisiensi di perangkat *edge*. Jika tidak dibedakan, celahnya terbaca keliru | Wajib |
| "Paper terdekat (Megalingam et al., 2026)..." | Ada dua paper terdekat dengan sisi berbeda: Megalingam dekat dari sisi perangkat, Zheng dekat dari sisi perbandingan. Menyebut keduanya membuat celah lebih tegas | Wajib |
| "...presisi INT8..." | Bertentangan dengan batasan 1.3 nomor 6: "Presisi numerik ditetapkan pada pengujian awal" | Perlu diselaraskan |
| "...dengan detektor dasar... yang sama" | TinyDark-YOLO adalah YOLO11n yang dimodifikasi, bukan YOLO11n yang sama. "Basis detektor yang sama" lebih tepat | Kecil |
| "energi per frame" | Bab 2 (2.2.6) memakai "energi per inferensi". Pilih satu istilah | Kecil |
| "lalu dihubungkan dengan GFLOPs" | Kabur. Yang dimaksud: apakah urutan GFLOPs sejalan dengan urutan latensi dan energi. Ini juga bagian dari masalah, bukan hanya metode | Disarankan |
| "Kontribusinya berupa data terukur..." | Sudah jujur. Bisa ditambah protokol pengukuran sebagai kontribusi | Opsional |
| (tidak ada) | Frasa "masing-masing diwakili oleh satu model" belum ada (lihat titik lemah nomor 1) | Disarankan |

## 7. Usulan rumusan masalah (bentuk pernyataan)

> Berdasarkan penjabaran di atas, perbandingan antara pipeline dua tahap dan model terintegrasi yang tersedia baru mencakup akurasi dan ukuran teoretis (GFLOPs dan jumlah parameter) pada GPU desktop, dengan *enhancer* Zero-DCE yang tidak dirancang untuk perangkat *edge* (Zheng et al., 2026). Di sisi lain, di antara penelitian *low-light* yang ditelaah, pengujian pada Raspberry Pi 5 hanya mencakup satu pipeline dua tahap, tanpa pembanding dari kategori model terintegrasi dan tanpa pelaporan energi per inferensi (Megalingam et al., 2026). Akibatnya, belum diketahui seberapa besar perbedaan akurasi dan efisiensi kedua pendekatan, yang masing-masing diwakili oleh satu model, ketika dijalankan pada SBC berbasis CPU dengan kondisi yang sama. Belum diketahui pula apakah urutan GFLOPs kedua pendekatan sejalan dengan urutan latensi dan energi yang terukur. Penelitian ini membandingkan keduanya secara terkontrol pada Raspberry Pi 5, dengan basis detektor, data, presisi numerik, runtime, dan protokol ukur yang sama. Latensi, energi per inferensi, penggunaan sumber daya, dan suhu diukur bersama mAP@0,5, lalu urutannya dibandingkan dengan GFLOPs. Pengujian dilakukan pada objek di dalam ruangan berpencahayaan terkontrol sebagai studi kasus. Kontribusinya berupa protokol pengukuran dan data terukur dari kombinasi komponen yang sudah ada, bukan arsitektur jaringan baru.

Catatan: "presisi numerik" dipakai agar sejalan dengan batasan 1.3. Jika presisi sudah pasti INT8, ganti kembali menjadi "presisi INT8" dan ubah batasan nomor 6.

## 8. Daftar tindakan

**Wajib sebelum seminar**
- [ ] Revisi rumusan masalah 1.2 (bagian 7), dengan menyebut Zheng et al. (2026) dan Megalingam et al. (2026)
- [ ] Tambahkan baris Zero-DCE + YOLO11n dari Zheng ke 2.1 dan Tabel 2.1, dengan catatan perangkat GPU dan tanpa ukuran efisiensi di perangkat *edge*
- [ ] Ganti kalimat "pola yang sama" di akhir 1.1 dengan versi eksplisit (titik lemah nomor 5)

**Penyelarasan antarbab**
- [ ] 1.6 Bab 1: hapus ExDark dari pelatihan dan kalibrasi, ganti dengan dataset kustom dalam ruangan
- [ ] 1.6 Bab 1: energi per frame dihitung dari daya *loaded*, bukan daya dinamis (sesuai Bab 2, 2.2.6)
- [ ] 1.6 Bab 1: hapus sisa rencana lama "kedua pipeline dua tahap (dan acuan)"
- [ ] Batasan 1.3 nomor 6 vs rumusan: presisi INT8 atau ditetapkan pada pengujian awal, pilih satu
- [ ] Istilah: "energi per frame" atau "energi per inferensi", pilih satu untuk Bab 1 sampai 3
- [ ] Pembuka 1.1: bingkai ulang motivasi keselamatan jalan, atau jelaskan dataset dalam ruangan sebagai *testbed* terkontrol

**Dicatat sebagai batasan atau risiko**
- [ ] Satu model per pendekatan: kesimpulan berlaku untuk model yang diuji
- [ ] Sensitivitas AIFI terhadap kuantisasi statis (pertimbangkan pengukuran FP32 sebagai pembanding)
- [ ] Pelatihan dari nol pada dataset kecil empat kelas
- [ ] Tanpa acuan YOLO11n polos: analisis GFLOPs vs latensi bertumpu pada urutan dua model dan latensi per tahap

**Kelayakan**
- [ ] Kode TinyDark-YOLO tersedia (`AGE.py`, `AIFI.py`, `LEHead.py`, `TinyDark-YOLO.yaml`, `yolo11n.pt` di folder `Source Code Model`)
- [ ] Kode CA-Zero-DCE++ (Megalingam et al., 2026) tidak ada di folder. Cek apakah dirilis. Jika tidak, harus diimplementasikan sendiri dari deskripsi paper, dan itu risiko jadwal
