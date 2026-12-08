# Catatan: Risiko Kuantisasi INT8 pada CA-Zero-DCE++

Dicatat 1 Desember 2026. Catatan pribadi, bukan bagian naskah. Terkait butir C1 dan C2 (presisi enhancer) di `.claude/todo.md`.

## Bukti (bersumber)

Megalingam et al. (2026) hanya mengkuantisasi YOLOv8n, bukan enhancer-nya:

> "The quantization of YOLOv8n model was performed using post training static quantization and dynamic quantization after which it was implemented along with the modified Zero-DCE++"

Jadi belum ada bukti CA-Zero-DCE++ berjalan baik dalam INT8.

## Alasan teknis (penalaran, belum bersumber, perlu diuji)

1. **Galat menumpuk di iterasi kurva.** Kurva $E_n = E_{n-1} + \alpha\,E_{n-1}(1 - E_{n-1})$ diterapkan 4 kali berturut-turut. Galat pembulatan 8 bit pada peta parameter $\alpha$ ikut terbawa ke setiap iterasi.
2. **Wilayah gelap kehilangan gradasi.** Pada citra *low-light*, sebagian besar piksel berada di rentang nilai sempit dekat nol. Dengan 256 tingkat INT8, detail halus di wilayah gelap, yang justru ingin dipulihkan *enhancer*, paling mudah hilang.
3. **Keluarannya citra, bukan kelas.** Detektor masih toleran terhadap galat kecil karena yang penting kotak dan kelasnya benar. *Enhancer* menghasilkan nilai piksel, sehingga galat kecil langsung terlihat sebagai artefak (misalnya *banding*), lalu diteruskan ke detektor.
4. **Untungnya kecil.** Jaringannya hanya sekitar 10 ribu parameter dan bekerja pada citra yang diperkecil 12 kali. Penerapan kurva pada resolusi penuh adalah operasi per elemen, bukan konvolusi, sehingga percepatan INT8-nya terbatas. Risiko besar, manfaat kecil.

## Cara menguji di pengujian awal

Jalankan enhancer dalam FP32 dan INT8, lalu bandingkan:
- citra keluarannya (selisih atau PSNR antara keluaran FP32 dan INT8), dan
- mAP detektor setelah menerima citra tersebut.

Jika selisihnya kecil, INT8 aman dipakai. Jika tidak, enhancer tetap FP32 (sesuai rencana C1 dan C2).

## Jika ingin dipakai di naskah

Alasan 1 sampai 4 perlu dicarikan sumber dulu, atau ditulis sebagai dugaan yang diuji pada pengujian awal, bukan sebagai fakta.
