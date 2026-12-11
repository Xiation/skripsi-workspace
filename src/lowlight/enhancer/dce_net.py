"""DCE-Net untuk Zero-DCE++ dengan opsi channel attention (CA-Zero-DCE++).

Ditulis dari deskripsi di Bab 2 (2.2.2.1 dan 2.2.2.2), yang bersumber dari Li et al. (2022) dan Megalingam et al. (2026):

- tujuh lapisan konvolusi 3x3 dengan sambungan lompat simetris,
- konvolusi depthwise separable (depthwise 3x3 lalu pointwise 1x1),
- masukan diperkecil dengan faktor `scale_factor` sebelum masuk jaringan, peta parameter diperbesar kembali,
- parameter sharing: jaringan hanya menghasilkan 3 kanal peta parameter yang dipakai pada semua iterasi,
- CA setelah ReLU pada enam lapisan pertama, tidak pada lapisan ketujuh (Tanh).
"""

from dataclasses import dataclass

import torch
import torch.nn.functional as F
from torch import nn

from lowlight.enhancer.ca import ChannelAttention
from lowlight.enhancer.curve import apply_curve


@dataclass(frozen=True)
class DCENetConfig:
    channels: int = 32
    scale_factor: int = 12  # faktor pengecilan masukan DCE-Net; 1 = tanpa pengecilan
    iterations: int = 4  # 8 pada Zero-DCE++ asli, 4 pada CA-Zero-DCE++
    use_ca: bool = True
    ca_reduction: int = 4  # pilihan desain, tidak disebut paper


class DepthwiseSeparableConv(nn.Module):
    """Konvolusi depthwise 3x3 diikuti pointwise 1x1."""

    def __init__(self, in_channels: int, out_channels: int):
        super().__init__()
        self.depthwise = nn.Conv2d(in_channels, in_channels, 3, padding=1, groups=in_channels)
        self.pointwise = nn.Conv2d(in_channels, out_channels, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.pointwise(self.depthwise(x))


class DCENet(nn.Module):
    """Penaksir peta parameter kurva alpha, tiga kanal di [-1, 1]."""

    def __init__(self, config: DCENetConfig | None = None):
        super().__init__()
        cfg = config or DCENetConfig()
        c = cfg.channels
        self.config = cfg
        # lapisan 1 sampai 4 berurutan, lapisan 5 sampai 7 menerima gabungan dengan lapisan simetrisnya
        self.convs = nn.ModuleList(
            [
                DepthwiseSeparableConv(3, c),  # 1
                DepthwiseSeparableConv(c, c),  # 2
                DepthwiseSeparableConv(c, c),  # 3
                DepthwiseSeparableConv(c, c),  # 4
                DepthwiseSeparableConv(2 * c, c),  # 5: gabungan keluaran 3 dan 4
                DepthwiseSeparableConv(2 * c, c),  # 6: gabungan keluaran 2 dan 5
                DepthwiseSeparableConv(2 * c, 3),  # 7: gabungan keluaran 1 dan 6
            ]
        )
        self.attention = nn.ModuleList(
            [ChannelAttention(c, cfg.ca_reduction) for _ in range(6)]
            if cfg.use_ca
            else [nn.Identity() for _ in range(6)]
        )

    def _block(self, index: int, x: torch.Tensor) -> torch.Tensor:
        """Konvolusi, ReLU, lalu CA (bila dipakai) untuk lapisan ke-(index + 1) dari enam lapisan pertama."""
        return self.attention[index](torch.relu(self.convs[index](x)))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        f1 = self._block(0, x)
        f2 = self._block(1, f1)
        f3 = self._block(2, f2)
        f4 = self._block(3, f3)
        f5 = self._block(4, torch.cat([f3, f4], dim=1))
        f6 = self._block(5, torch.cat([f2, f5], dim=1))
        return torch.tanh(self.convs[6](torch.cat([f1, f6], dim=1)))


class CAZeroDCEPP(nn.Module):
    """Enhancer lengkap: kecilkan, estimasi alpha, perbesar alpha, lalu terapkan kurva pada citra penuh."""

    def __init__(self, config: DCENetConfig | None = None):
        super().__init__()
        self.config = config or DCENetConfig()
        self.net = DCENet(self.config)

    def forward(self, image: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """Kembalikan (citra yang ditingkatkan, peta alpha pada ukuran penuh). Masukan (B, 3, H, W) di [0, 1]."""
        scale = self.config.scale_factor
        small = (
            image
            if scale == 1
            else F.interpolate(image, scale_factor=1.0 / scale, mode="bilinear", align_corners=False)
        )
        alpha = self.net(small)
        if scale != 1:
            alpha = F.interpolate(alpha, size=image.shape[-2:], mode="bilinear", align_corners=False)
        return apply_curve(image, alpha, self.config.iterations), alpha
