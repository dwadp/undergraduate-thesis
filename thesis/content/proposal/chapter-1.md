---
document: proposal
chapter: I
title: PENDAHULUAN
---

## 1.1 Latar Belakang

Log merupakan sumber utama untuk mendeteksi anomali dan mendiagnosis kegagalan sistem [@he2022survey].
Pada aplikasi modern yang tersusun atas banyak layanan, catatan *error* tidak berada di satu tempat, sehingga pemantauan melalui log menjadi kebutuhan utama [@kosinska2023observability; @faseeha2025observability].
Informasi *error* dapat berasal dari log *error* server seperti Apache dan OpenSSH [@zhu2023loghub], dari log akses *web server* yang mencatat kode status HTTP 4xx dan 5xx [@benova2023web], maupun dari riwayat insiden yang diumumkan melalui halaman status layanan [@chu2025empirical].
Setiap sumber memakai format yang berbeda: log *error* Apache berupa teks dengan *timestamp* lengkap, log OpenSSH tidak mencantumkan tahun, log akses Nginx memakai zona waktu lokal, dan riwayat insiden tersedia sebagai JSON bersarang yang hanya memuat 50 insiden terbaru.
Log yang ditulis sebagai teks tidak terstruktur juga mahal untuk dianalisis dalam skala besar [@kratzke2022cloudnative].
Data publik pun tidak selalu bersih; Chu dkk. menemukan bahwa hanya 14,34% laporan insiden layanan publik yang memperbarui seluruh tahapan statusnya [@chu2025empirical].
Akibatnya, *cloud engineer* yang ingin melihat *error* dari beberapa sumber harus membuka setiap file secara terpisah, menyaring entri *error* secara manual, dan menyamakan format waktu sendiri, tanpa mengetahui seberapa lengkap dan valid data yang dianalisisnya.

Pendekatan ETL (*Extract*, *Transform*, *Load*) dapat mengatasi permasalahan tersebut dengan mengekstraksi data dari berbagai sumber, menyeragamkan formatnya, lalu memuatnya ke *data warehouse* yang menyimpan data historis untuk analisis [@nambiar2022overview; @dinesh2024efficient].
Di GCP, BigQuery menyediakan *data warehouse serverless* untuk analisis data berskala besar [@berisha2022big], sedangkan transformasinya dapat dikelola dengan Dataform yang menyediakan pengujian kualitas data otomatis (*assertions*).
Pengukuran kualitas data secara otomatis diperlukan agar hasil analitik dapat dipercaya [@ehrlinger2022survey], dengan dimensi seperti kelengkapan (*completeness*), validitas, dan keunikan [@miller2024framework].
Penelitian sejenis seperti Putra dan Saptono [@putra2022penerapan] serta Rafli dkk.
[@rafli2024analisis] mengelola log server menggunakan ELK Stack, sedangkan Saputra dkk.
[@saputra2025desain] memantau metrik server menggunakan Prometheus dan Grafana; ketiga penelitian tersebut hanya mengolah satu jenis data pada lingkungan server tunggal.
Ghani dan Kurniawan [@ghani2024implementasi] menerapkan ETL di GCP menggunakan Dataprep dan BigQuery, tetapi objeknya data pendidikan dan kualitas datanya belum diukur secara kuantitatif, sementara pemanfaatan Looker Studio untuk dasbor interaktif [@ramadhanti2026pengembangan] belum diterapkan pada data *error* sistem.
Dengan demikian, integrasi data *error* dari beberapa sumber berformat berbeda beserta pengukuran kualitas data sebelum dan sesudah ETL masih menjadi celah penelitian.

Berdasarkan uraian tersebut, penelitian ini mengembangkan *data pipeline* ETL berbasis Dataform yang mengintegrasikan data log *error* dari tiga sumber publik, yaitu log *error* Apache dan OpenSSH dari kumpulan data Loghub [@zhu2023loghub; @jiang2024largescale], log akses Nginx toko daring Zanbil yang tersedia sebagai data publik di Kaggle dan telah digunakan dalam penelitian deteksi anomali lalu lintas web [@chua2024web], dan riwayat insiden dari API GitHub Status [@chu2025empirical], ke dalam skema terpadu di BigQuery serta menyajikannya dalam dasbor Looker Studio.
Keberhasilan *pipeline* diukur dari keterlacakan setiap baris data sumber dan dari berkurangnya baris bermasalah sesudah transformasi dibandingkan dengan sebelum transformasi, sedangkan dasbor diuji dengan pengujian *black-box* dan *User Acceptance Testing* (UAT), yaitu pengujian oleh pengguna dengan skenario yang diturunkan dari kebutuhan sistem [@antonelli2023aguter], sebagaimana diterapkan pada dasbor berbasis *data warehouse* oleh Savitri dkk.
[@savitri2025design].
Penggunaan data publik membuat penelitian tidak bergantung pada data instansi tertentu dan dapat direplikasi oleh peneliti lain.

## 1.2 Perumusan Masalah

Rumusan masalah penelitian ini adalah sebagai berikut.

- [1.] Bagaimana merancang dan membangun *data pipeline* ETL berbasis Dataform yang memuat data log *error* dari tiga sumber publik berformat berbeda (CSV, teks log, dan JSON dari API web) ke skema terpadu di BigQuery sehingga setiap baris data sumber berhasil dimuat atau tercatat penolakannya?
- [2.] Bagaimana perbandingan kualitas data sebelum dan sesudah transformasi Dataform, dilihat dari jumlah baris yang melanggar aturan kelengkapan, validitas, keunikan, dan konsistensi zona waktu?
- [3.] Bagaimana tingkat fungsionalitas dan penerimaan pengguna terhadap dasbor Looker Studio dalam menampilkan data *error* terpadu, diukur melalui pengujian *black-box* dan *User Acceptance Testing* (UAT)?

## 1.3 Batasan Masalah

Batasan masalah penelitian ini adalah sebagai berikut.

- [1.] Sumber data: penelitian memakai tiga sumber data publik, yaitu (a) log *error* Apache dan log OpenSSH versi terstruktur (CSV) dari Loghub-2.0 di Zenodo, (b) log akses Nginx toko daring Zanbil bulan Januari 2019 (teks) dari Kaggle, dan (c) riwayat insiden GitHub Status yang diambil melalui API publik (JSON). Data instansi atau perusahaan tidak digunakan. Sumber (a) dan (b) diunduh satu kali lalu dibekukan, sedangkan sumber (c) diambil setiap hari selama dua minggu.
- [2.] Platform: penelitian hanya menggunakan layanan GCP, yaitu Cloud Storage, BigQuery, Dataform, Cloud Run Job dan Cloud Scheduler (khusus pengambilan API), serta Looker Studio, dalam batas kuota gratis atau kredit GCP.
- [3.] Jenis *error*: data yang diolah adalah entri log ber-*level* *error* atau peringatan, kegagalan autentikasi SSH, respons HTTP 4xx dan 5xx, serta insiden layanan. Metrik, *trace*, deteksi anomali berbasis *machine learning*, dan notifikasi (*alerting*) tidak dibahas.
- [4.] Kualitas data: kualitas diukur pada dimensi kelengkapan, validitas, keunikan, dan konsistensi zona waktu, dengan membandingkan *layer staging* (sebelum pembersihan) dan *layer mart* (sesudah pembersihan).
- [5.] Pengguna dan evaluasi: pengguna sasaran adalah *cloud engineer*; dasbor diuji dengan pengujian *black-box* dan UAT berbasis skenario yang dijalankan oleh dua orang *cloud engineer* sebagai pengguna uji, tanpa kuesioner skala sikap.

## 1.4 Tujuan Penelitian

Tujuan umum penelitian ini adalah menghasilkan, dalam enam bulan penelitian, *data pipeline* ETL berbasis GCP yang mengintegrasikan data log *error* dari tiga sumber publik berformat berbeda ke BigQuery serta dasbor terpadu yang kualitas datanya terukur.
Sesuai dengan rumusan masalah, tujuan khusus penelitian ini adalah sebagai berikut.

- [1.] Merancang dan membangun *data pipeline* ETL berbasis Dataform yang memuat ketiga sumber data ke skema terpadu di BigQuery dengan seluruh baris sumber terlacak, yaitu jumlah baris sumber sama dengan jumlah baris yang dimuat ditambah jumlah baris yang ditolak beserta alasannya.
- [2.] Membandingkan kualitas data pada *layer staging* dan *layer mart* dari sisi kelengkapan, validitas, keunikan, dan konsistensi zona waktu, dengan target data pada *layer mart* lolos seluruh pemeriksaan kualitas dan jumlah baris bermasalahnya lebih sedikit daripada *layer staging*.
- [3.] Membangun dasbor Looker Studio yang lulus seluruh kasus uji *black-box* dan seluruh skenario UAT-nya dinyatakan diterima oleh kedua pengguna uji.

## 1.5 Manfaat Penelitian

Penelitian ini diharapkan memberikan manfaat teoretis dan praktis sebagai berikut.

- [a.] Manfaat teoretis: bagi bidang rekayasa perangkat lunak dan rekayasa data, penelitian ini memberikan rujukan penerapan ETL/ELT untuk mengintegrasikan data *error* dari sumber yang formatnya berbeda, khususnya rancangan skema terpadu dan cara mengukur kualitas data sebelum dan sesudah transformasi secara kuantitatif. Hasilnya dapat dikembangkan oleh peneliti selanjutnya, misalnya dengan menambahkan sumber data baru atau deteksi anomali.
- [b.] Manfaat praktis:
  - [1)] bagi *cloud engineer*, dasbor terpadu membantu melihat *error* dari beberapa sumber dalam satu tampilan tanpa menyaring dan menyamakan format data secara manual;
  - [2)] bagi organisasi pengguna GCP, *pipeline* berbasis kode (Dataform) dan skema terpadu dapat direplikasi untuk sumber log lain, dan hasil pemeriksaan kualitas data menunjukkan seberapa layak data dipakai untuk analisis; dan
  - [3)] bagi penulis, penelitian ini menjadi sarana menerapkan ilmu rekayasa perangkat lunak pada permasalahan yang ditemui dalam pekerjaan sebagai *cloud engineer*.
