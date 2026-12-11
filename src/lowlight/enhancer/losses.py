"""Empat fungsi rugi tanpa citra acuan untuk Zero-DCE++ (Persamaan 2.2 di Bab 2).

    L_total = L_spa + L_exp + W_col * L_col + W_tvA * L_tvA

Bobot bawaan mengikuti CA-Zero-DCE++ (Megalingam et al., 2026): E = 0,5, W_col = 0,5, W_tvA = 300.
Zero-DCE++ asli memakai E = 0,6 dan W_tvA = 20. Rumus mengikuti Guo et al. (2020) dan Li et al. (2022);
beberapa detail (norma L1 atau L2 pada L_exp, penanganan tepi pada L_spa) tidak ditetapkan paper dan
dicatat di docstring masing-masing.
"""

from dataclasses import dataclass

import torch
import torch.nn.functional as F
from torch import nn


def _luminance(x: torch.Tensor) -> torch.Tensor:
    """Intensitas rata-rata antar-kanal, bentuk (B, 1, H, W)."""
    return x.mean(dim=1, keepdim=True)


class SpatialConsistencyLoss(nn.Module):
    """L_spa: selisih intensitas antar-wilayah bertetangga harus sama antara masukan dan keluaran.

    Citra dibagi menjadi wilayah `region` x `region` piksel (rata-rata intensitas), lalu tiap wilayah
    dibandingkan dengan empat tetangganya. Selisih hanya dihitung pada tetangga yang ada (tanpa padding nol).
    """

    def __init__(self, region: int = 4):
        super().__init__()
        self.region = region

    def forward(self, enhanced: torch.Tensor, original: torch.Tensor) -> torch.Tensor:
        e = F.avg_pool2d(_luminance(enhanced), self.region)
        o = F.avg_pool2d(_luminance(original), self.region)
        terms = []
        for dim in (2, 3):  # vertikal, horizontal; tiap pasangan tetangga dihitung dua arah
            de = (e.narrow(dim, 1, e.shape[dim] - 1) - e.narrow(dim, 0, e.shape[dim] - 1)).abs()
            do = (o.narrow(dim, 1, o.shape[dim] - 1) - o.narrow(dim, 0, o.shape[dim] - 1)).abs()
            terms.append(((de - do) ** 2).mean() * 2)
        return sum(terms)  # pyright: ignore[reportReturnType]


class ExposureControlLoss(nn.Module):
    """L_exp: jarak rata-rata intensitas tiap wilayah `patch` x `patch` terhadap target eksposur E.

    Rumus paper memakai nilai mutlak (norm="l1"). Beberapa implementasi memakai kuadrat (norm="l2");
    paper CA-Zero-DCE++ tidak menyebut pilihannya, jadi ini hiperparameter yang perlu dicatat.
    """

    def __init__(self, patch: int = 16, target: float = 0.5, norm: str = "l1"):
        super().__init__()
        if norm not in ("l1", "l2"):
            raise ValueError("norm harus 'l1' atau 'l2'")
        self.patch, self.target, self.norm = patch, target, norm

    def forward(self, enhanced: torch.Tensor) -> torch.Tensor:
        local = F.avg_pool2d(_luminance(enhanced), self.patch)
        diff = local - self.target
        return diff.abs().mean() if self.norm == "l1" else (diff**2).mean()


class ColorConstancyLoss(nn.Module):
    """L_col: kuadrat selisih rata-rata antar-kanal warna (asumsi Gray-World), pasangan RG, RB, dan GB."""

    def forward(self, enhanced: torch.Tensor) -> torch.Tensor:
        r, g, b = enhanced.mean(dim=(2, 3)).unbind(dim=1)
        return ((r - g) ** 2 + (r - b) ** 2 + (g - b) ** 2).mean()


class IlluminationSmoothnessLoss(nn.Module):
    """L_tvA: penalti variasi total pada peta parameter alpha, (|dx| + |dy|) dikuadratkan."""

    def forward(self, alpha: torch.Tensor) -> torch.Tensor:
        dx = (alpha[:, :, :, 1:] - alpha[:, :, :, :-1]).abs()[:, :, :-1, :]
        dy = (alpha[:, :, 1:, :] - alpha[:, :, :-1, :]).abs()[:, :, :, :-1]
        return ((dx + dy) ** 2).mean()


@dataclass(frozen=True)
class LossWeights:
    exposure_target: float = 0.5
    exposure_patch: int = 16
    exposure_norm: str = "l1"
    color: float = 0.5
    smoothness: float = 300.0
    spatial_region: int = 4


class ZeroDCELoss(nn.Module):
    """Gabungan empat loss. Kembalikan (total, komponen) dengan komponen berupa dict nilai tanpa bobot."""

    def __init__(self, weights: LossWeights | None = None):
        super().__init__()
        w = weights or LossWeights()
        self.weights = w
        self.spa = SpatialConsistencyLoss(w.spatial_region)
        self.exp = ExposureControlLoss(w.exposure_patch, w.exposure_target, w.exposure_norm)
        self.col = ColorConstancyLoss()
        self.tva = IlluminationSmoothnessLoss()

    def forward(
        self, original: torch.Tensor, enhanced: torch.Tensor, alpha: torch.Tensor
    ) -> tuple[torch.Tensor, dict[str, torch.Tensor]]:
        parts = {
            "spa": self.spa(enhanced, original),
            "exp": self.exp(enhanced),
            "col": self.col(enhanced),
            "tva": self.tva(alpha),
        }
        total = parts["spa"] + parts["exp"] + self.weights.color * parts["col"] + self.weights.smoothness * parts["tva"]
        return total, parts
