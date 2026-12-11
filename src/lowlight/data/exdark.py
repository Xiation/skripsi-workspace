"""Konversi ExDark (Loh & Chan, 2019) ke format label YOLO untuk empat kelas: botol, kursi, cangkir, orang.

Masukan (struktur resmi ExDark):
    <images>/<Kelas>/<nama>.<ext>          citra, satu folder per kelas utama
    <anno>/<Kelas>/<nama>.<ext>.txt        anotasi bbGt: "% bbGt version=3", lalu "Kelas l t w h ..." dalam piksel
    imageclasslist.txt                     kolom: Name, Class (1-12), Light (1-10), In/Out (1 dalam, 2 luar), Split (1-3)

Keluaran (siap untuk Ultralytics):
    <keluaran>/images/<split>/<nama>.<ext>    tautan simbolik, salinan, atau tautan keras
    <keluaran>/labels/<split>/<nama>.txt      "id cx cy w h" ternormalisasi, id: 0 bottle, 1 chair, 2 cup, 3 people
    <keluaran>/data.yaml
    <keluaran>/ringkasan.json

Aturan seleksi bawaan "pilihan-tengah" (lihat doc/backup_plan/catatan-pertimbangan.md): citra dalam ruangan yang memuat
minimal satu objek target dipakai; citra luar ruangan dipakai hanya jika memuat botol, kursi, atau cangkir (bukan hanya orang).
Letak berkas bawaan (dari akar repo; semuanya ada di folder datasets/ yang tidak masuk git):
    datasets/exdark/imageclasslist.txt   datasets/exdark/ExDark_Annno/   datasets/exdark/ExDark/   -> datasets/exdark4/

Pemakaian (dari akar repo):
    uv run python -m lowlight.data.exdark --hanya-hitung     # hitung seleksi saja, tanpa citra
    uv run python -m lowlight.data.exdark                    # konversi penuh, butuh datasets/exdark/ExDark/
    uv run python -m lowlight.data.exdark --aturan indoor --mode copy -o datasets/exdark4_indoor
Cara mengunduh data: lihat bagian "Dataset" di README.md.
"""

import argparse
import json
import os
import shutil
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal

from PIL import Image

# Nomor kelas di imageclasslist.txt (mulai 1) mengikuti urutan abjad nama folder ExDark.
KELAS_EXDARK = (
    "Bicycle",
    "Boat",
    "Bottle",
    "Bus",
    "Car",
    "Cat",
    "Chair",
    "Cup",
    "Dog",
    "Motorbike",
    "People",
    "Table",
)
KELAS_TARGET = ("bottle", "chair", "cup", "people")  # indeks = id kelas YOLO
NON_ORANG = ("bottle", "chair", "cup")
INDOOR, OUTDOOR = 1, 2
NAMA_SPLIT = {1: "train", 2: "val", 3: "test"}
EKSTENSI_CITRA = {".jpg", ".jpeg", ".png", ".bmp"}

Aturan = Literal["pilihan-tengah", "indoor", "semua"]
ModeSalin = Literal["symlink", "copy", "hardlink"]
ModeSplit = Literal["semua-latih", "ikuti-exdark"]


@dataclass(frozen=True)
class Meta:
    nama: str  # dengan ekstensi, mis. 2015_00001.png
    kelas: int  # 1 sampai 12
    cahaya: int
    dalam_luar: int
    bagian: int  # 1 train, 2 val, 3 test pada pembagian resmi ExDark

    @property
    def stem(self) -> str:
        return kunci(self.nama)

    @property
    def folder(self) -> str:
        return KELAS_EXDARK[self.kelas - 1]


@dataclass(frozen=True)
class Kotak:
    kelas: str  # huruf kecil
    kiri: float
    atas: float
    lebar: float
    tinggi: float


@dataclass
class Ringkasan:
    aturan: str
    citra_terpilih: int = 0
    citra_dibuang_aturan: int = 0
    citra_tanpa_objek_target: int = 0
    citra_tanpa_kotak_valid: int = 0
    per_bagian: dict[str, int] = field(default_factory=dict)
    dalam_ruangan: int = 0
    luar_ruangan: int = 0
    instance: dict[str, int] = field(default_factory=lambda: dict.fromkeys(KELAS_TARGET, 0))
    kotak_dipotong: int = 0
    kotak_dibuang_degenerat: int = 0
    citra_hilang: list[str] = field(default_factory=list)
    anotasi_hilang: list[str] = field(default_factory=list)


def kunci(nama: str) -> str:
    """Kunci pencocokan: nama tanpa ekstensi, huruf kecil. Anotasi bernama '<citra>.<ext>.txt'."""
    if nama.lower().endswith(".txt"):
        nama = nama[:-4]
    return nama.rsplit(".", 1)[0].lower()


def baca_daftar(path: Path) -> list[Meta]:
    with open(path, encoding="utf-8") as f:
        next(f)  # baris judul
        hasil = []
        for baris in f:
            if not baris.strip():
                continue
            nama, kelas, cahaya, dalam_luar, bagian = baris.split()
            hasil.append(Meta(nama, int(kelas), int(cahaya), int(dalam_luar), int(bagian)))
    return hasil


def baca_anotasi(path: Path) -> list[Kotak]:
    """Baca satu berkas bbGt. Baris judul diawali '%'. Format: 'Kelas l t w h ...' dalam piksel."""
    kotak = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for baris in f:
            if baris.startswith("%") or not baris.strip():
                continue
            kata = baris.split()
            if len(kata) < 5:
                continue
            kotak.append(Kotak(kata[0].lower(), *(float(v) for v in kata[1:5])))
    return kotak


def lolos_aturan(meta: Meta, kotak: list[Kotak], aturan: Aturan) -> bool:
    """Apakah citra dipakai. Syarat dasar semua aturan: ada minimal satu objek target."""
    kelas_ada = {k.kelas for k in kotak if k.kelas in KELAS_TARGET}
    if not kelas_ada:
        return False
    if aturan == "semua":
        return True
    if meta.dalam_luar == INDOOR:
        return True
    return aturan == "pilihan-tengah" and any(k in kelas_ada for k in NON_ORANG)


def ke_yolo(kotak: Kotak, lebar: int, tinggi: int) -> tuple[int, float, float, float, float] | None:
    """Ubah satu kotak piksel menjadi (id, cx, cy, w, h) ternormalisasi. Kotak dipotong ke batas citra.

    Kembalikan None bila setelah dipotong lebar atau tingginya kurang dari satu piksel.
    """
    x0, y0 = max(0.0, kotak.kiri), max(0.0, kotak.atas)
    x1, y1 = min(float(lebar), kotak.kiri + kotak.lebar), min(float(tinggi), kotak.atas + kotak.tinggi)
    if x1 - x0 < 1 or y1 - y0 < 1:
        return None
    return (
        KELAS_TARGET.index(kotak.kelas),
        (x0 + x1) / 2 / lebar,
        (y0 + y1) / 2 / tinggi,
        (x1 - x0) / lebar,
        (y1 - y0) / tinggi,
    )


def _indeks_berkas(akar: Path, ekstensi: set[str] | None = None) -> dict[str, Path]:
    """Petakan kunci (nama tanpa ekstensi, huruf kecil) ke jalur berkas, menelusuri semua subfolder."""
    indeks: dict[str, Path] = {}
    for p in sorted(akar.rglob("*")):
        if not p.is_file():
            continue
        if ekstensi is not None and p.suffix.lower() not in ekstensi:
            continue
        indeks.setdefault(kunci(p.name), p)
    return indeks


def _pasang(sumber: Path, tujuan: Path, mode: ModeSalin) -> None:
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    if tujuan.is_symlink() or tujuan.exists():
        tujuan.unlink()
    if mode == "symlink":
        os.symlink(sumber.resolve(), tujuan)
    elif mode == "hardlink":
        os.link(sumber, tujuan)
    else:
        shutil.copy2(sumber, tujuan)


def _tulis_yaml(keluaran: Path, val: str | None) -> None:
    nama = "\n".join(f"  {i}: {n}" for i, n in enumerate(KELAS_TARGET))
    val_baris = f"val: {val}" if val else "val: images/train  # GANTI dengan data validasi rekaman sendiri"
    isi = f"path: {keluaran.resolve()}\ntrain: images/train\n{val_baris}\nnames:\n{nama}\n"
    (keluaran / "data.yaml").write_text(isi, encoding="utf-8")


def konversi(
    anno: Path,
    daftar: Path,
    images: Path | None = None,
    keluaran: Path | None = None,
    aturan: Aturan = "pilihan-tengah",
    split: ModeSplit = "semua-latih",
    mode: ModeSalin = "symlink",
    val: str | None = None,
) -> Ringkasan:
    """Seleksi dan konversi. Tanpa `images` dan `keluaran`, hanya menghitung (tidak menulis apa pun)."""
    hitung_saja = keluaran is None
    if not hitung_saja and images is None:
        raise ValueError("images wajib diisi bila keluaran diisi")
    ringkas = Ringkasan(aturan=aturan)
    idx_anno = _indeks_berkas(anno, {".txt"})
    idx_citra = _indeks_berkas(images, EKSTENSI_CITRA) if images is not None else {}
    label_dipakai: dict[str, str] = {}

    for meta in baca_daftar(daftar):
        jalur_anno = idx_anno.get(meta.stem)
        if jalur_anno is None:
            ringkas.anotasi_hilang.append(meta.nama)
            continue
        kotak = baca_anotasi(jalur_anno)
        if not any(k.kelas in KELAS_TARGET for k in kotak):
            ringkas.citra_tanpa_objek_target += 1
            continue
        if not lolos_aturan(meta, kotak, aturan):
            ringkas.citra_dibuang_aturan += 1
            continue

        bagian = NAMA_SPLIT[meta.bagian] if split == "ikuti-exdark" else "train"
        baris_label: list[str] = []
        jumlah: Counter[str] = Counter()
        if hitung_saja:
            for k in kotak:
                if k.kelas in KELAS_TARGET:
                    jumlah[k.kelas] += 1
        else:
            jalur_citra = idx_citra.get(meta.stem)
            if jalur_citra is None:
                ringkas.citra_hilang.append(meta.nama)
                continue
            with Image.open(jalur_citra) as im:
                lebar, tinggi = im.size
            for k in kotak:
                if k.kelas not in KELAS_TARGET:
                    continue
                hasil = ke_yolo(k, lebar, tinggi)
                if hasil is None:
                    ringkas.kotak_dibuang_degenerat += 1
                    continue
                if k.kiri < 0 or k.atas < 0 or k.kiri + k.lebar > lebar or k.atas + k.tinggi > tinggi:
                    ringkas.kotak_dipotong += 1
                i, cx, cy, w, h = hasil
                baris_label.append(f"{i} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}")
                jumlah[k.kelas] += 1
            if not baris_label:
                ringkas.citra_tanpa_kotak_valid += 1
                continue
            stem = jalur_citra.stem
            if stem in label_dipakai:
                raise ValueError(f"nama label bentrok: {stem} dari {meta.nama} dan {label_dipakai[stem]}")
            label_dipakai[stem] = meta.nama
            assert keluaran is not None
            _pasang(jalur_citra, keluaran / "images" / bagian / jalur_citra.name, mode)
            tujuan_label = keluaran / "labels" / bagian / f"{stem}.txt"
            tujuan_label.parent.mkdir(parents=True, exist_ok=True)
            tujuan_label.write_text("\n".join(baris_label) + "\n", encoding="utf-8")

        ringkas.citra_terpilih += 1
        ringkas.per_bagian[bagian] = ringkas.per_bagian.get(bagian, 0) + 1
        if meta.dalam_luar == INDOOR:
            ringkas.dalam_ruangan += 1
        else:
            ringkas.luar_ruangan += 1
        for kelas, n in jumlah.items():
            ringkas.instance[kelas] += n

    if keluaran is not None:
        keluaran.mkdir(parents=True, exist_ok=True)
        _tulis_yaml(keluaran, val)
        (keluaran / "ringkasan.json").write_text(
            json.dumps(asdict(ringkas), indent=2, ensure_ascii=False), encoding="utf-8"
        )
    return ringkas


def cetak_ringkasan(r: Ringkasan) -> None:
    rasio = max(r.instance.values()) / max(1, min(r.instance.values())) if any(r.instance.values()) else 0.0
    print(f"aturan                      : {r.aturan}")
    print(
        f"citra terpilih              : {r.citra_terpilih} ({r.dalam_ruangan} dalam ruangan, {r.luar_ruangan} luar ruangan)"
    )
    print(f"per bagian                  : {r.per_bagian}")
    print(f"citra dibuang oleh aturan   : {r.citra_dibuang_aturan}")
    print(f"citra tanpa objek target    : {r.citra_tanpa_objek_target}")
    print(f"citra tanpa kotak valid     : {r.citra_tanpa_kotak_valid}")
    print(
        "instance                    : "
        + "  ".join(f"{k}={v}" for k, v in r.instance.items())
        + f"  (rasio terbesar/terkecil {rasio:.1f})"
    )
    print(
        f"kotak dipotong ke batas citra: {r.kotak_dipotong}; kotak dibuang (kurang dari 1 piksel): {r.kotak_dibuang_degenerat}"
    )
    if r.anotasi_hilang:
        print(f"PERINGATAN anotasi tidak ditemukan: {len(r.anotasi_hilang)} (contoh: {r.anotasi_hilang[:3]})")
    if r.citra_hilang:
        print(f"PERINGATAN citra tidak ditemukan: {len(r.citra_hilang)} (contoh: {r.citra_hilang[:3]})")


BAWAAN_DAFTAR = Path("datasets/exdark/imageclasslist.txt")
BAWAAN_ANNO = Path("datasets/exdark/ExDark_Annno")
BAWAAN_CITRA = Path("datasets/exdark/ExDark")
BAWAAN_KELUARAN = Path("datasets/exdark4")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Konversi ExDark ke format YOLO (bottle, chair, cup, people).")
    ap.add_argument("--anno", type=Path, default=BAWAAN_ANNO, help="folder anotasi ExDark (bawaan: %(default)s)")
    ap.add_argument("--daftar", type=Path, default=BAWAAN_DAFTAR, help="imageclasslist.txt (bawaan: %(default)s)")
    ap.add_argument("--images", type=Path, default=BAWAAN_CITRA, help="folder citra ExDark (bawaan: %(default)s)")
    ap.add_argument(
        "-o", "--keluaran", type=Path, default=BAWAAN_KELUARAN, help="folder keluaran (bawaan: %(default)s)"
    )
    ap.add_argument("--aturan", choices=["pilihan-tengah", "indoor", "semua"], default="pilihan-tengah")
    ap.add_argument(
        "--split",
        choices=["semua-latih", "ikuti-exdark"],
        default="semua-latih",
        help="semua citra ke train, atau ikuti pembagian resmi ExDark",
    )
    ap.add_argument(
        "--mode",
        choices=["symlink", "copy", "hardlink"],
        default="symlink",
        help="cara menaruh citra di folder keluaran",
    )
    ap.add_argument("--val", help="nilai 'val' di data.yaml, mis. jalur data validasi rekaman sendiri")
    ap.add_argument(
        "--hanya-hitung",
        action="store_true",
        help="hanya hitung seleksi dan instance, tanpa citra dan tanpa menulis apa pun",
    )
    a = ap.parse_args(argv)
    perlu = [("--daftar", a.daftar, "berkas"), ("--anno", a.anno, "folder")]
    if not a.hanya_hitung:
        perlu.append(("--images", a.images, "folder"))
    for opsi, jalur, jenis in perlu:
        ada = jalur.is_file() if jenis == "berkas" else jalur.is_dir()
        if not ada:
            print(
                f"galat: {jenis} untuk {opsi} tidak ditemukan: {jalur}. Lihat bagian Dataset di README.md.",
                file=sys.stderr,
            )
            return 1
    try:
        ringkas = konversi(
            a.anno,
            a.daftar,
            None if a.hanya_hitung else a.images,
            None if a.hanya_hitung else a.keluaran,
            a.aturan,
            a.split,
            a.mode,
            a.val,
        )
    except (OSError, ValueError) as e:
        print(f"galat: {e}", file=sys.stderr)
        return 1
    cetak_ringkasan(ringkas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
