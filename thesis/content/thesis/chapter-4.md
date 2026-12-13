---
document: thesis
chapter: IV
title: HASIL DAN PEMBAHASAN
---

Bab ini menyajikan hasil implementasi *data pipeline* dan dasbor sesuai rancangan pada Bab III, hasil pengujian setiap hipotesis, serta analisis terhadap hasil tersebut.
Subbab 4.1 dan 4.2 hanya memaparkan hasil, sedangkan penafsirannya diuraikan pada subbab 4.3.

## 4.1 Hasil Implementasi Sistem

Subbab ini menyajikan hasil implementasi setiap komponen sesuai urutan aliran data pada Gambar 3.4, mulai dari penyiapan data sumber, pemuatan ke BigQuery, transformasi Dataform, hingga dasbor Looker Studio.
Subbab ini ditutup dengan penelusuran satu entri dari data sumber sampai tampil di dasbor untuk menunjukkan bahwa alur masukan, proses, dan keluaran berjalan tanpa galat.

### 4.1.1 Lingkungan Implementasi

Implementasi dilakukan pada lingkungan yang dirancang pada Tabel 3.19.
Versi perangkat lunak dan konfigurasi yang benar-benar digunakan disajikan pada Tabel 4.1.

::: table {widths="2300,3100,3103"}
Tabel 4.1 Lingkungan Implementasi

| Komponen | Rancangan (Tabel 3.19) | Realisasi |
|---|---|---|
| Perangkat lokal | Laptop (macOS) untuk konsol, CLI, dan penyunting kode | «versi macOS» |
| Platform *cloud* | Satu *project* GCP, asia-southeast2 | «ID *project* disamarkan, region» |
| Dataform | Repositori Dataform terhubung ke GitHub | «versi @dataform/core» |
| Pengambil API | Python 3 di Cloud Run Job | «versi Python dan pustaka» |
| Alat bantu | gcloud CLI, bq CLI, Git | «versi gcloud SDK» |
| Periode pengambilan S3 | Dua minggu (14 hari) | «tanggal mulai – tanggal selesai» |
:::

### 4.1.2 Hasil Penyiapan Data Sumber

File S1 diunduh satu kali dari Zenodo dan file S2 dari Kaggle, dihitung nilai *checksum* SHA-256-nya, lalu diunggah ke *bucket* Cloud Storage.
Nilai *checksum* dicatat agar pengujian dapat diulang dari file yang sama (KNF-06).
Daftar file yang dibekukan disajikan pada Tabel 4.2 dan isi *bucket* ditunjukkan pada Gambar 4.1.

::: table {widths="1500,2300,1100,2303,1300" font_size=8.5}
Tabel 4.2 File Sumber yang Dibekukan

| Sumber | Nama File | Ukuran | SHA-256 (12 karakter awal) | Tanggal Unduh |
|---|---|---|---|---|
| S1 Apache | «Apache_full.log_structured.csv» | «ISI» | «ISI» | «ISI» |
| S1 OpenSSH | «OpenSSH_full.log_structured.csv» | «ISI» | «ISI» | «ISI» |
| S2 Zanbil | «access.log» | «ISI» | «ISI» | «ISI» |
| S3 GitHub Status | «incidents_YYYYMMDD.json» (satu file per hari) | «total» | «dicatat per file di lampiran» | «rentang tanggal» |
:::

::: screenshot
caption: Gambar 4.1 Isi *Bucket* Cloud Storage untuk Data Sumber
shows: daftar objek di bucket Cloud Storage (folder s1/, s2/, s3/)
:::

Berdasarkan Gambar 4.1, *bucket* berisi «jumlah» objek yang terbagi ke dalam folder s1/, s2/, dan s3/ sesuai kode sumber pada Tabel 3.1.
Ukuran dan nama setiap objek sama dengan Tabel 4.2, sehingga pemuatan berikutnya memakai file yang identik dengan file yang dihitung *checksum*-nya.

### 4.1.3 Hasil Pengambil Data GitHub Status

Pengambil data S3 dibangun sebagai Cloud Run Job berbahasa Python dan dijalankan setiap hari oleh Cloud Scheduler (KF-02).
Selama periode pengambilan 14 hari, job berjalan «jumlah» kali, «jumlah» di antaranya berhasil dan «jumlah» gagal.
Riwayat eksekusi ditunjukkan pada Gambar 4.2.

::: screenshot
caption: Gambar 4.2 Riwayat Eksekusi Cloud Run Job Pengambil GitHub Status
shows: tab Executions pada Cloud Run Job beserta jadwal Cloud Scheduler
:::

Gambar 4.2 menunjukkan bahwa job dijalankan sesuai jadwal harian tanpa campur tangan manual.
«Bila ada eksekusi gagal: sebutkan tanggal dan penyebabnya, misalnya API tidak dapat dihubungi, serta bahwa data hari itu diambil ulang pada eksekusi berikutnya karena API mengembalikan 50 insiden terbaru.»

### 4.1.4 Hasil Pemuatan ke *Layer Raw*

Ketiga sumber dimuat apa adanya ke *dataset* raw di BigQuery menggunakan *load job* (KF-01), disertai nama file dan nomor baris.
Penguraian dan penolakan baris terjadi di *layer staging*, dan baris yang gagal diurai disimpan di tabel rejected_row.
Tabel load_audit mencatat jumlah baris sumber, baris yang masuk *raw*, baris yang dimuat ke *staging*, dan baris yang ditolak, sebagaimana ditunjukkan pada Gambar 4.3.
Angka rekonsiliasinya disajikan pada subbab 4.2.2.

::: screenshot
caption: Gambar 4.3 Isi Tabel load_audit
shows: hasil kueri SELECT * FROM load_audit di konsol BigQuery
:::

Berdasarkan Gambar 4.3, setiap baris load_audit mewakili satu file sumber dan memuat nama sumber, waktu muat, jumlah baris sumber, jumlah baris yang masuk *raw*, jumlah baris dimuat, dan jumlah baris ditolak.
Tabel ini menjadi dasar rekonsiliasi pada subbab 4.2.2.

### 4.1.5 Hasil Transformasi Dataform

Transformasi disusun sebagai repositori Dataform dengan tiga kelompok *action*, yaitu model *staging*, model *mart*, dan *assertions* (KF-03, KF-04, KF-05).
Daftar *action* disajikan pada Tabel 4.3 dan grafik dependensinya ditunjukkan pada Gambar 4.4.

::: table {src="tables/thesis/table-4-3-dataform-actions.yaml"}
Tabel 4.3 Daftar *Action* Dataform
:::

«Sesuaikan nama *action* dengan repositori yang sebenarnya.»

::: screenshot
caption: Gambar 4.4 Grafik Dependensi *Workflow* Dataform
shows: Compiled graph di Dataform
:::

Gambar 4.4 menunjukkan bahwa setiap model *mart* bergantung pada model *staging* yang sesuai, dan *assertions* dijalankan setelah model yang diperiksanya selesai dibuat.
Urutan ini ditentukan otomatis oleh Dataform dari referensi antar-*action*, sehingga tidak ada langkah yang dijalankan secara manual.

### 4.1.6 Hasil *Data Mart*

*Workflow* Dataform menghasilkan *data mart* berskema bintang sesuai Gambar 3.6.
Jumlah baris setiap tabel disajikan pada Tabel 4.4, sedangkan contoh isi tabel fakta dengan alamat IP yang telah disamarkan ditunjukkan pada Gambar 4.5.

::: table {widths="2600,1475,1475,1475,1478" center="1,2,3,4"}
Tabel 4.4 Jumlah Baris Tabel *Data Mart*

| Tabel | S1 Apache | S1 OpenSSH | S2 Zanbil | S3 GitHub |
|---|---|---|---|---|
| fact_error_event | «ISI» | «ISI» | «ISI» | «ISI» |
| dim_category (jumlah kategori) | «ISI» | «ISI» | «ISI» | «ISI» |
| dim_date (jumlah tanggal) | «ISI» | «ISI» | «ISI» | «ISI» |
:::

::: screenshot
caption: Gambar 4.5 Contoh Isi Tabel fact_error_event
shows: sepuluh baris fact_error_event dengan kolom event_ts_utc, severity_norm, error_category, dan client_hash
:::

Pada Gambar 4.5 terlihat bahwa entri dari ketiga sumber kini memiliki kolom yang sama: waktu dalam UTC, *severity* yang seragam, kategori *error*, dan alamat IP dalam bentuk *hash*, sehingga perbedaan format antarsumber tidak lagi tampak pada tabel fakta.

### 4.1.7 Hasil Dasbor Looker Studio

Dasbor dibangun di Looker Studio dengan sumber data *layer mart* dan tabel audit (KF-06, KF-07).
Halaman ringkasan pada Gambar 4.6 memuat filter, kartu ringkasan, grafik tren, dan distribusi kategori.
Gambar 4.7 menunjukkan tabel rincian hasil *drill-down*, dan Gambar 4.8 menunjukkan panel kualitas data.

::: screenshot
caption: Gambar 4.6 Halaman Ringkasan Dasbor Log *Error*
shows: halaman ringkasan dasbor tanpa filter
:::

::: screenshot
caption: Gambar 4.7 Tabel Rincian *Error* setelah *Drill-Down*
shows: tabel rincian setelah memilih satu titik grafik
:::

::: screenshot
caption: Gambar 4.8 Panel Kualitas Data
shows: panel perbandingan jumlah baris bermasalah staging dan mart
:::

Berdasarkan Gambar 4.6 sampai Gambar 4.8, seluruh komponen pada rancangan antarmuka Gambar 3.7 telah terwujud.
«Sebutkan perbedaan dengan rancangan bila ada, misalnya letak panel atau jenis grafik, beserta alasannya.»

### 4.1.8 Penelusuran Alur Data dari Sumber hingga Dasbor

Untuk menunjukkan bahwa sistem berjalan dari masukan sampai keluaran tanpa galat, satu entri *error* dari setiap sumber ditelusuri pada setiap *layer*.
Tabel 4.5 menyajikan penelusuran untuk satu entri S2, yaitu respons HTTP 5xx, dan Gambar 4.9 menunjukkan entri tersebut pada tabel rincian dasbor.
Penelusuran entri S1 dan S3 disajikan di Lampiran.

::: table {src="tables/thesis/table-4-5-s2-entry-trace.yaml"}
Tabel 4.5 Penelusuran Satu Entri S2 dari Sumber ke Dasbor
:::

::: screenshot
caption: Gambar 4.9 Entri S2 yang Ditelusuri pada Tabel Rincian Dasbor
shows: tabel rincian dasbor yang difilter ke entri pada Tabel 4.5
:::

Penelusuran pada Tabel 4.5 menunjukkan bahwa entri yang sama dapat diikuti dari file sumber sampai dasbor dengan perubahan sesuai aturan pemetaan pada Tabel 3.11, sehingga alur masukan, proses, dan keluaran berjalan sesuai rancangan.

## 4.2 Hasil Pengujian Sistem

Pengujian dilakukan sesuai rancangan pada subbab 3.4.2, yaitu pengujian *black-box*, pengujian keberhasilan muat (H1), pengujian kualitas data (H2), dan pengujian penerimaan pengguna dengan UAT (H3).

### 4.2.1 Hasil Pengujian *Black-Box*

Ketiga belas kasus uji pada Tabel 3.20 dijalankan pada «tanggal».
Hasilnya disajikan pada Tabel 4.6.

::: table {src="tables/thesis/table-4-6-black-box-results.yaml"}
Tabel 4.6 Hasil Pengujian *Black-Box*
:::

Dari 13 kasus uji, «jumlah» kasus berstatus berhasil dan «jumlah» kasus gagal.
«Bila ada yang gagal: sebutkan kodenya, penyebabnya, perbaikan yang dilakukan, dan hasil uji ulang.»

Bukti tangkapan layar seluruh kasus uji disajikan di Lampiran.
Empat kasus uji yang paling berkaitan dengan kebersihan data dijabarkan berikut ini.

- [1.] **BB-02 (baris rusak ditolak).** «Uraikan isi file uji, jumlah baris rusak yang disisipkan, dan isi rejected_row untuk file tersebut.» Gambar 4.10 menunjukkan bahwa baris yang rusak tercatat sebagai ditolak beserta nomor baris dan alasannya, sementara baris lain tetap dimuat.

::: screenshot
caption: Gambar 4.10 Baris Rusak S2 Tercatat pada rejected_row
shows: 'isi rejected_row untuk file uji BB-02: nomor baris, teks asli, alasan'
:::

- [2.] **BB-05 (konversi waktu ke UTC).** Gambar 4.11 membandingkan waktu sebuah entri S2 pada *layer staging* dan *mart*. «Tuliskan kedua nilai waktu dan selisihnya, yang seharusnya 3 jam 30 menit.»

::: screenshot
caption: Gambar 4.11 Perbandingan Waktu Entri S2 pada *Staging* dan *Mart*
shows: hasil kueri yang menampilkan waktu staging dan event_ts_utc mart untuk entri yang sama
:::

- [3.] **BB-07 (penghapusan data ganda).** Insiden S3 yang terambil pada dua hari berbeda muncul dua kali pada *layer staging*, tetapi hanya satu kali pada *mart*, sebagaimana ditunjukkan Gambar 4.12. «Sebutkan ID insiden yang dipakai.»

::: screenshot
caption: Gambar 4.12 Insiden S3 Ganda pada *Staging* dan Satu Baris pada *Mart*
shows: hasil kueri COUNT per id insiden pada staging dan mart
:::

- [4.] **BB-08 (penyamaran alamat IP).** Gambar 4.13 menunjukkan bahwa kolom alamat IP pada *mart* berisi nilai *hash*, sedangkan alamat IP asli tidak tersimpan di *layer* tersebut.

::: screenshot
caption: Gambar 4.13 Kolom client_hash pada Tabel Fakta
shows: hasil kueri kolom client_hash dan bukti tidak ada kolom IP asli di mart
:::

### 4.2.2 Hasil Pengujian Keberhasilan Muat (H1)

Jumlah baris setiap sumber dibandingkan dengan jumlah baris di *layer raw*, lalu jumlah baris *raw* dibandingkan dengan jumlah baris yang dimuat ke *staging* ditambah baris di rejected_row.
Hasilnya disajikan pada Tabel 4.7.

::: table {widths="2000,1300,1300,1300,1300,1303" center="1,2,3,4,5"}
Tabel 4.7 Hasil Rekonsiliasi Pemuatan per Sumber

| Sumber | Baris Sumber | Masuk *Raw* | Dimuat | Ditolak | Terlacak (Ya/Tidak) |
|---|---|---|---|---|---|
| S1 Apache | «51.977» | «ISI» | «ISI» | «ISI» | «ISI» |
| S1 OpenSSH | «638.946» | «ISI» | «ISI» | «ISI» | «ISI» |
| S2 Zanbil | «ISI» | «ISI» | «ISI» | «ISI» | «ISI» |
| S3 GitHub Status | «ISI» | «ISI» | «ISI» | «ISI» | «ISI» |
| Total | «ISI» | «ISI» | «ISI» | «ISI» | «ISI» |
:::

Keterangan: sumber dinyatakan terlacak apabila jumlah baris sumber sama dengan jumlah baris yang masuk *raw*, dan jumlah tersebut sama dengan jumlah baris dimuat ditambah jumlah baris ditolak.

Jumlah baris sumber S1 «sementara diambil dari dokumentasi Loghub-2.0; ganti dengan hasil hitung baris file yang dibekukan».
Rincian alasan penolakan baris disajikan pada Tabel 4.8.

::: table {widths="1800,4903,1800" center="2"}
Tabel 4.8 Alasan Penolakan Baris

| Sumber | Alasan Penolakan | Jumlah Baris |
|---|---|---|
| «ISI» | «contoh: jumlah kolom tidak sesuai» | «ISI» |
| «ISI» | «contoh: baris terpotong atau karakter tidak valid» | «ISI» |
:::

### 4.2.3 Hasil Pengujian Kualitas Data (H2)

*Assertions* pada Tabel 3.21 dijalankan dengan aturan yang sama pada *layer staging* dan *mart*.
Jumlah baris yang melanggar setiap *assertion* disajikan pada Tabel 4.9.

::: table {widths="2200,1800,1500,1500,1503" center="3,4"}
Tabel 4.9 Jumlah Baris yang Melanggar *Assertions*

| *Assertion* | Dimensi | Sumber | *Staging* | *Mart* |
|---|---|---|---|---|
| «assert_nonnull_*» | Kelengkapan | «ISI» | «ISI» | «ISI» |
| «assert_valid_*» | Validitas | «ISI» | «ISI» | «ISI» |
| «assert_unique_record_hash» | Keunikan | «ISI» | «ISI» | «ISI» |
| «assert_utc_*» | Konsistensi zona waktu | «ISI» | «ISI» | «ISI» |
:::

Total baris bermasalah setiap sumber pada kedua *layer* direkap pada Tabel 4.10.

::: table {widths="2100,1600,1600,1600,1603" center="1,2,3,4"}
Tabel 4.10 Rekap Baris Bermasalah per Sumber dan *Layer*

| Sumber | Baris Diperiksa | Bermasalah di *Staging* | Bermasalah di *Mart* | Status |
|---|---|---|---|---|
| S1 Apache | «ISI» | «ISI» | «ISI» | «Lolos/Tidak lolos» |
| S1 OpenSSH | «ISI» | «ISI» | «ISI» | «Lolos/Tidak lolos» |
| S2 Zanbil | «ISI» | «ISI» | «ISI» | «Lolos/Tidak lolos» |
| S3 GitHub Status | «ISI» | «ISI» | «ISI» | «Lolos/Tidak lolos» |
:::

Keterangan: sumber dinyatakan lolos apabila tidak ada baris bermasalah di *mart* dan jumlahnya lebih sedikit daripada di *staging*.

Perbandingan jumlah baris bermasalah pada *staging* dan *mart* untuk setiap sumber divisualisasikan pada Gambar 4.14.

::: screenshot
caption: Gambar 4.14 Grafik Perbandingan Jumlah Baris Bermasalah *Staging* dan *Mart* per Sumber
shows: grafik batang berkelompok dari Tabel 4.9 dan 4.10
:::

«Uraikan secara singkat apa yang terlihat pada grafik, misalnya dimensi mana yang paling banyak berkurang baris bermasalahnya, tanpa menafsirkannya; penafsiran diberikan pada subbab 4.3.3.»

### 4.2.4 Hasil Pengujian Penerimaan Pengguna (H3)

#### a. Pengguna Uji

UAT dijalankan oleh dua *cloud engineer* yang dipilih secara *purposive* sesuai subbab 3.1.3.
Identitas pengguna uji disamarkan menjadi U01 dan U02, dengan profil pada Tabel 4.11.

::: table {widths="1200,3000,2300,2003" center="0,1,2,3"}
Tabel 4.11 Profil Pengguna Uji

| Kode | Pengalaman GCP | Pernah Memakai Looker Studio | Tanggal Pengujian |
|---|---|---|---|
| U01 | «< 1 / 1–3 / > 3 tahun» | «Ya/Tidak» | «ISI» |
| U02 | «< 1 / 1–3 / > 3 tahun» | «Ya/Tidak» | «ISI» |
:::

#### b. Hasil *User Acceptance Testing*

Setiap pengguna uji menjalankan lima skenario UAT pada Tabel 3.22 dan menuliskan hasil aktual yang terlihat di dasbor.
Peneliti mencocokkan setiap hasil aktual dengan hasil kueri BigQuery pada kondisi yang sama.
Hasilnya disajikan pada Tabel 4.12 dengan format skenario pengujian UAT pada template.

::: table {src="tables/thesis/table-4-12-uat-results.yaml"}
Tabel 4.12 Hasil Skenario Pengujian UAT
:::

Keterangan: √ = diterima, × = tidak diterima.
Dari 10 penilaian (5 skenario × 2 pengguna uji), «n» dinyatakan diterima.
«Bila ada skenario yang tidak diterima: tuliskan catatan pengguna uji, perbaikan yang dilakukan, dan hasil uji ulang.» Bila setelah uji ulang masih ada skenario yang tidak diterima, hasilnya dilaporkan apa adanya dan dasbor dinyatakan diterima sebagian, disertai skenario yang belum terpenuhi.

### 4.2.5 Rekapitulasi Pengujian Hipotesis

Rekapitulasi hasil pengujian terhadap kriteria pada Tabel 3.23 disajikan pada Tabel 4.13.

::: table {src="tables/thesis/table-4-13-hypothesis-summary.yaml"}
Tabel 4.13 Rekapitulasi Pengujian Hipotesis
:::

## 4.3 Analisis Implementasi dan Pengujian Sistem

### 4.3.1 Ketercapaian Kebutuhan Sistem

Setiap kebutuhan pada Tabel 3.12 dan Tabel 3.13 dicocokkan dengan bukti implementasi dan hasil pengujian, sebagaimana disajikan pada Tabel 4.14.

::: table {widths="1000,2700,3203,1600" center="0,3" font_size=8.5}
Tabel 4.14 Ketercapaian Kebutuhan Fungsional dan Nonfungsional

| Kode | Kebutuhan | Bukti | Status |
|---|---|---|---|
| KF-01 | Pemuatan file sumber | Gambar 4.3, 4.10; BB-01, BB-02; Tabel 4.7 | «ISI» |
| KF-02 | Pengambilan data API terjadwal | Gambar 4.2; BB-03, BB-04 | «ISI» |
| KF-03 | Transformasi ke skema terpadu | Tabel 4.3, Gambar 4.4; BB-05, BB-06 | «ISI» |
| KF-04 | Pembersihan dan penyamaran data | Gambar 4.5; BB-07, BB-08 | «ISI» |
| KF-05 | Pemeriksaan kualitas data | Tabel 4.9; BB-09 | «ISI» |
| KF-06 | Dasbor *error* terpadu | Gambar 4.6, 4.7; BB-10, BB-11; UAT-01–UAT-03 | «ISI» |
| KF-07 | Dasbor kualitas data | Gambar 4.8; BB-12; UAT-04, UAT-05 | «ISI» |
| KNF-01 | Keberhasilan muat | Tabel 4.7, 4.8 | «ISI» |
| KNF-02 | Kualitas data | Tabel 4.9, 4.10 | «ISI» |
| KNF-03 | Privasi dan keamanan | BB-08, BB-13 | «ISI» |
| KNF-04 | Penerimaan pengguna | Tabel 4.12 | «ISI» |
| KNF-05 | Biaya | «laporan penagihan GCP selama penelitian» | «ISI» |
| KNF-06 | Keterulangan | Tabel 4.2; «tautan repositori Git» | «ISI» |
:::

### 4.3.2 Analisis Keberhasilan Muat

Hasil pada Tabel 4.7 menunjukkan bahwa «seluruh/tidak seluruh» sumber terlacak, yaitu tidak ada baris yang hilang antara file sumber, *layer raw*, dan *layer staging*.
Penolakan terbanyak terjadi pada «sumber» karena «alasan pada Tabel 4.8».
«Jelaskan mengapa sumber tersebut paling banyak menghasilkan baris ditolak, misalnya karena S2 berupa teks bebas yang sebagian barisnya tidak sesuai format *combined*, sedangkan S1 sudah terstruktur.»

Keterlacakan seluruh baris berarti setiap baris yang tidak tampil di dasbor dapat dijelaskan alasannya melalui rejected_row.
Hal ini menjawab masalah M1 dan M5 pada analisis kondisi eksisting, karena proses yang sebelumnya dilakukan dengan membuka setiap file secara terpisah kini berjalan otomatis dan tercatat.
«Bila H1 ditolak: uraikan sumber yang jumlah barisnya tidak cocok, penyebabnya, dan apakah penyebab itu berasal dari data sumber atau dari aturan pemuatan.»

### 4.3.3 Analisis Kualitas Data

Perbandingan pada Tabel 4.9 dan Tabel 4.10 menunjukkan perubahan kualitas data setelah transformasi.
Penurunan baris bermasalah terbesar terjadi pada dimensi «dimensi» untuk «sumber», dari «n» baris di *staging* menjadi «n» baris di *mart*.
«Jelaskan penyebabnya; contoh yang diharapkan: baris S2 yang belum UTC berkurang karena waktu +0330 dikonversi ke UTC, dan duplikat S3 hilang karena insiden yang terambil berulang dihapus berdasarkan record_hash.»

Aturan yang sejak *layer staging* sudah tidak memiliki pelanggaran, misalnya «aturan», tetap tercatat nol baris di *mart* dan tidak memengaruhi keputusan H2.
«Sebutkan aturan yang masih memiliki pelanggaran di *mart*, jika ada, beserta penyebabnya.» Hasil ini sejalan dengan pandangan bahwa pengukuran kualitas data perlu dilakukan secara otomatis dan berulang agar hasil analitik dapat dipercaya [@ehrlinger2022survey], dan dimensi yang digunakan mengikuti kerangka kualitas data pada [@miller2024framework].

Dua asumsi memengaruhi tafsiran hasil pemeriksaan zona waktu.
Waktu S1 Apache tidak memiliki zona waktu sehingga diasumsikan «zona waktu asumsi», dan log S1 OpenSSH tidak memuat tahun sehingga diasumsikan «tahun asumsi».
Dengan asumsi tersebut, nol pelanggaran zona waktu pada S1 menunjukkan bahwa seluruh waktu telah tersimpan dalam format TIMESTAMP UTC, bukan bahwa waktu aslinya terverifikasi.

### 4.3.4 Analisis Fungsionalitas dan Penerimaan Dasbor

Pengujian *black-box* menghasilkan «n» dari 13 kasus uji lulus (Tabel 4.6), sehingga fungsi pemuatan, transformasi, dan dasbor «telah/belum seluruhnya» berjalan sesuai spesifikasi [@wulandari2022pengujian].

Pada UAT, «n» dari 10 penilaian dinyatakan diterima (Tabel 4.12).
«Bila ada skenario yang tidak diterima: sebutkan kodenya, catatan pengguna uji, misalnya filter sulit ditemukan atau istilah pada panel kualitas kurang jelas, serta hasil setelah perbaikan.» Karena setiap skenario diturunkan dari kebutuhan fungsional dan *use case*, skenario yang diterima menunjukkan bahwa kebutuhan terkait dapat dipenuhi dari sisi pengguna [@antonelli2023aguter].
Hasil ini sejalan dengan Savitri dkk.
[@savitri2025design] yang memakai UAT oleh pengguna yang terlibat langsung untuk menilai dasbor berbasis *data warehouse*.
UAT dengan dua pengguna uji menunjukkan bahwa dasbor dapat diterima untuk skenario yang diuji, tetapi tidak mengukur tingkat kebergunaan secara kuantitatif.

### 4.3.5 Penyelesaian Masalah Kondisi Eksisting

Keterkaitan hasil penelitian dengan lima masalah yang ditemukan pada subbab 3.2 disajikan pada Tabel 4.15.

::: table {src="tables/thesis/table-4-15-existing-problem-resolution.yaml"}
Tabel 4.15 Penyelesaian Masalah Kondisi Eksisting
:::

### 4.3.6 Perbandingan dengan Penelitian Sebelumnya

Putra dan Saptono [@putra2022penerapan] serta Rafli dkk.
[@rafli2024analisis] memusatkan log server dengan ELK Stack, dan Saputra dkk.
[@saputra2025desain] memusatkan metrik dengan Prometheus dan Grafana.
Ketiganya mengolah satu jenis data dari lingkungan server tunggal dan menilai keberhasilan secara fungsional.
Penelitian ini menggabungkan tiga sumber dengan format berbeda dan melaporkan rekonsiliasi baris setiap sumber serta jumlah baris bermasalah per aturan kualitas, sehingga keberhasilan integrasi dapat dinilai dengan angka.

Ghani dan Kurniawan [@ghani2024implementasi] juga membangun ETL di GCP dengan BigQuery, tetapi memakai Dataprep yang berbasis antarmuka visual dan tidak melaporkan ukuran kualitas data.
Pada penelitian ini transformasi ditulis sebagai kode SQLX yang tersimpan di Git, dan kualitas data diukur dengan *assertions* yang sama sebelum dan sesudah transformasi.
Ramadhanti dkk.
[@ramadhanti2026pengembangan] menunjukkan bahwa Looker Studio efektif untuk dasbor interaktif, tetapi tidak menguji dasbornya dengan pengguna; penelitian ini melengkapinya dengan UAT, dengan «n» dari 10 penilaian dinyatakan diterima.

Dari sisi data, Loghub-2.0 dirancang sebagai kumpulan data untuk penelitian *log parsing* [@zhu2023loghub; @jiang2024largescale], sedangkan log akses Zanbil telah dipakai untuk deteksi anomali lalu lintas web [@chua2024web].
Penelitian ini memakai kedua kumpulan data tersebut untuk tujuan yang berbeda, yaitu integrasi dan pengukuran kualitas data.
Temuan Chu dkk.
[@chu2025empirical] bahwa banyak laporan insiden layanan publik tidak memperbarui seluruh tahapan statusnya «sejalan/tidak sejalan» dengan temuan pada S3, yaitu «uraikan temuan pada data GitHub Status».

### 4.3.7 Kelebihan dan Keterbatasan Sistem

Kelebihan sistem yang dihasilkan adalah sebagai berikut.

- [1.] Setiap baris sumber dapat ditelusuri sampai ke status dimuat atau ditolak melalui nama file dan nomor barisnya.
- [2.] Kualitas data diukur dengan aturan yang sama pada dua *layer*, sehingga dampak transformasi terlihat dalam angka.
- [3.] Seluruh transformasi berupa kode di Git, dan data sumber dibekukan dengan *checksum*, sehingga hasil dapat diulang.
- [4.] Sumber baru dapat ditambahkan dengan membuat model *staging* dan aturan pemetaan baru tanpa mengubah tabel fakta.

Keterbatasan sistem adalah sebagai berikut.

- [1.] Data S1 dan S2 adalah log historis (2005 dan 2019) yang dibekukan, sehingga sistem belum diuji pada aliran log produksi yang terus bertambah.
- [2.] Zona waktu S1 Apache dan tahun S1 OpenSSH berasal dari asumsi karena tidak tercantum pada data sumber.
- [3.] API GitHub Status hanya mengembalikan 50 insiden terbaru, sehingga insiden yang lebih lama dari jangkauan pengambilan pertama tidak tercakup.
- [4.] *Pipeline* berjalan secara *batch* harian, belum *streaming*, dan belum dilengkapi notifikasi (*alerting*).
- [5.] UAT hanya melibatkan dua pengguna uji dan menilai diterima atau tidaknya skenario, sehingga belum mengukur tingkat kebergunaan dasbor secara kuantitatif.
- [6.] «Tambahkan keterbatasan lain yang ditemukan selama implementasi.»

Secara keseluruhan, *data pipeline* yang dibangun «telah/belum sepenuhnya» memenuhi kriteria ketiga hipotesis.
Data *error* dari tiga sumber berformat berbeda «seluruhnya/sebagian» terlacak dari file sumber sampai *layer staging*, tampil lebih bersih pada *layer mart* dengan baris bermasalah berkurang dari «n» menjadi «n», dan dasbornya «diterima/diterima sebagian» oleh pengguna uji.
