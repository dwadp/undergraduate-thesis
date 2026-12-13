---
document: proposal
chapter: III
title: METODE PENELITIAN
---

## 3.1 Objek dan Metode Penelitian

### 3.1.1 Objek, Lokasi, dan Waktu Penelitian

Objek penelitian ini adalah proses integrasi data log *error* dari tiga sumber publik yang formatnya berbeda, yaitu file CSV, file teks log, dan JSON dari API web.
Ketiga sumber dipilih karena masing-masing memuat catatan *error* yang jelas, berlisensi atau berketentuan penggunaan yang memungkinkan pemakaian akademik, dan telah digunakan atau dideskripsikan dalam publikasi ilmiah.
Penggunaan data publik membuat penelitian tidak bergantung pada data instansi tertentu dan dapat direplikasi oleh peneliti lain.
Rincian sumber data disajikan pada Tabel 3.1.

::: table {src="tables/proposal/table-3-1-data-sources.yaml"}
Tabel 3.1 Sumber Data Penelitian
:::

Pengembangan dan pengujian *pipeline* dilakukan pada satu *project* GCP milik peneliti di region asia-southeast2 (Jakarta).
Pengujian penerimaan pengguna (UAT) dilakukan secara daring oleh dua *cloud engineer* rekan kerja peneliti yang berpartisipasi sebagai individu di luar jam kerja.
Penelitian ini tidak menggunakan data maupun sistem milik instansi tempat peneliti bekerja, dan nama instansi tidak dicantumkan dalam laporan.
Penelitian direncanakan berlangsung selama enam bulan, yaitu Januari hingga Juni 2027, dengan jadwal seperti pada Tabel 3.2.

::: table {src="tables/proposal/table-3-2-research-schedule.yaml"}
Tabel 3.2 Jadwal Penelitian
:::

### 3.1.2 Jenis dan Tahapan Penelitian

Penelitian ini merupakan penelitian terapan (*applied research*) karena bertujuan menghasilkan solusi praktis berupa *data pipeline* ETL dan dasbor.
Pendekatan yang digunakan adalah kuantitatif.
Hipotesis H1 dan H2 diuji dengan menghitung jumlah baris dan hasil *assertions* pada data yang sama, sehingga hasilnya dapat diulang oleh peneliti lain.
Hipotesis H3 diuji dengan kasus uji *black-box* dan UAT berbasis skenario.
Tahapan penelitian secara berurutan disajikan pada Gambar 3.1.
{keep}

![Gambar 3.1 Tahapan Penelitian](research-stages.png){width=6.5}

Tahap pertama adalah studi literatur dan penelusuran sumber data untuk menyusun landasan teori dan memilih dataset.
Tahap kedua adalah analisis kondisi eksisting, yaitu menyusun profil data setiap sumber dan menggambarkan cara analisis *error* yang dilakukan secara manual (subbab 3.2).
Tahap ketiga dan keempat adalah analisis kebutuhan dan perancangan arsitektur, *use case*, basis data, serta antarmuka (subbab 3.3).
Tahap kelima dan keenam adalah implementasi dan pengujian sesuai rancangan pada subbab 3.4, sedangkan tahap ketujuh adalah analisis hasil pengujian terhadap hipotesis H1–H3 dan penyusunan laporan.

### 3.1.3 Populasi dan Teknik Sampling

Penelitian ini memiliki dua jenis populasi.
Populasi data adalah seluruh baris pada file S1 dan S2 serta seluruh insiden S3 yang diambil selama dua minggu.
Untuk populasi data digunakan sampling jenuh (sensus), artinya seluruh baris diolah, karena perhitungan keberhasilan muat dan kualitas data membandingkan jumlah baris di sumber dengan jumlah baris di BigQuery sehingga tidak boleh ada baris yang tidak diikutkan.
Populasi pengguna uji adalah *cloud engineer* di lingkungan kerja peneliti yang terbiasa membaca log *error*.

Untuk pengguna uji digunakan *purposive sampling*, yaitu pemilihan secara sengaja berdasarkan kriteria yang relevan dengan tujuan penelitian [@memon2025purposive].
Kriteria pengguna uji adalah: (1) memiliki pengalaman minimal satu tahun mengelola infrastruktur *cloud*; (2) pernah menelusuri *error* dari log server atau log akses; dan (3) pernah menggunakan dasbor pemantauan.
Berdasarkan kriteria tersebut, pengguna uji penelitian ini adalah dua *cloud engineer*, dengan satu orang cadangan bila tersedia.
Jumlah ini cukup karena UAT menilai apakah setiap skenario dapat dijalankan dan hasilnya sesuai harapan, bukan mengukur sikap pengguna secara statistik.
Perbandingan *purposive sampling* dengan *simple random sampling* disajikan pada Tabel 3.3.

::: table {src="tables/proposal/table-3-3-sampling-techniques.yaml"}
Tabel 3.3 Perbandingan Teknik Sampling Pengguna Uji
:::

Baltes dan Ralph [@baltes2022sampling] mencatat bahwa *random sampling* jarang dapat diterapkan dalam penelitian rekayasa perangkat lunak karena kerangka sampel yang lengkap sulit diperoleh.
Keputusan diterima atau tidaknya setiap skenario UAT didasarkan pada kriteria yang ditetapkan sebelum pengujian.
Hasil yang diharapkan ditulis dalam bentuk angka atau tampilan yang dapat diperiksa, misalnya jumlah *error* HTTP 5xx pada rentang tanggal tertentu.
Pengguna uji menuliskan hasil aktual yang terlihat di dasbor, lalu peneliti mencocokkannya dengan hasil kueri BigQuery pada data yang sama.

### 3.1.4 Teknik dan Instrumen Pengumpulan Data

#### a. Kebutuhan Data Penelitian

Penelitian ini membutuhkan tiga kelompok data.
Kelompok pertama adalah data sumber dan profilnya, yang diperoleh dengan mengunduh S1 dan S2 serta mengambil S3 melalui API, lalu dicatat karakteristiknya dengan lembar profil data.
Kelompok kedua adalah data hasil pengukuran *pipeline*, yaitu catatan rekonsiliasi baris (tabel load_audit) dan hasil *assertions* pada *layer staging* dan *mart* (tabel quality_result), yang mengacu pada dimensi kualitas data dalam [@ehrlinger2022survey] dan [@miller2024framework].
Kelompok ketiga adalah data evaluasi dasbor, yaitu hasil kasus uji *black-box* dan hasil UAT.
UAT dipilih karena skenarionya dapat diturunkan langsung dari kebutuhan pengguna [@antonelli2023aguter] dan telah digunakan untuk menguji dasbor berbasis *data warehouse* oleh pengguna yang terlibat langsung [@savitri2025design].
Rincian kebutuhan data disajikan pada Tabel 3.4.

::: table {widths="1850,1650,1600,1803,1600"}
Tabel 3.4 Kebutuhan Data Penelitian

| Data | Sumber | Teknik | Instrumen | Skala |
|---|---|---|---|---|
| Karakteristik dan *error* pada data sumber | S1, S2, S3 | Dokumentasi dan profil data | Lembar profil data (Tabel 3.5) | Rasio (jumlah baris) dan deskriptif |
| Jumlah baris sumber, masuk *raw*, dimuat, dan ditolak | File sumber, respons API, *layer raw* dan *staging* | Rekonsiliasi otomatis | Tabel load_audit dan rejected_row | Rasio (jumlah baris) |
| Jumlah baris yang melanggar aturan kualitas | *Layer staging* dan *mart* | *Assertions* Dataform | Tabel quality_result | Rasio (jumlah baris) |
| Hasil fungsi sistem | Sistem yang dibangun | Pengujian *black-box* | Lembar kasus uji (Tabel 3.20) | Nominal (lulus/gagal) |
| Penerimaan dasbor oleh pengguna | *Cloud engineer* (*purposive*) | UAT berbasis skenario | Lembar UAT (Tabel 3.22) | Nominal (diterima/tidak diterima) |
:::

#### b. Lembar Profil Data Sumber

Profil data disusun untuk setiap sumber sebelum transformasi dirancang.
Peneliti membaca dokumentasi dataset, menghitung jumlah baris, lalu mencatat setiap aspek pada Tabel 3.5.
Hasilnya menjadi dasar aturan transformasi dan *assertions*, sekaligus menjadi bukti "*error* yang dibaca dari data sumber".

::: table {src="tables/proposal/table-3-5-source-data-profile-sheet.yaml"}
Tabel 3.5 Lembar Profil Data Sumber
:::

#### c. Lembar *User Acceptance Testing*

Lembar UAT memuat skenario pada Tabel 3.22 beserta hasil yang diharapkan.
Untuk setiap skenario, pengguna uji menuliskan hasil aktual berupa angka atau isi tampilan yang terlihat di dasbor, menyatakan apakah skenario dapat diselesaikan, dan menuliskan catatan bila ada.
Lembar diisi melalui Google Form tanpa meminta nama atau alamat surel.
Peneliti kemudian menjalankan kueri BigQuery dengan kondisi yang sama untuk setiap skenario.
Skenario dinyatakan diterima apabila pengguna uji dapat menyelesaikannya dan hasil aktualnya sama dengan hasil kueri.
Hasilnya direkap per skenario dan per pengguna uji.

#### d. Prosedur Pengumpulan Data

Prosedur pengumpulan data disusun agar setiap langkah memiliki penanggung jawab dan waktu yang jelas, sebagaimana disajikan pada Tabel 3.6.

::: table {src="tables/proposal/table-3-6-data-collection-procedure.yaml"}
Tabel 3.6 Prosedur Pengumpulan Data
:::

#### e. Rencana Validitas dan Reliabilitas Instrumen

Skenario UAT diturunkan dari kebutuhan fungsional dan *use case* (Tabel 3.12 dan Tabel 3.15), sehingga setiap skenario dapat ditelusuri ke kebutuhan yang diujinya [@antonelli2023aguter].
Keutuhan file sumber dijaga dengan *checksum* SHA-256 yang dicatat saat unduh dan diperiksa ulang sebelum pemuatan.
Jumlah baris sumber dihitung dengan dua cara, yaitu dengan perintah penghitung baris pada file dan dengan menghitung baris yang masuk ke *layer raw*, lalu keduanya dibandingkan.
Pelanggaran kualitas dihitung dengan *assertions* yang sama pada *layer staging* dan *mart* [@ehrlinger2022survey], sehingga perbedaan jumlah pelanggaran hanya disebabkan oleh transformasi.
Lembar profil data, lembar kasus uji, dan lembar UAT yang disusun peneliti ditinjau oleh dosen pembimbing untuk memastikan setiap aspek dirumuskan dengan jelas.

#### f. Etika Penelitian dan Mitigasi Privasi

Setiap pengguna uji diberi penjelasan dan diminta menyetujui lembar persetujuan (*informed consent*) sebelum mencoba dasbor dan mengisi lembar UAT.
Karena pengguna uji adalah rekan kerja peneliti, partisipasi ditegaskan bersifat sukarela, dilakukan sebagai individu dan tidak mewakili instansi, dilaksanakan di luar jam kerja, serta tidak berpengaruh pada hubungan kerja.
Bila kebijakan instansi mensyaratkan, peneliti memberitahukan kegiatan ini kepada atasan sebelum pengumpulan data.
Isi lembar persetujuan adalah sebagai berikut.
{keep}

{{gap}}

::: box
[center] **Lembar Persetujuan Pengguna Uji**
[both] Saya diminta berpartisipasi dalam penelitian berjudul “Pengembangan Data Pipeline ETL Berbasis Dataform untuk Integrasi Data Log Error Multisumber pada Google Cloud Platform” oleh I Dewa Made Adi Perdana Putra (Politeknik Negeri Bali). Partisipasi saya berupa menjalankan skenario pengujian pada dasbor dan mengisi lembar UAT (±30 menit). Saya berpartisipasi sebagai individu dan tidak mewakili instansi tempat saya bekerja. Partisipasi bersifat sukarela, tidak berkaitan dengan pekerjaan atau penilaian kinerja saya, dan saya dapat berhenti kapan saja tanpa konsekuensi. Identitas saya tidak akan dicantumkan dalam laporan; jawaban hanya digunakan untuk keperluan penelitian dan dihapus paling lambat enam bulan setelah penelitian selesai. Dengan mencentang kotak di bawah ini, saya menyatakan telah memahami penjelasan tersebut dan bersedia berpartisipasi.
[left] ☐ Saya setuju untuk berpartisipasi.
:::

{{gap}}

Identitas pengguna uji diganti menjadi kode U01 dan U02.
Pada data sumber, log OpenSSH dan log akses Zanbil memuat alamat IP asli.
Alamat IP tersebut disamarkan dengan *hashing* SHA-256 pada tahap transformasi sebelum data masuk ke *layer mart* dan dasbor, sejalan dengan temuan Aghili dkk.
[@aghili2025protecting] bahwa log perangkat lunak sering memuat atribut yang perlu dianonimkan.
Penggunaan setiap sumber mengikuti ketentuannya: Loghub hanya untuk keperluan riset atau akademik dengan merujuk repositori dan makalahnya [@zhu2023loghub], data Zanbil berlisensi CC0 dan diambil dari Kaggle karena file aslinya di Harvard Dataverse dibatasi aksesnya, dan data GitHub Status diambil dari API publik hanya untuk analisis akademik.
Risiko privasi dan mitigasinya disajikan pada Tabel 3.7.

::: table {src="tables/proposal/table-3-7-privacy-risks.yaml"}
Tabel 3.7 Risiko Privasi dan Mitigasinya
:::

## 3.2 Analisis Kondisi Eksisting

Kondisi eksisting dianalisis dari dua sisi, yaitu cara *error* dari beberapa sumber dianalisis tanpa *pipeline* dan karakteristik data sumber itu sendiri.
Aktor dan alat yang terlibat dalam proses saat ini disajikan pada Tabel 3.8.

::: table {src="tables/proposal/table-3-8-existing-process-actors-and-tools.yaml"}
Tabel 3.8 Aktor dan Alat pada Proses Eksisting
:::

Alur analisis *error* secara manual digambarkan pada Gambar 3.2.
{keep}

![Gambar 3.2 *Flowchart* Proses Analisis *Error* yang Berjalan](manual-error-analysis-flowchart.png){width=7.5}

Penjelasan langkah pada Gambar 3.2 adalah sebagai berikut.
{keep}

- [1.] Proses dimulai ketika *engineer* perlu mengetahui *error* yang terjadi.
- [2.] *Engineer* mengunduh dan membuka data dari ketiga sumber, yaitu file CSV, file teks log, dan respons JSON.
- [3.] *Engineer* membaca struktur setiap sumber secara terpisah karena kolom dan formatnya berbeda.
- [4.] *Engineer* menyaring entri *error* secara manual, misalnya dengan perintah *grep* atau filter *spreadsheet*.
- [5.] *Engineer* menyamakan format waktu, zona waktu, dan istilah *severity* secara manual.
- [6.] *Engineer* menggabungkan hasilnya ke satu *spreadsheet*.
- [7.] *Engineer* menilai apakah data sudah lengkap dan konsisten.
- [8.] Jika belum, *engineer* memperbaiki atau mencari ulang data yang kurang, kemudian kembali ke langkah 4.
- [9.] Jika sudah, *engineer* menyusun ringkasan *error* secara manual.
- [10.] Proses selesai.

Pemeriksaan awal terhadap dokumentasi dan contoh data setiap sumber menghasilkan karakteristik pada Tabel 3.9.
Profil lengkap dengan angka akan diisi pada tahap analisis kondisi eksisting menggunakan Tabel 3.5.

::: table {src="tables/proposal/table-3-9-source-data-characteristics.yaml"}
Tabel 3.9 Karakteristik Awal Data Sumber
:::

Dari proses dan karakteristik data tersebut ditemukan lima masalah yang selanjutnya diberi kode M1–M5 dan menjadi dasar penurunan kebutuhan pada subbab 3.3.3.

- [M1.] Data *error* tersebar di tiga sumber dengan format berbeda (CSV, teks log, dan JSON bersarang), sehingga setiap sumber harus dibuka dan dibaca dengan cara yang berbeda. Kondisi ini serupa dengan penelitian terdahulu yang hanya menangani satu jenis data dari satu perangkat [@putra2022penerapan; @rafli2024analisis; @saputra2025desain].
- [M2.] Format waktu, zona waktu, dan istilah *severity* tidak seragam, sehingga *error* dari sumber yang berbeda tidak dapat diurutkan atau dibandingkan secara langsung. Log yang tidak terstruktur dan tidak terpadu menyulitkan analisis [@kratzke2022cloudnative].
- [M3.] Data sumber mengandung masalah kualitas, seperti baris yang tidak sesuai format, nilai kosong, dan data ganda, tetapi tidak ada pengukuran yang menunjukkan seberapa besar masalah tersebut [@ehrlinger2022survey].
- [M4.] Data sumber memuat alamat IP yang termasuk data pribadi, sehingga tidak dapat ditampilkan apa adanya [@aghili2025protecting].
- [M5.] Hasil analisis disusun manual dalam *spreadsheet*, tidak tersimpan dalam struktur analitik, dan harus diulang setiap kali data bertambah.

## 3.3 Rancangan Penelitian

Rancangan penelitian menjelaskan metode pengembangan, arsitektur, kebutuhan, dan desain sistem yang dibangun untuk menjawab masalah M1–M5.

### 3.3.1 Pendekatan dan Metode Pengembangan Sistem

Metode pengembangan perangkat lunak yang digunakan adalah Waterfall dengan tahapan analisis kebutuhan, desain sistem, implementasi, pengujian, dan pemeliharaan, sebagaimana ditunjukkan pada Gambar 3.3.
Metode ini dipilih karena ruang lingkup dan sumber data telah ditetapkan dengan jelas melalui rumusan dan batasan masalah, sementara setiap tahap menghasilkan dokumentasi yang menjadi masukan bagi tahap berikutnya.
Kajian sistematis Cahyani dan Mahdiana [@cahyani2024tinjauan] menunjukkan bahwa Waterfall membantu mengendalikan proses pengembangan dan sesuai untuk proyek dengan kebutuhan yang stabil.
{keep}

![Gambar 3.3 Tahapan Metode Waterfall](waterfall-stages.png){width=12}

Aktivitas dan luaran setiap tahap Waterfall pada penelitian ini disajikan pada Tabel 3.10.

::: table {src="tables/proposal/table-3-10-waterfall-activities.yaml"}
Tabel 3.10 Aktivitas dan Luaran Tahapan Waterfall
:::

### 3.3.2 Perancangan Arsitektur Sistem

Arsitektur sistem yang diusulkan disajikan pada Gambar 3.4.
Arsitektur ini mengikuti pola ELT di BigQuery, yaitu data mentah dimuat terlebih dahulu lalu ditransformasikan di dalam *data warehouse* menggunakan Dataform [@nambiar2022overview; @berisha2022big].
{keep}

![Gambar 3.4 Arsitektur Sistem *Data Pipeline* dan Dasbor Log *Error*](system-architecture.png){width=15}

Alur kerja arsitektur pada Gambar 3.4 terdiri atas empat bagian.
Pertama, file S1 dan S2 diunduh satu kali dan disimpan di Cloud Storage, sedangkan respons S3 diambil oleh Cloud Run Job yang dipicu Cloud Scheduler setiap hari lalu disimpan sebagai file JSON di Cloud Storage.
Kedua, ketiga sumber dimuat ke *layer raw* di BigQuery apa adanya dengan *load job*: S1 sebagai CSV dengan seluruh kolom bertipe teks, S2 satu baris log per baris tabel, dan S3 satu file JSON per baris tabel, masing-masing disertai nama file dan, untuk S1 dan S2, nomor barisnya (Tabel 3.17).
Dengan cara ini *load job* tidak menolak baris, dan jumlah baris yang masuk dicatat di tabel load_audit.
Ketiga, *workflow* Dataform membentuk *layer staging*, yaitu data yang sudah dipisahkan per kolom dan diberi tipe data tetapi belum dibersihkan.
Baris yang gagal diurai disimpan di tabel rejected_row bersama nama file, nomor baris, teks aslinya, dan alasan penolakannya.
Setelah itu Dataform membentuk *layer mart* yang sudah dibersihkan dan diseragamkan.
*Assertions* yang sama dijalankan pada kedua *layer* dan hasilnya disimpan di tabel quality_result.
Keempat, Looker Studio membaca *layer mart* dan tabel audit untuk menyajikan dasbor [@ramadhanti2026pengembangan].
Aturan pemetaan setiap sumber ke skema terpadu disajikan pada Tabel 3.11.

::: table {src="tables/proposal/table-3-11-unified-schema-mapping-rules.yaml"}
Tabel 3.11 Aturan Pemetaan ke Skema Terpadu
:::

Tabel fakta *mart* hanya memuat entri dengan severity_norm WARN, ERROR, atau CRITICAL.
Agar perbandingan kualitas adil, *assertions* pada *layer staging* dijalankan terhadap baris yang memenuhi penanda *error* yang sama.
Setiap baris juga diberi record_hash dari kolom kuncinya untuk mendeteksi data ganda, terutama pada S3 yang diambil berulang setiap hari.

### 3.3.3 Desain Fungsional dan Nonfungsional

Berdasarkan analisis kondisi eksisting, profil data sumber, dan studi literatur, kebutuhan fungsional sistem disajikan pada Tabel 3.12.

::: table {src="tables/proposal/table-3-12-functional-requirements.yaml"}
Tabel 3.12 Kebutuhan Fungsional
:::

Kebutuhan nonfungsional ditetapkan dengan target terukur yang mengacu pada tujuan penelitian dan batasan masalah, sebagaimana disajikan pada Tabel 3.13.

::: table {src="tables/proposal/table-3-13-non-functional-requirements.yaml"}
Tabel 3.13 Kebutuhan Nonfungsional
:::

Keterkaitan antara masalah pada kondisi eksisting dengan kebutuhan yang dirancang ditunjukkan pada Tabel 3.14, sehingga setiap kebutuhan dapat ditelusuri ke masalah yang dijawabnya.

::: table {widths="700,3803,2000,2000" center="0,3"}
Tabel 3.14 Keterlacakan Masalah Eksisting dan Kebutuhan Sistem

| Kode | Masalah Eksisting | Kebutuhan | Hipotesis |
|---|---|---|---|
| M1 | Data tersebar di tiga sumber berformat berbeda | KF-01, KF-02, KF-06, KNF-01 | H1, H3 |
| M2 | Format waktu dan *severity* tidak seragam | KF-03, KNF-02 | H2 |
| M3 | Masalah kualitas data tidak terukur | KF-04, KF-05, KF-07, KNF-02 | H2 |
| M4 | Data memuat alamat IP | KF-04, KNF-03 | H2 |
| M5 | Hasil analisis manual dan tidak tersimpan | KF-06, KNF-04, KNF-05, KNF-06 | H3 |
:::

### 3.3.4 Desain Sistem (UML dan Basis Data)

#### a. *Use Case Diagram*

Interaksi antara aktor dan sistem dimodelkan dengan *use case diagram* pada Gambar 3.5.
Sistem memiliki tiga aktor, yaitu *Cloud Engineer* sebagai pengguna dasbor, Administrator *Pipeline* yang mengelola pemuatan, transformasi, dan hak akses, serta Penjadwal berupa Cloud Scheduler dan jadwal Dataform yang menjalankan proses secara otomatis.
{keep}

![Gambar 3.5 *Use Case Diagram* Sistem](use-case-diagram.png){width=14.5}

Deskripsi setiap *use case* pada Gambar 3.5 disajikan pada Tabel 3.15.

::: table {src="tables/proposal/table-3-15-use-case-descriptions.yaml"}
Tabel 3.15 Deskripsi *Use Case*
:::

#### b. Rancangan Basis Data

Basis data analitik dirancang sebagai *data mart* dengan skema bintang (*star schema*) di BigQuery, sebagaimana ditunjukkan pada *Entity Relationship Diagram* (ERD) pada Gambar 3.6.
Tabel fakta fact_error_event dihubungkan dengan dimensi sumber, waktu, *severity*, dan kategori, sedangkan tabel load_audit dan quality_result menyimpan hasil rekonsiliasi dan pemeriksaan kualitas data [@ehrlinger2022survey; @miller2024framework].
{keep}

![Gambar 3.6 *Entity Relationship Diagram* *Data Mart* Log *Error*](data-mart-erd.png){width=13.5}

Penjelasan setiap entitas pada Gambar 3.6 disajikan pada Tabel 3.16.

::: table {src="tables/proposal/table-3-16-data-mart-entities.yaml"}
Tabel 3.16 Deskripsi Entitas *Data Mart*
:::

Selain *data mart*, BigQuery menyimpan dua *layer* antara yang strukturnya disajikan pada Tabel 3.17.
*Layer raw* menyimpan isi file sumber apa adanya dalam kolom bertipe teks, sedangkan *layer staging* menyimpan hasil penguraian setiap sumber dalam kolom yang sudah bertipe.
Tabel pada kedua *layer* ini tidak saling berelasi karena masing-masing hanya menjadi tahap antara bagi satu sumber.
Kolom file_name dan line_number dibawa dari *raw* ke *staging* sehingga setiap baris dapat ditelusuri ke posisinya di file sumber.

::: table {src="tables/proposal/table-3-17-raw-and-staging-layers.yaml"}
Tabel 3.17 Struktur *Layer Raw* dan *Staging*
:::

Nomor baris S1 diambil dari kolom LineId bawaan Loghub.
File S2 tidak memiliki nomor baris, sehingga sebelum diunggah setiap barisnya diberi nomor dengan skrip awk, sedangkan *checksum* tetap dihitung dari file asli.
S2 kemudian dimuat sebagai CSV dua kolom (line_number dan raw_text) dengan karakter pemisah yang tidak pernah muncul di log dan tanpa tanda kutip, agar tanda koma dan kutip di dalam URL atau *user agent* tidak memecah baris.
*Encoding* setiap file diperiksa saat *profiling*.
Bila ditemukan byte yang tidak sah dalam UTF-8, file dimuat dengan *encoding* ISO-8859-1 agar tidak ada baris yang ditolak *load job*.
Respons S3 diperiksa validitas JSON-nya oleh Cloud Run Job dan disimpan dalam satu baris sebelum ditulis ke Cloud Storage.

### 3.3.5 Teknologi Tambahan

Selain layanan utama pada arsitektur, penelitian ini menggunakan beberapa teknologi tambahan untuk menjamin kualitas, keamanan, dan keterulangan, sebagaimana disajikan pada Tabel 3.18.

::: table {src="tables/proposal/table-3-18-additional-technology.yaml"}
Tabel 3.18 Teknologi Tambahan
:::

## 3.4 Rancangan Implementasi dan Pengujian Penelitian

### 3.4.1 Rancangan Implementasi

#### a. Lingkungan Pengembangan

Lingkungan pengembangan yang digunakan disajikan pada Tabel 3.19.

::: table {src="tables/proposal/table-3-19-development-environment.yaml"}
Tabel 3.19 Lingkungan Pengembangan
:::

#### b. Tahapan Implementasi

- [1.] Menyiapkan *project* GCP, IAM hak akses minimal, anggaran biaya, *bucket* Cloud Storage, dan *dataset* BigQuery untuk *layer raw*, *staging*, dan *mart*.
- [2.] Mengunggah file S1 dan S2 beserta *checksum*-nya, memberi nomor baris pada S2, memuat keduanya ke *layer raw* apa adanya, lalu mencatat jumlah baris sumber dan baris yang masuk di load_audit.
- [3.] Membangun pengambil API S3 dengan Python sebagai Cloud Run Job yang memeriksa validitas JSON sebelum menyimpannya, lalu menjadwalkannya setiap hari dengan Cloud Scheduler.
- [4.] Menyusun repositori Dataform: model *staging*, aturan pemetaan pada Tabel 3.11, penyamaran IP, penghapusan data ganda, tabel fakta dan dimensi, serta *assertions* untuk kedua *layer*.
- [5.] Membangun dasbor Looker Studio sesuai rancangan antarmuka pada subbab 3.5.
- [6.] Menjalankan uji coba awal pada sebagian kecil data sebelum pengujian formal.

### 3.4.2 Rancangan Pengujian

#### a. Pengujian *Black-Box*

Pengujian fungsional menggunakan metode *black-box* dengan teknik *equivalence partitioning*, yaitu masukan dibagi menjadi kelas valid dan tidak valid lalu setiap kelas diwakili satu kasus uji [@wulandari2022pengujian].
Rancangan kasus uji disajikan pada Tabel 3.20.
Kebutuhan fungsional dinyatakan terpenuhi apabila seluruh kasus uji memberikan hasil sesuai harapan.

::: table {src="tables/proposal/table-3-20-black-box-test-cases.yaml"}
Tabel 3.20 Rancangan Kasus Uji *Black-Box*
:::

#### b. Pengujian Keberhasilan Muat (H1)

Untuk setiap sumber, jumlah baris pada file S1 dan S2 dihitung dengan perintah penghitung baris, sedangkan jumlah objek insiden S3 dihitung dari setiap file JSON.
Rekonsiliasi dilakukan dalam dua tahap.
Pertama, jumlah baris sumber dibandingkan dengan jumlah baris yang masuk ke *layer raw*.
Kedua, jumlah baris di *layer raw* dibandingkan dengan jumlah baris yang berhasil dimuat ke *layer staging* ditambah jumlah baris di rejected_row.
Hasil kedua tahap disimpan di load_audit.
Untuk S3, satuan barisnya adalah objek insiden.
H1 diterima jika untuk setiap sumber jumlah baris sumber sama dengan jumlah baris di *layer raw*, jumlah tersebut sama dengan jumlah baris yang dimuat ditambah jumlah baris yang ditolak, dan setiap baris yang ditolak memiliki alasan di rejected_row.

#### c. Pengujian Kualitas Data (H2)

*Assertions* pada Tabel 3.21 dijalankan dengan aturan yang sama pada *layer staging* dan *mart*, lalu jumlah baris yang melanggar setiap aturan dicatat per sumber di tabel quality_result.
H2 diterima jika tidak ada baris yang melanggar pada *layer mart* dan jumlah baris bermasalah pada *layer mart* lebih sedikit daripada *layer staging*.

::: table {src="tables/proposal/table-3-21-data-quality-assertions.yaml"}
Tabel 3.21 Rancangan *Assertions* Kualitas Data
:::

#### d. Pengujian Penerimaan Pengguna (H3)

Kedua pengguna uji (U01 dan U02) menjalankan lima skenario UAT pada Tabel 3.22 secara daring, kemudian mengisi lembar UAT tanpa didampingi peneliti.
Skenario dinyatakan diterima apabila hasil aktual sesuai dengan hasil yang diharapkan.
H3 diterima jika seluruh kasus uji *black-box* lulus dan kelima skenario UAT diterima oleh kedua pengguna uji.
Skenario yang tidak diterima diperbaiki lalu diuji ulang, dan hasil sebelum serta sesudah perbaikan sama-sama dilaporkan.

::: table {src="tables/proposal/table-3-22-uat-scenarios.yaml"}
Tabel 3.22 Skenario *User Acceptance Testing*
:::

#### e. Ringkasan Pengujian Hipotesis

Ringkasan teknik pengujian dan kriteria penerimaan setiap hipotesis disajikan pada Tabel 3.23.

::: table {src="tables/proposal/table-3-23-hypothesis-test-summary.yaml"}
Tabel 3.23 Ringkasan Pengujian Hipotesis
:::

## 3.5 Hasil yang Diharapkan

Hasil yang diharapkan dari penelitian ini adalah *data pipeline* ETL berbasis Dataform yang memuat data *error* dari tiga sumber publik ke *data mart* BigQuery dengan seluruh baris sumber terlacak dan kualitas data yang diperiksa dengan *assertions*, serta dasbor Looker Studio yang menampilkan *error* dari ketiga sumber dalam satu tampilan.
Rancangan antarmuka dasbor ditunjukkan pada Gambar 3.7.
{keep}

![Gambar 3.7 Rancangan Antarmuka Dasbor Log *Error*](dashboard-mockup.png){width=13}

Bagian atas dasbor memuat filter sumber, rentang waktu, *severity*, dan kategori beserta keterangan waktu pemuatan data.
Empat kartu ringkasan menampilkan jumlah entri *error*, jumlah respons HTTP 5xx, jumlah insiden layanan, dan jumlah baris yang gagal *assertion* pada *layer mart*.
Grafik tren dan distribusi kategori menggantikan pembacaan setiap sumber secara terpisah (M1), sedangkan tabel rincian dengan waktu UTC dan *severity* yang seragam menggantikan penyamaan format secara manual (M2).
Panel kualitas data menampilkan jumlah baris bermasalah pada *staging* dan *mart* untuk menjawab M3, dan kolom alamat IP hanya tampil dalam bentuk *hash* (M4).
Baris paling bawah menampilkan rekonsiliasi baris per sumber, yaitu jumlah baris sumber, dimuat, dan ditolak (KF-07).
Nilai yang tampak pada Gambar 3.7 bersifat ilustratif.

Selain dasbor, data *error* dari ketiga sumber tersimpan dalam struktur analitik di BigQuery sehingga dapat dianalisis ulang tanpa menyusun *spreadsheet* baru (M5).
Seluruh kode transformasi dan skrip pengambil API disimpan di repositori Git sehingga *pipeline* dapat direplikasi atau ditambah dengan sumber data lain.
