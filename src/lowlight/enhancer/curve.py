"""Penerapan kurva peningkatan pencahayaan (Persamaan 2.1 di Bab 2).

    E_0 = I
    E_n = E_{n-1} + alpha_n * E_{n-1} * (1 - E_{n-1})

Dengan alpha di [-1, 1] dan I di [0, 1], setiap E_n tetap di [0, 1]. Alasannya: E_n = E_{n-1} * (1 + alpha_n * (1 - E_{n-1})),
dan faktor di dalam kurung berada di [0, 2 - E_{n-1}] sehingga hasilnya tidak keluar dari rentang.
"""

import torch


def apply_curve(image: torch.Tensor, alpha: torch.Tensor, iterations: int) -> torch.Tensor:
    """Terapkan kurva kuadratik berulang pada citra.

    image: (B, 3, H, W) di [0, 1].
    alpha: (B, 3, H, W) untuk parameter sharing (peta yang sama dipakai tiap iterasi, Zero-DCE++),
           atau (B, 3 * iterations, H, W) untuk satu peta per iterasi (Zero-DCE asli).
    """
    if iterations < 1:
        raise ValueError("iterations harus minimal 1")
    channels = image.shape[1]
    if alpha.shape[1] == channels:
        maps = [alpha] * iterations
    elif alpha.shape[1] == channels * iterations:
        maps = list(torch.split(alpha, channels, dim=1))
    else:
        raise ValueError(f"alpha harus punya {channels} atau {channels * iterations} kanal, bukan {alpha.shape[1]}")
    enhanced = image
    for a in maps:
        enhanced = enhanced + a * enhanced * (1.0 - enhanced)
    return enhanced
