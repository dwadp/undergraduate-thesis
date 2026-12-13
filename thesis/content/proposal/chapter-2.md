---
document: proposal
chapter: II
title: TINJAUAN PUSTAKA
---

## 2.1 Penelitian Sebelumnya

Penelusuran literatur dilakukan pada portal jurnal (Google Scholar, Garuda, dan laman penerbit) dengan kata kunci *observability*, *log management*, ELK Stack, Prometheus–Grafana, ETL *data warehouse* BigQuery, dan Looker Studio.
Kriteria inklusi yang digunakan adalah: (1) artikel jurnal ilmiah terbit tahun 2022–2026; (2) memiliki DOI atau URL yang dapat ditelusuri; dan (3) membahas pengelolaan log atau metrik infrastruktur, ETL dan *data warehouse* di *cloud*, atau dasbor visualisasi data.
Seleksi menghasilkan tujuh jurnal yang paling relevan dan seluruhnya dikelola dalam Mendeley.
Hasil telaah disajikan pada Tabel 2.1.

::: table {src="tables/proposal/table-2-1-state-of-the-art.yaml"}
Tabel 2.1 *State of the Art* Penelitian Sebelumnya
:::

Hasil telaah menunjukkan tiga kelompok pendekatan.
Kelompok pertama membangun sistem pemantauan infrastruktur dengan perangkat sumber terbuka.
Putra dan Saptono [@putra2022penerapan] serta Rafli dkk.
[@rafli2024analisis] menggunakan ELK Stack untuk log server, sedangkan Saputra dkk.
[@saputra2025desain] memakai Prometheus dan Grafana untuk metrik.
Ketiganya menunjukkan bahwa pemusatan data mempermudah pemantauan, tetapi masing-masing hanya menangani satu jenis data dari lingkungan server tunggal atau *on-premise*, dan menilai keberhasilan secara fungsional tanpa mengukur kualitas data.
Kratzke [@kratzke2022cloudnative] menegaskan bahwa log, metrik, dan *trace* adalah silo yang perlu distandarkan, namun solusinya berada pada sisi instrumentasi aplikasi, bukan pengolahan data di dalam *data warehouse*.

Kelompok kedua membahas ETL dan *data warehouse* di *cloud*.
Ghani dan Kurniawan [@ghani2024implementasi] membangun ETL di GCP dengan Dataprep dan BigQuery, sedangkan Dinesh dan Devi [@dinesh2024efficient] mengoptimasi tahap transformasi ETL di arsitektur *cloud*.
Dinesh dan Devi menekankan bahwa tahap transformasi paling menentukan, tetapi tidak menyentuh data *error* sistem, sedangkan [@ghani2024implementasi] belum mengukur kualitas data secara kuantitatif.
Kelompok ketiga berkaitan dengan penyajian data.
Ramadhanti dkk.
[@ramadhanti2026pengembangan] menunjukkan efektivitas Looker Studio untuk dasbor interaktif, namun datanya statis dari satu sumber dan kebergunaan dasbornya belum dievaluasi.
Perbandingan cakupan ketujuh penelitian dengan penelitian ini ditunjukkan pada Tabel 2.2.

::: table {widths="2203,900,1100,900,900,1000,800,700" center="1,2,3,4,5,6,7" blank_line_after=false}
Tabel 2.2 Perbandingan Cakupan Penelitian Sebelumnya dengan Penelitian Ini

| Penelitian | Log/ *error* | Multi-sumber | *Cloud* | ETL/ ELT | Kualitas data | Dasbor | Evaluasi pengguna |
|---|---|---|---|---|---|---|---|
| Putra & Saptono [@putra2022penerapan] | ✓ | – | – | – | – | ✓ | – |
| Rafli dkk. [@rafli2024analisis] | ✓ | – | – | – | – | ✓ | – |
| Saputra dkk. [@saputra2025desain] | – | – | – | – | – | ✓ | – |
| Kratzke [@kratzke2022cloudnative] | ✓ | ✓ | ✓ | – | – | – | – |
| Ghani & Kurniawan [@ghani2024implementasi] | – | – | ✓ | ✓ | – | – | – |
| Dinesh & Devi [@dinesh2024efficient] | – | – | ✓ | ✓ | – | – | – |
| Ramadhanti dkk. [@ramadhanti2026pengembangan] | – | – | – | – | – | ✓ | – |
| Penelitian ini | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
:::

::: note
Keterangan: ✓ = dibahas/diukur; – = tidak dibahas. Multisumber = menggabungkan beberapa sumber data yang formatnya berbeda.
:::

Dari Tabel 2.1 dan Tabel 2.2 dapat diidentifikasi empat celah penelitian (*research gap*) sebagai berikut.
{keep}

- [1.] Integrasi sumber data. Data log masih ditangani dari satu jenis sumber atau satu perangkat [@putra2022penerapan; @rafli2024analisis; @saputra2025desain], sedangkan upaya penyatuan data [@kratzke2022cloudnative] dilakukan pada sisi instrumentasi aplikasi, bukan dalam *data warehouse* yang dapat dikueri lintas sumber.
- [2.] Lingkungan penelitian. Penelitian pemantauan di Indonesia masih berada pada server tunggal atau *on-premise* [@putra2022penerapan; @rafli2024analisis; @saputra2025desain]; belum ada yang mengolah data *error* dengan layanan terkelola GCP seperti BigQuery dan Dataform.
- [3.] Pengukuran kualitas data. Penelitian ETL di GCP [@ghani2024implementasi] belum mengukur kualitas data secara kuantitatif, apalagi membandingkan kualitas data sebelum dan sesudah transformasi.
- [4.] Evaluasi dasbor. Dasbor yang dibangun [@ramadhanti2026pengembangan] belum diuji penerimaannya oleh pengguna.

Posisi penelitian ini berada pada irisan ketiga kelompok tersebut, yaitu membangun *data pipeline* ETL berbasis Dataform yang mengintegrasikan data log *error* dari tiga sumber publik berformat berbeda ke dalam satu skema terpadu di BigQuery dan menyajikannya melalui dasbor Looker Studio.
Pembeda penelitian ini adalah: (a) data *error* dari file CSV, file teks log, dan API JSON digabung dalam satu *data mart*; (b) transformasi berbasis kode SQL yang dapat dikelola dengan Git dan dilengkapi *assertions* sehingga kualitas data terukur; (c) kualitas data dibandingkan antara sebelum dan sesudah transformasi pada dimensi yang sama; serta (d) dasbor diuji melalui pengujian *black-box* dan UAT.

## 2.2 Landasan Teori

Landasan teori disusun dari konsep dan alat yang dipakai pada Bab III, yaitu data yang diolah (log dan data *error* sistem), sistem yang dibangun (*data pipeline* ETL, *data warehouse*, dan skema bintang), ukuran keberhasilan (kualitas data), layanan GCP yang digunakan, media penyajian (dasbor), metode pengembangan (Waterfall), notasi diagram untuk merancang sistem (*flowchart*, diagram arsitektur, *use case diagram*, dan ERD), serta metode pengujian (*black-box testing* dan UAT).
Setiap teori diakhiri dengan keterkaitannya terhadap penelitian ini.

### 2.2.1 Log dan Data *Error* Sistem

Log adalah catatan peristiwa yang dilengkapi stempel waktu dan dihasilkan oleh perangkat lunak selama berjalan.
Log merupakan sumber utama untuk mendeteksi anomali dan mendiagnosis kegagalan sistem [@he2022survey], dan menjadi salah satu pilar *observability* bersama metrik dan *trace* [@kosinska2023observability; @faseeha2025observability].
Sebagian besar log ditulis sebagai teks semi-terstruktur, sehingga analisisnya diawali dengan *log parsing*, yaitu memisahkan bagian tetap (templat *event*) dan bagian variabel dari setiap baris log [@jiang2024largescale].
Log yang terstruktur, misalnya dalam bentuk kolom atau JSON, lebih mudah diolah dan dikorelasikan antarsumber [@kratzke2022cloudnative].
Loghub adalah kumpulan log sistem nyata, antara lain dari Apache, OpenSSH, Linux, dan Hadoop, yang dipublikasikan untuk keperluan riset analitik log [@zhu2023loghub]; versi Loghub-2.0 menyediakan log yang telah dianotasi templatnya sehingga setiap baris memiliki *level* dan jenis *event* [@jiang2024largescale].

Selain log *error* server, informasi *error* juga terdapat pada log akses *web server*.
Setiap baris log akses mencatat alamat klien, waktu, permintaan, kode status HTTP, dan ukuran respons; kode 4xx menandakan kesalahan di sisi klien dan kode 5xx menandakan kegagalan di sisi server [@benova2023web].
Log akses publik telah dipakai sebagai data penelitian deteksi anomali lalu lintas web [@chua2024web].
Sumber ketiga adalah halaman status layanan yang mengumumkan insiden beserta tingkat dampak (*impact*) dan tahapan penanganannya (*investigating*, *identified*, *monitoring*, *resolved*).
Chu dkk.
[@chu2025empirical] mengumpulkan data dari halaman status layanan publik dan menemukan bahwa laporan insiden sering melewatkan sebagian tahapan status, sehingga data tersebut perlu dibersihkan sebelum dianalisis.

Pada penelitian ini, teori tersebut menentukan data yang diolah dan jenis *error* yang dibaca, yaitu entri ber-*level* *error* pada log Apache, kegagalan autentikasi pada log OpenSSH, kode status 4xx dan 5xx pada log akses Nginx, serta insiden pada GitHub Status.
Ketiga sumber memiliki format, cara penulisan waktu, dan istilah tingkat keparahan (*severity*) yang berbeda, sehingga perlu diseragamkan.

### 2.2.2 *Data Pipeline* ETL/ELT dan *Data Warehouse*

*Data warehouse* adalah repositori data yang terintegrasi, berorientasi subjek, dan menyimpan data historis untuk analisis serta pengambilan keputusan, berbeda dengan *data lake* yang menyimpan data mentah apa adanya [@nambiar2022overview].
Data dimasukkan ke *data warehouse* melalui proses ETL yang terdiri atas tahap *extract* (mengambil data dari berbagai sumber), *transform* (membersihkan, menstandarkan, menggabungkan, dan memvalidasi data), dan *load* (memuat data ke tabel tujuan) [@nambiar2022overview].
Tahap transformasi merupakan tahap paling kompleks dan paling berpengaruh terhadap biaya serta kualitas hasil ETL [@dinesh2024efficient].
Perkembangan *data warehouse* berbasis *cloud* mendorong pergeseran ke ELT, yaitu data mentah dimuat terlebih dahulu lalu ditransformasi di dalam *data warehouse*; BigQuery merupakan *data warehouse serverless* yang memproses data berskala besar menggunakan SQL tanpa mengelola server [@berisha2022big].

Teori ini menjadi dasar arsitektur solusi penelitian ini.
Tahap *extract* dilakukan dengan mengunduh file sumber ke Cloud Storage dan mengambil JSON dari API GitHub Status, tahap *load* memuat data mentah ke *layer raw* di BigQuery, dan tahap *transform* dijalankan dengan Dataform di dalam BigQuery.
Hasil akhirnya adalah *layer staging* dan *data mart* berisi tabel fakta *error* beserta dimensinya.
Layanan yang menjalankan setiap tahap dijelaskan pada subbab 2.2.5.

### 2.2.3 Pemodelan Dimensional dan Skema Bintang

Pemodelan dimensional adalah cara menyusun tabel di *data warehouse* agar mudah dikueri untuk analisis.
Pendekatan Kimball memisahkan data menjadi tabel fakta, yang berisi peristiwa atau ukuran yang dianalisis, dan tabel dimensi, yang berisi konteks untuk mengelompokkan dan memfilter fakta tersebut, seperti waktu, lokasi, atau kategori [@savitri2025design].
Susunan satu tabel fakta di tengah yang dikelilingi beberapa tabel dimensi disebut skema bintang (*star schema*).
Setiap tabel dimensi memiliki kunci utama yang dirujuk oleh kunci tamu pada tabel fakta, sehingga satu baris dimensi dapat berpasangan dengan banyak baris fakta [@nambiar2022overview; @savitri2025design].
Savitri dkk.
[@savitri2025design] menerapkan pendekatan ini untuk dasbor pemantauan proyek yang datanya diperbarui terus-menerus dan menyajikannya melalui Google Data Studio, yang kini bernama Looker Studio.

Pada penelitian ini, skema bintang dipakai untuk *data mart* log *error*.
Satu baris pada tabel fakta fact_error_event mewakili satu entri *error*, sedangkan dimensi sumber, waktu, *severity*, dan kategori menjadi dasar filter dan pengelompokan pada dasbor.
Rancangannya digambarkan dengan ERD pada subbab 3.3.4.

### 2.2.4 Kualitas Data

Kualitas data adalah tingkat kesesuaian data terhadap tujuan penggunaannya yang diukur melalui dimensi seperti kelengkapan (*completeness*), validitas, keunikan, dan konsistensi [@miller2024framework].
Pengukuran kualitas data perlu dilakukan secara otomatis dan berkelanjutan, misalnya dengan aturan validasi yang dijalankan setiap kali data diperbarui [@ehrlinger2022survey].

Dalam penelitian ini, kelengkapan berarti kolom wajib terisi, validitas berarti nilai sesuai format dan daftar nilai yang diizinkan, keunikan berarti tidak ada baris ganda, dan konsistensi zona waktu berarti waktu kejadian disimpan dalam UTC.
Setiap aturan diterapkan pada setiap baris, dan baris yang melanggar dicatat.
Sebelum kualitas diperiksa, hasil pemuatan dicek dengan rekonsiliasi jumlah baris, yaitu setiap baris sumber harus masuk ke *layer raw* atau tercatat ditolak beserta alasannya.
Pemuatan dinyatakan lengkap apabila jumlah baris sumber sama dengan jumlah baris yang dimuat ditambah jumlah baris yang ditolak.

Bagi penelitian ini, teori kualitas data menyediakan aturan pemeriksaan untuk rumusan masalah pertama dan kedua.
*Assertions* Dataform (pemeriksaan nilai wajib tidak kosong, keunikan, dan nilai yang diizinkan) dijalankan dengan aturan yang sama pada *layer staging* dan *mart*.
Jumlah baris yang melanggar pada kedua *layer* kemudian dibandingkan untuk menunjukkan apakah data menjadi lebih bersih setelah transformasi.

### 2.2.5 Layanan Google Cloud Platform yang Digunakan

Google Cloud Platform (GCP) menyediakan layanan terkelola, yaitu layanan yang server dan perawatannya diurus oleh penyedia *cloud* sehingga pengguna cukup mengatur konfigurasi dan kodenya.
Ghani dan Kurniawan [@ghani2024implementasi] memanfaatkan layanan GCP untuk membangun ETL dan *data warehouse*, sedangkan Berisha dkk.
[@berisha2022big] menjelaskan BigQuery sebagai *data warehouse serverless* yang memproses data berskala besar dengan SQL.
Model *serverless* juga dipakai untuk menjalankan kode.
Penyedia *cloud* menyiapkan sumber daya saat kode dipanggil, menskalakannya secara otomatis, dan menagih sesuai pemakaian, sehingga cocok untuk tugas singkat yang berjalan terjadwal [@hassan2021survey].
Layanan GCP yang digunakan dalam penelitian ini dirangkum pada Tabel 2.3.

::: table {src="tables/proposal/table-2-3-gcp-services.yaml"}
Tabel 2.3 Layanan GCP yang Digunakan
:::

Kombinasi layanan pada Tabel 2.3 menjadi komponen arsitektur sistem pada Gambar 3.4.
Seluruh layanan berjalan di satu *project* GCP sehingga penelitian ini tidak memerlukan server yang dikelola sendiri.

### 2.2.6 Dasbor dan Visualisasi Data

Dasbor adalah tampilan visual yang mengonsolidasikan indikator penting dalam satu layar sehingga kondisi suatu sistem dapat dipantau dengan cepat dan mendukung pengambilan keputusan [@almasi2023usability].
Komponen umum dasbor meliputi sumber data, kartu indikator (*scorecard*), grafik deret waktu, tabel rincian, dan filter interaktif [@ramadhanti2026pengembangan].
Google Looker Studio adalah layanan visualisasi data yang dapat terhubung dengan berbagai sumber data, menghasilkan dasbor interaktif yang mudah dibagikan, dan terbukti efektif untuk menyajikan data berskala besar [@ramadhanti2026pengembangan].

Pada penelitian ini, Looker Studio dihubungkan langsung ke *data mart* di BigQuery untuk menampilkan tren *error* per sumber, distribusi kategori *error*, rincian entri *error*, dan hasil pemeriksaan kualitas data, dilengkapi filter sumber, rentang waktu, *severity*, dan kategori agar *cloud engineer* dapat melihat *error* dari ketiga sumber dalam satu tampilan.

### 2.2.7 Metode Pengembangan Waterfall

Waterfall adalah metode pengembangan perangkat lunak yang menjalankan tahapan secara berurutan, yaitu analisis kebutuhan, desain sistem, implementasi, pengujian, dan pemeliharaan.
Setiap tahap menghasilkan dokumen atau luaran yang menjadi masukan tahap berikutnya.
Kajian sistematis Cahyani dan Mahdiana [@cahyani2024tinjauan] menunjukkan bahwa Waterfall membantu mengendalikan proses pengembangan dan sesuai untuk proyek yang kebutuhannya sudah jelas dan stabil sejak awal.
Karena tahapannya berurutan, perubahan kebutuhan di tengah pengerjaan lebih sulit diakomodasi dibanding metode iteratif.

Kebutuhan penelitian ini sudah dibatasi sejak awal oleh rumusan masalah, tiga sumber data yang tetap, dan target terukur pada hipotesis.
Oleh karena itu, Waterfall dipakai sebagai metode pengembangan, dan luaran setiap tahapnya dijabarkan pada subbab 3.3.1.

### 2.2.8 Notasi Pemodelan Sistem

Perancangan sistem pada Bab III menggunakan empat jenis diagram, yaitu *flowchart*, diagram arsitektur, *use case diagram*, dan ERD.
Notasi dan simbol setiap diagram dijelaskan sebagai berikut.

#### a. *Flowchart*

*Flowchart* atau diagram alir adalah gambaran langkah-langkah suatu proses atau algoritma menggunakan simbol standar yang dihubungkan dengan garis alir.
Andrzejewska dan Stolińska [@andrzejewska2022structured] membandingkan *flowchart* dengan *pseudocode* dan menemukan bahwa responden menganalisis *flowchart* lebih cepat, dengan kesalahan lebih sedikit, dan dengan keyakinan lebih tinggi.
Simbol *flowchart* yang digunakan dalam penelitian ini disajikan pada Tabel 2.4.

::: table {src="tables/proposal/table-2-4-flowchart-symbols.yaml"}
Tabel 2.4 Simbol *Flowchart*
:::

Simbol pada Tabel 2.4 dipakai untuk menggambarkan tahapan penelitian pada Gambar 3.1 dan proses analisis *error* yang masih dilakukan secara manual pada Gambar 3.2.

#### b. Diagram Arsitektur Sistem

Diagram arsitektur menggambarkan komponen sistem, tempat data disimpan, dan arah aliran data di antara komponen tersebut.
Jongeling dkk.
[@jongeling2025informal] menemukan bahwa dalam praktik rekayasa perangkat lunak, diagram arsitektur sering digambar secara informal dengan kotak dan garis tanpa mengikuti bahasa pemodelan formal seperti UML, dan dipakai untuk komunikasi serta dokumentasi sistem.
Karena tidak mengikuti notasi baku, arti setiap simbol pada diagram seperti ini perlu dijelaskan.
Simbol diagram arsitektur dalam penelitian ini disajikan pada Tabel 2.5.

::: table {src="tables/proposal/table-2-5-architecture-diagram-symbols.yaml"}
Tabel 2.5 Simbol Diagram Arsitektur Sistem
:::

Simbol pada Tabel 2.5 dipakai pada Gambar 3.4 untuk menunjukkan perjalanan data dari tiga sumber publik hingga ke dasbor.

#### c. *Use Case Diagram*

*Unified Modeling Language* (UML) adalah bahasa pemodelan visual untuk merancang dan mendokumentasikan perangkat lunak.
Salah satu diagramnya, *use case diagram*, menggambarkan fungsi sistem dari sudut pandang pengguna, yaitu siapa aktor yang berinteraksi dengan sistem dan layanan apa yang mereka gunakan.
Rospricilia dan Ma'ady [@rospricilia2024pemodelan] menjelaskan notasi dasar *use case diagram* dan penerapannya pada sistem yang terintegrasi dengan sistem lain, termasuk aktor yang berupa sistem eksternal.
Simbol *use case diagram* yang digunakan disajikan pada Tabel 2.6.

::: table {src="tables/proposal/table-2-6-use-case-diagram-symbols.yaml"}
Tabel 2.6 Simbol *Use Case Diagram*
:::

Pada Gambar 3.5, aktor Penjadwal mewakili Cloud Scheduler dan jadwal Dataform, sesuai dengan konsep aktor berupa sistem lain pada [@rospricilia2024pemodelan].

#### d. *Entity Relationship Diagram* (ERD)

*Entity Relationship Diagram* (ERD) adalah diagram yang menggambarkan entitas data, atribut setiap entitas, dan hubungan antarentitas.
Hampel [@hampel2022creating] menjelaskan bahwa model *entity-relationship* dipakai sebagai model konseptual yang kemudian diubah menjadi model logis berupa tabel relasional, dengan kunci utama sebagai pengenal unik setiap baris dan kunci tamu sebagai penghubung antartabel.
Karena *data mart* dalam penelitian ini langsung dibangun sebagai tabel di BigQuery, ERD digambar dalam bentuk tabel seperti pada Tabel 2.7.

::: table {src="tables/proposal/table-2-7-erd-symbols.yaml"}
Tabel 2.7 Simbol *Entity Relationship Diagram*
:::

Notasi pada Tabel 2.7 dipakai pada Gambar 3.6 untuk menggambarkan skema bintang *data mart*, yaitu relasi 1 : N antara setiap tabel dimensi dan tabel fakta.

### 2.2.9 Pengujian Perangkat Lunak: *Black-Box Testing* dan *User Acceptance Testing*

*Black-box testing* adalah metode pengujian fungsional yang memeriksa kesesuaian keluaran perangkat lunak terhadap masukan berdasarkan spesifikasi kebutuhan tanpa melihat struktur kode; salah satu tekniknya adalah *equivalence partitioning*, yaitu membagi data masukan ke kelas valid dan tidak valid sehingga setiap kelas cukup diwakili satu kasus uji [@wulandari2022pengujian].
*User Acceptance Testing* (UAT) adalah pengujian yang dilakukan oleh pengguna untuk menilai apakah fungsi sistem dapat diterima sesuai kebutuhannya.
Savitri dkk.
[@savitri2025design] menempatkan UAT sebagai tahap akhir setelah dasbor berbasis *data warehouse* selesai dibangun, dengan melibatkan pengguna yang terlibat langsung dalam proses yang dipantau.
Kasus uji UAT dapat diturunkan dari skenario yang menggambarkan kebutuhan pengguna, sehingga setiap kasus uji dapat ditelusuri ke kebutuhan yang diujinya [@antonelli2023aguter].
Pada penelitian ini setiap skenario dinyatakan diterima apabila hasil aktual sesuai dengan hasil yang diharapkan.

Kedua metode tersebut dipakai dalam penelitian ini: *black-box testing* dengan *equivalence partitioning* menguji fungsi pemuatan, transformasi, dan dasbor, sedangkan UAT dijalankan oleh *cloud engineer* sebagai pengguna uji dengan skenario yang diturunkan dari kebutuhan fungsional dasbor, sehingga keduanya menjawab rumusan masalah ketiga.

### 2.2.10 Kerangka Berpikir

Kerangka berpikir pada Gambar 2.1 menunjukkan alur hubungan antara masalah, teori, dan solusi.
Masalah berawal dari data *error* yang tersebar di tiga sumber publik dengan format, cara penulisan waktu, dan istilah *severity* yang berbeda, sementara kualitas datanya belum terukur dan penelitian sebelumnya belum mengintegrasikan sumber yang beragam tersebut.

![Gambar 2.1 Kerangka Berpikir](thinking-framework.png){width=13}

Teori log dan data *error* menentukan data yang diolah.
Teori ETL/ELT, *data warehouse*, dan skema bintang menjadi dasar arsitektur solusi, yaitu pengambilan data dari ketiga sumber, transformasi dengan Dataform, dan pemuatan ke *data mart* BigQuery, yang seluruhnya dijalankan dengan layanan GCP.
Metode Waterfall dan notasi pemodelan (*flowchart*, diagram arsitektur, *use case diagram*, dan ERD) menjadi cara merancang dan membangun solusi tersebut.
Teori kualitas data menyediakan aturan pemeriksaan untuk menilai keberhasilan *pipeline*, teori dasbor menjadi dasar penyajian di Looker Studio, dan teori pengujian perangkat lunak (*black-box* dan UAT) digunakan untuk menunjukkan bahwa dasbor berfungsi benar dan diterima oleh pengguna.
Kriteria keberhasilan tersebut kemudian dirumuskan menjadi hipotesis yang diuji.

### 2.2.11 Hipotesis dan Cara Pengujian

Berdasarkan kerangka berpikir, hipotesis (dugaan keberhasilan solusi) dalam penelitian ini dirumuskan sebagai berikut.

- [H1:] *Data pipeline* ETL berbasis Dataform mampu memuat ketiga sumber data ke BigQuery dengan seluruh baris sumber terlacak, yaitu setiap baris dimuat atau tercatat ditolak beserta alasannya.
- [H2:] Transformasi Dataform menghasilkan *data mart* yang lolos seluruh pemeriksaan kelengkapan, validitas, keunikan, dan konsistensi zona waktu, dengan jumlah baris bermasalah lebih sedikit daripada *layer staging*.
- [H3:] Dasbor Looker Studio lulus seluruh kasus uji *black-box* dan seluruh skenario UAT diterima oleh kedua pengguna uji.

Cara pengujian setiap hipotesis dirangkum pada Tabel 2.8.

::: table {src="tables/proposal/table-2-8-hypotheses-and-tests.yaml"}
Tabel 2.8 Hipotesis dan Cara Pengujian
:::

Hipotesis dinyatakan diterima apabila seluruh kriteria pada Tabel 2.8 terpenuhi; apabila tidak, penyebabnya dianalisis dan dijadikan dasar perbaikan *pipeline* atau dasbor.
