"""Hitung jumlah citra ExDark untuk kelas bottle, chair, cup, people.

Pemakaian:
    python hitung_exdark_empat_kelas.py --anno ExDark_Annno --daftar imageclasslist.txt [--simpan terpilih.txt]

--anno    folder anotasi ExDark (berisi 12 subfolder kelas, tiap file "<citra>.txt")
--daftar  Groundtruth/imageclasslist.txt dari repo resmi ExDark
"""

import argparse
import collections
import os

KELAS = ("bottle", "chair", "cup", "people")
NON_ORANG = ("bottle", "chair", "cup")
INDOOR, OUTDOOR = 1, 2


def baca_meta(path):
    meta = {}
    with open(path, encoding="utf-8") as f:
        next(f)
        for baris in f:
            nama, _kelas, _cahaya, dalam_luar, _bagian = baris.split()
            meta[nama.rsplit(".", 1)[0].lower()] = int(dalam_luar)
    return meta


def baca_anotasi(root):
    instance = {}
    for sub in os.listdir(root):
        folder = os.path.join(root, sub)
        if not os.path.isdir(folder):
            continue
        for nama in os.listdir(folder):
            if not nama.endswith(".txt"):
                continue
            kunci = nama[:-4].rsplit(".", 1)[0].lower()
            hitung = collections.Counter()
            with open(os.path.join(folder, nama), encoding="utf-8", errors="ignore") as f:
                for baris in f:
                    if baris.startswith("%"):
                        continue
                    kata = baris.split()
                    if kata and kata[0].lower() in KELAS:
                        hitung[kata[0].lower()] += 1
            instance[kunci] = hitung
    return instance


def pilihan_tengah(hitung, dalam_luar):
    if not hitung:
        return False
    if dalam_luar == INDOOR:
        return True
    return any(hitung[k] for k in NON_ORANG)


def ringkas(nama, terpilih, instance):
    total = collections.Counter()
    for k in terpilih:
        total.update(instance[k])
    nilai = [total[k] for k in KELAS]
    rasio = max(nilai) / min(nilai) if min(nilai) else float("inf")
    kolom = " ".join(f"{k}={total[k]:5d}" for k in KELAS)
    print(f"{nama:<28} citra={len(terpilih):5d}  {kolom}  rasio={rasio:.1f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anno", required=True)
    ap.add_argument("--daftar", required=True)
    ap.add_argument("--simpan")
    a = ap.parse_args()

    meta = baca_meta(a.daftar)
    instance = baca_anotasi(a.anno)
    tidak_cocok = [k for k in instance if k not in meta]
    print(f"citra di daftar: {len(meta)}, berkas anotasi: {len(instance)}, tidak cocok: {len(tidak_cocok)}")
    print(f"instance people seluruh ExDark: {sum(c['people'] for c in instance.values())} (paper: 7460)")
    print()

    ada = [k for k in instance if k in meta and instance[k]]
    ringkas("Tanpa filter", ada, instance)
    ringkas("Indoor saja", [k for k in ada if meta[k] == INDOOR], instance)
    ringkas("Outdoor saja", [k for k in ada if meta[k] == OUTDOOR], instance)
    terpilih = [k for k in ada if pilihan_tengah(instance[k], meta[k])]
    ringkas("Pilihan tengah (dipilih)", terpilih, instance)

    dalam = sum(1 for k in terpilih if meta[k] == INDOOR)
    print(f"\npilihan tengah = {dalam} indoor + {len(terpilih) - dalam} outdoor (memuat botol, kursi, atau cangkir)")
    print(f"dibuang: {len(ada) - len(terpilih)} citra (seluruhnya outdoor, hanya berisi orang)")

    if a.simpan:
        with open(a.simpan, "w", encoding="utf-8") as f:
            f.write("\n".join(sorted(terpilih)) + "\n")
        print(f"daftar citra terpilih disimpan di {a.simpan}")


if __name__ == "__main__":
    main()
