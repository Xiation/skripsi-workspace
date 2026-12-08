Dataset outdoor
Ya, ada beberapa yang perlu dipertimbangkan.

Kamera tetap terpakai. Di opsi "latih BDD100K, uji videoku", kamera merekam video uji. Ia hanya tidak tersambung ke Pi saat pengukuran, persis seperti rancangan Bab 3 sekarang.
400 sampai 500 frame-mu lebih bernilai sebagai data uji, bukan tambahan data latih, karena jumlahnya kecil sekali dibanding BDD100K. Frame uji wajib dianotasi, kalau tidak mAP tidak bisa dihitung.
Susunan yang kusarankan:
latih pada subset malam BDD100K (car, motor, person),
mAP dilaporkan pada validasi malam BDD100K (utama) dan rekamanmu (tambahan),
efisiensi cukup diukur pada satu set frame.
Risiko:
Motor jarang di BDD100K, padahal dominan di Indonesia.
Beda domain: dashcam luar negeri vs jalan Indonesia. Paper BDD100K juga mencatat selisih siang dan malam yang signifikan.
Melatih dua detektor dari nol di RTX 3050 6 GB atau Colab akan berat.
Lisensi BDD100K: sumber bertentangan (BSD-3 vs hanya riset). Cek di doc.bdd100k.com/license.html.
Rekaman sendiri: privasi wajah dan pelat, serta keselamatan saat merekam malam.
Alternatif lebih ringan: ExDark (7.363 citra, punya car, motorbike, people, dipakai Zheng), tapi tidak sepenuhnya sudut pandang jalan.

Langkah penentu: unduh label BDD100K, lalu hitung citra dan objek malam untuk tiga kelas itu. Angka tersebut yang memutuskan BDD100K atau ExDark.

Placeholder
Saran temanmu bagus untuk proposal, dengan satu syarat: tiap parameter harus punya cara penetapan. Tanpa itu penguji akan bertanya "ditentukan bagaimana?". Usulan untuk 3.6.1:

Dari pengujian awal ditetapkan parameter pengukuran berikut. Jumlah frame pemanasan ditentukan dari titik saat latensi per frame tidak lagi menunjukkan tren turun. Durasi pencatatan daya idle ditetapkan sampai rata-rata daya idle stabil. Jeda pendinginan antar-ulangan ditentukan dari waktu yang dibutuhkan suhu CPU untuk kembali mendekati suhu awal sesi. Laju cuplik pencatat dipilih agar setiap sesi memperoleh cukup sampel daya tanpa menambah beban CPU yang berarti. Jumlah thread ditetapkan sama untuk kedua pendekatan, dan jumlah ulangan ditentukan dari variasi latensi antar-ulangan sehingga cukup untuk membedakan kedua pendekatan.

Kata "stabil", "cukup", dan "berarti" masih bisa dikejar penguji. Jawabannya: ambangnya ditetapkan setelah pengujian awal.

context_handoff.md sudah diperbarui di bagian 0 dengan kedua jawaban ini sebagai keputusan yang masih menunggumu. Bab 1 dan Bab 3 tidak kuubah. Di sesi baru cukup ketik "baca context_handoff.md dulu".