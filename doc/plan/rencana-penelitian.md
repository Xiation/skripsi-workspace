# Rencana Penelitian

Dibuat 11 Desember 2026. Sempro diperkirakan awal Januari 2027, dan sesudahnya ada sekitar lima bulan untuk perangkat keras, data, dan software.

## 1. Sebelum sempro (Desember 2026)

Prioritas utama: persiapan sempro (slide, latihan tanya jawab). Software hanya yang tidak bergantung pada keputusan penguji.

- [x] Cek ketersediaan kode CA-Zero-DCE++: tidak ditemukan, ditulis sendiri dari deskripsi paper.
- [x] Lingkungan uv, ruff, pyright, pytest.
- [x] Kerangka CA-Zero-DCE++ di `src/lowlight/enhancer/` (channel attention, DCE-Net, loss, kurva) beserta tes bentuk keluaran dan jumlah parameter.
- [ ] Uji kelayakan INT8 di Pi 5: YOLO11n ke ONNX, kuantisasi statis, bandingkan latensi FP32 dan INT8. Hasilnya untuk jawaban lisan, bukan untuk naskah.
- [x] Skrip data: `src/lowlight/data/exdark.py` mengonversi subset ExDark empat kelas ke label YOLO. Seleksi terverifikasi pada anotasi asli (4.193, 2.056, dan 2.542 citra untuk aturan semua, indoor, dan pilihan-tengah). Konversi dengan citra nyata belum dijalankan karena citra ExDark belum diunduh.
- [ ] Komponen tahap inferensi (praproses, backend ONNX Runtime, pascaproses) dan `SequentialRunner`, tanpa pengukuran daya dulu.

Ditunda sampai sesudah sempro karena bergantung pada keputusan penguji: pelatihan penuh, perekaman data uji, perakitan jalur daya.

## 2. Sesudah sempro (sekitar lima bulan)

Urutan kasar, beberapa bisa paralel.

| Tahap | Keluaran | Catatan |
|---|---|---|
| Penyesuaian hasil sempro | Naskah revisi | B1-1 dan catatan pribadi di naskah, lihat `.claude/todo.md` |
| Perangkat keras | Jalur daya INA219 terpasang dan terverifikasi | Rencana cadangan PMIC di `doc/backup_plan/pertimbangan-pengukuran-daya-pmic.md` |
| Data | Rekaman indoor teranotasi, dibagi per adegan | Kelas mengikuti hasil sempro |
| Pelatihan | CA-Zero-DCE++, YOLO11n pada citra hasil enhancer, TinyDark-YOLO | Dari nol, kebijakan pelatihan sama |
| Ekspor dan kuantisasi | Model ONNX INT8 statis | Risiko enhancer dicatat di `doc/backup_plan/catatan-kuantisasi-ca-zero-dce.md` |
| Pengujian awal | Galat INA219, parameter pengukuran | Bab 3, 3.6.1 |
| Pengukuran kinerja | Log latensi, daya, suhu, sumber daya | Bab 3, 3.6.2, diselang-seling A, B, A, B |
| Pengujian akurasi | mAP@0.5 | Bab 3, 3.6.3 |
| Analisis dan penulisan | Bab 4 dan 5 | |

## 3. Risiko jadwal

| Risiko | Mitigasi |
|---|---|
| Implementasi CA-Zero-DCE++ tidak setia pada paper | Bandingkan jumlah parameter, ukuran model, dan bentuk kurva loss dengan yang dilaporkan paper |
| INT8 tidak lebih cepat atau gagal di Pi | Uji kelayakan sebelum sempro |
| INA219 bermasalah | Rencana cadangan PMIC |
| Portofolio menyedot waktu | Batas waktu ketat, dikerjakan sesudah pengukuran skripsi berjalan |
