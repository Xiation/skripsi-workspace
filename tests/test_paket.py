"""Uji asap: paket lowlight bisa diimpor."""

import lowlight


def test_paket_bisa_diimpor():
    assert lowlight.__doc__
