"""Uji konversi ExDark ke format YOLO dengan dataset sintetis kecil."""

import json
from pathlib import Path

import pytest
from PIL import Image

from lowlight.data.exdark import KELAS_TARGET, Kotak, Meta, baca_anotasi, ke_yolo, konversi, kunci, lolos_aturan, main

JUDUL = "Name Class Light In/Out Train/Val/Test"


def buat_dataset(akar: Path) -> tuple[Path, Path, Path]:
    """Dataset sintetis. Kolom daftar: nama, kelas (1-12), cahaya, dalam(1)/luar(2), bagian."""
    anno, citra = akar / "anno", akar / "citra"
    baris = [JUDUL]

    def tambah(
        folder: str,
        nama: str,
        kelas: int,
        dalam_luar: int,
        bagian: int,
        ukuran: tuple[int, int],
        kotak: list[str],
        nama_berkas: str | None = None,
    ):
        (citra / folder).mkdir(parents=True, exist_ok=True)
        (anno / folder).mkdir(parents=True, exist_ok=True)
        Image.new("RGB", ukuran).save(citra / folder / (nama_berkas or nama))
        isi = ["% bbGt version=3", *kotak]
        (anno / folder / f"{nama}.txt").write_text("\n".join(isi) + "\n", encoding="utf-8")
        baris.append(f"{nama} {kelas} 1 {dalam_luar} {bagian}")

    # a1: dalam ruangan, botol; 200x100, kotak (20,10,60,40) -> cx 0.25 cy 0.3 w 0.3 h 0.4
    tambah("Bottle", "a1.jpg", 3, 1, 1, (200, 100), ["Bottle 20 10 60 40 0 0 0 0 0 0 0"])
    # b1: luar ruangan, kursi, kotak keluar batas kiri; 100x100
    tambah("Chair", "b1.png", 7, 2, 2, (100, 100), ["Chair -10 50 40 80 0 0 0 0 0 0 0"])
    # c1: luar ruangan, hanya orang -> dibuang aturan pilihan-tengah
    tambah("People", "c1.jpg", 11, 2, 1, (100, 100), ["People 10 10 20 20 0 0 0 0 0 0 0"])
    # d1: hanya mobil -> tidak ada objek target
    tambah("Car", "d1.jpg", 5, 2, 1, (100, 100), ["Car 10 10 20 20 0 0 0 0 0 0 0"])
    # e1: dalam ruangan, orang dan meja (meja bukan target) serta satu kotak degenerat; nama citra berekstensi huruf besar
    tambah(
        "People",
        "e1.jpg",
        11,
        1,
        3,
        (100, 100),
        ["People 10 10 30 30 0 0 0 0 0 0 0", "Table 0 0 50 50 0 0 0 0 0 0 0", "People 50 50 0.5 30 0 0 0 0 0 0 0"],
        nama_berkas="E1.JPG",
    )
    daftar = akar / "imageclasslist.txt"
    daftar.write_text("\n".join(baris) + "\n", encoding="utf-8")
    return anno, citra, daftar


def baca_label(path: Path) -> list[list[float]]:
    return [[float(v) for v in baris.split()] for baris in path.read_text(encoding="utf-8").strip().splitlines()]


def test_kunci_mengabaikan_ekstensi_dan_huruf_besar():
    assert kunci("2015_00001.PNG") == kunci("2015_00001.png.txt") == "2015_00001"


def test_baca_anotasi_melewati_judul_dan_memakai_huruf_kecil(tmp_path):
    berkas = tmp_path / "x.jpg.txt"
    berkas.write_text("% bbGt version=3\nBottle 1 2 3 4 0 0 0 0 0 0 0\n\nPeople 5 6 7 8 0 0 0\n", encoding="utf-8")
    assert baca_anotasi(berkas) == [Kotak("bottle", 1, 2, 3, 4), Kotak("people", 5, 6, 7, 8)]


def test_ke_yolo_menghitung_titik_tengah_dan_ukuran_ternormalisasi():
    hasil = ke_yolo(Kotak("bottle", 20, 10, 60, 40), 200, 100)
    assert hasil is not None
    assert hasil[0] == 0
    assert hasil[1:] == pytest.approx((0.25, 0.3, 0.3, 0.4))


def test_ke_yolo_memotong_ke_batas_citra_dan_membuang_kotak_degenerat():
    hasil = ke_yolo(Kotak("chair", -10, 50, 40, 80), 100, 100)
    assert hasil is not None
    assert hasil[1:] == pytest.approx((0.15, 0.75, 0.3, 0.5))
    assert ke_yolo(Kotak("people", 50, 50, 0.5, 30), 100, 100) is None
    assert ke_yolo(Kotak("people", 200, 50, 20, 20), 100, 100) is None  # seluruhnya di luar citra


def test_id_kelas_mengikuti_urutan_empat_kelas():
    assert KELAS_TARGET == ("bottle", "chair", "cup", "people")
    assert ke_yolo(Kotak("people", 0, 0, 10, 10), 100, 100)[0] == 3  # type: ignore[index]


@pytest.mark.parametrize(
    ("dalam_luar", "kelas", "aturan", "diharapkan"),
    [
        (1, ["people"], "pilihan-tengah", True),
        (2, ["people"], "pilihan-tengah", False),
        (2, ["people", "cup"], "pilihan-tengah", True),
        (2, ["bottle"], "pilihan-tengah", True),
        (2, ["people"], "indoor", False),
        (1, ["people"], "indoor", True),
        (2, ["people"], "semua", True),
        (1, ["car"], "semua", False),  # tanpa objek target tidak pernah dipakai
    ],
)
def test_aturan_seleksi(dalam_luar, kelas, aturan, diharapkan):
    meta = Meta("x.jpg", 1, 1, dalam_luar, 1)
    assert lolos_aturan(meta, [Kotak(k, 0, 0, 5, 5) for k in kelas], aturan) is diharapkan


def test_hanya_hitung_tidak_butuh_citra_dan_tidak_menulis(tmp_path):
    anno, _, daftar = buat_dataset(tmp_path)
    r = konversi(anno, daftar)
    assert r.citra_terpilih == 3  # a1, b1, e1; c1 dibuang aturan, d1 tanpa objek target
    assert r.citra_dibuang_aturan == 1 and r.citra_tanpa_objek_target == 1
    assert r.instance == {"bottle": 1, "chair": 1, "cup": 0, "people": 2}
    assert not (tmp_path / "keluaran").exists()


def test_konversi_menulis_label_citra_dan_data_yaml(tmp_path):
    anno, citra, daftar = buat_dataset(tmp_path)
    keluar = tmp_path / "keluaran"
    r = konversi(anno, daftar, citra, keluar)
    assert r.citra_terpilih == 3
    assert r.kotak_dipotong == 1 and r.kotak_dibuang_degenerat == 1
    assert r.instance == {"bottle": 1, "chair": 1, "cup": 0, "people": 1}
    assert r.dalam_ruangan == 2 and r.luar_ruangan == 1

    assert baca_label(keluar / "labels/train/a1.txt") == [pytest.approx([0, 0.25, 0.3, 0.3, 0.4])]
    assert baca_label(keluar / "labels/train/b1.txt") == [pytest.approx([1, 0.15, 0.75, 0.3, 0.5])]
    assert baca_label(keluar / "labels/train/E1.txt") == [pytest.approx([3, 0.25, 0.25, 0.3, 0.3])]
    assert not (keluar / "labels/train/c1.txt").exists() and not (keluar / "labels/train/d1.txt").exists()

    gambar = keluar / "images/train/a1.jpg"
    assert gambar.is_symlink() and gambar.resolve() == (citra / "Bottle/a1.jpg").resolve()

    yaml = (keluar / "data.yaml").read_text(encoding="utf-8")
    assert "train: images/train" in yaml and "0: bottle" in yaml and "3: people" in yaml and "GANTI" in yaml
    assert json.loads((keluar / "ringkasan.json").read_text(encoding="utf-8"))["citra_terpilih"] == 3


def test_split_mengikuti_pembagian_resmi_dan_val_bisa_ditentukan(tmp_path):
    anno, citra, daftar = buat_dataset(tmp_path)
    keluar = tmp_path / "keluaran"
    r = konversi(anno, daftar, citra, keluar, split="ikuti-exdark", mode="copy", val="/data/validasi")
    assert r.per_bagian == {"train": 1, "val": 1, "test": 1}
    assert (keluar / "labels/val/b1.txt").exists() and (keluar / "labels/test/E1.txt").exists()
    assert not (keluar / "images/train/a1.jpg").is_symlink()
    assert "val: /data/validasi" in (keluar / "data.yaml").read_text(encoding="utf-8")


def test_konversi_bisa_diulang_di_folder_yang_sama(tmp_path):
    anno, citra, daftar = buat_dataset(tmp_path)
    keluar = tmp_path / "keluaran"
    konversi(anno, daftar, citra, keluar)
    r = konversi(anno, daftar, citra, keluar)
    assert r.citra_terpilih == 3


def test_citra_hilang_dilaporkan_tanpa_menghentikan_proses(tmp_path):
    anno, citra, daftar = buat_dataset(tmp_path)
    (citra / "Bottle/a1.jpg").unlink()
    r = konversi(anno, daftar, citra, tmp_path / "keluaran")
    assert r.citra_hilang == ["a1.jpg"] and r.citra_terpilih == 2


def test_cli_ringkasan_dan_galat_berkas_tidak_ada(tmp_path, capsys):
    anno, citra, daftar = buat_dataset(tmp_path)
    assert main(["--anno", str(anno), "--daftar", str(daftar), "--hanya-hitung"]) == 0
    assert "citra terpilih" in capsys.readouterr().out
    assert main(["--anno", str(anno), "--daftar", str(daftar), "--images", str(citra), "-o", str(tmp_path / "k")]) == 0
    # citra tidak ada: konversi penuh ditolak dengan pesan jelas, tetapi --hanya-hitung tetap jalan
    tidak_ada = tmp_path / "tidak-ada"
    assert (
        main(["--anno", str(anno), "--daftar", str(daftar), "--images", str(tidak_ada), "-o", str(tmp_path / "k2")])
        == 1
    )
    assert "--images" in capsys.readouterr().err
    assert main(["--anno", str(anno), "--daftar", str(tidak_ada / "x.txt"), "--hanya-hitung"]) == 1
    assert "--daftar" in capsys.readouterr().err


def test_cli_memakai_letak_bawaan_dari_akar_repo(tmp_path, monkeypatch, capsys):
    buat_dataset(tmp_path)
    (tmp_path / "datasets/exdark").mkdir(parents=True)
    (tmp_path / "anno").rename(tmp_path / "datasets/exdark/ExDark_Annno")
    (tmp_path / "imageclasslist.txt").rename(tmp_path / "datasets/exdark/imageclasslist.txt")
    monkeypatch.chdir(tmp_path)
    assert main(["--hanya-hitung"]) == 0
    assert "citra terpilih              : 3" in capsys.readouterr().out
