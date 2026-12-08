3.6.2 Pengujian Kinerja
	Pengujian kinerja mengevaluasi efisiensi kedua pendekatan pada Raspberry Pi 5 dengan menjalankan keduanya pada data uji yang sama, lalu mengukur latensi, daya, energi, suhu, serta penggunaan sumber daya. Penelitian ini tidak menetapkan target kinerja yang harus dicapai (3.4). Keluaran pengujian adalah nilai ukur setiap parameter untuk masing-masing pendekatan, dan sebuah sesi pengukuran hanya diterima apabila memenuhi kriteria sesi sah pada Tabel [XX].

Tabel [XX] Rancangan pengujian kinerja
No
Aspek yang diuji
Pertanyaan yang dijawab
Cara pengujian
Keluaran (pertimbangin perlu dimasukin atau ga ini)
Kriteria sesi sah
1
Latensi end-to-end
Berapa waktu yang dibutuhkan untuk memproses satu frame, dan berapa bagian setiap tahap?
Seluruh frame uji diproses berurutan dengan ukuran batch 1, waktu dicatat dengan penghitung waktu resolusi tinggi pada batas tahap
Median dan p95 latensi per sesi, latensi per tahap
Frame pemanasan tidak dihitung, tidak ada throttling
2
Daya aktif dan energi per frame
Berapa daya dan energi tambahan akibat inferensi?
INA219 membaca tegangan dan arus selama sesi, daya idle dicatat sebelum pemanasan
Daya aktif (W), energi per frame (mJ)
Galat INA219 diketahui (3.6.1), tidak ada undervoltage
3
Suhu dan sumber daya
Seberapa besar beban termal dan penggunaan CPU serta memori?
Suhu CPU, penggunaan CPU, dan memori proses inferensi dicatat selama sesi
Suhu rata-rata dan maksimum, CPU rata-rata (%), memori puncak (MB)
Status throttling bersih
4
Kestabilan hasil
Seberapa konsisten hasil antar-ulangan?
Sesi diulang [n] kali dengan urutan pendekatan yang diselang-seling dan jeda pendinginan
Median dan rentang antar-ulangan
Suhu awal tiap sesi seragam


Pengujian dilakukan pada kondisi yang sama untuk kedua pendekatan, sesuai kebutuhan nomor 5 sampai 9 pada Sub-bab 3.4. Raspberry Pi 5 dijalankan tanpa monitor dan perangkat masukan melalui akses SSH dari laptop, serta kamera dilepas agar tidak ada perangkat tambahan yang menarik daya. Frame data uji dimuat ke memori RAM sebelum sesi dimulai, sehingga waktu pembacaan berkas (file I/O) dan decoding tidak ikut terhitung dalam latensi pemrosesan model (Jabbar et al., 2026; Kong et al., 2026). Suhu ruangan dicatat pada awal sesi sebagai kontrol kondisi lingkungan.
Setiap ulangan terdiri atas lima kegiatan berurutan. Pertama, daya idle dicatat selama [t detik], yaitu daya dasar yang ditarik Raspberry Pi 5 saat menyala tanpa menjalankan model. Nilai ini dikurangkan dari daya saat inferensi agar daya aktif yang terukur murni mencerminkan beban komputasi model (Jabbar et al., 2026). Kedua, [n] frame pertama dijalankan sebagai fase pemanasan (warm-up) dan tidak dihitung dalam data latensi, karena frame awal cenderung lebih lambat akibat inisialisasi graph runtime serta mekanisme penyesuaian frekuensi CPU (Jabbar et al., 2026; Kong et al., 2026). Ketiga, seluruh frame uji diproses secara berurutan dengan ukuran batch 1 sambil mencatat waktu setiap tahap, daya aktif, dan suhu CPU (Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026). Keempat, status throttling sistem diperiksa, di mana ulangan yang mengalami kondisi undervoltage atau thermal throttling dibuang dan diulang untuk menghindari artefak pembengkakan latensi non-model (Jabbar et al., 2026). Kelima, Raspberry Pi 5 didiamkan selama interval pendinginan sampai suhu CPU kembali ke [nilai awal] agar ulangan berikutnya tidak dimulai dalam keadaan papan yang panas. Ulangan kedua pendekatan dijalankan secara bergantian (interleaving: A, B, A, B), sehingga fluktuasi suhu ruangan maupun akumulasi panas tidak menumpuk pada salah satu pendekatan saja (Hoefler dan Belli, 2015).
3.6.3 Pengujian Akurasi
	Pengujian akurasi dilakukan dengan menjalankan model terkuantisasi dari kedua pendekatan pada data uji yang sama dan menyimpan kotak pembatas keluarannya. Hasil tersebut dibandingkan dengan anotasi data uji menggunakan skrip evaluasi yang sama untuk kedua pendekatan di laptop, sehingga mAP@0.5 dihitung dengan cara yang identik. Karena model, data uji, dan skrip evaluasi bersifat tetap, mAP tidak memerlukan ulangan seperti pengukuran kinerja.

3.7 Parameter Evaluasi
	Kinerja kedua pendekatan dievaluasi dengan parameter pada Tabel [XX], yang terbagi atas efisiensi, akurasi, ukuran model, dan gabungan akurasi dengan efisiensi. Seluruh parameter dihitung dengan cara yang sama untuk kedua pendekatan pada data uji yang sama.

Tabel [XX] Parameter evaluasi
No
Parameter
Satuan
Sumber data
Referensi Acuan
1
Latensi end-to-end
ms
Log waktu per tahap pada program inferensi
Megalingam et al., 2026; Kong et al., 2026; Ren et al., 2023; Jabbar et al., 2026


2
Daya aktif
W
Pembacaan INA219
(Jabbar et al., 2026; Kong et al., 2026; Megalingam et al., 2026)


3
Energi per frame
mJ/frame
Daya aktif dan durasi sesi
(Kong et al., 2026; Jabbar et al., 2026)


4
Suhu CPU
°C
Sensor suhu internal
(Megalingam et al., 2026; Jabbar et al., 2026)


5
Penggunaan CPU dan memori
% dan MB
Pemantauan proses inferensi
(Megalingam et al., 2026; Jabbar et al., 2026; Kong et al., 2026)


6
mAP@0.5
–
Keluaran deteksi dan anotasi data uji
Everingham et al. (2010); Padilla et al. (2021)
7
Jumlah parameter dan GFLOPs
juta dan GFLOPs
Model terkuantisasi
Ma et al. (2018); Ren et al. (2023)
8
mAP per Joule
1/J
Parameter 3 dan 6
Jabbar et al. (2026)

