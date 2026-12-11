# Rencana

Dibuat 11 Desember 2026. Folder ini berisi rencana kerja, bukan naskah. Isinya boleh berubah kapan saja.

| Berkas | Isi |
|---|---|
| [rencana-penelitian.md](rencana-penelitian.md) | Tahapan skripsi: sebelum sempro, sesudah sempro, dan prioritasnya |
| [rencana-portofolio.md](rencana-portofolio.md) | Proyek pipeline inferensi C++ dan materi belajarnya, bertahap |
| [desain-sistem-awal.md](desain-sistem-awal.md) | Sketsa arsitektur dan opsi pola desain untuk antarmuka backend inferensi |

## Prinsip urutan

1. Skripsi lebih dulu. Portofolio tidak boleh memakan jatah waktu skripsi.
2. Prototipe dan kerangka di Python. Ia jadi acuan perilaku dan sumber tes emas.
3. Logika tahap dipisah dari cara menjalankannya: skripsi memakai penjalan berurutan, portofolio memakai penjalan multi-thread.
4. C++ menyusul, dibangun di laptop dulu, lalu dikompilasi untuk Pi.

## Garis waktu kasar

| Periode | Skripsi | Portofolio |
|---|---|---|
| Desember 2026 sampai sempro (awal Januari 2027) | Persiapan sempro, uji kelayakan INT8 di Pi, kerangka CA-Zero-DCE++, skrip data | Belajar saja, tanpa membangun |
| Sesudah sempro, sekitar lima bulan | Perangkat keras, perekaman data, pelatihan, kuantisasi, pengukuran, analisis, penulisan | Prototipe `ThreadedRunner` di Python, lalu portingan C++ dengan batas waktu ketat |
| Sesudah pengukuran skripsi selesai | Penulisan dan sidang | Kemasan portofolio: README, tolok ukur, CI, build Pi |

Rentang di atas perkiraan, bukan jadwal resmi.
