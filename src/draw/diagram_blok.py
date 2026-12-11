"""diagram_blok: pustaka kecil untuk diagram blok dengan panah lurus (hanya horizontal atau vertikal).

Kamu mendeskripsikan diagram (kotak, bingkai, panah, keterangan), pustaka yang menggambar.
Panah dihitung otomatis dari posisi kotak, jadi tidak perlu menghitung koordinat ujung panah,
dan tidak mungkin berkelok atau miring kecuali kamu memintanya (miring=True).

Mulai cepat
-----------
    from diagram_blok import Diagram

    d = Diagram(900, 500)
    d.bingkai("pi", 20, 20, 560, 460, judul="Raspberry Pi 5", gaya="biru")
    d.kotak("a", 60, 100, 200, 100, judul="Program", sub="inferensi", gaya="biru")
    d.kotak("b", 320, 100, 200, 100, judul="Log", sub="waktu per tahap", gaya="biru")
    d.kotak("lap", 650, 100, 200, 100, judul="Laptop", gaya="hijau")
    d.panah("a", "b", label="frame")            # horizontal, otomatis
    d.panah("b", "lap", gaya="putus")           # menembus bingkai Pi, tetap lurus
    d.simpan("contoh.png")

Konsep
------
* Koordinat dalam piksel logis (kiri-atas = 0,0). Berkas akhir dikali `skala` (bawaan 2).
* Urutan menulis bebas. Saat digambar: bingkai, kotak, panah, keterangan panah, legenda.
* `panah(a, b)`: a dan b adalah id kotak atau bingkai. Kalau dua sisinya saling berhadapan secara
  vertikal, panahnya vertikal di tengah irisan kedua kotak. Kalau berhadapan horizontal,
  panahnya horizontal. Pilih posisi sendiri dengan x=... (vertikal) atau y=... (horizontal).
  Kalau tidak bisa lurus (kotak tidak sejajar), muncul galat yang menyebut kotak mana yang harus digeser.
* `Grid` memberi koordinat kotak dari kolom dan baris, jadi menggeser satu baris cukup mengubah satu angka.
* `bingkai(..., sekitar=["a", "b"], padding=30)` membuat bingkai yang membungkus kotak lain otomatis.
* Gaya bisa ditambah: d.gaya_kotak("merah", isi="#FFD0D0"), d.gaya_panah("serial", warna="#0050C0", putus=True).
* Teks otomatis dikecilkan kalau melebihi lebar kotak, dan hal itu dicatat di `d.peringatan`.
  Panah yang menembus kotak lain juga dicatat di sana.

Tema dari berkas
----------------
Pengaturan gaya yang sama untuk semua gambar (font, ukuran huruf, warna, tebal garis, bentuk kepala panah)
bisa disimpan di berkas TOML dan dimuat dengan Tema.muat("cetak") (= tema_cetak.toml di folder ini)
atau Tema.muat("/jalur/ke/berkas.toml"). Isi berkas boleh sebagian saja,
sisanya memakai bawaan kode. Kunci yang salah ketik ditolak dengan pesan galat. Lihat tema_berwarna.toml
(semua pengaturan beserta penjelasannya) dan tema_cetak.toml (hitam-putih untuk dicetak).
Posisi, ukuran kotak, dan isi teks sengaja tidak masuk berkas tema, karena itu urusan tiap gambar.

Latar transparan: Diagram(..., latar="transparan"), atau [warna] latar = "transparan" di berkas tema. PNG-nya RGBA,
dan latar di belakang keterangan panah ikut dihapus. Teks dan garis tetap gelap, jadi pakai di halaman berlatar terang.

Butuh Pillow dan Python 3.11 ke atas (tomllib). Font bawaan Liberation Sans (mirip Arial), dengan cadangan lain.
"""

from __future__ import annotations

import math
import tomllib
from collections.abc import Sequence
from dataclasses import dataclass, field, fields, replace
from functools import cache
from pathlib import Path
from typing import TypedDict

from PIL import Image, ImageDraw, ImageFont

__all__ = ["Diagram", "GayaBingkai", "GayaKotak", "GayaPanah", "Grid", "Sel", "Tema"]

# Daftar kandidat font, dicoba berurutan. Jalur font beda tiap mesin, jadi satu jalur tetap kurang tahan pindah komputer.
FONT_REG = (
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",  # Debian, Ubuntu
    "/usr/share/fonts/liberation/LiberationSans-Regular.ttf",  # Fedora
    "/usr/share/fonts/TTF/LiberationSans-Regular.ttf",  # Arch
    "LiberationSans-Regular.ttf",
    "Arial.ttf",
    "arial.ttf",
    "/Library/Fonts/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "DejaVuSans.ttf",
)
FONT_TEBAL = (
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/TTF/LiberationSans-Bold.ttf",
    "LiberationSans-Bold.ttf",
    "Arial Bold.ttf",
    "arialbd.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "DejaVuSans-Bold.ttf",
)

SS = 4  # pengali saat menggambar, supaya garis dan huruf halus setelah diperkecil

Titik = tuple[float, float]
Rect = tuple[float, float, float, float]  # x0, y0, x1, y1


# ----------------------------------------------------------------------------- tema
@dataclass
class GayaKotak:
    isi: str | None = "white"
    garis: str = "#404040"
    tebal: float = 3


@dataclass
class GayaBingkai:
    garis: str = "#404040"
    tebal: float = 3
    putus: bool = False
    warna_judul: str | None = None  # None = sama dengan garis


@dataclass
class GayaPanah:
    warna: str = "#404040"
    putus: bool = False
    tebal: float = 3


def _kotak_bawaan() -> dict[str, GayaKotak]:
    return {
        "putih": GayaKotak("white"),
        "biru": GayaKotak("#DDEBF7"),
        "kuning": GayaKotak("#FFF2CC"),
        "hijau": GayaKotak("#E2EFDA"),
        "abu": GayaKotak("#F2F2F2"),
    }


def _bingkai_bawaan() -> dict[str, GayaBingkai]:
    return {
        "hitam": GayaBingkai("#404040"),
        "biru": GayaBingkai("#2F5597", tebal=4),
        "hijau": GayaBingkai("#548235"),
        "abu": GayaBingkai("#595959", putus=True),
    }


def _panah_bawaan() -> dict[str, GayaPanah]:
    return {
        "data": GayaPanah("#404040"),
        "daya": GayaPanah("#C00000"),
        "putus": GayaPanah("#595959", putus=True),
    }


@cache
def _pilih_font(kandidat: tuple[str, ...]) -> str:
    for k in kandidat:
        try:
            ImageFont.truetype(k, 12)
            return k
        except OSError:
            continue
    raise OSError(
        "tidak ada font yang bisa dibuka. Dicoba: "
        + ", ".join(kandidat)
        + ". Pasang Liberation Sans atau isi [font] di berkas tema dengan jalur font yang ada."
    )


_KUNCI_TOML = {
    "font": {"regular": "font_reg", "tebal": "font_tebal"},
    "ukuran": {
        "judul": "ukuran_judul",
        "sub": "ukuran_sub",
        "label": "ukuran_label",
        "judul_bingkai": "ukuran_judul_bingkai",
    },
    "warna": {"teks": "warna_teks", "label": "warna_label", "latar": "latar"},
    "garis": {
        "radius_kotak": "radius_kotak",
        "radius_bingkai": "radius_bingkai",
        "kepala_panjang": "kepala_panjang",
        "kepala_setengah": "kepala_setengah",
        "dash": "dash",
        "jeda": "jeda",
    },
    "keluaran": {"skala": "skala"},
}


@dataclass
class Tema:
    font_reg: str | Sequence[str] = FONT_REG  # satu jalur, atau daftar kandidat
    font_tebal: str | Sequence[str] = FONT_TEBAL
    ukuran_judul: float = 30
    ukuran_sub: float = 25
    ukuran_label: float = 24
    ukuran_judul_bingkai: float = 26
    warna_teks: str = "#111111"
    warna_label: str = "#222222"
    latar: str = "white"
    radius_kotak: float = 16
    radius_bingkai: float = 22
    kepala_panjang: float = 24  # panjang kepala panah
    kepala_setengah: float = 10  # setengah lebar kepala panah
    dash: float = 14  # panjang goresan garis putus-putus
    jeda: float = 9  # panjang celah garis putus-putus
    skala: int = 2  # pengali ukuran berkas terhadap koordinat logis
    kotak: dict[str, GayaKotak] = field(default_factory=_kotak_bawaan)
    bingkai: dict[str, GayaBingkai] = field(default_factory=_bingkai_bawaan)
    panah: dict[str, GayaPanah] = field(default_factory=_panah_bawaan)

    @property
    def transparan(self) -> bool:
        """True jika latar diatur "transparan" (juga "transparent" atau "none")."""
        return str(self.latar).strip().lower() in ("transparan", "transparent", "none")

    @property
    def warna_latar(self):
        """Warna untuk mengisi/menghapus latar: warna latar biasa, atau (0, 0, 0, 0) bila transparan."""
        return (0, 0, 0, 0) if self.transparan else self.latar

    def jalur_font(self, tebal: bool = False) -> str:
        """Jalur font pertama dari daftar kandidat yang bisa dibuka."""
        k = self.font_tebal if tebal else self.font_reg
        return _pilih_font((k,) if isinstance(k, str) else tuple(k))

    @classmethod
    def muat(cls, nama_atau_jalur: str | Path) -> Tema:
        """Muat tema dari jalur berkas .toml, atau dari nama (mis. "cetak" = tema_cetak.toml di folder pustaka ini)."""
        p = Path(nama_atau_jalur)
        if not p.is_file():
            p = Path(__file__).resolve().parent / f"tema_{nama_atau_jalur}.toml"
        if not p.is_file():
            ada = sorted(f.stem[5:] for f in Path(__file__).resolve().parent.glob("tema_*.toml"))
            raise FileNotFoundError(
                f"tema '{nama_atau_jalur}' tidak ditemukan: bukan berkas, dan tidak ada {p.name}. "
                f"Tema yang tersedia: {', '.join(ada) or '(tidak ada)'}"
            )
        return cls.dari_toml(p)

    @classmethod
    def dari_toml(cls, jalur: str | Path) -> Tema:
        """Muat tema dari berkas TOML. Pengaturan yang tidak ditulis memakai bawaan kode."""
        jalur = Path(jalur)
        with open(jalur, "rb") as f:
            data = tomllib.load(f)
        t = cls()
        bagian_sah = set(_KUNCI_TOML) | {"kotak", "bingkai", "panah"}
        if set(data) - bagian_sah:
            raise ValueError(
                f"{jalur.name}: bagian tidak dikenal: {', '.join(sorted(set(data) - bagian_sah))}. "
                f"Pilihan: {', '.join(sorted(bagian_sah))}"
            )
        for bagian, pemetaan in _KUNCI_TOML.items():
            for kunci, nilai in data.get(bagian, {}).items():
                if kunci not in pemetaan:
                    raise ValueError(
                        f"{jalur.name}: [{bagian}] tidak punya kunci '{kunci}'. Pilihan: {', '.join(sorted(pemetaan))}"
                    )
                setattr(t, pemetaan[kunci], tuple(nilai) if isinstance(nilai, list) else nilai)
        for bagian, kamus, kelas in (
            ("kotak", t.kotak, GayaKotak),
            ("bingkai", t.bingkai, GayaBingkai),
            ("panah", t.panah, GayaPanah),
        ):
            for nama, nilai in data.get(bagian, {}).items():
                if not isinstance(nilai, dict):
                    raise ValueError(f"{jalur.name}: [{bagian}.{nama}] harus berupa tabel, bukan nilai tunggal")
                sah = {f.name for f in fields(kelas)}
                if set(nilai) - sah:
                    raise ValueError(
                        f"{jalur.name}: [{bagian}.{nama}] tidak punya kunci "
                        f"{', '.join(sorted(set(nilai) - sah))}. Pilihan: {', '.join(sorted(sah))}"
                    )
                kamus[nama] = replace(kamus.get(nama, kelas()), **nilai)  # pyright: ignore[reportArgumentType]
        return t


# ------------------------------------------------------------------------ elemen
@dataclass
class _Kotak:
    id: str
    x: float
    y: float
    w: float
    h: float
    gaya: str
    baris: list[tuple[str, float, bool]]  # (teks, ukuran, tebal)
    putus: bool = False


@dataclass
class _Bingkai:
    id: str
    x: float | None
    y: float | None
    w: float | None
    h: float | None
    sekitar: list[str] | None
    padding: tuple[float, float, float, float]
    judul: str
    judul_xy: Titik | None
    judul_pos: str
    ukuran_judul: float | None
    gaya: str


@dataclass
class _Panah:
    awal: str | Titik
    akhir: str | Titik
    gaya: str
    x: float | None
    y: float | None
    label: str | None
    label_pos: str | None
    label_t: float
    label_jarak: float | None
    label_xy: Titik | None
    dua_arah: bool
    tanpa_kepala: bool
    miring: bool
    jarak_awal: float
    jarak_akhir: float


@dataclass
class _Legenda:
    x: float
    y: float
    item: list[tuple[str, str]]
    jarak: float
    panjang: float
    ukuran: float


class Sel(TypedDict):
    """Posisi dan ukuran satu kotak, hasil Grid. Dipakai sebagai d.kotak("a", **g(1, 2), ...)."""

    x: float
    y: float
    w: float
    h: float


class Grid:
    """Koordinat kotak dari kolom dan baris.

    kolom: daftar (x, lebar). baris: daftar (y, tinggi).
    g(k, b) mengembalikan Sel(x, y, w, h) untuk sel kolom k, baris b (mulai 0), siap dipakai: d.kotak("a", **g(1, 2), ...).
    Nilai x, y, w, h bisa ditimpa per kotak: g(0, 3, x=130, w=535).
    Satu kotak bisa melintasi beberapa sel: g(2, 2, baris=2) = tinggi dua baris (termasuk jeda di antaranya).
    """

    def __init__(self, kolom: Sequence[tuple[float, float]], baris: Sequence[tuple[float, float]]):
        self.kolom = list(kolom)
        self.baris = list(baris)

    def __call__(
        self,
        k: int,
        b: int,
        kolom: int = 1,
        baris: int = 1,
        *,
        x: float | None = None,
        y: float | None = None,
        w: float | None = None,
        h: float | None = None,
    ) -> Sel:
        if not (k >= 0 and k + kolom <= len(self.kolom) and b >= 0 and b + baris <= len(self.baris)):
            raise IndexError(
                f"sel ({k}, {b}) dengan lebar {kolom} kolom dan tinggi {baris} baris di luar grid "
                f"({len(self.kolom)} kolom, {len(self.baris)} baris)"
            )
        x0, _ = self.kolom[k]
        xk, wk = self.kolom[k + kolom - 1]
        y0, _ = self.baris[b]
        yb, hb = self.baris[b + baris - 1]
        return Sel(
            x=x0 if x is None else x,
            y=y0 if y is None else y,
            w=xk + wk - x0 if w is None else w,
            h=yb + hb - y0 if h is None else h,
        )


# ------------------------------------------------------------------------- pena
@cache
def _font(path: str, px: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, px)


_UKUR = ImageDraw.Draw(Image.new("RGB", (1, 1)))


class _Pena:
    """Primitif gambar pada kanvas yang diperbesar SS kali."""

    def __init__(self, img: Image.Image, tema: Tema):
        self.d = ImageDraw.Draw(img)
        self.tema = tema

    @staticmethod
    def P(v: float) -> int:
        return round(v * SS)

    def font(self, ukuran: float, tebal: bool = False) -> ImageFont.FreeTypeFont:
        return _font(self.tema.jalur_font(tebal), self.P(ukuran))

    def garis_putus(self, x1, y1, x2, y2, warna, lebar):
        dash, jeda = self.tema.dash, self.tema.jeda
        panjang = math.hypot(x2 - x1, y2 - y1)
        if panjang == 0:
            return
        ux, uy = (x2 - x1) / panjang, (y2 - y1) / panjang
        pos = 0.0
        while pos < panjang:
            akhir = min(pos + dash, panjang)
            self.d.line(
                [self.P(x1 + ux * pos), self.P(y1 + uy * pos), self.P(x1 + ux * akhir), self.P(y1 + uy * akhir)],
                fill=warna,
                width=self.P(lebar),
            )
            pos += dash + jeda

    def kepala(self, x, y, ux, uy, warna):
        panjang, setengah = self.tema.kepala_panjang, self.tema.kepala_setengah
        bx, by = x - ux * panjang, y - uy * panjang
        px, py = -uy, ux
        self.d.polygon(
            [
                (self.P(x), self.P(y)),
                (self.P(bx + px * setengah), self.P(by + py * setengah)),
                (self.P(bx - px * setengah), self.P(by - py * setengah)),
            ],
            fill=warna,
        )

    def panah(self, x1, y1, x2, y2, gaya: GayaPanah, kepala_akhir=True, kepala_awal=False):
        panjang = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / panjang, (y2 - y1) / panjang
        sx, sy, ex, ey = x1, y1, x2, y2
        potong = self.tema.kepala_panjang - 4  # garis berhenti sedikit di dalam kepala panah, tanpa celah
        if kepala_akhir:
            ex, ey = x2 - ux * potong, y2 - uy * potong
        if kepala_awal:
            sx, sy = x1 + ux * potong, y1 + uy * potong
        if gaya.putus:
            self.garis_putus(sx, sy, ex, ey, gaya.warna, gaya.tebal)
        else:
            self.d.line([self.P(sx), self.P(sy), self.P(ex), self.P(ey)], fill=gaya.warna, width=self.P(gaya.tebal))
        if kepala_akhir:
            self.kepala(x2, y2, ux, uy, gaya.warna)
        if kepala_awal:
            self.kepala(x1, y1, -ux, -uy, gaya.warna)

    def label(self, cx, cy, teks, ukuran, rata="tengah"):
        f = self.font(ukuran)
        kiri, atas, kanan, bawah = self.d.textbbox((0, 0), teks, font=f)
        lebar, tinggi = (kanan - kiri) / SS, (bawah - atas) / SS
        x0 = {"tengah": cx - lebar / 2, "kiri": cx, "kanan": cx - lebar}[rata]
        y0 = cy - tinggi / 2
        self.d.rectangle(
            [self.P(x0 - 5), self.P(y0 - 4), self.P(x0 + lebar + 5), self.P(y0 + tinggi + 4)],
            fill=self.tema.warna_latar,
        )  # bila transparan, latar label dihapus (bukan dicat putih)
        self.d.text((self.P(x0) - kiri, self.P(y0) - atas), teks, font=f, fill=self.tema.warna_label)

    def teks_tengah(self, cx, cy, baris):
        tinggi = [u * 1.2 for _, u, _ in baris]
        y = cy - sum(tinggi) / 2
        for (teks, ukuran, tebal), th in zip(baris, tinggi, strict=True):
            f = self.font(ukuran, tebal)
            kiri, atas, kanan, bawah = self.d.textbbox((0, 0), teks, font=f)
            lebar = (kanan - kiri) / SS
            self.d.text(
                (self.P(cx - lebar / 2) - kiri, self.P(y + th / 2) - (atas + bawah) // 2),
                teks,
                font=f,
                fill=self.tema.warna_teks,
            )
            y += th

    def kotak(self, x, y, w, h, gaya: GayaKotak, putus: bool):
        r = self.tema.radius_kotak
        self.d.rounded_rectangle(
            [self.P(x), self.P(y), self.P(x + w), self.P(y + h)],
            radius=self.P(r),
            fill=gaya.isi,
            outline=None if putus else gaya.garis,
            width=self.P(gaya.tebal),
        )
        if putus:
            self.tepi_putus(x, y, w, h, gaya.garis, gaya.tebal, r)

    def tepi_putus(self, x, y, w, h, warna, lebar, r):
        # sisi putus-putus, sudut melengkung utuh
        self.garis_putus(x + r, y, x + w - r, y, warna, lebar)
        self.garis_putus(x + r, y + h, x + w - r, y + h, warna, lebar)
        self.garis_putus(x, y + r, x, y + h - r, warna, lebar)
        self.garis_putus(x + w, y + r, x + w, y + h - r, warna, lebar)
        for cx, cy, a0 in (
            (x + r, y + r, 180),
            (x + w - r, y + r, 270),
            (x + w - r, y + h - r, 0),
            (x + r, y + h - r, 90),
        ):
            self.d.arc(
                [self.P(cx - r), self.P(cy - r), self.P(cx + r), self.P(cy + r)],
                a0,
                a0 + 90,
                fill=warna,
                width=self.P(lebar),
            )

    def bingkai(self, x, y, w, h, gaya: GayaBingkai):
        r = self.tema.radius_bingkai
        if gaya.putus:
            self.tepi_putus(x, y, w, h, gaya.garis, gaya.tebal, r)
        else:
            self.d.rounded_rectangle(
                [self.P(x), self.P(y), self.P(x + w), self.P(y + h)],
                radius=self.P(r),
                outline=gaya.garis,
                width=self.P(gaya.tebal),
            )


# ----------------------------------------------------------------------- diagram
class Diagram:
    def __init__(self, lebar: float, tinggi: float, tema: Tema | None = None, latar: str | None = None):
        self.lebar, self.tinggi = lebar, tinggi
        self.tema = tema or Tema()
        if latar:  # salinan, supaya objek Tema milik pemanggil tidak berubah
            self.tema = replace(self.tema, latar=latar)
        self.peringatan: list[str] = []
        self._kotak: dict[str, _Kotak] = {}
        self._bingkai: dict[str, _Bingkai] = {}
        self._panah: list[_Panah] = []
        self._legenda: list[_Legenda] = []

    # --- gaya tambahan
    def gaya_kotak(self, nama: str, isi: str | None = "white", garis: str = "#404040", tebal: float = 3) -> None:
        self.tema.kotak[nama] = GayaKotak(isi, garis, tebal)

    def gaya_bingkai(
        self, nama: str, garis: str = "#404040", tebal: float = 3, putus: bool = False, warna_judul: str | None = None
    ) -> None:
        self.tema.bingkai[nama] = GayaBingkai(garis, tebal, putus, warna_judul)

    def gaya_panah(self, nama: str, warna: str = "#404040", putus: bool = False, tebal: float = 3) -> None:
        self.tema.panah[nama] = GayaPanah(warna, putus, tebal)

    # --- elemen
    def kotak(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        judul: str | Sequence[str] = "",
        sub: str | Sequence[str] = (),
        gaya: str = "putih",
        ukuran_judul: float | None = None,
        ukuran_sub: float | None = None,
        baris: Sequence[tuple[str, float, bool]] | None = None,
        putus: bool = False,
    ) -> _Kotak:
        """Kotak dengan teks di tengah.

        judul: teks tebal (satu baris, atau daftar baris). sub: teks biasa di bawahnya (satu baris atau daftar).
        baris=[(teks, ukuran, tebal), ...] menimpa judul dan sub untuk kendali penuh.
        putus=True menggambar tepi putus-putus.
        """
        self._cek_id(id)
        self._cek_gaya(self.tema.kotak, gaya, "kotak")
        if baris is None:
            uj = ukuran_judul or self.tema.ukuran_judul
            us = ukuran_sub or self.tema.ukuran_sub
            baris = [(t, uj, True) for t in _daftar(judul) if t] + [(t, us, False) for t in _daftar(sub) if t]
        k = _Kotak(id, x, y, w, h, gaya, list(baris), putus)
        self._kotak[id] = k
        return k

    def bingkai(
        self,
        id: str,
        x: float | None = None,
        y: float | None = None,
        w: float | None = None,
        h: float | None = None,
        *,
        sekitar: Sequence[str] | None = None,
        padding: float | tuple[float, float, float, float] = 30,
        judul: str = "",
        judul_pos: str = "kiri-atas",
        judul_xy: Titik | None = None,
        ukuran_judul: float | None = None,
        gaya: str = "hitam",
    ) -> _Bingkai:
        """Bingkai berjudul. Beri x, y, w, h, atau sekitar=[id, ...] untuk membungkus kotak lain (+ padding).

        padding: angka, atau (kiri, atas, kanan, bawah). Beri ruang atas lebih besar bila ada judul.
        judul_pos: "kiri-atas" atau "kiri-bawah". judul_xy=(dx, dy) menimpa, relatif terhadap sudut kiri-atas bingkai.
        """
        self._cek_id(id)
        self._cek_gaya(self.tema.bingkai, gaya, "bingkai")
        if sekitar is None and None in (x, y, w, h):
            raise ValueError(f"bingkai '{id}': beri x, y, w, h, atau sekitar=[...]")
        if sekitar is not None and any(v is not None for v in (x, y, w, h)):
            raise ValueError(f"bingkai '{id}': pilih salah satu, x/y/w/h atau sekitar")
        if judul_pos not in ("kiri-atas", "kiri-bawah"):
            raise ValueError("judul_pos harus 'kiri-atas' atau 'kiri-bawah'")
        if isinstance(padding, int | float):
            pad = (padding, padding, padding, padding)
        else:
            kiri, atas, kanan, bawah = padding
            pad = (kiri, atas, kanan, bawah)
        b = _Bingkai(
            id, x, y, w, h, list(sekitar) if sekitar else None, pad, judul, judul_xy, judul_pos, ukuran_judul, gaya
        )
        self._bingkai[id] = b
        return b

    def panah(
        self,
        awal: str,
        akhir: str,
        *,
        gaya: str = "data",
        x: float | None = None,
        y: float | None = None,
        label: str | None = None,
        label_pos: str | None = None,
        label_t: float = 0.5,
        label_jarak: float | None = None,
        label_xy: Titik | None = None,
        dua_arah: bool = False,
        tanpa_kepala: bool = False,
        jarak_awal: float = 0,
        jarak_akhir: float = 0,
    ) -> None:
        """Panah lurus dari kotak/bingkai `awal` ke `akhir`.

        x=...: paksa panah vertikal di x itu. y=...: paksa horizontal di y itu. Tanpa keduanya, posisinya di tengah
        irisan kedua kotak. label_pos: "atas", "bawah", "kiri", "kanan" (bawaan: atas untuk horizontal, kanan untuk
        vertikal). label_t: posisi label sepanjang panah (0 = pangkal, 1 = ujung). label_xy menimpa semuanya.
        jarak_awal/jarak_akhir: sisakan celah dari tepi kotak.
        """
        self._cek_gaya(self.tema.panah, gaya, "panah")
        self._panah.append(
            _Panah(
                awal,
                akhir,
                gaya,
                x,
                y,
                label,
                label_pos,
                label_t,
                label_jarak,
                label_xy,
                dua_arah,
                tanpa_kepala,
                False,
                jarak_awal,
                jarak_akhir,
            )
        )

    def garis_panah(
        self,
        awal: Titik,
        akhir: Titik,
        *,
        gaya: str = "data",
        miring: bool = False,
        label: str | None = None,
        label_pos: str | None = None,
        label_t: float = 0.5,
        label_jarak: float | None = None,
        label_xy: Titik | None = None,
        dua_arah: bool = False,
        tanpa_kepala: bool = False,
    ) -> None:
        """Panah bebas antara dua titik. Galat jika miring, kecuali miring=True."""
        self._cek_gaya(self.tema.panah, gaya, "panah")
        self._panah.append(
            _Panah(
                (awal[0], awal[1]),
                (akhir[0], akhir[1]),
                gaya,
                None,
                None,
                label,
                label_pos,
                label_t,
                label_jarak,
                label_xy,
                dua_arah,
                tanpa_kepala,
                miring,
                0,
                0,
            )
        )

    def legenda(
        self,
        x: float,
        y: float,
        item: Sequence[tuple[str, str]],
        jarak: float = 48,
        panjang: float = 70,
        ukuran: float = 24,
    ) -> None:
        """Keterangan jenis garis. item: [("aliran data", "data"), ("jalur daya", "daya"), ...] (teks, nama gaya panah)."""
        for _, g in item:
            self._cek_gaya(self.tema.panah, g, "panah")
        self._legenda.append(_Legenda(x, y, list(item), jarak, panjang, ukuran))

    def titik(self, id: str, sisi: str, t: float = 0.5) -> Titik:
        """Titik di sisi kotak/bingkai ('atas', 'bawah', 'kiri', 'kanan'), t = posisi sepanjang sisi. Untuk garis_panah."""
        x0, y0, x1, y1 = self._rect(id)
        if sisi == "atas":
            return (x0 + (x1 - x0) * t, y0)
        if sisi == "bawah":
            return (x0 + (x1 - x0) * t, y1)
        if sisi == "kiri":
            return (x0, y0 + (y1 - y0) * t)
        if sisi == "kanan":
            return (x1, y0 + (y1 - y0) * t)
        raise ValueError("sisi harus 'atas', 'bawah', 'kiri', atau 'kanan'")

    # --- keluaran
    def render(self, skala: int | None = None) -> Image.Image:
        skala = skala or self.tema.skala
        self.peringatan = []
        mode = "RGBA" if self.tema.transparan else "RGB"
        img = Image.new(mode, (int(self.lebar * SS), int(self.tinggi * SS)), self.tema.warna_latar)
        pena = _Pena(img, self.tema)

        for b in self._bingkai.values():
            x0, y0, x1, y1 = self._rect(b.id)
            gaya = self.tema.bingkai[b.gaya]
            pena.bingkai(x0, y0, x1 - x0, y1 - y0, gaya)
            if b.judul:
                dx, dy = b.judul_xy if b.judul_xy else ((25, 13) if b.judul_pos == "kiri-atas" else (25, y1 - y0 - 38))
                pena.d.text(
                    (pena.P(x0 + dx), pena.P(y0 + dy)),
                    b.judul,
                    font=pena.font(b.ukuran_judul or self.tema.ukuran_judul_bingkai, True),
                    fill=gaya.warna_judul or gaya.garis,
                )

        for k in self._kotak.values():
            pena.kotak(k.x, k.y, k.w, k.h, self.tema.kotak[k.gaya], k.putus)
            baris = self._muat(k.id, k.baris, k.w - 28)
            pena.teks_tengah(k.x + k.w / 2, k.y + k.h / 2, baris)

        label_gambar = []
        for p in self._panah:
            x1, y1, x2, y2 = self._selesaikan(p)
            gaya = self.tema.panah[p.gaya]
            pena.panah(x1, y1, x2, y2, gaya, kepala_akhir=not p.tanpa_kepala, kepala_awal=p.dua_arah)
            if p.label:
                label_gambar.append((p, x1, y1, x2, y2))
        for p, x1, y1, x2, y2 in label_gambar:
            lx, ly, rata = self._posisi_label(p, x1, y1, x2, y2)
            pena.label(lx, ly, p.label, self.tema.ukuran_label, rata)

        for lg in self._legenda:
            for i, (teks, g) in enumerate(lg.item):
                yy = lg.y + i * lg.jarak
                pena.panah(lg.x, yy, lg.x + lg.panjang, yy, self.tema.panah[g])
                pena.d.text(
                    (pena.P(lg.x + lg.panjang + 15), pena.P(yy) - pena.P(14)),
                    teks,
                    font=pena.font(lg.ukuran),
                    fill=self.tema.warna_label,
                )

        if skala != SS:
            img = img.resize((int(self.lebar * skala), int(self.tinggi * skala)), Image.Resampling.LANCZOS)
        return img

    def simpan(self, jalur: str, skala: int | None = None) -> str:
        img = self.render(skala)
        img.save(jalur, optimize=True)
        for p in self.peringatan:
            print("peringatan:", p)
        print(f"tersimpan: {jalur} {img.size}")
        return jalur

    # --- internal
    def _cek_id(self, id: str) -> None:
        if id in self._kotak or id in self._bingkai:
            raise ValueError(f"id '{id}' sudah dipakai")

    @staticmethod
    def _cek_gaya(kamus: dict, nama: str, jenis: str) -> None:
        if nama not in kamus:
            raise KeyError(f"gaya {jenis} '{nama}' tidak ada. Pilihan: {', '.join(sorted(kamus))}")

    def _rect(self, id: str, _tumpukan: tuple[str, ...] = ()) -> Rect:
        if id in self._kotak:
            k = self._kotak[id]
            return (k.x, k.y, k.x + k.w, k.y + k.h)
        if id not in self._bingkai:
            raise KeyError(f"id '{id}' tidak ditemukan (kotak atau bingkai belum dibuat)")
        if id in _tumpukan:
            raise ValueError(f"bingkai '{id}' membungkus dirinya sendiri")
        b = self._bingkai[id]
        if b.sekitar is None:
            assert b.x is not None and b.y is not None and b.w is not None and b.h is not None
            return (b.x, b.y, b.x + b.w, b.y + b.h)
        r = [self._rect(i, (*_tumpukan, id)) for i in b.sekitar]
        kiri, atas, kanan, bawah = b.padding
        return (
            min(a[0] for a in r) - kiri,
            min(a[1] for a in r) - atas,
            max(a[2] for a in r) + kanan,
            max(a[3] for a in r) + bawah,
        )

    def _muat(self, id: str, baris, lebar_maks: float):
        """Kecilkan huruf tiap baris sampai muat dalam lebar kotak."""
        hasil = []
        for teks, ukuran, tebal in baris:
            asal = ukuran
            while ukuran > 14:
                f = _font(self.tema.jalur_font(tebal), _Pena.P(ukuran))
                kiri, _, kanan, _ = _UKUR.textbbox((0, 0), teks, font=f)
                if (kanan - kiri) / SS <= lebar_maks:
                    break
                ukuran -= 1
            if ukuran != asal:
                self.peringatan.append(f"kotak '{id}': teks \"{teks}\" dikecilkan dari {asal:g} ke {ukuran:g}")
            hasil.append((teks, ukuran, tebal))
        return hasil

    def _selesaikan(self, p: _Panah) -> tuple[float, float, float, float]:
        if isinstance(p.awal, str) and isinstance(p.akhir, str):
            x1, y1, x2, y2 = self._lurus(p.awal, p.akhir, p.x, p.y)
            ujung: tuple[str, ...] = (p.awal, p.akhir)
        elif isinstance(p.awal, tuple) and isinstance(p.akhir, tuple):
            (x1, y1), (x2, y2) = p.awal, p.akhir
            if not p.miring and abs(x1 - x2) > 1e-6 and abs(y1 - y2) > 1e-6:
                raise ValueError(f"panah dari {p.awal} ke {p.akhir} miring. Samakan x atau y, atau pakai miring=True")
            ujung = ()
        else:
            raise ValueError("panah: awal dan akhir harus sama-sama id atau sama-sama titik")
        panjang = math.hypot(x2 - x1, y2 - y1)
        if panjang == 0:
            raise ValueError(f"panah {p.awal} -> {p.akhir} panjangnya nol")
        ux, uy = (x2 - x1) / panjang, (y2 - y1) / panjang
        x1, y1 = x1 + ux * p.jarak_awal, y1 + uy * p.jarak_awal
        x2, y2 = x2 - ux * p.jarak_akhir, y2 - uy * p.jarak_akhir
        self._cek_tabrakan(p, x1, y1, x2, y2, ujung)
        return x1, y1, x2, y2

    def _lurus(
        self, awal: str, akhir: str, x_paksa: float | None, y_paksa: float | None
    ) -> tuple[float, float, float, float]:
        a, b = self._rect(awal), self._rect(akhir)
        nama = f"'{awal}' -> '{akhir}'"
        if x_paksa is not None and y_paksa is not None:
            raise ValueError(f"panah {nama}: beri x (vertikal) atau y (horizontal), jangan keduanya")
        irisan_x = (max(a[0], b[0]), min(a[2], b[2]))
        irisan_y = (max(a[1], b[1]), min(a[3], b[3]))
        if x_paksa is not None or (y_paksa is None and irisan_x[1] > irisan_x[0]):
            x = x_paksa if x_paksa is not None else (irisan_x[0] + irisan_x[1]) / 2
            for r, id in ((a, awal), (b, akhir)):
                if not (r[0] - 1e-6 <= x <= r[2] + 1e-6):
                    raise ValueError(f"panah {nama}: x={x:g} di luar '{id}' (lebarnya {r[0]:g} sampai {r[2]:g})")
            if a[3] <= b[1]:
                return x, a[3], x, b[1]
            if b[3] <= a[1]:
                return x, a[1], x, b[3]
            raise ValueError(
                f"panah {nama}: kedua kotak bertumpang tindih secara vertikal, tidak ada ruang untuk panah vertikal"
            )
        if y_paksa is not None or irisan_y[1] > irisan_y[0]:
            y = y_paksa if y_paksa is not None else (irisan_y[0] + irisan_y[1]) / 2
            for r, id in ((a, awal), (b, akhir)):
                if not (r[1] - 1e-6 <= y <= r[3] + 1e-6):
                    raise ValueError(f"panah {nama}: y={y:g} di luar '{id}' (tingginya {r[1]:g} sampai {r[3]:g})")
            if a[2] <= b[0]:
                return a[2], y, b[0], y
            if b[2] <= a[0]:
                return a[0], y, b[2], y
            raise ValueError(
                f"panah {nama}: kedua kotak bertumpang tindih secara horizontal, tidak ada ruang untuk panah horizontal"
            )
        raise ValueError(
            f"panah {nama} tidak bisa lurus: kotaknya tidak sejajar. Geser salah satu kotak sampai tepinya "
            f"berhimpit secara horizontal atau vertikal, atau pakai garis_panah() dengan titik sendiri"
        )

    def _cek_tabrakan(self, p: _Panah, x1, y1, x2, y2, ujung: tuple[str, ...]) -> None:
        for k in self._kotak.values():
            if k.id in ujung:
                continue
            kena = False
            if abs(x1 - x2) < 1e-6:
                kena = k.x < x1 < k.x + k.w and max(min(y1, y2), k.y) < min(max(y1, y2), k.y + k.h)
            elif abs(y1 - y2) < 1e-6:
                kena = k.y < y1 < k.y + k.h and max(min(x1, x2), k.x) < min(max(x1, x2), k.x + k.w)
            if kena:
                nama = f"{p.awal} -> {p.akhir}" if isinstance(p.awal, str) else f"({x1:g},{y1:g}) -> ({x2:g},{y2:g})"
                self.peringatan.append(f"panah {nama} menembus kotak '{k.id}'")

    @staticmethod
    def _posisi_label(p: _Panah, x1, y1, x2, y2) -> tuple[float, float, str]:
        if p.label_xy is not None:
            return p.label_xy[0], p.label_xy[1], "tengah"
        vertikal = abs(x1 - x2) < 1e-6
        pos = p.label_pos or ("kanan" if vertikal else "atas")
        mx, my = x1 + (x2 - x1) * p.label_t, y1 + (y2 - y1) * p.label_t
        jarak = p.label_jarak if p.label_jarak is not None else (12 if pos in ("kiri", "kanan") else 24)
        if pos == "atas":
            return mx, my - jarak, "tengah"
        if pos == "bawah":
            return mx, my + jarak, "tengah"
        if pos == "kanan":
            return mx + jarak, my, "kiri"
        if pos == "kiri":
            return mx - jarak, my, "kanan"
        raise ValueError("label_pos harus 'atas', 'bawah', 'kiri', atau 'kanan'")


def _daftar(v: str | Sequence[str]) -> list[str]:
    return [v] if isinstance(v, str) else list(v)
