# Draf 2.2.5 (gabungan 2.2.5 dan 2.2.6 lama), belum digabung ke bab2-landasan-teori.md

## 2.2.5 Pemanfaatan Sumber Daya Perangkat Keras pada Sistem *Deep Learning* di SBC

Pemanfaatan sumber daya perangkat keras adalah banyaknya sumber daya komputasi yang dipakai model saat inferensi, yaitu waktu proses, penggunaan CPU, penggunaan memori, dan beban termal. Pada perangkat *edge*, ukuran-ukuran ini dilaporkan bersama akurasi karena sumber daya perangkat terbatas (Jabbar et al., 2026; Kong et al., 2026) `[VERIFIKASI: sitasi dari Tabel 3.7, cek apakah kedua paper melaporkan sumber daya bersama akurasi]`. Subbab ini membahas karakteristik SBC berbasis CPU, optimasi inferensi pada CPU, dan kompleksitas model sebagai ukuran teoretis dari beban tersebut. Konsumsi daya dibahas terpisah karena diukur dengan alat eksternal.

### 2.2.5.1 Karakteristik SBC Berbasis CPU dan Dampaknya pada Latensi

Raspberry Pi 5 adalah komputer papan tunggal (*Single Board Computer*, SBC) yang memakai SoC Broadcom BCM2712 dengan CPU Arm Cortex-A76 empat inti pada 2,4 GHz, memori LPDDR4X-4267 yang dipakai bersama CPU dan GPU, serta GPU VideoCore VII (Raspberry Pi Ltd., n.d.) `[VERIFIKASI: cocokkan dengan halaman produk resmi, sementara dari ulasan Tom's Hardware]`. Inferensi pada penelitian ini dijalankan hanya di CPU, sehingga CPU dan memori utama adalah sumber daya yang menentukan latensi. Berbeda dari sistem dengan GPU terpisah, tidak ada memori khusus (VRAM), sehingga model dan data inferensi menempati memori utama yang sama dengan sistem operasi `[VERIFIKASI: klaim ini turunan dari memori bersama, cek ke dokumentasi resmi]`.

Latensi adalah waktu yang dibutuhkan untuk memproses satu frame, dan laju proses (FPS) adalah kebalikannya, sehingga latensi 50 ms setara dengan 20 FPS. Latensi per frame dan FPS adalah ukuran yang umum dilaporkan pada deteksi objek di perangkat *edge* (Megalingam et al., 2026; Kong et al., 2026; Ren et al., 2023; Jabbar et al., 2026) `[VERIFIKASI: sitasi dari Tabel 3.7]`. Waktu per frame berbeda dari frame ke frame karena penjadwalan sistem operasi, kondisi *cache*, dan perubahan frekuensi CPU, sehingga latensi dilaporkan sebagai ringkasan dari seluruh frame.

Perubahan frekuensi CPU yang paling besar dampaknya adalah *thermal throttling*, yaitu penurunan frekuensi CPU secara otomatis jika suhu mendekati sekitar 80 °C, dan kondisi ini dapat dibaca dengan perintah `vcgencmd get_throttled` (Raspberry Pi Ltd., n.d.) `[VERIFIKASI: ambang suhu dari dokumentasi resmi]`. Pada satu ulasan tanpa pendingin, Raspberry Pi 5 mencapai 86,7 °C di bawah beban dan frekuensinya turun dari 2,4 GHz ke sekitar 1,5 GHz, sedangkan dengan pendingin aktif resmi suhunya 59,3 °C (Tom's Hardware, 2023) `[VERIFIKASI: sumber sekunder]`. Karena itu penelitian ini memakai pendingin aktif, memeriksa status throttling setiap sesi, dan memberi jeda pendinginan antar ulangan.

Selain waktu dan suhu, beban inferensi pada SBC dilihat dari penggunaan CPU dan memori. Penggunaan CPU adalah persentase total kapasitas seluruh inti CPU yang terpakai selama sesi, sehingga nilainya berkisar 0 sampai 100% untuk keempat inti sekaligus (Megalingam et al., 2026) `[VERIFIKASI: cek bagian pengukuran CPU di Megalingam et al. (2026); [ISI: alat pemantau yang kamu pakai]]`. Penggunaan memori adalah ukuran memori utama yang ditempati proses inferensi, dilaporkan sebagai nilai puncak (MB) karena puncak menentukan apakah model muat dengan aman di memori papan. Keduanya dicatat selama sesi (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026) `[VERIFIKASI: sitasi dari Tabel 3.7]`. Penggunaan memori relevan pada perbandingan dua pendekatan karena *pipeline* dua tahap memuat dua model, sedangkan model terintegrasi memuat satu `[VERIFIKASI: kedua model dimuat bersamaan atau bergantian pada implementasimu]`.

### 2.2.5.2 Optimasi Inferensi pada CPU: ONNX Runtime dan Kuantisasi INT8

ONNX adalah format terbuka untuk menyimpan model jaringan saraf sebagai graf operator, sehingga model yang dilatih di satu kerangka kerja dapat dijalankan di tempat lain. ONNX Runtime adalah mesin yang menjalankan model ONNX, termasuk pada CPU, dan mengoptimalkan grafnya sebelum dijalankan `[SITASI: ONNX Runtime developers (n.d.) untuk optimasi graf]`. Pembuatan sesi, pemuatan model ke memori, dan lintasan pertama membawa biaya inisialisasi yang tidak ada pada lintasan berikutnya, sehingga beberapa frame pertama dibuang sebagai frame pemanasan.

Kuantisasi adalah proses menyimpan bobot dan aktivasi dalam bilangan bulat 8 bit (INT8) sebagai ganti bilangan desimal 32 bit (FP32), sehingga ukuran model mengecil dan operasi dapat dijalankan dengan instruksi bilangan bulat. Nilai desimal dipetakan ke bilangan bulat dengan hubungan affine berikut (Jacob et al., 2018; ONNX Runtime developers, n.d.):

$$x_{fp32} = s\,(x_{int8} - z) \tag{2.5}$$

di mana:
- $x_{fp32}$ adalah nilai desimal asli,
- $x_{int8}$ adalah nilai bilangan bulat 8 bit hasil kuantisasi,
- $s$ adalah skala yang memetakan rentang desimal ke rentang 8 bit,
- $z$ adalah titik nol (*zero point*) yang memastikan nilai nol tetap dapat dinyatakan secara tepat, penting karena padding nol umum pada konvolusi.

Kuantisasi statis menghitung $s$ dan $z$ untuk aktivasi di muka dengan menjalankan model pada data kalibrasi, lalu nilai itu dipakai tetap pada semua masukan. Metode ini dianjurkan untuk model konvolusional, sedangkan kuantisasi dinamis lebih sering dianjurkan untuk model berbasis transformer atau RNN (ONNX Runtime developers, n.d.). INT8 dapat mempercepat inferensi jika CPU memiliki instruksi bilangan bulat yang sesuai, tetapi percepatannya tidak dijamin, dan pembulatan ke 8 bit dapat menurunkan akurasi (ONNX Runtime developers, n.d.). Keputusan presisi untuk tiap komponen, termasuk apakah CA-Zero-DCE++ tetap FP32, ditetapkan pada pengujian awal.

### 2.2.5.3 Kompleksitas Model: Parameter dan GFLOPs

Jumlah parameter adalah banyaknya bobot yang dapat dilatih pada model, yaitu ukuran model di memori. GFLOPs (miliar operasi *floating point*) menyatakan jumlah operasi untuk memproses satu masukan, dan pada jaringan konvolusional didominasi oleh operasi *multiply-accumulate* pada lapisan konvolusi. Jumlah operasi *multiply-accumulate* pada satu lapisan konvolusi standar dan pada *depthwise separable convolution* dapat dirumuskan sebagai berikut:

$$\mathrm{MAC}_{standar} = H\,W\,C_{in}\,C_{out}\,k^{2} \tag{2.6}$$

$$\mathrm{MAC}_{DWConv} = H\,W\,C_{in}\,(k^{2} + C_{out}) \tag{2.7}$$

di mana:
- $H$ dan $W$ adalah tinggi dan lebar peta fitur keluaran,
- $C_{in}$ dan $C_{out}$ adalah jumlah kanal masukan dan keluaran,
- $k$ adalah ukuran kernel konvolusi.

> **[GAMBAR 2.7: Konvolusi standar dibanding Depthwise Separable Convolution]**
> Isi: konvolusi standar satu tahap (kernel $k \times k \times C_{in}$ untuk setiap kanal keluaran) dibanding konvolusi depthwise per kanal yang diikuti konvolusi pointwise $1 \times 1$.
> Sumber usulan: gambar sendiri.
> Keterangan: "Gambar 2.7 Perbandingan konvolusi standar dan depthwise separable convolution."
>
> **[BOLEH DIHAPUS jika Gambar 2.7 dipakai: Persamaan (2.6), Persamaan (2.7), dan daftar "di mana:" di atasnya.]** Kalimat sesudahnya ("Rasio keduanya adalah ...") perlu diubah menjadi "Rasio jumlah operasi DWConv terhadap konvolusi standar adalah $1/C_{out} + 1/k^{2}$", dan penomoran persamaan sesudahnya bergeser.

Rasio keduanya adalah $1/C_{out} + 1/k^{2}$. Untuk $k = 3$ dan $C_{out} = 32$, rasionya sekitar 0,14, atau sekitar tujuh kali lebih sedikit operasi, sehingga DWConv menjelaskan sebagian besar penghematan pada Zero-DCE++. Karena beberapa alat menghitung satu *multiply-accumulate* sebagai dua operasi dan yang lain sebagai satu, angka GFLOPs hanya dapat dibandingkan jika dihitung dengan alat dan resolusi masukan yang sama `[VERIFIKASI: konvensi alat penghitung yang akan kamu pakai]`.

Parameter dan GFLOPs adalah ukuran teoretis, dan keduanya tidak otomatis menentukan kecepatan. FLOPs hanya mengukur kecepatan secara tidak langsung, karena waktu eksekusi juga dipengaruhi biaya akses memori, tingkat paralelisme, dan platform yang dipakai (Ma et al., 2018). Operasi dengan FLOPs kecil tetapi memindahkan banyak data, seperti konvolusi depthwise, dapat berjalan lebih lambat daripada perkiraan dari FLOPs-nya. GFLOPs dan FPS beberapa model *low-light* pada perangkat *edge* tidak berubah sebanding (Ren et al., 2023).

Hal ini relevan dengan perbandingan dua pendekatan. *Pipeline* dua tahap menjalankan dua jaringan sehingga citra hasil enhancer perlu disimpan di memori sebelum dibaca detektor, sedangkan model terintegrasi menjalankan satu jaringan tanpa citra perantara tetapi memiliki jumlah parameter yang berbeda dan modul *attention*. Apakah selisih GFLOPs kedua pendekatan sejalan dengan selisih latensi pada Raspberry Pi 5 tidak dapat disimpulkan dari angka teoretis, sehingga latensi diukur langsung dan dibandingkan dengan GFLOPs.

---

## Catatan untuk Abyan (hapus saat digabung)

**Apa yang baru, apa yang dipindah**
- Baru: paragraf pembuka 2.2.5, kalimat VRAM, definisi penggunaan CPU dan memori (paragraf terakhir 2.2.5.1), dan kalimat memori pada perbandingan dua pendekatan.
- Dipindah dari 2.2.8 lama: definisi latensi dan FPS (kalimat pertama dan terakhir paragraf latensi). Median, rata-rata, p95, dan sisanya tetap di 2.2.8 (jadi 2.2.7). Paragraf pertama 2.2.8 lama perlu dipangkas: buang "Latensi adalah ... satu frame" dan kalimat FPS, mulai dari "Waktu per frame berbeda...".
- Dipindah dari 2.2.5 dan 2.2.6 lama: sisanya tanpa perubahan klaim. Semua "bila" diganti "jika".

**Konsekuensi penomoran**
- 2.2.7 (INA219) menjadi 2.2.6, 2.2.8 (dasar pengukuran) menjadi 2.2.7.
- Nomor gambar tidak bergeser (Gambar 2.7 tetap). Nomor persamaan sudah disesuaikan setelah Persamaan (2.5) dan (2.6) lama di 2.2.4 dihapus: kuantisasi menjadi (2.5), MAC standar dan DWConv menjadi (2.6) dan (2.7), dan tiga persamaan INA219 menjadi (2.8) sampai (2.10).
- Rujukan yang perlu diubah: 2.2.4 baris 172 ("dibahas pada subbab 2.2.6" menjadi "2.2.5.3"). Cek juga rujukan "subbab 2.2.x" dari Bab 1 dan Bab 3.

**Persen CPU**
- Definisi di draf: total seluruh inti, 0 sampai 100% (acuan Megalingam et al., 2026). Pastikan alat pemantaumu juga menghasilkan angka dengan konvensi itu. Pembacaan per proses di beberapa alat bisa melewati 100% pada CPU multi-inti, dan Tabel 3.7 menulis "pemantauan proses inferensi". Jika yang kamu pakai per proses, bagi dengan jumlah inti (4) atau pakai pembacaan seluruh sistem. Saya belum memverifikasi alatnya.

**Sitasi**
- Sitasi hanya dari daftar pustaka yang sudah ada: Megalingam 2026, Jabbar 2026, Kong 2026, Ren 2023, Ma 2018, Jacob 2018, Raspberry Pi Ltd., Tom's Hardware, dan ONNX Runtime developers. Tidak ada literatur baru.
- Sitasi pada metrik (latensi, CPU, memori, suhu) saya ambil dari Tabel 3.7 apa adanya, belum saya cek ke isi paper masing-masing. Jika salah satu paper ternyata tidak mengukur metrik itu, hapus dari kurung sitasinya.
- Landasan teori memang tidak wajib menambah literatur baru jika klaimnya cukup ditopang yang sudah ada. Definisi CPU dan memori di atas adalah definisi umum, jadi tanpa sitasi pun masih aman.
