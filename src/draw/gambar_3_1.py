"""Gambar 3.1: diagram hubungan perangkat keras, perangkat lunak, dan skenario pengujian.

Contoh pemakaian diagram_blok. Ubah isi, posisi, atau gaya di fungsi buat() lalu jalankan (dari folder mana pun):
    python3 src/draw/gambar_3_1.py                       # tema berwarna -> doc/main/images/gambar-3-1-diagram-sistem.png
    python3 src/draw/gambar_3_1.py --tema cetak          # tema hitam-putih -> ...-cetak.png
    python3 src/draw/gambar_3_1.py --transparan          # tanpa latar (PNG transparan) -> ...-transparan.png
    python3 src/draw/gambar_3_1.py -o /jalur/lain.png    # simpan ke jalur lain
    python3 src/draw/gambar_3_1.py --skala 3             # resolusi lebih tinggi
    python3 src/draw/gambar_3_1.py --tema ~/tema_saya.toml
"""

import argparse
import sys
from pathlib import Path

# diagram_blok.py satu folder dengan berkas ini, jadi impor tetap jalan dari folder mana pun
sys.path.insert(0, str(Path(__file__).resolve().parent))
from diagram_blok import Diagram, Grid, Tema

# src/draw/gambar_3_1.py -> parents[2] = akar workspace
FOLDER_BAWAAN = Path(__file__).resolve().parents[2] / "doc" / "main" / "images"
TEMA_BAWAAN = "berwarna"


def buat(tema: Tema | None = None) -> Diagram:
    """Susun diagramnya. Mengembalikan Diagram yang belum disimpan (bisa dipakai ulang dari skrip lain)."""
    d = Diagram(1260, 1450, tema)

    # Grid: kolom (x, lebar) dan baris (y, tinggi). Menggeser satu baris cukup mengubah satu angka di sini.
    KOL_PI_KIRI, KOL_PI_KANAN, KOL_LAPTOP = 0, 1, 2
    REK, B1, B2, B3, B4, B_INA, B_BAWAH = range(7)
    g = Grid(
        kolom=[(55, 330), (410, 330), (905, 305)],
        baris=[(78, 116), (300, 116), (476, 116), (652, 116), (828, 116), (1090, 116), (1276, 116)],
    )

    # ------------------------------------------------------------------ bingkai
    d.bingkai(
        "rekam",
        395,
        30,
        835,
        185,
        judul="Tahap perekaman data (offline, tidak tersambung ke Pi)",
        judul_xy=(15, 10),
        ukuran_judul=24,
        gaya="abu",
    )
    d.bingkai("pi", 30, 270, 735, 714, judul="Raspberry Pi 5 (unit uji)", gaya="biru")
    d.bingkai("laptop", 885, 270, 345, 990, judul="Laptop (akses SSH)", judul_xy=(20, 952), gaya="hijau")
    d.bingkai("jalur", 30, 1040, 735, 380, judul="Jalur daya", judul_xy=(25, 12), gaya="abu")

    # --------------------------------------------------------------- perekaman
    d.kotak("lux", **g(KOL_PI_KANAN, REK), judul="Instrumen ukur lux", sub="mencatat kondisi cahaya", gaya="abu")
    d.kotak("kamera", **g(KOL_LAPTOP, REK), judul="Kamera", sub="konfigurasi dikunci", gaya="abu")

    # ---------------------------------------------------- Raspberry Pi 5 (unit uji)
    d.kotak("data", **g(KOL_PI_KANAN, B1), judul="Data uji tersimpan", sub="frame dimuat ke memori", gaya="biru")
    d.kotak(
        "infer",
        **g(KOL_PI_KANAN, B2),
        judul="Program inferensi",
        sub=["pipeline dua tahap atau", "model terintegrasi"],
        gaya="biru",
    )
    d.kotak("logwaktu", **g(KOL_PI_KANAN, B3), judul=["Log waktu per tahap", "dan keluaran deteksi"], gaya="biru")
    d.kotak("suhu", **g(KOL_PI_KIRI, B3), judul="Sensor suhu internal", sub="suhu CPU", gaya="biru")
    d.kotak(
        "pencatat",
        **g(KOL_PI_KIRI, B4),
        judul=["Pencatat daya", "dan suhu"],
        sub="proses terpisah dari inferensi",
        ukuran_sub=23,
        gaya="biru",
    )

    # ------------------------------------------------------------------- laptop
    d.kotak("anotasi", **g(KOL_LAPTOP, B1), judul="Anotasi data uji", sub="ekstraksi frame, Roboflow", gaya="hijau")
    d.kotak(
        "olah",
        **g(KOL_LAPTOP, B3, baris=2),
        judul=["Pengolahan data", "dan metrik"],
        sub=["latensi, energi per", "inferensi, penggunaan", "sumber daya, mAP@0.5"],
        ukuran_sub=24,
        gaya="hijau",
    )
    d.kotak(
        "tabel", **g(KOL_LAPTOP, B_INA), judul="Tabel metrik", sub=["perbandingan kedua", "pendekatan"], gaya="hijau"
    )

    # ---------------------------------------------------------------- jalur daya
    d.kotak(
        "ina",
        **g(KOL_PI_KIRI, B_INA, x=130, w=535),
        judul="Sensor INA219",
        sub=["tegangan, arus, dan daya", "dipasang seri pada jalur 5 V"],
        gaya="kuning",
    )
    d.kotak("catu", **g(KOL_PI_KIRI, B_BAWAH), judul="Catu daya DC 5 V", gaya="kuning")
    d.kotak(
        "multimeter", **g(KOL_PI_KANAN, B_BAWAH), judul="Multimeter", sub="verifikasi INA219", gaya="abu", putus=True
    )

    # -------------------------------------------------------------------- panah
    PI_KIRI_C = 55 + 330 / 2  # sumbu vertikal kolom kiri Pi
    PI_KANAN_C = 410 + 330 / 2  # sumbu vertikal kolom kanan Pi

    d.panah("kamera", "anotasi", gaya="putus", label="rekaman video", label_pos="kiri", label_t=0.453)
    d.panah("anotasi", "data", gaya="putus", label="frame uji")
    d.panah("anotasi", "olah", label="anotasi")
    d.panah("data", "infer", label="frame")
    d.panah("infer", "logwaktu")
    d.panah("suhu", "pencatat", label="suhu CPU")
    d.panah("logwaktu", "olah", label="log waktu")
    d.panah("pencatat", "olah", label="log daya dan suhu", label_t=0.471)
    d.panah("olah", "tabel")
    d.panah("ina", "pencatat", x=PI_KIRI_C, label="I2C", label_t=0.534)
    d.panah("ina", "pi", x=PI_KANAN_C, gaya="daya", label="daya 5 V", label_t=0.736)
    d.panah("catu", "ina", x=PI_KIRI_C, gaya="daya", label="5 V")
    d.panah("multimeter", "ina", x=PI_KANAN_C, gaya="putus", label="verifikasi")

    d.legenda(40, 62, [("aliran data", "data"), ("jalur daya 5 V", "daya"), ("perekaman, verifikasi", "putus")])
    return d


if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description="Gambar 3.1: diagram hubungan perangkat keras, perangkat lunak, dan skenario pengujian."
    )
    ap.add_argument(
        "-t",
        "--tema",
        default=TEMA_BAWAAN,
        help="nama tema (berwarna, cetak, ...) atau jalur berkas .toml (bawaan: %(default)s)",
    )
    ap.add_argument(
        "--transparan", action="store_true", help="hilangkan latar (PNG transparan); menimpa pengaturan latar di tema"
    )
    ap.add_argument(
        "-o",
        "--keluaran",
        type=Path,
        help=f"jalur berkas PNG keluaran (bawaan: {FOLDER_BAWAAN}/gambar-3-1-diagram-sistem[-<tema>][-transparan].png)",
    )
    ap.add_argument(
        "--skala", type=int, help="pengali ukuran berkas terhadap koordinat logis (bawaan: dari tema, biasanya 2)"
    )
    a = ap.parse_args()

    try:
        tema = Tema.muat(a.tema)
    except (FileNotFoundError, ValueError, OSError) as e:
        sys.exit(f"galat tema: {e}")
    if a.transparan:
        tema.latar = "transparan"
    keluaran = a.keluaran
    if keluaran is None:  # tema selain bawaan dan latar transparan diberi akhiran, supaya tidak menimpa gambar bawaan
        akhiran = "" if a.tema == TEMA_BAWAAN else "-" + Path(a.tema).stem.removeprefix("tema_")
        akhiran += "-transparan" if tema.transparan else ""
        keluaran = FOLDER_BAWAAN / f"gambar-3-1-diagram-sistem{akhiran}.png"
    keluaran.parent.mkdir(parents=True, exist_ok=True)
    try:
        buat(tema).simpan(str(keluaran), skala=a.skala)
    except OSError as e:  # mis. font tidak ditemukan
        sys.exit(f"galat: {e}")
