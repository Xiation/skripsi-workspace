# Simpanan untuk Bab 3 (Rancangan Sistem)

Dipindah dari 2.2.7 Bab 2 pada 29 November 2026. Isi lama 2.2.7 disalin utuh di bawah. Yang dipakai untuk Bab 3: paragraf INA219 (Texas Instruments, 2015, sudah terverifikasi ke datasheet SBOS448G), persamaan hukum Ohm untuk shunt, dan kotak Gambar 2.8. Bagian daya idle/aktif dan mAP per Joule di bawah sudah usang (diganti definisi Jabbar: energi dari daya loaded).

---

## 2.2.7 Pengukuran Daya dan Efisiensi Energi

INA219 adalah sensor pemantau arus dan daya dengan antarmuka I2C, yaitu sensor yang membaca tegangan jatuh pada resistor shunt eksternal dan tegangan bus pada sisi beban, lalu mengubahnya menjadi nilai arus dan daya melalui ADC internal 12 bit (Texas Instruments, 2015). Rentang tegangan bus yang didukung adalah 0 sampai 26 V, dan galat maksimum varian INA219B adalah 0,5% pada seluruh rentang suhu (Texas Instruments, 2015). Arus tidak dibaca langsung, tetapi diperoleh dari tegangan jatuh pada resistor shunt kecil yang dipasang seri dengan beban, sesuai hukum Ohm:

$$V_{shunt} = I\,R_{shunt} \tag{2.8}$$

di mana $V_{shunt}$ adalah tegangan jatuh pada resistor shunt, $I$ adalah arus yang mengalir ke beban, dan $R_{shunt}$ adalah hambatan resistor shunt. Daya listrik searah yang ditarik beban adalah hasil kali tegangan dan arus, dan energi adalah daya yang terakumulasi sepanjang waktu:

$$P = V\,I \tag{2.9}$$

$$E = \int P\,dt \approx \bar{P}\,T \tag{2.10}$$

di mana:
- $P$ adalah daya (W),
- $V$ adalah tegangan bus pada sisi beban (V),
- $E$ adalah energi (J),
- $\bar{P}$ adalah daya rata-rata selama pengukuran, dan $T$ adalah durasi pengukuran (s).

> **[GAMBAR 2.8: Skema pengukuran daya]**
> Isi: catu daya, INA219 dengan resistor shunt seri di jalur +5 V, Raspberry Pi 5, dan jalur I2C dari INA219 ke Pi, dengan titik pembacaan $V_{shunt}$ dan tegangan bus.
> Sumber usulan: gambar sendiri, sebaiknya sama dengan skema perkabelan di Bab 3.5.1.
> Keterangan: "Gambar 2.8 Skema pengukuran daya Raspberry Pi 5 dengan INA219."
>
> **[BOLEH DIHAPUS bila Gambar 2.8 memuat $V_{shunt}$ dan $R_{shunt}$: Persamaan (2.8) dan kalimat "di mana" sesudahnya.]** Pertahankan (2.9) dan (2.10), karena dipakai langsung di 3.7.2.

Sensor yang dipasang pada jalur catu daya membaca daya seluruh papan, tidak hanya kerja model. Papan tetap menarik daya walaupun model tidak berjalan, sehingga daya idle diukur terpisah sebagai garis dasar (Jabbar et al., 2026). Daya idle adalah daya papan saat menyala tanpa menjalankan inferensi, dan daya aktif adalah selisih daya saat inferensi dan daya idle, sehingga daya aktif mengisolasi daya tambahan akibat model (Jabbar et al., 2026). Energi per frame diperoleh dari daya aktif dan waktu pemrosesan satu frame. Raspberry Pi 5 yang menjalankan CA-Zero-DCE++ dan YOLOv8n terkuantisasi INT8 dilaporkan menarik daya sekitar 4,8 W, tanpa pelaporan energi per frame (Megalingam et al., 2026).

Model yang lebih akurat dapat lebih boros energi, dan model yang hemat dapat kurang akurat. mAP per Joule adalah ukuran yang membagi akurasi (mAP@0,5) dengan energi per inferensi, yaitu akurasi yang diperoleh per satuan energi, dan diperkenalkan untuk menilai detektor di perangkat *edge* (Jabbar et al., 2026). Energi per inferensi pada ukuran tersebut dihitung dari daya saat inferensi berlangsung, bukan dari daya aktif (Jabbar et al., 2026), sehingga nilainya bergantung pada definisi energi yang dipakai. Karena membagi dengan energi, model dengan akurasi sedikit lebih rendah tetapi energi jauh lebih kecil dapat memperoleh nilai lebih tinggi, sehingga ukuran ini lebih tepat dipakai sebagai pembanding tambahan daripada kriteria utama.

