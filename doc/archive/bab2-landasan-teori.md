# 2.2 Landasan Teori (draf 3, gaya Abyan)

Subbab ini menjelaskan teori yang mendasari penelitian, dimulai dari citra *low-light* dan dua pendekatan penanganannya (2.2.1). Selanjutnya dibahas komponen pipeline dua tahap, yaitu Zero-DCE++ dengan *channel attention* (2.2.2) dan YOLO11n (2.2.3), kemudian model terintegrasi TinyDark-YOLO (2.2.4). Bagian berikutnya menjelaskan perangkat dan cara menjalankan model (2.2.5), kompleksitas model (2.2.6), pengukuran daya (2.2.7), dan dasar pengukuran kinerja (2.2.8).

Penanda `[VERIFIKASI: ...]` berarti belum kuperiksa ke sumber primer, dan `[SITASI: ...]` berarti butuh sumber. Hapus setelah kamu cek.

Penanda `[GAMBAR 2.x ...]` berarti tempat yang bisa diisi gambar. Rumus di dekatnya belum kuhapus. Bila gambar dipakai, bagian yang bertanda `[BOLEH DIHAPUS ...]` bisa dibuang.

**Peta gambar**

| Gambar | Subbab | Isi | Sumber usulan | Rumus yang boleh dihapus bila gambar dipakai | Saranku |
|---|---|---|---|---|---|
| 2.1 | 2.2.1 | Alur pipeline dua tahap dan model terintegrasi | Gambarmu sendiri (digambar ulang tanpa panah miring) | Tidak ada | Disarankan |
| 2.2 | 2.2.2.1 | Kurva penyesuaian untuk beberapa nilai $\alpha$ | Buat sendiri (bisa kubuatkan) atau Guo et al. (2020) | Tidak ada, pelengkap (2.1) | Opsional |
| 2.3 | 2.2.2.1 | Arsitektur DCE-Net Zero-DCE++ (DWConv, downsample, upsample, penerapan kurva) | Li et al. (2021) | Tidak ada | Disarankan |
| 2.4 | 2.2.2.2 | Arsitektur CA-Zero-DCE++ beserta alur modul CA (GAP, GMP, shared MLP, sigmoid) | Megalingam et al. (2026), ditempel apa adanya (cek lisensi) | Tidak ada; pertahankan (2.3) dan (2.4) | Disarankan |
| 2.5 | 2.2.3 | Arsitektur YOLO11n (backbone, neck, head) | Dokumentasi Ultralytics atau makalah ringkasan arsitektur YOLO11 (cek lisensinya) | Daftar tiga bagian bisa diringkas | Disarankan |
| 2.6 | 2.2.4 | Posisi AGE, AIFI, LEHead pada TinyDark-YOLO | Zheng et al. (2026), dipakai apa adanya | Tidak ada; persamaan gamma dan *self-attention* sudah diringkas menjadi kalimat | Disarankan |
| 2.7 | 2.2.6 | Konvolusi standar dibanding DWConv | Cui et al. (2024), CC BY 4.0 | Persamaan MAC sudah dihapus, rasio dijelaskan di teks | Dipakai |
| 2.8 | Bab 3 | Skema pengukuran daya (dipindah ke Bab 3, lihat `simpanan-bab3-rancangan-sistem.md`) | Gambar sendiri | Tidak ada | Pindah ke Bab 3 |
| 2.9 | 2.2.8 | Sebaran latensi (median, rata-rata, p95) | Gambar sendiri | Tidak ada | Opsional |
| 2.10 | 2.2.8 | IoU dan kurva presisi terhadap *recall* | Gambar sendiri | Tidak ada | Opsional |

Persamaan (2.1), (2.2), (2.5), dan (2.6) sampai (2.9) sebaiknya tetap ada, karena dipakai langsung di analisis atau desain pengukuranmu.

---

## 2.2.1 Citra Low-Light dan Dua Pendekatan Penanganannya

Citra low-light ditandai oleh penurunan rasio sinyal terhadap derau (*signal-to-noise ratio*, SNR), kontras yang sangat rendah, distorsi warna, dan hilangnya detail tekstur pada wilayah bayangan akibat terbatasnya foton yang diterima sensor kamera (Loh & Chan, 2019; Bakshi & Aggarwal, 2024). Degradasi ini melemahkan fitur visual yang menjadi dasar deteksi, sehingga jaringan konvolusi standar sulit mengekstraksi peta fitur (*feature map*) yang representatif untuk deteksi objek. Literatur menangani masalah ini dengan dua pendekatan, yaitu pipeline dua tahap (*two-stage hybrid cascade*) dan model terintegrasi (*integrated single-stage model*) (Wang et al., 2023; Zheng et al., 2026). Pada pipeline dua tahap, peningkatan pencahayaan dilakukan secara terpisah oleh jaringan *enhancer* sebelum citra diteruskan ke detektor objek (Ren et al., 2023; Megalingam et al., 2026). Pada model terintegrasi, pemulihan dan penguatan fitur gelap ditanamkan ke dalam arsitektur detektor melalui modul khusus, sehingga ekstraksi fitur dan penajaman kontras berlangsung dalam satu lintasan inferensi (Zheng et al., 2026; Weng & Niu, 2025; Wu et al., 2026).

> **[GAMBAR 2.1: Alur kedua pendekatan]**
> Isi: frame masuk, lalu pipeline dua tahap (enhancer, detektor, NMS) dan model terintegrasi (satu jaringan, NMS), keluaran kotak dan kelas.
> Sumber: gambarmu sendiri (`alur_dua_pendekatan.png`, digambar ulang tanpa panah miring).
> Keterangan: "Gambar 2.1 Alur pipeline dua tahap dan model terintegrasi."

---

## 2.2.2 Zero-DCE++ dan Modifikasi Channel Attention (CA-Zero-DCE++)

### 2.2.2.1 Zero-DCE++

Peningkatan pencahayaan dengan Zero-DCE adalah metode peningkatan pencahayaan berbasis kurva, yaitu memodelkan penyesuaian kisaran dinamis citra sebagai fungsi kurva kuadratik berulang tanpa memerlukan citra acuan (*zero-reference learning*). Metode ini mula-mula bekerja dengan memperkirakan peta parameter kurva untuk setiap piksel menggunakan jaringan konvolusi ringan bernama DCE-Net, lalu menerapkan kurva tersebut secara berulang pada citra masukan. Metode ini kemudian dibuat lebih efisien pada Zero-DCE++ dengan modifikasi pada jenis konvolusi, resolusi citra yang diproses jaringan, dan cara peta parameter dipakai ulang (Guo et al., 2020; Li et al., 2021). Penyesuaian intensitas piksel dengan metode tersebut pada iterasi ke-$n$ dapat dirumuskan sebagai berikut:

$$E_0(x) = I(x), \qquad E_n(x) = E_{n-1}(x) + \alpha_n(x)\,E_{n-1}(x)\bigl(1 - E_{n-1}(x)\bigr), \quad n = 1, 2, \dots, N \tag{2.1}$$

di mana:
- $x$ adalah koordinat spasial piksel,
- $I(x)$ adalah citra masukan yang dinormalisasi pada rentang 0 hingga 1, dan $E_0(x)$ adalah keadaan awal iterasi yang sama dengan citra masukan,
- $E_n(x)$ adalah citra hasil iterasi ke-$n$, dan $E_N(x)$ adalah citra keluaran akhir,
- $N$ adalah jumlah iterasi kurva, yaitu delapan pada Zero-DCE (Li et al., 2021),
- $\alpha_n(x) \in [-1, 1]$ adalah peta parameter kurva. Nilai $\alpha_n(x) > 0$ mencerahkan piksel, $\alpha_n(x) < 0$ menggelapkannya, dan $\alpha_n(x) = 0$ mempertahankan intensitas asli.

> **[GAMBAR 2.2 (opsional): Kurva penyesuaian untuk beberapa nilai $\alpha$]**
> Isi: grafik $E_n$ terhadap $E_{n-1}$ untuk $\alpha$ negatif, nol, dan positif, memperlihatkan titik 0 dan 1 tetap. Bisa kubuatkan dengan matplotlib.
> Keterangan: "Gambar 2.2 Kurva penyesuaian kuadratik untuk beberapa nilai $\alpha$."
> Gambar ini pelengkap, Persamaan (2.1) tetap dipertahankan.

Peta parameter diestimasi oleh DCE-Net, yaitu jaringan yang terdiri atas tujuh lapisan konvolusi $3 \times 3$ dengan sambungan lompat simetris (*symmetric skip connections*) (Guo et al., 2020; Megalingam et al., 2026) `[VERIFIKASI: Gambar 2.4 dari Megalingam tidak menggambarkan sambungan lompat. Cek apakah teks paper menyebutnya; bila tidak, cabut sitasi Megalingam dari klausa ini dan beri keterangan bahwa Gambar 2.4 disederhanakan]`. Pada Zero-DCE, lapisan akhir memiliki 24 kernel dengan aktivasi Tanh sehingga menghasilkan 24 peta parameter, yaitu tiga kanal warna untuk masing-masing delapan iterasi (Guo et al., 2020; Li et al., 2021). Dibandingkan dengan Zero-DCE yang memiliki sekitar 79 ribu parameter dan sekitar 85 GFLOPs pada citra $1200 \times 900$, Zero-DCE++ menerapkan tiga efisiensi (Li et al., 2021):

1. *Depthwise Separable Convolution* (DWConv) menggantikan konvolusi standar, yaitu konvolusi depthwise $3 \times 3$ pada setiap kanal yang diikuti konvolusi pointwise $1 \times 1$, sehingga parameter dan jumlah operasi per lapisan berkurang. Jumlah parameter turun dari sekitar 79 ribu menjadi sekitar 10 ribu. Penghematan jumlah operasinya dijelaskan pada subbab 2.2.6.
2. DCE-Net bekerja pada citra masukan yang di-*downsample* dengan faktor 12 (*default*), sehingga jumlah operasi jaringan berkurang. Peta parameter yang dihasilkan kemudian diperbesar kembali ke ukuran citra asli, lalu kurva diterapkan pada citra beresolusi penuh.
3. Peta parameter yang sama dipakai pada seluruh iterasi (*parameter sharing*), sehingga $\alpha_n(x) = \alpha(x)$ untuk semua $n$ dan jaringan hanya menghasilkan 3 kanal, bukan 24.

Dengan perubahan tersebut, kompleksitas teoretis Zero-DCE++ sebesar 0,115 GFLOPs pada citra $1200 \times 900$ (Li et al., 2021).

> **[GAMBAR 2.3: Arsitektur DCE-Net pada Zero-DCE++]**
> Isi: citra masukan, downsample faktor 12, tujuh lapisan DWConv dengan sambungan lompat simetris, tiga peta parameter, upsample, lalu penerapan kurva berulang pada citra beresolusi penuh.
> Sumber usulan: Li et al. (2021), digambar ulang atau diadaptasi.
> Keterangan: "Gambar 2.3 Arsitektur DCE-Net pada Zero-DCE++. Diadaptasi dari Li et al. (2021)."
> Paragraf DCE-Net dan tiga butir efisiensi di atas tetap dipertahankan, gambar hanya melengkapi.

Pelatihan DCE-Net dilakukan tanpa citra acuan, sehingga kualitas citra keluaran dinilai oleh empat fungsi rugi (*loss functions*) yang digabungkan secara terbobot sebagai berikut (Guo et al., 2020; Li et al., 2021):

$$L_{total} = L_{spa} + L_{exp} + W_{col}\,L_{col} + W_{tvA}\,L_{tvA} \tag{2.2}$$

di mana:
- $L_{spa}$ (*spatial consistency loss*) mempertahankan selisih intensitas antar-wilayah bertetangga antara citra masukan dan keluaran, sehingga struktur spasial dan tepi objek terjaga,
- $L_{exp}$ (*exposure control loss*) mengukur jarak rata-rata intensitas tiap wilayah lokal ($16 \times 16$ piksel) terhadap nilai eksposur target $E = 0{,}6$ agar tidak terjadi *under-exposure* maupun *over-exposure*,
- $L_{col}$ (*color constancy loss*) meminimalkan selisih rata-rata antar-kanal RGB berdasarkan asumsi *Gray-World* untuk mencegah pergeseran warna (*color cast*), dengan bobot $W_{col} = 0{,}5$,
- $L_{tvA}$ (*illumination smoothness loss*) menerapkan penalti variasi total (*total variation penalty*) pada peta parameter $\alpha$ agar piksel bertetangga memperoleh penyesuaian yang serupa dan tidak muncul artefak, dengan bobot $W_{tvA} = 20$.

### 2.2.2.2 Modifikasi Channel Attention (CA-Zero-DCE++)

*Channel Attention* (CA) merupakan modul yang memberi bobot adaptif pada setiap kanal peta fitur, sehingga kanal yang kaya informasi diperkuat dan kanal yang kurang informatif, seperti kanal yang didominasi derau sensor, ditekan. Agar dapat dijalankan pada *Single Board Computer*, Zero-DCE++ dimodifikasi dengan menyisipkan modul CA pada DCE-Net, mengurangi jumlah iterasi kurva, dan menyesuaikan bobot fungsi rugi (Megalingam et al., 2026). Pada DCE-Net, modul CA ditempatkan setelah aktivasi ReLU pada masing-masing dari enam lapisan konvolusi pertama, sedangkan lapisan ketujuh yang beraktivasi Tanh dan menghasilkan peta parameter kurva tidak diberi modul CA (Gambar 2.4; Megalingam et al., 2026).

> **[GAMBAR 2.4: Arsitektur CA-Zero-DCE++]**
> Isi: tujuh lapisan DCE-Net dengan modul CA setelah ReLU pada enam lapisan pertama, lapisan ketujuh ber-Tanh tanpa CA.
> Sumber: Megalingam et al. (2026), ditempel apa adanya. Gambar ini sudah memuat kotak *Channel attention* yang merinci GAP, GMP, shared MLP, penjumlahan, dan sigmoid, sehingga tidak ada gambar terpisah untuk alur modul CA.
> Keterangan: "Gambar 2.4 Arsitektur CA-Zero-DCE++ beserta alur modul *Channel Attention*. Sumber: Megalingam et al. (2026)."
> `[VERIFIKASI: lisensi artikel Megalingam et al. (2026) di halaman jurnal (misalnya CC BY) sebelum gambar dipakai apa adanya, atau tanyakan ke Mas Lukman]`

Pembobot kanal pada keluaran lapisan ke-$l$ (kotak *Channel attention* pada Gambar 2.4) dapat dirumuskan sebagai berikut:

$$M_l = \sigma\bigl(\mathrm{MLP}(F_{l,\mathrm{avg}}) + \mathrm{MLP}(F_{l,\mathrm{max}})\bigr) \tag{2.3}$$

di mana:
- $F_l \in \mathbb{R}^{C \times H \times W}$ adalah peta fitur keluaran lapisan konvolusi ke-$l$ setelah ReLU,
- $F_{l,\mathrm{avg}}$ adalah hasil *Global Average Pooling* (GAP) pada $F_l$, yaitu vektor berukuran $C \times 1 \times 1$ yang menangkap informasi iluminasi rata-rata tiap kanal,
- $F_{l,\mathrm{max}}$ adalah hasil *Global Max Pooling* (GMP) pada $F_l$, yaitu vektor berukuran $C \times 1 \times 1$ yang menangkap respons paling menonjol tiap kanal, seperti tepi objek,
- $\mathrm{MLP}(\cdot) = W_{2}\,\mathrm{ReLU}(W_{1}\,\cdot)$ adalah *shared Multi-Layer Perceptron* dua lapis yang dipakai bersama oleh kedua jalur,
- $\sigma$ adalah fungsi Sigmoid, dan $M_l \in (0, 1)^{C \times 1 \times 1}$ adalah pembobot kanal.

Rancangan atensi kanal dengan dua jalur pooling ini serupa dengan modul atensi kanal pada CBAM (Woo et al., 2018). Peta fitur terbobot diperoleh dengan mengalikan pembobot dengan peta fitur awal, seperti pada persamaan berikut:

$$F_l' = F_l \odot M_l \tag{2.4}$$

di mana $\odot$ adalah perkalian elemen demi elemen (*element-wise*) antara $F_l$ dan $M_l$ untuk menghasilkan peta fitur terbobot $F_l'$ yang diteruskan ke lapisan berikutnya, yaitu *Improved Feature Map* pada Gambar 2.4. Gambar tersebut tidak menggambarkan langkah perkaliannya secara eksplisit, melainkan langsung menampilkan hasilnya.

> **[CATATAN, BOLEH DIHAPUS]** Persamaan (2.3) dan (2.4) kupertahankan karena CA bagian yang kamu tekankan dan gambar tidak memperlihatkan perkalian dengan $F_l$. Tidak ada rumus yang perlu dihapus di bagian ini.

Penggunaan CA pada DCE-Net bertujuan mengatasi derau sensor, yang umumnya tinggi pada citra *low-light*. Zero-DCE++ standar memperlakukan seluruh kanal fitur secara seragam, sehingga derau berisiko ikut teramplifikasi saat kurva iluminasi diestimasi. Dengan CA, kanal yang kaya isyarat struktur dan pencahayaan diberi bobot lebih tinggi, sedangkan kanal yang didominasi derau sensor ditekan, sehingga peta parameter kurva (*illumination map*) yang dihasilkan lebih halus (Megalingam et al., 2026). Secara analitis, variansi peta setelah penyisipan CA lebih kecil daripada sebelumnya, sehingga fluktuasi piksel berkurang dan galat rekonstruksi menurun (Megalingam et al., 2026).

Pengurangan jumlah iterasi kurva dari $n = 8$ menjadi $n = 4$ bertujuan mengurangi akumulasi *over-enhancement* berupa saturasi warna dan pembesaran derau yang dipicu iterasi berlebih (Megalingam et al., 2026). Pada analisis dengan *conceptual error model*, MSE teoretisnya sebesar 0,2653 pada $n = 4$ dan 0,3234 pada $n = 8$ (Megalingam et al., 2026). Karena kurva diterapkan pada citra beresolusi penuh, pengurangan iterasi juga mengurangi jumlah operasi penerapan kurva pada resolusi tersebut.

Penyesuaian target eksposur pada $L_{exp}$ dari $E = 0{,}6$ menjadi $E = 0{,}5$ bertujuan menjaga kecerahan menengah, karena nilai yang lebih kecil membuat citra redup dan nilai yang lebih besar membuatnya tampak terang secara tidak alami (Megalingam et al., 2026). Bobot $L_{tvA}$ dinaikkan dari 20 menjadi $W_{tvA} = 300$, yang dipilih dari rentang 200 sampai 400 karena memberikan keseimbangan terbaik antara kehalusan iluminasi, pelestarian tepi, dan mAP deteksi (Megalingam et al., 2026).

Penambahan modul CA menambah parameter dan operasi pada DCE-Net, sedangkan pengurangan iterasi mengurangi operasi penerapan kurva pada resolusi penuh. Kedua perubahan bekerja berlawanan arah pada biaya, sehingga dampak bersihnya pada latensi di Raspberry Pi 5 tidak dapat disimpulkan dari uraian ini.

---

## 2.2.3 Detektor Objek YOLO11n

Berbeda dengan detektor dua tahap yang lebih dulu mengusulkan wilayah kandidat (*region proposal*), YOLO memprediksi kotak pembatas (*bounding box*) dan kelas objek secara langsung dalam satu lintasan jaringan (Redmon et al., 2016). YOLO11 merupakan lanjutan pengembangan detektor objek satu tahap YOLO oleh Ultralytics, dengan blok `C3k2` yang menggantikan `C2f` pada *backbone* dan *neck* dari versi YOLO sebelumnya, serta modul perhatian spasial `C2PSA` sebagai tambahan (Jocher & Qiu, 2024; Khanam & Hussain, 2024). Arsitektur YOLO11 memiliki tiga bagian yang sama seperti model YOLO lainnya, yaitu *backbone*, *neck*, dan *head*, dengan blok penyusun yang diperbarui untuk meningkatkan efisiensi ekstraksi fitur (Khanam & Hussain, 2024) (Gambar 2.5). YOLO11 tersedia dalam lima ukuran model dengan jumlah parameter dan beban komputasi yang berbeda pada setiap ukuran, yaitu *nano* (n), *small* (s), *medium* (m), *large* (l), dan *extra-large* (x) (Jocher & Qiu, 2024).

> **[GAMBAR 2.5: Arsitektur YOLO11n]**
> Isi: masukan, backbone (C3k2, SPPF, C2PSA), neck (FPN dan PAN pada P3, P4, P5), head terpisah, keluaran kotak dan kelas.
> Sumber usulan: Khanam & Hussain (2024) atau dokumentasi Ultralytics. Cek lisensi gambar, atau gambar ulang dengan keterangan "Diadaptasi dari ...".
> Keterangan: "Gambar 2.5 Arsitektur YOLO11n."
>
> **[CATATAN, BOLEH DIHAPUS]** Gambar sengaja diletakkan tepat setelah kalimat yang pertama merujuknya, supaya tiga paragraf di bawah dibaca sambil melihat gambar. Tidak ada rumus yang dihapus di bagian ini.

*Backbone* mengubah citra masukan menjadi peta fitur pada beberapa tingkat resolusi. Citra diperkecil bertahap oleh lapisan konvolusi, dan blok `C3k2` mengekstraksi fitur pada tiap tingkat dengan komputasi yang lebih hemat daripada blok pendahulunya (Khanam & Hussain, 2024). Pada ujung *backbone*, `SPPF` menggabungkan hasil *max pooling* berurutan sehingga fitur dari beberapa ukuran medan pandang terwakili dalam satu peta (Jocher & Qiu, 2024). Setelah itu, `C2PSA` menambahkan perhatian spasial, yaitu pembobotan posisi pada peta fitur yang lebih informatif (Khanam & Hussain, 2024). Keluaran *backbone* pada tiga tingkat resolusi, yang disebut P3, P4, dan P5, diteruskan ke *neck* (Jocher & Qiu, 2024).

Neck menggabungkan fitur dari ketiga skala itu agar setiap skala memuat makna semantik sekaligus detail posisi. Pada jalur atas-ke-bawah, peta beresolusi rendah yang kaya makna diperbesar lalu digabung dengan peta beresolusi lebih tinggi, seperti pada Feature Pyramid Network (FPN) (Lin et al., 2017). Pada jalur bawah-ke-atas, peta beresolusi tinggi yang kaya detail posisi diperkecil lalu digabung kembali ke peta beresolusi rendah, seperti pada Path Aggregation Network (PAN) (Liu et al., 2018). Dengan dua jalur ini, peta fitur pada setiap skala memuat makna semantik tingkat tinggi sekaligus sinyal lokasi dari lapisan yang lebih dangkal, dan setiap penggabungan diolah oleh blok C3k2 (Khanam & Hussain, 2024; Jocher & Qiu, 2024).


Head mengubah peta fitur pada tiap skala menjadi prediksi kotak dan kelas. Head ini bersifat anchor-free, yaitu kotak diprediksi langsung dari setiap posisi pada peta fitur tanpa kotak acuan (anchor) yang ditetapkan lebih dulu, dan decoupled, yaitu cabang untuk kotak dan cabang untuk kelas dipisah dengan lapisan masing-masing. Jarak dari titik grid ke setiap sisi kotak diprediksi sebagai distribusi peluang atas 16 nilai diskret (distribution focal loss, reg_max = 16), dan jarak akhirnya diambil sebagai nilai harapan dari distribusi tersebut (Li et al., 2020; Jocher & Qiu, 2024.).


Keluaran mentah detektor berupa banyak kotak kandidat berskor, termasuk beberapa kotak untuk objek yang sama. Sebagai contoh, pada masukan 640  640 dengan stride 8. 16, dan 32, peta fitur berukuran 80  80 , 40 40, dan 20 20. Setiap posisi menghasilkan satu kotak, sehingga totalnya 8400 kandidat. Non-maximum suppression (NMS) menyaring kandidat tersebut dengan mengurutkan kotak berdasarkan skor, mempertahankan kotak berskor tertinggi, lalu membuang kotak lain yang tumpang tindih dengan kotak itu jika nilai tumpang tindihnya melebihi ambang tertentu. Tumpang tindih tersebut diukur dengan Intersection over Union (IoU), yaitu luas irisan dua kotak dibagi luas gabungannya. IoU bernilai 0 jika kedua kotak tidak bertemu dan 1 jika keduanya sama persis, sehingga kotak dengan IoU tinggi terhadap kotak berskor tertinggi dianggap menandai objek yang sama.


YOLO11 tersedia dalam lima ukuran model dengan jumlah parameter dan beban komputasi yang berbeda pada setiap ukuran, yaitu nano (n), small (s), medium (m), large (l), dan extra-large (x) (Jocher & Qiu, 2024). Di antara kelima ukuran YOLO11 tersebut, varian YOLO11n memiliki jumlah parameter dan GFLOPs terendah dibandingkan varian lainnya (Jocher & Qiu, 2024). Menurut dokumentasi Ultralytics, YOLO11n memiliki sekitar 2,6 juta parameter dan 6,5 GFLOPs pada masukan  640  640 dan 80 kelas COCO (Jocher & Qiu, 202). Jumlah parameter dan GFLOPs bergantung pada jumlah kelas dan cara penghitungan.

---

## 2.2.4 TinyDark-YOLO

TinyDark-YOLO adalah model deteksi objek berbasis YOLO11n yang menangani cahaya rendah langsung di dalam jaringan detektor itu sendiri, tanpa enhancer terpisah dan tanpa citra perantara di antara dua jaringan (Zheng et al., 2026). Model ini mengganti lapisan konvolusi pertama pada backbone dengan AGE, modul SPPF di ujung backbone dengan AIFI, dan head dengan LEHead (Zheng et al., 2026).

> **[GAMBAR 2.6: Arsitektur TinyDark-YOLO]**
> Isi: YOLO11n dengan AGE menggantikan konvolusi pertama, AIFI menggantikan SPPF di ujung backbone, dan LEHead menggantikan head.
> Sumber: Zheng et al. (2026), dipakai apa adanya tanpa modifikasi (lisensi CC BY-NC-ND 4.0).
> Keterangan: "Gambar 2.6 Arsitektur TinyDark-YOLO. Sumber: Zheng et al. (2026)."

Adaptive Gamma Enhancement (AGE) menggantikan lapisan konvolusi pertama pada backbone. Citra masukan diperkecil menjadi 256×256, lalu sebuah CNN kecil bernama CNN-Gamma memperkirakan satu koefisien gamma dari citra tersebut. Koefisien itu dipakai untuk mengoreksi kecerahan citra beresolusi asli, dan hasilnya diteruskan ke konvolusi 3×3 (Zheng et al., 2026). CNN-Gamma terdiri atas lima blok konvolusi dan dua lapisan fully connected dengan sekitar 165 ribu parameter, dan dilatih bersama detektor melalui loss deteksi (Zheng et al., 2026). Koreksi gamma memangkatkan nilai piksel (pada rentang 0 sampai 1) dengan koefisien γ yang dibatasi pada [0,01;0,99]. Karena γ<1, piksel gelap terangkat lebih banyak daripada piksel terang sehingga citra menjadi lebih cerah (Zheng et al., 2026).

Attention-based Intra-scale Feature Interaction (AIFI) menggantikan SPPF di ujung backbone. Modul yang berasal dari RT-DETR (Zhao et al., 2024) ini menerapkan transformer encoder satu skala dengan multi-head self-attention pada fitur tertinggi (P5), sehingga konteks global pada citra dapat dimodelkan (Zheng et al., 2026). Self-attention menghitung hubungan setiap posisi pada peta fitur dengan semua posisi lainnya (Vaswani et al., 2017). Biaya perhitungan self-attention naik kuadratik terhadap jumlah posisi, tetapi AIFI hanya bekerja pada fitur tingkat tertinggi yang paling kecil, sehingga biaya komputasinya berkurang (Vaswani et al., 2017; Zheng et al., 2026).

Lite Efficient Head (LEHead) memasang dua lapis group convolution 3×3 pada setiap skala (P3, P4, dan P5), menggantikan depthwise convolution pada head YOLO11. Pada group convolution, kanal dibagi menjadi G=C/16 kelompok dan tiap kelompok dikonvolusi sendiri, sehingga biaya operasinya 1/G dari konvolusi standar. Tujuannya menangkap konteks lokal dan kontur objek redup sekaligus menekan jumlah operasi (Zheng et al., 2026).

TinyDark-YOLO dilaporkan memiliki 3,10 juta parameter dan 5,8 GFLOPs pada masukan 640×640, dengan mAP@0,5 sebesar 67,20% pada ExDark dibandingkan 64,81% pada YOLO11n yang memiliki 2,58 juta parameter dan 6,3 GFLOPs. Kedua model dilatih dari awal tanpa bobot pralatih pada pembagian data yang sama (Zheng et al., 2026). Pada GPU RTX 5060 dengan PyTorch, TinyDark-YOLO mencapai 415,0 FPS dan YOLO11n 457,3 FPS (Zheng et al., 2026), sehingga GFLOPs yang lebih sedikit tidak menghasilkan kecepatan yang lebih tinggi. Kecepatan pada CPU Raspberry Pi 5 belum diketahui dan menjadi bagian yang diuji pada penelitian ini.

---

## 2.2.5 Optimasi Inferensi: ONNX Runtime dan Kuantisasi INT8

Pada perangkat tepi seperti *Single Board Computer* (SBC), sumber daya komputasi terbatas dan umumnya tidak ada GPU khusus, sehingga detektor objek perlu dioptimasi untuk menyeimbangkan akurasi, waktu inferensi, dan ukuran model (Jabbar et al., 2026).
ONNX adalah format terbuka untuk menyimpan model jaringan saraf sebagai graf operator, sehingga model yang dilatih di satu kerangka kerja dapat dijalankan di tempat lain `[SITASI: ONNX untuk definisi format]`. ONNX Runtime adalah mesin yang menjalankan model ONNX, termasuk pada CPU, dan menerapkan optimasi graf seperti *constant folding* dan *node fusion* saat sesi inferensi dibuat (ONNX Runtime developers, n.d.-a). Pembuatan sesi membawa biaya inisialisasi yang tidak ada pada lintasan berikutnya, sehingga beberapa frame pertama dapat dibuang sebagai frame pemanasan.

Kuantisasi adalah proses menyimpan bobot dan aktivasi dalam bilangan bulat 8 bit (INT8) sebagai ganti bilangan desimal 32 bit (FP32), sehingga ukuran model mengecil dan operasi dapat dijalankan dengan instruksi bilangan bulat. Nilai desimal dipetakan ke bilangan bulat dengan pemetaan afin berikut (Jacob et al., 2017; ONNX Runtime developers, n.d.-b):

$$x_{fp32} = s\,(x_{int8} - z) \tag{2.5}$$

di mana:
- $x_{fp32}$ adalah nilai desimal asli,
- $x_{int8}$ adalah nilai bilangan bulat 8 bit hasil kuantisasi,
- $s$ adalah skala yang memetakan rentang desimal ke rentang 8 bit,
- $z$ adalah titik nol (*zero point*) yang memastikan nilai nol tetap dapat dinyatakan secara tepat, penting karena padding nol umum pada konvolusi.

Kuantisasi statis menghitung $s$ dan $z$ untuk aktivasi di muka dengan menjalankan model pada data kalibrasi, lalu nilai itu dipakai tetap pada semua masukan. Metode ini dianjurkan untuk model konvolusional (ONNX Runtime developers, n.d.-b). Pada YOLOv8n, kuantisasi INT8 statis pasca-pelatihan dengan 50 citra kalibrasi menurunkan ukuran model dari 6 MB menjadi 3,3 MB dan waktu inferensi pada Raspberry Pi 5 dari 317 ms menjadi 191 ms (Megalingam et al., 2026).

INT8 dapat mempercepat inferensi, tetapi percepatannya bergantung pada model dan perangkat kerasnya, dan pembulatan ke 8 bit dapat menurunkan akurasi (ONNX Runtime developers, n.d.-b). Pada detektor ringan, kuantisasi INT8 pasca-pelatihan dilaporkan mengecilkan model hingga 3,8 kali dan menurunkan latensi hingga 3 kali, dengan kehilangan akurasi yang terukur (Jabbar et al., 2026).

---

## 2.2.6 Kompleksitas Model: Parameter, GFLOPs, dan Latensi

Jumlah parameter adalah banyaknya bobot yang dapat dilatih pada model, dan jumlah ini menentukan ukuran model di memori. GFLOPs (miliar operasi *floating point*) menyatakan jumlah operasi untuk memproses satu masukan, dan pada jaringan konvolusional didominasi oleh operasi *multiply-accumulate* (MAC) pada lapisan konvolusi. Konvolusi standar memakai satu kernel berukuran $k \times k \times C_{in}$ untuk setiap kanal keluaran, sedangkan *depthwise separable convolution* (DWConv) memecahnya menjadi konvolusi *depthwise* $k \times k$ pada setiap kanal masukan yang diikuti konvolusi *pointwise* $1 \times 1$ (Gambar 2.7).

> **[GAMBAR 2.7: Konvolusi standar dibanding Depthwise Separable Convolution]**
> Isi: konvolusi standar satu tahap dibanding konvolusi depthwise per kanal yang diikuti konvolusi pointwise $1 \times 1$.
> Sumber: Cui et al. (2024), dipakai apa adanya dengan atribusi (lisensi CC BY 4.0).
> Keterangan: "Gambar 2.7 Perbandingan konvolusi standar dan depthwise separable convolution. Sumber: Cui et al. (2024)."

Dengan pemecahan ini, rasio jumlah MAC DWConv terhadap konvolusi standar adalah $1/C_{out} + 1/k^{2}$, dengan $k$ adalah ukuran kernel dan $C_{out}$ adalah jumlah kanal keluaran. Untuk $k = 3$ dan $C_{out} = 32$, rasionya sekitar 0,14, atau sekitar tujuh kali lebih sedikit operasi. Pada Zero-DCE++, DWConv menjelaskan sebagian besar penurunan parameter, sedangkan penurunan GFLOPs terutama berasal dari pengecilan citra masukan (Li et al., 2022). Sebagian penelitian mendefinisikan FLOPs sebagai jumlah operasi *multiply-add*, sehingga satu MAC dihitung sebagai satu operasi (Ma et al., 2018). Penelitian lain menghitungnya sebagai dua operasi (Jabbar et al., 2026), sehingga angka GFLOPs hanya dapat dibandingkan jika dihitung dengan alat dan resolusi masukan yang sama.

Parameter dan GFLOPs adalah ukuran teoretis, dan keduanya tidak otomatis menentukan kecepatan. FLOPs hanya mengukur kecepatan secara tidak langsung, karena waktu eksekusi juga dipengaruhi biaya akses memori, tingkat paralelisme, dan platform yang dipakai (Ma et al., 2018). Operasi dengan FLOPs kecil tetapi memindahkan banyak data, seperti konvolusi depthwise, dapat berjalan lebih lambat daripada perkiraan dari FLOPs-nya (Ma et al., 2018). GFLOPs dan FPS beberapa model *low-light* pada perangkat *edge* tidak berubah sebanding (Ren et al., 2023). Pada SoC *edge* berdaya komputasi rendah, latensi inferensi juga lebih berkorelasi dengan akurasi model (mAP) daripada dengan FLOPs atau jumlah parameter (Kong et al., 2026). Pada GPU yang sama, TinyDark-YOLO dengan 5,8 GFLOPs mencapai 415,0 FPS, sedangkan YOLO11n dengan 6,3 GFLOPs mencapai 457,3 FPS (Zheng et al., 2026).

Pipeline dua tahap menjalankan dua jaringan sehingga citra hasil *enhancer* perlu disimpan di memori sebelum dibaca detektor. Model terintegrasi menjalankan satu jaringan tanpa citra perantara, tetapi membawa modul *attention* dan jumlah parameter yang berbeda dari pipeline dua tahap. Apakah selisih GFLOPs kedua pendekatan sejalan dengan selisih latensi pada Raspberry Pi 5 tidak dapat disimpulkan dari angka teoretis, sehingga latensi diukur langsung dan dibandingkan dengan GFLOPs.

---

## 2.2.7 Pengukuran Daya dan Efisiensi Energi

Daya listrik searah yang ditarik perangkat adalah hasil kali tegangan dan arus pada jalur catu dayanya:

$$P = V\,I \tag{2.6}$$

di mana $P$ adalah daya (W), $V$ adalah tegangan (V), dan $I$ adalah arus (A).

Daya yang terbaca pada jalur catu daya mencakup seluruh perangkat, tidak hanya kerja model. Karena itu, daya diukur pada dua kondisi, yaitu daya diam (*idle power*) saat perangkat menyala tanpa inferensi dan daya saat inferensi (*loaded power*) selama inferensi berlangsung (Jabbar et al., 2026). Selisih keduanya disebut daya dinamis, yaitu daya tambahan yang ditarik selama inferensi berlangsung (Jabbar et al., 2026):

$$P_{dinamis} = P_{loaded} - P_{idle} \tag{2.7}$$

Dari daya tersebut dihitung energi per inferensi, yaitu daya rata-rata selama inferensi dikalikan latensi satu inferensi (Jabbar et al., 2026; Kong et al., 2026):

$$E_{inf} = P_{loaded}\,t_{inf} \tag{2.8}$$

di mana $E_{inf}$ adalah energi per inferensi (J) dan $t_{inf}$ adalah latensi satu inferensi (s). Daya rata-rata itu dapat diukur dengan alat ukur eksternal pada jalur catu daya selama inferensi berkelanjutan (Kong et al., 2026). Nilai energinya biasa dilaporkan dalam milijoule dengan mengalikannya dengan 1000 (Jabbar et al., 2026).

Model yang lebih akurat belum tentu hemat energi, sehingga akurasi dan energi perlu dinilai bersama. mAP per Joule adalah ukuran yang membagi akurasi dengan energi per inferensi, yaitu akurasi yang diperoleh per satuan energi, dan diperkenalkan untuk menilai detektor di perangkat *edge* (Jabbar et al., 2026):

$$\text{mAP per Joule} = \frac{\text{mAP@0,5}}{E_{inf}} \tag{2.9}$$

dengan $E_{inf}$ dalam joule. Karena berupa rasio, model yang akurasinya jauh lebih rendah tetap dapat memperoleh nilai tinggi jika energinya cukup kecil, sehingga ukuran ini lebih tepat dipakai sebagai pembanding tambahan daripada kriteria utama.

---

## 2.2.8 Dasar Pengukuran Kinerja

Latensi adalah waktu yang dibutuhkan untuk memproses satu frame, sehingga satu frame menghasilkan satu nilai waktu dan satu sesi menghasilkan sebaran nilai. Waktu per frame berbeda dari frame ke frame karena penjadwalan sistem operasi, kondisi cache, dan perubahan frekuensi CPU, sehingga latensi dilaporkan sebagai ringkasan dari seluruh frame. Median adalah nilai tengah, yaitu separuh frame lebih cepat dan separuh lebih lambat, dan tidak banyak berubah oleh beberapa frame yang sangat lambat. Rata-rata sebaliknya tertarik oleh frame seperti itu. Persentil ke-$p$ adalah nilai yang tidak dilampaui oleh $p$ persen frame, sehingga p95 menggambarkan latensi pada frame yang lambat. Benchmark inferensi standar melaporkan latensi sebagai persentil (Reddi et al., 2020), dan pemeriksaan apakah rata-rata atau median sesuai untuk data yang diukur dianjurkan (Hoefler & Belli, 2015). Laju proses (FPS) adalah kebalikan dari latensi, sehingga latensi 50 ms setara dengan 20 FPS.

> **[GAMBAR 2.9 (opsional): Sebaran latensi dan ringkasannya]**
> Isi: histogram latensi per frame dengan garis median, rata-rata, dan p95, memperlihatkan rata-rata tertarik oleh frame yang lambat. Bisa kubuatkan dengan data ilustrasi, atau nanti dengan data pengujian awalmu.
> Keterangan: "Gambar 2.9 Contoh sebaran latensi per frame beserta median, rata-rata, dan persentil ke-95."

*Intersection over Union* (IoU) adalah ukuran tumpang tindih antara kotak prediksi dan kotak anotasi, yaitu luas irisan dibagi luas gabungan keduanya. Nilainya 0 bila kotak tidak bertemu dan 1 bila kotak sama persis. Sebuah deteksi dianggap benar bila kelasnya sesuai dan IoU-nya melebihi ambang, yaitu 0,5 pada PASCAL VOC, dan bila ada beberapa deteksi pada objek yang sama, satu dihitung benar dan sisanya dihitung salah (Everingham et al., 2010). Rumus IoU dan metrik berikutnya ada pada subbab 3.7.4.

Dari hasil deteksi dihitung jumlah deteksi benar (*true positive*, TP), deteksi salah (*false positive*, FP), dan objek yang terlewat (*false negative*, FN). Presisi menyatakan seberapa banyak dari deteksi yang dibuat benar, dan *recall* menyatakan seberapa banyak dari objek yang ada berhasil ditemukan. Keduanya saling tarik: menurunkan ambang skor menemukan lebih banyak objek (*recall* naik) tetapi menambah deteksi salah (presisi turun). Bila ambang skor digeser dari tinggi ke rendah, diperoleh kurva presisi terhadap *recall*. *Average precision* (AP) adalah luas di bawah kurva tersebut untuk satu kelas, dan *mean average precision* (mAP) adalah rata-rata AP seluruh kelas. Notasi "@0,5" berarti IoU 0,5 dipakai sebagai ambang kebenaran deteksi, berbeda dengan mAP@0,5:0,95 pada COCO yang merata-ratakan mAP pada beberapa ambang IoU sehingga angkanya tidak dapat dibandingkan langsung. Cara menghitung luas di bawah kurva (interpolasi 11 titik, 101 titik, atau integral) berbeda antar-pustaka dan dapat mengubah nilai yang dilaporkan (Padilla et al., 2021), sehingga kedua pendekatan dievaluasi dengan skrip yang sama.

> **[GAMBAR 2.10 (opsional): IoU dan kurva presisi terhadap *recall*]**
> Isi: (a) dua kotak yang bertumpang tindih dengan area irisan dan gabungan diberi warna, (b) kurva presisi terhadap *recall* dengan area di bawah kurva diarsir sebagai AP.
> Sumber usulan: gambar sendiri.
> Keterangan: "Gambar 2.10 (a) Ilustrasi IoU. (b) Kurva presisi terhadap *recall* dan AP."

Pengukuran pada perangkat nyata tidak deterministik, karena hasil dapat bergeser oleh suhu, proses latar, dan kondisi daya. Satu kali pengukuran karenanya tidak cukup untuk menyatakan selisih dua pendekatan, sehingga pengukuran diulang beberapa kali dan hasilnya dilaporkan sebagai median dan rentang antar-ulangan. Bila rentang dua pendekatan saling tumpang, selisih yang terukur tidak dapat dibedakan dari variasi pengukuran. Penelitian ini tidak menggunakan uji hipotesis statistik, sehingga selisih disajikan dengan nilai absolut kedua pendekatan dan keterbatasannya dibahas pada Bab 4 (Hoefler & Belli, 2015).

---

## Daftar pustaka tambahan 2.2 (format sementara)

Entri yang sudah ada di daftar pustaka 3.7 tidak diulang di sini. Entri baru:

Guo, C., Li, C., Guo, J., Loy, C. C., Hou, J., Kwong, S., & Cong, R. (2020). Zero-reference deep curve estimation for low-light image enhancement. *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 1780–1789. `[VERIFIKASI]`

Jacob, B., Kligys, S., Chen, B., Zhu, M., Tang, M., Howard, A., Adam, H., & Kalenichenko, D. (2018). Quantization and training of neural networks for efficient integer-arithmetic-only inference. *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2704–2713. `[VERIFIKASI]`

Jocher, G., & Qiu, J. (2024). *Ultralytics YOLO11*. `[VERIFIKASI: samakan dengan entri di Bab 3]`

Li, C., Guo, C., & Loy, C. C. (2021). Learning to enhance low-light image via zero-reference deep curve estimation. *IEEE Transactions on Pattern Analysis and Machine Intelligence*. `[VERIFIKASI: volume, nomor, halaman, tahun terbit cetak]`

ONNX Runtime developers. (n.d.). *Quantize ONNX models*. ONNX Runtime documentation. https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html `[VERIFIKASI: tanggal akses]`

Redmon, J., Divvala, S., Girshick, R., & Farhadi, A. (2016). You only look once: Unified, real-time object detection. *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 779–788. `[VERIFIKASI]`

Texas Instruments. (n.d.). *INA219 zero-drift, bidirectional current/power monitor with I2C interface* (SBOS448G). `[VERIFIKASI]`

Tom's Hardware. (2023). *Raspberry Pi 5 review*. `[VERIFIKASI: penulis dan tanggal]`

Ultralytics. (n.d.). *YOLO architecture guide*. https://docs.ultralytics.com/guides/yolo-architecture `[VERIFIKASI: tanggal akses]`

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. *Advances in Neural Information Processing Systems, 30*. `[VERIFIKASI]`

Woo, S., Park, J., Lee, J.-Y., & Kweon, I. S. (2018). CBAM: Convolutional block attention module. *Proceedings of the European Conference on Computer Vision (ECCV)*, 3–19. `[VERIFIKASI]`

Zhao, Y., Lv, W., Xu, S., Wei, J., Wang, G., Dang, Q., Liu, Y., & Chen, J. (2024). DETRs beat YOLOs on real-time object detection. *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*. `[VERIFIKASI]`

Zheng, [inisial], Chen, [inisial], & Zhang, [inisial]. (2026). TinyDark-YOLO for adaptive and lightweight object detection in low-light conditions. *Scientific Reports, 16*, 25712. `[VERIFIKASI: inisial penulis]`

Yang belum punya entri di draf mana pun: Loh & Chan (2019), Bakshi & Aggarwal (2024), Wang et al. (2023), Weng & Niu (2025), Wu et al. (2026) dari 2.2.1, dari 2.2.1.

---

## Catatan penulis

1. **Gaya.** Semua subbab sekarang memakai polamu: definisi "X adalah ..., yaitu/sehingga ...", alur dengan sitasi di akhir kalimat, persamaan dengan pengantar "dapat dirumuskan sebagai berikut:", dan daftar "di mana:". Frasa "yang artinya" sudah kuganti di semua tempat dengan "yaitu", "sehingga", atau "dengan cara" sesuai fungsi kalimatnya. 2.2.1 kubiarkan persis versimu. 2.2.8 sengaja tanpa daftar "di mana:" karena rumusnya sudah di 3.7 (tidak duplikat).
2. **Sitasi.** Mengikuti gayamu: "&" dalam kurung, "dan" dalam kalimat, dan nama penulis tidak membuka kalimat: argumen dulu, sitasi di akhir, "et al." untuk tiga penulis atau lebih, dan "(n.d.)" untuk sumber tanpa tahun.
3. **Angka YOLO11n berbeda dengan Bab 3.** Dokumentasi: sekitar 2,6 juta parameter dan 6,5 GFLOPs (sementara dipakai di 2.2.3). Bab 3.5.3.1: 2,58 juta dan 6,3. Pilih satu sumber supaya Bab 2.1, 2.2, dan 3.5 konsisten.
4. **Persamaan (2.6) sampai (2.9) di 2.2.7 berdekatan dengan (3.3) sampai (3.5) dan (3.11) di Bab 3.** Boleh biarkan, atau ubah 3.7.2 menjadi merujuk ke Bab 2.
5. **Tom's Hardware** dipakai karena dokumentasi resmi Raspberry Pi tidak bisa kubuka. Sumber sekunder.
6. **Rincian AGE, AIFI, LEHead** masih dari file verifikasimu dan Bab 3, belum kucek ke paper. Dua kalimat tentang kemiripan AGE dengan Zero-DCE++ yang ada di draf 1 kuhapus dari versi ini.
7. **"(two-stage hybrid cascade)" dan "integrated single-stage model"** di 2.2.1 kubiarkan seperti versimu. Pastikan istilah itu memang dari paper yang dikutip.
8. **Gambar.** Peta di awal berisi 10 usulan gambar. Gambar yang diambil dari paper lain hanya aman ditempel apa adanya bila lisensinya terbuka (misalnya CC BY) dan sumbernya disebut. Aku tidak mengecek lisensi Li et al., Megalingam et al., Zheng et al., dan Ultralytics. Gambar Megalingam (arsitektur CA-Zero-DCE++) akan ditempel apa adanya dengan keterangan "Sumber: ...", jadi lisensinya perlu dicek. Untuk gambar lain, cara paling aman adalah menggambar ulang sendiri dengan keterangan "Diadaptasi dari ...". Setiap gambar tetap perlu dirujuk dari teks ("Gambar 2.x menunjukkan ...") dan diberi satu paragraf yang menuntun pembaca.
9. **Teks efisiensi Zero-DCE++ (2.2.2.1)** sudah kuperbarui sesuai perbaikan terakhir kita: DWConv kini bersumber langsung dari Li et al. (paper menyebut "sekitar 10 ribu", angka 10.561 dan sitasi MobileIE dibuang), "faktor 12 (*default*)", kalimat bahwa kurva diterapkan pada citra beresolusi penuh, dan "bukan 24".
10. **2.2.3 ditulis ulang di draf 3** dengan pola paragraf: pembuka dari versimu, lalu paragraf *backbone*, *neck*, dan *head* masing-masing dibuka pernyataan pendek. Tiga hal belum diputuskan: (a) paragraf IoU di 2.2.8 sekarang mengulang penjelasan IoU di 2.2.3, jadi bisa dipendekkan menjadi satu kalimat rujukan ke 2.2.3; (b) tiga sitasi opsional (Lin et al., 2017 untuk FPN; Liu et al., 2018 untuk PAN; Li et al., 2020 untuk DFL) belum masuk daftar pustaka; (c) angka YOLO11n masih beda dengan Bab 3.
