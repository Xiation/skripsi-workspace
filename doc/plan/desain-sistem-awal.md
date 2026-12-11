# Sketsa Desain Sistem Awal

Dibuat 11 Desember 2026. Sketsa, bukan keputusan final. Tujuannya: komponen skripsi (Python) dirancang sehingga bisa dipakai ulang oleh pipeline portofolio dan diporting ke C++.

## 1. Gambaran besar

Dua sisi, dihubungkan oleh berkas model ONNX dan data uji.

```
LAPTOP (pelatihan dan analisis)                         RASPBERRY PI 5 (pengukuran)
┌──────────────────────────────────────┐                ┌────────────────────────────────────────────┐
│ data/      ExDark 4 kelas -> label YOLO│                │ Runner (Sequential untuk skripsi)          │
│ enhancer/  CA-Zero-DCE++ (PyTorch)    │   model.onnx   │   Source -> Preprocess -> Backend(s)       │
│ train      YOLO11n, TinyDark-YOLO     │ ─────────────> │          -> Postprocess -> Recorder        │
│ export     ONNX + kuantisasi INT8     │   data uji     │                                            │
│ eval       mAP, tabel metrik          │ <───────────── │ Pencatat daya dan suhu (proses terpisah)   │
└──────────────────────────────────────┘   log, deteksi └────────────────────────────────────────────┘
```

Susunan paket yang diusulkan:

```
src/lowlight/
  enhancer/     ca.py, dce_net.py, curve.py, losses.py      (PyTorch, hanya di laptop)
  data/         konversi ExDark, pembagian data
  export/       ekspor ONNX, kalibrasi dan kuantisasi INT8
  runtime/      antarmuka tahap, backend ONNX Runtime, praproses, pascaproses, runner
  measure/      pencatat daya (INA219, cadangan PMIC), suhu, tracing waktu
  eval/         mAP@0.5, energi per inferensi, tabel
```

Aturan ketergantungan: `runtime/` tidak boleh mengimpor torch atau ultralytics, supaya bisa dipasang di Pi hanya dengan grup `pi`, dan supaya mudah diporting ke C++.

## 2. Inti runtime

Tiga konsep, dipisah dengan sengaja:

1. **Tahap (Stage):** fungsi murni dari satu item ke item berikutnya. Tidak tahu soal thread.
2. **Detektor (Detector):** komposisi tahap untuk satu pendekatan. Kedua pendekatan skripsi memenuhi antarmuka yang sama.
3. **Penjalan (Runner):** cara menjalankan tahap. `SequentialRunner` untuk skripsi, `ThreadedRunner` untuk portofolio.

```python
class InferenceBackend(Protocol):          # satu sesi model
    def run(self, inputs: dict[str, np.ndarray]) -> dict[str, np.ndarray]: ...

class Detector(Protocol):                  # satu pendekatan penelitian
    def detect(self, frame: Frame) -> Detections: ...

# Pendekatan A: dua sesi, dua tahap
class TwoStageDetector:      # enhancer backend -> detector backend
# Pendekatan B: satu sesi
class IntegratedDetector:    # TinyDark-YOLO backend
```

Karena keduanya memenuhi `Detector`, program pengukuran yang sama menjalankan keduanya. Itu syarat keterbandingan di Bab 3.

Tracing waktu per tahap dipasang dari luar (lihat pola Decorator di bawah), sehingga kode tahap yang diukur tidak berubah.

## 3. Opsi pola desain untuk antarmuka backend inferensi

Tiap baris adalah keputusan terpisah. Kolom "Saran" adalah usulanku, bukan keharusan.

| Keputusan | Opsi | Untung | Rugi | Saran |
|---|---|---|---|---|
| Memilih runtime | **Strategy** (`InferenceBackend` dengan implementasi ORT, nanti NCNN atau OpenVINO) | Ganti runtime tanpa ubah tahap lain | Antarmuka harus cukup umum | Strategy |
| | Panggil ORT langsung | Paling sederhana | Terkunci ke satu runtime | |
| Membuat backend | **Factory atau registry** dari konfigurasi (YAML) | Eksperimen cukup ganti berkas konfigurasi | Satu lapisan tambahan | Factory sederhana, tanpa sistem plugin |
| | Konstruksi manual di skrip | Jelas | Duplikasi antar-skrip | |
| Menyusun pendekatan | **Composite** (`TwoStageDetector` berisi dua backend) | Kedua pendekatan satu antarmuka | Perlu hati-hati memisah waktu per tahap | Composite |
| | Pipeline generik berisi daftar tahap | Fleksibel | Lebih abstrak dari yang dibutuhkan skripsi | Untuk portofolio |
| Pra dan pascaproses | **Komposisi** (tahap terpisah yang dirangkai) | Bisa diuji dan dipakai ulang satu per satu | Lebih banyak objek | Komposisi |
| | Template Method (kelas dasar dengan langkah tetap) | Alur seragam | Pewarisan kaku, sulit diporting | |
| Pengukuran waktu | **Decorator** (pembungkus yang mencatat waktu) | Kode tahap tidak tersentuh | Overhead kecil, harus diukur | Decorator |
| | Timer ditulis di dalam tahap | Sederhana | Mencampur logika dan pengukuran | |
| Melaporkan metrik | **Observer** (pendengar menerima kejadian) | Banyak keluaran (berkas, konsol) tanpa ubah inti | Urutan dan thread pendengar harus jelas | Observer untuk portofolio, berkas log langsung untuk skripsi |
| Eksekusi | Panggilan sinkron | Deterministik, cocok untuk pengukuran | Tidak memanfaatkan paralelisme | Sinkron untuk skripsi |
| | **Producer-consumer** dengan antrean berbatas | Paralel antar-tahap, backpressure jelas | Menambah waktu tunggu antrean | Untuk portofolio |
| | Future atau async | Ringkas untuk satu permintaan | Sulit dibaca untuk aliran frame | |
| Buffer frame | Alokasi per frame | Sederhana | Alokasi berulang, fragmentasi | Untuk prototipe |
| | **Object pool** dan zero-copy (ORT IoBinding) | Latensi stabil | Kepemilikan buffer harus disiplin | Untuk C++ |
| Penanganan galat | Exception | Idiomatis di Python | Mahal dan tersembunyi di C++ | Exception di Python |
| | Result atau `std::expected` | Eksplisit | Lebih bertele-tele | `std::expected` di C++ |

### Saluran antar-tahap (untuk `ThreadedRunner`)

Satu `Channel<T>` dengan kebijakan per sambungan:

| Kebijakan | Perilaku saat penuh | Cocok untuk |
|---|---|---|
| `Block` | Produsen menunggu | Pemrosesan offline, tidak boleh ada frame hilang |
| `DropOldest` (ring buffer) | Item tertua dibuang | Menyerap lonjakan sesaat |
| `DropNewest` | Item baru dibuang | Melindungi urutan data lama |
| `LatestOnly` (slot isi satu) | Item lama ditimpa | Kamera langsung, hanya frame terbaru yang berguna |

Event-driven tidak dipakai sebagai pola utama, karena frame mengalir tetap melewati tahap yang sama. Ia hanya muncul di tepi: callback kamera dan kejadian kontrol (mulai, berhenti, galat, metrik).

### Catatan untuk portingan C++

| Python | C++ |
|---|---|
| `Protocol` | Kelas dasar abstrak (virtual), atau type erasure bila ingin tanpa pewarisan |
| `dict[str, np.ndarray]` | Struktur tensor dengan `std::span` ke buffer milik kolam |
| Exception | `std::expected` |
| `threading` dan `queue.Queue` | `std::jthread`, antrean berbatas sendiri, lalu SPSC bebas kunci bila terukur perlu |
| Tes pytest | Google Test dengan tes emas dari keluaran Python |

## 4. Yang sengaja belum diputuskan

- Format konfigurasi (YAML atau TOML).
- Apakah praproses dilakukan sekali untuk kedua pendekatan atau per pendekatan (resolusi masukan enhancer dan detektor bisa berbeda).
- Bentuk log hasil pengukuran (CSV per sesi atau satu berkas per ulangan).
- Nama repo portofolio.
