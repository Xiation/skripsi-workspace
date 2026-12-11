# Low-light Object Detection pada Raspberry Pi 5

Kode dan dokumen skripsi S1 Elektronika dan Instrumentasi, FMIPA UGM: perbandingan pipeline dua tahap (CA-Zero-DCE++ lalu YOLO11n) dan model terintegrasi (TinyDark-YOLO) pada Raspberry Pi 5 (CPU), diukur dari latensi, daya, energi per inferensi, penggunaan sumber daya, dan mAP@0.5.

## Struktur

- `doc/main/`: naskah proposal (Bab 1 sampai 3 dan daftar pustaka).
- `doc/backup_plan/`: pertimbangan dan rencana cadangan.
- `src/lowlight/`: paket kode penelitian.
- `src/draw/`: pembuat diagram untuk naskah.
- `src/measurement/`: skrip pengukuran daya.

## Dataset

Dataset ada di `datasets/` (tidak masuk git). Sumber: repo resmi ExDark, <https://github.com/cs-chan/Exclusively-Dark-Image-Dataset>. Cek ketentuan penggunaannya di sana.

```
datasets/exdark/
  imageclasslist.txt      daftar citra: kelas, cahaya, dalam atau luar ruangan, pembagian resmi
  ExDark_Annno/<Kelas>/   anotasi bbGt, satu berkas .txt per citra (7.363 berkas)
  ExDark/<Kelas>/         citra (1,5 GB)
datasets/exdark4/         hasil konversi ke format YOLO (dibuat oleh skrip)
```

| Berkas | Sumber |
|---|---|
| `imageclasslist.txt` | `https://raw.githubusercontent.com/cs-chan/Exclusively-Dark-Image-Dataset/master/Groundtruth/imageclasslist.txt` |
| Anotasi (4,2 MB) | <https://drive.google.com/file/d/1P3iO3UYn7KoBi5jiUkogJq96N6maZS1i/view>, ekstrak `ExDark_Annno/` (abaikan folder `__MACOSX`) |
| Citra (1,5 GB) | <https://drive.google.com/file/d/1BHmPgu8EsHoFDDkMGLVoXIlCth2dW6Yx/view>, ekstrak menjadi `ExDark/<Kelas>/...` |

Google Drive menampilkan peringatan pemindaian virus untuk berkas besar, jadi unduh lewat peramban.

```bash
uv run python -m lowlight.data.exdark --hanya-hitung   # hitung seleksi empat kelas (tanpa citra)
uv run python -m lowlight.data.exdark                  # konversi penuh ke datasets/exdark4
```

## Lingkungan (uv)

```bash
uv sync                      # grup dev: ruff, pyright, pytest
uv sync --group train        # laptop: torch, ultralytics, onnx (unduhan besar)
uv sync --group analysis     # pandas, matplotlib, scipy
uv sync --only-group pi      # Raspberry Pi: onnxruntime, opencv headless, psutil

uv run ruff check
uv run ruff format
uv run pyright
uv run pytest
```
