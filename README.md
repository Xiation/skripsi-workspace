# Low-light Object Detection pada Raspberry Pi 5

Kode dan dokumen skripsi S1 Elektronika dan Instrumentasi, FMIPA UGM: perbandingan pipeline dua tahap (CA-Zero-DCE++ lalu YOLO11n) dan model terintegrasi (TinyDark-YOLO) pada Raspberry Pi 5 (CPU), diukur dari latensi, daya, energi per inferensi, penggunaan sumber daya, dan mAP@0.5.

## Struktur

- `doc/main/`: naskah proposal (Bab 1 sampai 3 dan daftar pustaka).
- `doc/backup_plan/`: pertimbangan dan rencana cadangan.
- `src/lowlight/`: paket kode penelitian.
- `src/draw/`: pembuat diagram untuk naskah.
- `src/measurement/`: skrip pengukuran daya.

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
