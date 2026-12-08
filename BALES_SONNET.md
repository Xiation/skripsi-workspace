
untuk 3 batasan tolong tulis di catatan dulu aja, karena aku masih mempertimbangkan batasan tersebut

untuk bagian 1.6, aku masih mempertimbangkan untuk aku keep, tapi yang jelas, ketika aku submit proposal ku, aku bakal hapus bagian itu, tapi jangan dihapus di markdown saat ini dulu

untuk placeholder di bab 3, nah bagian itu bakal aku revisi (serta arah kalimatnya juga) tapi nanti dulu

terus untuk bagian pembuka berkaitan motivasi keselamatan jalan yang tidak sejalan dengan pengujian ku di dataset indoor, mikirku gini sih (ada pertimbangan ku yang lain juga) ini kan pengujianku gak real time, alias aku mengukur daya ketika model ku jalankan dengan dataset yang ada di video atau gak real time, dengan kondisi itu sebenarnya aku udah cukup gampang jadi untuk dataset ga masalah kalau aku ngambilnya outdoor, tapi memang untuk bagian paragrafku yang tertulis yang mengarahnya ke pencahayaan terkontrol bakal diganti atau disesuaikan kembali tapi aku perlu pertimbangan lagi perihal perubahan hal ini. Terus pertimbangan kedua, aku masih mempertanyakan apa pengujiannya aku jalankan secara real time inference saja ya? kalau misalnya lewat video, jujur kualitas gambar sangat bergantung sama codec tapi aku akuin kalau pengujian lewat video membuat pengukuran metric evaluasiku menjadi lebih terisolasi pengukuran hanya mengukur daya dari model saja. Kalau dipikir pikir, mungkin aku bisa maju dulu ke sidang dengan membaga pengujian dan rancangan data dengan video dulu. Pertimbangan real time bisa dicatat dulu aja, sama halnya dengan batasan yang ku maksud di atas untuk dicatat terlebih dahulu saja sebelum masuk ke dokumen proposal




## REVISI DATASET OUTDOOR
Untuk dataset, pertimbangan ku ada di hal hal seperti ini
- Kelas objek: rencananya aku mau menyamakan dengan dataset publik, contohnya seperti car, motorcyle, people, atau dataset yang sekiranya aku bisa ambil sendiri. Strateginya, aku melatih model dengan dataset publik, lalu ditambah dengan dataset yang aku ambil sendiri jumlahnya mungkin sekitaran 400-500 tergantung dengan jumlah dataset yang bisa aku ambil nanti (jumlah dataset bisa lebih dikit, perlu dipertimbangin lagi, bisa aku coba pendekatan tersebut untuk aku uji di sidang proposal nanti)
- Rekaman: Seperti yang aku sebutkan di atas, jadi tetep akan ada rekaman dari diriku, tapi ada rekaman dari publik dataset, mungkin karena ambil studi kasus jalan raya, maka dataset make BDD100K, dengan kelas objek dari BDD100K yang bisa aku pake dan ambil sendiri untuk kasus pengambilan dan rekaman video sendiri

ATAU, malah kepikirannya, model dilatih dengan BDD100K, tapi pengujiannya pake video ku, tapi kamera jadi ga kepake....

ada pertimbangan yang perlu aku consider lagi? 


## REVISI PLACEHOLDER
Lanjut ke placeholder bab 3 untuk n, t detik, hz, sama nilai awal. Aku jadi kepikiran, untuk jumlah angka ga aku set dulu, temenku nyaranin hal hal tersebut dijelaskan secara tahap saja daripada langsung menulis angkanya langsung. 