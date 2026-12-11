# Rencana Portofolio: Pipeline Inferensi Computer Vision

Dibuat 11 Desember 2026. Tujuan: belajar praktik industri untuk pipeline computer vision, dengan hasil yang bisa ditunjukkan.

## 1. Lingkup

- **Yang dibangun:** antarmuka inferensi dan pipeline di atas runtime yang sudah ada (ONNX Runtime). Sumber frame, praproses, inferensi, pascaproses, dan keluaran, dengan metrik dan tracing.
- **Yang tidak dibangun:** inference engine (kernel, graph optimizer). Itu tugas ONNX Runtime, TensorRT, atau NCNN.
- **Bukan bagian skripsi.** Naskah menyebut program inferensi berupa Python. Keputusan memakai C++ untuk pengukuran, jika ada, diambil terpisah dan sesudah sempro.

## 2. Tahapan

Tiap tahap punya kriteria selesai. Jangan lanjut sebelum kriteria terpenuhi.

| Tahap | Isi | Selesai jika |
|---|---|---|
| P0. Belajar (sekarang sampai sempro) | Bacaan dan latihan kecil, tanpa repo | Paham materi di bagian 3 |
| P1. Prototipe Python | `ThreadedRunner`, `Channel` dengan kebijakan, sumber dan keluaran palsu | Tes perilaku lulus: tidak ada frame hilang pada `Block`, frame lama dibuang pada `LatestOnly`, penghentian bersih |
| P2. C++ berurutan | Backend ONNX Runtime C++, letterbox, NMS, satu thread | Keluaran sama dengan tes emas dari Python dalam toleransi |
| P3. C++ multi-thread | Saluran berkebijakan, kolam buffer, metrik per saluran | Lulus ThreadSanitizer, tolok ukur throughput dan latensi tersedia |
| P4. Sumber nyata | Kamera atau video, `LatestOnly` | Eksperimen backpressure terdokumentasi |
| P5. Kemasan | README dengan diagram, grafik tolok ukur, CI, build aarch64 untuk Pi | Orang lain bisa membangun dan menjalankan dari README |

## 3. Materi belajar

- **C++ modern:** C++20, RAII, move semantics, `std::span`, `std::jthread` dan `stop_token`, `std::expected` (C++23) atau penggantinya.
- **Konkurensi:** mutex dan condition variable, antrean berbatas, antrean SPSC bebas kunci, false sharing (`alignas(64)`), memory order dasar.
- **Build dan kualitas:** CMake, vcpkg atau Conan, clang-format, clang-tidy, sanitizer (ASan, UBSan, TSan), Google Test, Google Benchmark, GitHub Actions.
- **Computer vision runtime:** ONNX Runtime C++ API (Session, IoBinding, pengaturan thread), letterbox, NMS, layout tensor NCHW.
- **Sistem:** cross-compile atau build native aarch64, CPU affinity, oversubscription thread ORT dan thread pipeline pada empat inti Pi 5.
- **Observabilitas:** tracing per tahap, persentil latensi (p50, p95, p99), jitter, jumlah frame dibuang.

## 4. Yang perlu diketahui sebelum mendesain antarmuka inferensi C++

Urutan di bawah dari yang paling mendasar. Tiap butir diakhiri pertanyaan cek diri: jika belum bisa menjawabnya, pelajari dulu sebelum mendesain.

### 4.1 Model dan runtime

- **Apa yang ada di dalam berkas ONNX:** graf, nama dan bentuk masukan serta keluaran, tipe data, dimensi dinamis, opset. *Cek: apa nama, bentuk, dan tipe masukan YOLO11n hasil ekspormu, dan dimensi mana yang dinamis?*
- **Siklus hidup sesi ORT:** `Env` (sekali per proses), `SessionOptions` (thread, optimasi graf, execution provider), `Session` (mahal dibuat, dipakai berulang), `Run`. *Cek: mengapa sesi tidak boleh dibuat per frame?*
- **Thread di dalam runtime:** intra-op (paralel di dalam satu operator) dan inter-op (antar-operator). Thread ORT ditambah thread pipeline bisa melebihi jumlah inti (oversubscription), apalagi di Pi 5 yang hanya empat inti. *Cek: jika pipeline punya tiga thread, berapa thread intra-op yang masuk akal untuk ORT?*
- **Model terkuantisasi:** format QDQ dan QOperator, kalibrasi, dan bahwa INT8 belum tentu lebih cepat di setiap CPU. *Cek: bagaimana kamu memastikan operator INT8 benar-benar dieksekusi sebagai INT8?*
- **Keamanan thread `Session::Run`:** apakah satu sesi boleh dipanggil dari beberapa thread sekaligus. Baca dokumentasi ORT, jangan berasumsi. *Cek: desainmu memakai satu sesi bersama atau satu sesi per thread, dan mengapa?*

### 4.2 Data dan memori

- **Layout tensor:** NCHW dan NHWC, BGR dan RGB, uint8 ke float32, normalisasi. Kesalahan di sini tidak membuat program gagal, tetapi membuat hasil salah diam-diam. *Cek: urutan langkah dari `cv::Mat` BGR uint8 ke tensor NCHW float32 ternormalisasi?*
- **Letterbox dan pemetaan balik koordinat:** skala, padding, lalu mengembalikan kotak ke ukuran citra asli. *Cek: rumus mengembalikan koordinat kotak dari ruang 640×640 ke citra asli?*
- **Kepemilikan buffer:** siapa yang mengalokasikan, siapa yang membebaskan, berapa lama buffer harus hidup. `Ort::Value` bisa membungkus memori milikmu tanpa menyalin. *Cek: apa yang terjadi jika buffer dibebaskan sebelum `Run` selesai?*
- **Penyalinan dan alokasi:** setiap salinan dan alokasi per frame menambah latensi dan jitter. Object pool dan IoBinding menguranginya. *Cek: berapa kali satu frame disalin dari kamera sampai masuk ke model di desainmu?*

### 4.3 Bahasa C++

- **RAII dan nilai semantik:** konstruktor, destruktor, move, aturan nol atau lima. *Cek: mengapa kelas pembungkus sesi sebaiknya bisa dipindah (move) tetapi tidak disalin (copy)?*
- **Polimorfisme:** virtual (antarmuka abstrak), templat (polimorfisme statis, CRTP), dan type erasure. Masing-masing punya biaya dan kelenturan berbeda. *Cek: kapan biaya panggilan virtual per frame berarti, dan kapan tidak?*
- **Penanganan galat:** exception, kode galat, `std::expected`. Tentukan satu kebijakan untuk batas antarmuka. *Cek: bagaimana galat dari ORT diteruskan ke pemanggil di desainmu?*
- **ABI dan batas pustaka:** pimpl untuk menyembunyikan ketergantungan ORT dari header publik, supaya pengguna pustakamu tidak ikut mengompilasi header ORT. *Cek: apa yang terlihat di header publik antarmukamu?*

### 4.4 Konkurensi

- **Dasar sinkronisasi:** data race, mutex, condition variable, spurious wakeup, deadlock. *Cek: mengapa `wait` pada condition variable harus memakai predikat?*
- **Antrean berbatas dan backpressure:** apa yang terjadi saat konsumen lebih lambat dari produsen, dan kebijakan `Block`, `DropOldest`, `LatestOnly`. *Cek: untuk kamera 30 FPS dan inferensi 8 FPS, kebijakan mana dan mengapa?*
- **Penghentian bersih:** setiap thread harus bisa berhenti tanpa menggantung dan tanpa membocorkan buffer. `std::jthread` dan `stop_token`. *Cek: bagaimana thread yang sedang menunggu antrean kosong diberi tahu untuk berhenti?*
- **Atomik dan memory order:** cukup untuk memahami antrean SPSC bebas kunci. Jangan memakainya sebelum versi mutex terukur lambat. *Cek: mengapa `relaxed` tidak cukup untuk menerbitkan data antar-thread?*
- **False sharing dan afinitas inti:** penghitung yang sering ditulis oleh thread berbeda sebaiknya dipisah per cache line. *Cek: apa itu false sharing dan bagaimana `alignas(64)` membantu?*

### 4.5 Pengukuran

- **Jam yang benar:** `std::chrono::steady_clock`, bukan jam dinding. *Cek: mengapa `system_clock` tidak cocok untuk mengukur latensi?*
- **Statistik latensi:** rata-rata menyembunyikan ekor. Laporkan p50, p95, p99, dan jitter, pisahkan pemanasan. *Cek: mengapa p99 lebih penting dari rata-rata untuk sistem waktu nyata?*
- **Latensi dan throughput itu berbeda:** pipeline multi-thread bisa menaikkan throughput sambil menaikkan latensi per frame karena antrean. *Cek: dalam kondisi apa throughput naik tetapi latensi juga naik?*

### 4.6 Rekayasa perangkat lunak

- **Antarmuka yang bisa diuji:** sumber, tahap, dan keluaran palsu supaya pipeline bisa diuji tanpa kamera dan tanpa model. *Cek: bagaimana menguji kebijakan `LatestOnly` tanpa kamera?*
- **Tes emas:** keluaran C++ dibandingkan dengan keluaran Python pada masukan yang sama, dengan toleransi. *Cek: berapa toleransi yang wajar untuk skor dan koordinat kotak, dan mengapa tidak nol?*
- **Build lintas arsitektur:** CMake, pengelola paket, membangun untuk aarch64 (native di Pi atau cross-compile). *Cek: dari mana pustaka ORT untuk aarch64 didapat, dan bagaimana CMake menemukannya?*

### Bacaan pertama yang disarankan

1. Dokumentasi ONNX Runtime: C++ API, pengaturan thread, kuantisasi, dan IoBinding.
2. *C++ Concurrency in Action* (Anthony Williams), bab tentang antrean thread-safe dan model memori.
3. CppCoreGuidelines, bagian sumber daya (R), antarmuka (I), dan konkurensi (CP).
4. Kode contoh inferensi YOLO dengan ORT C++ dari repositori resmi atau komunitas, dibaca untuk memahami letterbox dan NMS, bukan disalin.

## 5. Catatan lisensi

- YOLO11 (Ultralytics) berlisensi AGPL-3.0. Untuk repo portofolio publik, pertimbangkan model berlisensi permisif (YOLOX atau NanoDet, setahuku Apache-2.0, cek dulu) atau model buatan sendiri.
- ONNX Runtime berlisensi MIT, dan OpenCV Apache-2.0. Cek ulang saat memakai.

## 6. Repositori dan cabang

Rencana Abyan: satu repo, lalu cabang dibagi antara skripsi dan portofolio sesudah deployment berjalan. Catatan untuk dipertimbangkan:

- **Cabang yang hidup lama dan terpisah cenderung menyimpang.** Perbaikan di satu cabang harus dipindah manual ke cabang lain, dan lama-lama keduanya sulit digabung. Cabang cocok untuk pekerjaan sementara yang akan digabung kembali.
- **Isi dan pembacanya berbeda.** Repo skripsi berisi naskah, catatan, dan data penelitian. Repo portofolio dibaca perekrut dan perlu README yang fokus.
- **Lisensi lebih bersih jika dipisah.** Kode skripsi memakai Ultralytics (AGPL-3.0). Repo portofolio bisa memilih model dan lisensi sendiri.
- **Usulan:** repo portofolio terpisah, dibuat saat tahap P2 dimulai. Kode Python yang dipakai bersama dipindahkan dengan riwayatnya (`git subtree split` atau `git filter-repo`), dan kedua repo saling menautkan. Nama repo diputuskan nanti.
