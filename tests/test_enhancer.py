"""Uji kerangka CA-Zero-DCE++: bentuk keluaran, jumlah parameter, sifat kurva, dan loss."""

import pytest
import torch

from lowlight.enhancer import CAZeroDCEPP, ChannelAttention, DCENet, DCENetConfig, LossWeights, ZeroDCELoss, apply_curve
from lowlight.enhancer.losses import (
    ColorConstancyLoss,
    ExposureControlLoss,
    IlluminationSmoothnessLoss,
    SpatialConsistencyLoss,
)


def jumlah_parameter(modul: torch.nn.Module) -> int:
    return sum(p.numel() for p in modul.parameters())


# ------------------------------------------------------------------ channel attention
def test_ca_bentuk_dan_rentang_bobot():
    ca = ChannelAttention(32, reduction=4)
    x = torch.randn(2, 32, 8, 8)
    bobot = ca.weights(x)
    assert bobot.shape == (2, 32, 1, 1)
    assert bool((bobot > 0).all() and (bobot < 1).all())
    assert ca(x).shape == x.shape


def test_ca_memperkecil_magnitudo_karena_bobot_di_bawah_satu():
    ca = ChannelAttention(16, reduction=4)
    x = torch.rand(1, 16, 6, 6)
    assert bool((ca(x).abs() <= x.abs() + 1e-6).all())


def test_ca_jumlah_parameter_tanpa_bias():
    ca = ChannelAttention(32, reduction=4)
    assert jumlah_parameter(ca) == 2 * 32 * 8


def test_ca_tolak_argumen_tidak_valid():
    with pytest.raises(ValueError):
        ChannelAttention(0)
    with pytest.raises(ValueError):
        ChannelAttention(8, reduction=0)


# ------------------------------------------------------------------------------ kurva
def test_kurva_alpha_nol_tidak_mengubah_citra():
    x = torch.rand(1, 3, 8, 8)
    assert torch.allclose(apply_curve(x, torch.zeros_like(x), iterations=4), x)


def test_kurva_tetap_di_rentang_nol_satu_untuk_alpha_apa_pun():
    x = torch.rand(2, 3, 16, 16)
    alpha = torch.empty_like(x).uniform_(-1, 1)
    hasil = apply_curve(x, alpha, iterations=8)
    assert float(hasil.min()) >= 0.0 and float(hasil.max()) <= 1.0


def test_kurva_alpha_positif_mencerahkan_dan_monoton():
    x = torch.rand(1, 3, 8, 8) * 0.5
    alpha = torch.full_like(x, 0.8)
    satu = apply_curve(x, alpha, iterations=1)
    empat = apply_curve(x, alpha, iterations=4)
    assert bool((satu >= x).all()) and bool((empat >= satu).all())


def test_kurva_menerima_alpha_bersama_atau_per_iterasi():
    x = torch.rand(1, 3, 8, 8)
    bersama = torch.rand(1, 3, 8, 8)
    assert torch.allclose(apply_curve(x, bersama, 4), apply_curve(x, bersama.repeat(1, 4, 1, 1), 4))
    with pytest.raises(ValueError):
        apply_curve(x, torch.rand(1, 5, 8, 8), 4)
    with pytest.raises(ValueError):
        apply_curve(x, bersama, 0)


# ---------------------------------------------------------------------------- DCE-Net
def test_dcenet_tanpa_ca_sekitar_sepuluh_ribu_parameter():
    # Bab 2: Zero-DCE++ memiliki sekitar 10 ribu parameter (tiga kanal keluaran, DWConv 32 kanal)
    net = DCENet(DCENetConfig(use_ca=False))
    assert jumlah_parameter(net) == 10561


def test_dcenet_ca_menambah_enam_modul():
    tanpa = jumlah_parameter(DCENet(DCENetConfig(use_ca=False)))
    dengan = jumlah_parameter(DCENet(DCENetConfig(use_ca=True, ca_reduction=4)))
    assert dengan - tanpa == 6 * 2 * 32 * 8


def test_dcenet_alpha_tiga_kanal_di_rentang_tanh():
    with torch.no_grad():
        alpha = DCENet()(torch.rand(2, 3, 20, 30))
    assert alpha.shape == (2, 3, 20, 30)
    assert float(alpha.min()) >= -1.0 and float(alpha.max()) <= 1.0


@pytest.mark.parametrize("scale", [1, 4, 12])
@pytest.mark.parametrize("ukuran", [(96, 128), (101, 157)])
def test_enhancer_bentuk_keluaran_untuk_ukuran_sembarang(scale, ukuran):
    model = CAZeroDCEPP(DCENetConfig(scale_factor=scale)).eval()
    x = torch.rand(2, 3, *ukuran)
    with torch.no_grad():
        enhanced, alpha = model(x)
    assert enhanced.shape == x.shape and alpha.shape == x.shape
    assert float(enhanced.min()) >= 0.0 and float(enhanced.max()) <= 1.0


# ------------------------------------------------------------------------------ loss
def test_loss_spasial_nol_untuk_citra_yang_sama_dan_positif_bila_berbeda():
    x = torch.rand(1, 3, 32, 32)
    loss = SpatialConsistencyLoss()
    assert float(loss(x, x)) == 0.0
    assert float(loss(torch.rand_like(x), x)) > 0.0


def test_loss_eksposur_nol_pada_target_dan_positif_di_luarnya():
    loss = ExposureControlLoss(target=0.5)
    assert float(loss(torch.full((1, 3, 32, 32), 0.5))) == pytest.approx(0.0, abs=1e-7)
    assert float(loss(torch.full((1, 3, 32, 32), 0.2))) == pytest.approx(0.3, abs=1e-6)
    assert float(ExposureControlLoss(norm="l2")(torch.full((1, 3, 32, 32), 0.2))) == pytest.approx(0.09, abs=1e-6)
    with pytest.raises(ValueError):
        ExposureControlLoss(norm="l3")


def test_loss_warna_nol_untuk_citra_abu_dan_positif_untuk_citra_berwarna():
    loss = ColorConstancyLoss()
    abu = torch.rand(1, 1, 16, 16).repeat(1, 3, 1, 1)
    berwarna = torch.cat([torch.ones(1, 1, 16, 16), torch.zeros(1, 2, 16, 16)], dim=1)
    assert float(loss(abu)) == pytest.approx(0.0, abs=1e-7)
    assert float(loss(berwarna)) > 0.0


def test_loss_kehalusan_nol_untuk_peta_konstan_dan_positif_untuk_derau():
    loss = IlluminationSmoothnessLoss()
    assert float(loss(torch.full((1, 3, 16, 16), 0.3))) == 0.0
    assert float(loss(torch.rand(1, 3, 16, 16))) > 0.0


def test_loss_gabungan_memakai_bobot_dan_memberi_gradien_ke_semua_parameter():
    model = CAZeroDCEPP(DCENetConfig(scale_factor=4))
    x = torch.rand(2, 3, 64, 64)
    enhanced, alpha = model(x)
    total, bagian = ZeroDCELoss()(x, enhanced, alpha)
    w = LossWeights()
    manual = bagian["spa"] + bagian["exp"] + w.color * bagian["col"] + w.smoothness * bagian["tva"]
    assert torch.allclose(total, manual)
    assert torch.isfinite(total)
    total.backward()
    assert all(p.grad is not None and bool(torch.isfinite(p.grad).all()) for p in model.parameters())


def test_satu_langkah_pelatihan_menjaga_loss_tetap_berhingga():
    torch.manual_seed(0)
    model = CAZeroDCEPP(DCENetConfig(scale_factor=4))
    optim = torch.optim.Adam(model.parameters(), lr=1e-4)
    kriteria = ZeroDCELoss()
    x = torch.rand(4, 3, 64, 64) * 0.3
    for _ in range(3):
        enhanced, alpha = model(x)
        total, _ = kriteria(x, enhanced, alpha)
        optim.zero_grad()
        total.backward()
        optim.step()
        assert torch.isfinite(total)
