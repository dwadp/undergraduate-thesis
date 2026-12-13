---
document: thesis
chapter: V
title: PENUTUP
---

## 5.1 Kesimpulan

Berdasarkan hasil implementasi, pengujian, dan pembahasan pada Bab IV, kesimpulan penelitian ini adalah sebagai berikut.

- [1.] **Integrasi data *error* multisumber.** *Data pipeline* ETL berbasis Dataform «berhasil/belum berhasil» memuat data log *error* dari tiga sumber publik berformat CSV, teks log, dan JSON ke skema terpadu di BigQuery. Untuk «seluruh» sumber, jumlah baris sumber sama dengan jumlah baris yang dimuat ditambah yang ditolak beserta alasannya, sehingga H1 «diterima/ditolak».
- [2.] **Kebersihan data setelah transformasi.** Transformasi Dataform «meningkatkan/tidak meningkatkan» kualitas data. Pada *layer mart* terdapat «n» baris yang melanggar aturan kelengkapan, validitas, keunikan, dan konsistensi zona waktu, dibandingkan «n» baris pada *layer staging*, dengan penurunan terbesar pada «dimensi dan sumber». Dengan demikian H2 «diterima/ditolak».
- [3.] **Fungsionalitas dan penerimaan dasbor.** Dasbor Looker Studio lulus «n» dari 13 kasus uji *black-box* dan «n» dari 10 penilaian UAT oleh dua *cloud engineer* dinyatakan diterima, sehingga H3 «diterima/ditolak» dan dasbor «layak/belum layak» digunakan untuk melihat *error* dari beberapa sumber dalam satu tampilan.

## 5.2 Saran

Berdasarkan keterbatasan yang ditemukan, saran untuk pengembangan selanjutnya adalah sebagai berikut.

- [1.] **Pengujian pada log produksi.** Menguji *pipeline* pada log produksi yang terus bertambah, misalnya dengan mengalirkan log Cloud Logging ke BigQuery melalui *log sink*, agar kinerja dan biaya pada data yang hidup dapat diukur.
- [2.] **Kelengkapan informasi waktu.** Menggunakan sumber data yang mencantumkan zona waktu dan tahun secara lengkap, atau memvalidasi asumsi waktu dengan pemilik data, sehingga hasil pemeriksaan zona waktu tidak bergantung pada asumsi.
- [3.] **Pemrosesan mendekati *real-time* dan notifikasi.** Menambahkan pemrosesan mendekati *real-time* serta notifikasi ketika jumlah *error* atau jumlah baris yang gagal pemeriksaan kualitas melewati ambang tertentu.
- [4.] **Dimensi kualitas tambahan.** Menambahkan dimensi kualitas data lain, seperti ketepatan waktu (*timeliness*) dan akurasi terhadap sumber acuan.
- [5.] **Evaluasi pengguna yang lebih luas.** Melibatkan pengguna uji yang lebih banyak dan beragam, serta menambahkan pengukuran kebergunaan seperti *System Usability Scale* atau waktu penyelesaian tugas, agar penerimaan dasbor dapat dinilai lebih luas.
- [6.] «Sesuaikan atau tambahkan saran berdasarkan temuan selama penelitian.»
