"""Modul channel attention (CA) untuk DCE-Net.

Ditulis dari deskripsi Megalingam et al. (2026) dan Persamaan (2.3) dan (2.4) di Bab 2:

    M_l  = sigmoid(MLP(GAP(F_l)) + MLP(GMP(F_l)))
    F_l' = F_l * M_l
    MLP(z) = W2 ReLU(W1 z)    (satu MLP yang dipakai bersama oleh kedua jalur)

Rasio reduksi MLP tidak disebut paper, jadi `reduction` adalah pilihan desain yang harus dicatat
di laporan. Bias dimatikan karena rumus paper tidak memuatnya.
"""

import torch
from torch import nn


class ChannelAttention(nn.Module):
    """Pembobot kanal dari pooling rata-rata dan maksimum yang berbagi satu MLP dua lapis."""

    def __init__(self, channels: int, reduction: int = 4):
        super().__init__()
        if channels < 1 or reduction < 1:
            raise ValueError("channels dan reduction harus bernilai positif")
        hidden = max(1, channels // reduction)
        self.channels = channels
        self.hidden = hidden
        self.fc1 = nn.Linear(channels, hidden, bias=False)  # W1
        self.fc2 = nn.Linear(hidden, channels, bias=False)  # W2

    def _mlp(self, z: torch.Tensor) -> torch.Tensor:
        return self.fc2(torch.relu(self.fc1(z)))

    def weights(self, features: torch.Tensor) -> torch.Tensor:
        """Pembobot M_l dengan bentuk (B, C, 1, 1) dan nilai di (0, 1)."""
        avg = features.mean(dim=(2, 3))
        mx = features.amax(dim=(2, 3))
        return torch.sigmoid(self._mlp(avg) + self._mlp(mx))[:, :, None, None]

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        return features * self.weights(features)
