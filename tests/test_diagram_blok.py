"""Uji pustaka diagram_blok: panah selalu lurus, galat jelas, dan keluaran gambar benar."""

import pytest
from diagram_blok import Diagram, Grid, Tema


def alfa(gambar, x: int, y: int) -> int:
    """Nilai alfa satu piksel gambar RGBA."""
    a = gambar.getchannel("A")
    return a.tobytes()[y * a.width + x]


def dua_kotak_sejajar() -> Diagram:
    d = Diagram(400, 200)
    d.kotak("a", 20, 40, 100, 60, judul="A")
    d.kotak("b", 220, 40, 100, 60, judul="B")
    return d


def test_panah_horizontal_otomatis_lurus():
    d = dua_kotak_sejajar()
    d.panah("a", "b")
    x1, y1, x2, y2 = d._selesaikan(d._panah[0])
    assert y1 == y2 == 70
    assert (x1, x2) == (120, 220)


def test_panah_vertikal_dengan_x_dipaksa():
    d = Diagram(400, 300)
    d.kotak("atas", 20, 20, 200, 60)
    d.kotak("bawah", 20, 180, 200, 60)
    d.panah("atas", "bawah", x=50)
    x1, y1, x2, y2 = d._selesaikan(d._panah[0])
    assert x1 == x2 == 50
    assert (y1, y2) == (80, 180)


def test_kotak_tidak_sejajar_ditolak():
    d = Diagram(400, 300)
    d.kotak("p", 10, 10, 100, 60)
    d.kotak("q", 200, 150, 100, 60)
    d.panah("p", "q")
    with pytest.raises(ValueError, match="tidak bisa lurus"):
        d.render()


def test_garis_miring_ditolak_kecuali_diminta():
    d = Diagram(400, 300)
    d.garis_panah((10, 10), (100, 80))
    with pytest.raises(ValueError, match="miring"):
        d.render()
    d2 = Diagram(400, 300)
    d2.garis_panah((10, 10), (100, 80), miring=True)
    d2.render()


def test_id_ganda_dan_gaya_tidak_ada():
    d = Diagram(100, 100)
    d.kotak("a", 0, 0, 10, 10)
    with pytest.raises(ValueError, match="sudah dipakai"):
        d.kotak("a", 0, 0, 10, 10)
    with pytest.raises(KeyError, match="tidak ada"):
        d.kotak("b", 0, 0, 10, 10, gaya="nggak-ada")


def test_panah_menembus_kotak_lain_dicatat():
    d = Diagram(300, 400)
    d.kotak("atas", 50, 10, 100, 60)
    d.kotak("tengah", 50, 150, 100, 60)
    d.kotak("bawah", 50, 300, 100, 60)
    d.panah("atas", "bawah")
    d.render()
    assert any("menembus kotak 'tengah'" in p for p in d.peringatan)


def test_grid_menggabungkan_baris_dan_menimpa_nilai():
    g = Grid(kolom=[(10, 100), (130, 100)], baris=[(20, 50), (90, 50), (160, 50)])
    assert g(1, 0) == {"x": 130, "y": 20, "w": 100, "h": 50}
    assert g(0, 1, baris=2) == {"x": 10, "y": 90, "w": 100, "h": 120}
    assert g(0, 0, x=5, w=300)["w"] == 300
    with pytest.raises(IndexError):
        g(2, 0)


def test_latar_transparan_menghapus_latar_label():
    d = dua_kotak_sejajar()
    d.panah("a", "b", label="uji")
    img = d.render(skala=1)
    assert img.mode == "RGB"
    tr = Diagram(400, 200, tema=Tema(latar="transparan"))
    tr.kotak("a", 20, 40, 100, 60)
    tr.kotak("b", 220, 40, 100, 60)
    tr.panah("a", "b", label="uji")
    gambar = tr.render(skala=1)
    assert gambar.mode == "RGBA"
    assert alfa(gambar, 2, 2) == 0  # sudut luar transparan
    assert alfa(gambar, 70, 70) == 255  # isi kotak buram
