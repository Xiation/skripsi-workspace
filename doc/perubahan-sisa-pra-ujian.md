# Perubahan Sisa Sebelum Ujian: "di mana", Rujukan Gambar, Nomor Tabel, GFLOPs, Daftar Keterangan Persamaan

Dibuat 8 Desember 2026. Berisi kalimat sekarang dan usulan pengganti, untuk dicek sebelum ditulis ke dokumen. **Belum ada yang diterapkan.** Status: `[ ]` belum, `[x]` sudah.

Yang sudah diterapkan sebelumnya (tidak dibahas lagi di sini): desimal (koma untuk nilai, titik untuk nama "mAP@0.5"), "apabila", "di mana" di Bab 2 baris 7, "Weng & Niu", "et al.", "analisis sistem" di Bab 1 baris 72, dan nomor `Gambar` di Bab 2 dan Bab 3.

---

## R1. "di mana" menjadi "dengan" (Bab 2, 7 tempat)

Pemindaian sebelumnya hanya mencari huruf kecil, jadi lima tempat berawalan "Di mana" baru ketahuan sekarang. Semuanya pembuka keterangan persamaan. Bab 3 memakai "Dengan ... adalah ..." untuk keterangan yang sama, jadi usulannya menyamakan.

- [ ] **Baris 45, setelah Persamaan (2.1)**
  - Sekarang: `Di mana:`
  - Usulan: `Dengan:`
- [ ] **Baris 67, setelah Persamaan (2.2)**
  - Sekarang: `di mana:`
  - Usulan: `dengan:`
- [ ] **Baris 83, setelah Persamaan (2.3)**
  - Sekarang: `Di mana:`
  - Usulan: `Dengan:`
- [ ] **Baris 94, setelah Persamaan (2.4)**
  - Sekarang: "di mana $\odot$ adalah perkalian elemen demi elemen (element-wise) antara $F_l$ dan $M_l$ untuk menghasilkan peta fitur terbobot $F_l'$ ..."
  - Usulan: "dengan $\odot$ adalah perkalian elemen demi elemen (element-wise) antara $F_l$ dan $M_l$ untuk menghasilkan peta fitur terbobot $F_l'$ ..." *(sisanya tetap)*
- [ ] **Baris 150, setelah Persamaan (2.5)**
  - Sekarang: `Di mana:`
  - Usulan: `Dengan:`
- [ ] **Baris 163, setelah Persamaan (2.7)**
  - Sekarang: "di mana $E_{inf}$ adalah energi per inferensi (J), $t_{inf}$ adalah latensi satu inferensi (s). Daya rata-rata itu ..."
  - Usulan: "dengan $E_{inf}$ adalah energi per inferensi (J) dan $t_{inf}$ adalah latensi satu inferensi (s). Daya rata-rata itu ..." *(sisanya tetap)*
  - Kata "dan" ditambahkan karena dua keterangan tadi hanya dipisah koma.
- [ ] **Baris 169, setelah Persamaan (2.8)**
  - Sekarang: "Di mana $E_{inf}$ dalam joule. Karena berupa rasio, model yang akurasinya jauh lebih rendah ..."
  - Usulan: "Satuan $E_{inf}$ adalah joule. Karena berupa rasio, model yang akurasinya jauh lebih rendah ..." *(sisanya tetap)*
  - Kalimat sekarang tidak punya predikat ("Di mana $E_{inf}$ dalam joule."), jadi di sini bentuknya kuubah, bukan hanya kata pembukanya.
- [x] **Baris 49, daftar keterangan Persamaan (2.1)** (typo, bukan "di mana"): diterapkan 8 Desember 2026
  - Sekarang: "... dan $E_N(x)$ adalah citra keluaran akhir,,"
  - Usulan: "... dan $E_N(x)$ adalah citra keluaran akhir,"

---

## R2. Rujukan untuk Gambar 2.1 dan 2.4 (Bab 2)

Dua gambar ini belum disebut di teks. Usulan memakai pola Bab 3 ("ditunjukkan pada Gambar ...") dan kalimat pendek tepat di atas gambarnya.

- [ ] **Gambar 2.1 (baris 59), akhir paragraf sebelum gambar**
  - Sekarang: "Dengan perubahan tersebut, kompleksitas teoretis Zero-DCE++ sebesar 0,115 GFLOPs pada citra $1200 \times 900$ (Li et al., 2022)."
  - Usulan: "Dengan perubahan tersebut, kompleksitas teoretis Zero-DCE++ sebesar 0,115 GFLOPs pada citra $1200 \times 900$ (Li et al., 2022). Arsitektur DCE-Net pada Zero-DCE++ ditunjukkan pada Gambar 2.1."
- [ ] **Gambar 2.4 (baris 120), akhir paragraf pembuka 2.2.4**
  - Sekarang: "... dan head dengan LEHead (Zheng et al., 2026)."
  - Usulan: "... dan head dengan LEHead (Zheng et al., 2026). Arsitektur TinyDark-YOLO ditunjukkan pada Gambar 2.4."

---

## R3. Nomor tabel Bab 3

Urutan nomor mengikuti kemunculan tabel: alat 3.1, bahan 3.2, tahapan 3.3, rancangan pengujian 3.4, parameter evaluasi 3.5. Bab 2 sudah memakai "Tabel 2.1".

| Baris | Sekarang | Usulan |
|---|---|---|
| 9 | "...dijabarkan pada Tabel [x] serta bahan penelitian pada Tabel [z]." | "...dijabarkan pada Tabel 3.1 serta bahan penelitian pada Tabel 3.2." |
| 11 | `**Tabel [x] alat-alat kebutuhan sistem**` | `**Tabel 3.1 Alat yang Digunakan**` |
| 37 | `**Tabel [z] Bahan yang Diperlukan**` | `**Tabel 3.2 Bahan yang Diperlukan**` |
| 48 | "...dijabarkan pada Tabel [XX]." | "...dijabarkan pada Tabel 3.3." |
| 50 | `**Tabel [XX] Tahapan Penelitian**` | `**Tabel 3.3 Tahapan Penelitian**` |
| 119 | "...ditunjukkan pada Tabel [XX]." (3.6.2) | "...ditunjukkan pada Tabel 3.4." |
| 121 | `**Tabel [XX] Rancangan pengujian kinerja**` | `**Tabel 3.4 Rancangan Pengujian Kinerja**` |
| 140 | "...dengan parameter pada Tabel [XX]..." (3.7) | "...dengan parameter pada Tabel 3.5..." |
| 142 | `**Tabel [XX] Parameter evaluasi**` | `**Tabel 3.5 Parameter Evaluasi**` |

- [ ] Nomor tabel (semua baris di atas).
- [ ] **Judul tabel** (opsional, bisa dipisah dari nomor). Dua perubahan di luar nomor:
  - Baris 11: "alat-alat kebutuhan sistem" menjadi "Alat yang Digunakan". Istilah "kebutuhan sistem" tidak lagi punya tabel pendamping di 3.4, dan judulnya jadi sepasang dengan "Bahan yang Diperlukan".
  - Baris 121 dan 142: huruf kapital pada judul disamakan dengan "Tahapan Penelitian" dan "Tabel 2.1 Tabulasi Penelitian Terdahulu" (Title Case).

---

## R4. Alat penghitung GFLOPs (3.7.5 dan Tabel 3.5 baris 7)

- [x] **Kalimat 3.7.5 (baris 209)**: diterapkan Usulan A (8 Desember 2026)
  - Sekarang: "Kedua nilai ini adalah ukuran teoretis yang dilaporkan sebagai karakteristik model, dan dihitung dengan alat dan konvensi yang sama untuk kedua pendekatan `[ISI: alat penghitung GFLOPs]`."
  - **Usulan A (disarankan, tetap umum):** hapus placeholder.
    > "Kedua nilai ini adalah ukuran teoretis yang dilaporkan sebagai karakteristik model, dan dihitung dengan alat dan konvensi yang sama untuk kedua pendekatan."
    Alat ditulis di laporan akhir. Sejalan dengan keputusanmu menjaga naskah umum, dan kalimat sudah mengikat "alat dan konvensi yang sama".
  - **Usulan B (menyebut alat):**
    > "Kedua nilai ini adalah ukuran teoretis yang dilaporkan sebagai karakteristik model, dan dihitung dengan pustaka thop pada masukan 640 × 640 untuk kedua pendekatan, dengan satu operasi multiply-accumulate dihitung sebagai dua operasi floating point."
- [ ] **Tabel 3.5 baris 7, kolom "Sumber data" (baris 152)** (belum diterapkan)
  - Sekarang: "Model terkuantisasi"
  - Usulan: "Model terlatih"
  - Alasan: thop berjalan pada model PyTorch, sedangkan model ONNX INT8 dibuat sesudahnya. Jumlah operasi dan parameter tidak berubah oleh kuantisasi, hanya tipe datanya, jadi menghitung di model terlatih tidak mengubah arti ukurannya.

**Dasar untuk Usulan B** (jawaban lisan jika ditanya):
- **Terverifikasi** (kode `ultralytics/utils/torch_utils.py`, fungsi `get_flops`, diunduh 8 Desember 2026): Ultralytics menghitung GFLOPs dengan `thop.profile(...)[0] / 1e9 * 2`, yaitu keluaran thop (MACs) dikalikan 2 menjadi FLOPs. Angka GFLOPs yang dilaporkan ke pengguna Ultralytics (`model.info()`) memakai konvensi ini.
- **Belum dicek:** apakah Zheng et al. (2026) menghitung 6,3 dan 5,8 GFLOPs dengan alat yang sama. Kemungkinan besar karena kode TinyDark-YOLO dibangun di atas Ultralytics, tetapi artikelnya belum kubaca untuk bagian ini.
- **Belum diuji:** thop menghitung per modul PyTorch, sehingga operasi yang ditulis sebagai fungsi biasa (misalnya perkalian matriks pada atensi AIFI, interpolasi, atau iterasi kurva Zero-DCE++) bisa tidak terhitung. Nilai CA-Zero-DCE++ dan TinyDark-YOLO perlu dibandingkan dengan alat kedua saat penelitian sebelum dilaporkan.
- Todo lama: GFLOPs CA-Zero-DCE++ pada 640 × 640 belum dihitung.

---

## R5. Merapikan daftar keterangan Persamaan (2.1) dan (2.5) (Bab 2)

Masalah di daftar sekarang: tanda baca campur (ada yang berakhir koma, ada yang tanpa tanda), $E_0(x)$ didefinisikan dua kali (baris 46 dan 47), $N$ muncul di baris 49 tetapi tidak pernah dijelaskan, dan baris 51 menyebut $n$ sebagai "jumlah iterasi" padahal di persamaan $n$ adalah indeks iterasi. Daftar keterangan 2.2 dan 2.3 memakai pola: tiap butir berakhir koma, butir terakhir berakhir titik. Usulan memakai pola yang sama.

- [ ] **Daftar keterangan Persamaan (2.1), baris 45 sampai 52**
  - **Sekarang:**
    > Di mana:
    > - $x$ adalah koordinat spasial piksel
    > - $E_0(x)$ adalah citra masukan
    > - $I(x)$ adalah citra masukan yang dinormalisasi pada rentang 0 hingga 1, dan $E_0(x)$ adalah keadaan awal iterasi yang sama dengan citra masukan,
    > - $E_n(x)$ adalah citra hasil iterasi ke-$n$, dan $E_N(x)$ adalah citra keluaran akhir,
    > - $n$ adalah jumlah iterasi kurva, jumlah iterasi kurva pada zero-DCE adalah 8 (Li et al., 2022)
    > - $\alpha_n(x) \in [-1, 1]$ adalah peta parameter kurva. Nilai $\alpha_n(x) > 0$ mencerahkan piksel, $\alpha_n(x) < 0$ menggelapkannya, dan $\alpha_n(x) = 0$ mempertahankan intensitas asli.
  - **Usulan** (memakai "Dengan:" dari R1; jika R1 tidak diterapkan, tulis "Di mana:"):
    > Dengan:
    > - $x$ adalah koordinat spasial piksel,
    > - $I(x)$ adalah citra masukan yang dinormalisasi pada rentang 0 hingga 1,
    > - $E_0(x)$ adalah keadaan awal iterasi, yaitu sama dengan $I(x)$,
    > - $E_n(x)$ adalah citra hasil iterasi ke-$n$, dan $E_N(x)$ adalah citra keluaran akhir,
    > - $n$ adalah indeks iterasi kurva dan $N$ adalah jumlah iterasi, yaitu 8 pada Zero-DCE (Li et al., 2022),
    > - $\alpha_n(x) \in [-1, 1]$ adalah peta parameter kurva. Nilai $\alpha_n(x) > 0$ mencerahkan piksel, $\alpha_n(x) < 0$ menggelapkannya, dan $\alpha_n(x) = 0$ mempertahankan intensitas asli.
  - Perubahan, dari yang hanya bentuk sampai yang mengubah arti:
    - Tanda baca: butir berakhir koma, butir terakhir sudah berakhir titik (tidak diubah).
    - Urutan: $I(x)$ lebih dulu, lalu $E_0(x)$, mengikuti persamaan ($E_0(x) = I(x)$).
    - $E_0(x)$ yang tadinya didefinisikan dua kali kini sekali: "keadaan awal iterasi, yaitu sama dengan $I(x)$".
    - "zero-DCE" menjadi "Zero-DCE" (nama metode, huruf kapital seperti di tempat lain).
    - **Mengubah arti:** $n$ tadinya "jumlah iterasi kurva", kini "indeks iterasi", dan $N$ (yang dipakai di $E_N(x)$ tetapi belum dijelaskan) ditambahkan sebagai jumlah iterasi. Angka 8 dan sitasi Li et al. (2022) tetap. Kalau kamu lebih suka mempertahankan rumusan lama, bagian ini bisa dilewati.
- [ ] **Daftar keterangan Persamaan (2.5), baris 150 sampai 153** (opsional, cacat yang sama: tanpa tanda baca)
  - **Sekarang:**
    > Di mana:
    > - $P$ adalah daya (W)
    > - $V$ adalah tegangan (V)
    > - $I$ adalah arus (A)
  - **Usulan:**
    > Dengan:
    > - $P$ adalah daya (W),
    > - $V$ adalah tegangan (V), dan
    > - $I$ adalah arus (A).

---

## Tidak termasuk dokumen ini

- B1-1 (batasan 4 Bab 1) dan catatan pribadi di naskah: ditunda sampai setelah ujian, lihat `.claude/todo.md`.
- Daftar pustaka ke Word, tahun Li et al. di caption Gambar 2.1 (Word lama "2021", markdown "2022"), dan cek kode CA-Zero-DCE++: pekerjaan di luar naskah markdown.
