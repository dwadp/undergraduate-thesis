# References register

The source of truth for citation data is `thesis/refs/refs.json`. Chapters cite with citekeys, for example `[@zhu2023loghub]`. The builder turns them into Mendeley Cite citations and numbers them in IEEE order, restarting at [1] in each chapter file. The numeric keys below are internal IDs in `refs.json`, not printed numbers.

Mendeley folders:

| Folder | ID |
|---|---|
| Proposal Skripsi | `b48eaf1a-1f06-4b34-9b48-7c582439134d` |
| Landasan Teori | `98ab0118-f7d9-47f0-806c-13ec2c833ba9` |
| Penelitian Terdahulu | `38b8f4eb-133c-4afd-bc97-77516fa137e9` |
| Metode Penelitian | `2e64d0af-75b8-4ab0-9910-0d70dfe420f6` |
| Sumber Data Penelitian | `be7f7daf-1751-4191-a825-5422870750d1` |

Rules (D-003):
- Journals, proceedings, or theses from 2021–2026 only; no web pages.
- Check for duplicates with `mendeley_search_library` before adding.
- Add every new reference to "Proposal Skripsi" plus its topic folder.
- Never type a citation by hand.

Volume, issue, and pages cannot be set through the MCP. Enter them in the Mendeley app from the column below.

Cited in: P1–P3 = proposal chapters I–III, T4-5 = thesis chapters IV–V.

| Key | Citekey | Reference | DOI | Vol / issue / pages | Mendeley ID | Used for | Cited in |
|---|---|---|---|---|---|---|---|
| 1 | `kosinska2023observability` | Kosińska et al. (2023), *Toward the Observability of Cloud-Native Applications: The Overview of the State-of-the-Art*, IEEE Access | 10.1109/ACCESS.2023.3281860 | 11 / – / 73036-73052 | `da3b7c31-a53c-34e0-ac5b-4df2e98a2ffb` | observability of cloud-native applications | P1, P2, P3, T4-5 |
| 2 | `faseeha2025observability` | Faseeha et al. (2025), *Observability in Microservices: An In-Depth Exploration of Frameworks, Challenges, and Deployment Paradigms*, IEEE Access | 10.1109/ACCESS.2025.3562125 | 13 / – / 72011-72039 | `724eada2-0a34-39ff-beae-ee4b4536d715` | observability challenges in microservices | P1, P2, T4-5 |
| 3 | `he2022survey` | He et al. (2022), *A Survey on Automated Log Analysis for Reliability Engineering*, ACM Computing Surveys | 10.1145/3460345 | 54 / 6 / 130 | `a4d639d3-83a0-3c85-8f8f-606fb3faac29` | logs for anomaly detection and failure diagnosis | P1, P2 |
| 4 | `kratzke2022cloudnative` | Kratzke (2022), *Cloud-Native Observability: The Many-Faceted Benefits of Structured and Unified Logging—A Multi-Case Study*, Future Internet | 10.3390/fi14100274 | 14 / 10 / 274 | `66af8930-618f-3f34-bdcc-6ca0de7f9dc7` | separate logs/metrics/traces are hard to correlate; unstructured logs are costly to analyse | P1, P2, P3 |
| 5 | `nambiar2022overview` | Nambiar & Mundra (2022), *An Overview of Data Warehouse and Data Lake in Modern Enterprise Data Management*, Big Data and Cognitive Computing | 10.3390/bdcc6040132 | 6 / 4 / 132 | `e4fad4a0-b81d-3fbb-93ad-2f4f5cd0efb7` | data warehouse and data lake; dimensional modelling | P1, P2, P3 |
| 6 | `dinesh2024efficient` | Dinesh & Devi (2024), *An efficient hybrid optimization of ETL process in data warehouse of cloud architecture*, Journal of Cloud Computing | 10.1186/s13677-023-00571-y | 13 / – / 12 | `26f19f7c-7126-31ab-ac36-2e49a7eee338` | ETL process in data warehouses | P1, P2, P3 |
| 7 | `berisha2022big` | Berisha et al. (2022), *Big data analytics in Cloud computing: an overview*, Journal of Cloud Computing | 10.1186/s13677-022-00301-w | 11 / – / 24 | `72089153-b769-3bbd-bc7e-96ae7f642eb3` | BigQuery as a serverless warehouse; shift from ETL to ELT | P1, P2, P3 |
| 8 | `ehrlinger2022survey` | Ehrlinger & Wöß (2022), *A Survey of Data Quality Measurement and Monitoring Tools*, Frontiers in Big Data | 10.3389/fdata.2022.850611 | 5 / – / 850611 | `d52ac772-1bab-3536-bae5-9a0afd4153e2` | measuring and monitoring data quality | P1, P2, P3, T4-5 |
| 9 | `miller2024framework` | Miller et al. (2024), *A Framework for Current and New Data Quality Dimensions: An Overview*, Data | 10.3390/data9120151 | 9 / 12 / 151 | `2bc17169-85f8-304b-9aeb-d050aa5982e9` | data quality dimensions (completeness and others) | P1, P2, P3, T4-5 |
| 10 | `putra2022penerapan` | Putra & Saptono (2022), *Penerapan Log Analyzer untuk Mengetahui Lalu Lintas Jaringan berbasis Elasticsearch, Logstash, dan Kibana*, Jurnal Informatika Terpadu | 10.54914/jit.v8i1.388 | 8 / 1 / 21-25 | `905ee263-5a13-3274-bf28-6333cb3623a0` | ELK log analyzer (logs only, single server) | P1, P2, P3, T4-5 |
| 11 | `rafli2024analisis` | Rafli et al. (2024), *Analisis dan Peningkatan Performa Log File Pada Server dengan ELK Stack*, Jurnal Sarjana Teknik Informatika | 10.12928/jstie.v12i1.28235 | 12 / 1 / 1-9 | `a69ad58e-a3a3-36de-ba3c-9dd0892181ad` | ELK log file performance (logs only) | P1, P2, P3, T4-5 |
| 12 | `saputra2025desain` | Saputra et al. (2025), *Desain dan Implementasi Monitoring Infrastruktur Perangkat Jaringan dan Server Menggunakan Grafana dan Prometheus*, Jurnal Teknik Informatika dan Sistem Informasi (JATISI) | – | 12 / 3 / 29-47 | `b15dd743-0621-3661-a01e-2dfbdc26ac76` | Prometheus and Grafana (metrics only) | P1, P2, P3, T4-5 |
| 13 | `ghani2024implementasi` | Ghani & Kurniawan (2024), *Implementasi Extract, Transform, Load Process pada Perancangan Data Warehouse Terkait Kualitas Pendidikan di Kabupaten Serang*, JATI (Jurnal Mahasiswa Teknik Informatika) | 10.36040/jati.v8i2.9081 | 8 / 2 / 2083-2090 | `2203e820-7e0c-3291-a9d3-427e7adcc039` | ETL on GCP with Dataprep, no quantitative measure; GCP services | P1, P2, T4-5 |
| 14 | `ramadhanti2026pengembangan` | Ramadhanti et al. (2026), *Pengembangan Dashboard Interaktif untuk Visualisasi Data Peserta Pelatihan Menggunakan Google Looker Studio*, JATI (Jurnal Mahasiswa Teknik Informatika) | – | 10 / 1 / 534-540 | `7a0e81a8-dd87-35c7-80fc-cb14f9f3ccd2` | Looker Studio dashboards | P1, P2, P3, T4-5 |
| 15 | `almasi2023usability` | Almasi et al. (2023), *Usability Evaluation of Dashboards: A Systematic Literature Review of Tools*, BioMed Research International | 10.1155/2023/9990933 | 2023 / – / 9990933 | `d12cf5e8-ff60-3334-b9cf-138f7c66bc3f` | dashboard usability evaluation | P2 |
| 16 | `wulandari2022pengujian` | Wulandari et al. (2022), *Pengujian Aplikasi Sistem Informasi Akademik Berbasis Web Menggunakan Metode Black Box Testing Equivalence Partitioning*, Jurnal Teknologi Sistem Informasi dan Aplikasi | 10.32493/jtsi.v5i2.17561 | 5 / 2 / 102-109 | `83a4941c-d214-387c-9694-0a88031b9d89` | black-box testing | P2, P3, T4-5 |
| 17 | `deshmukh2024validation` | Deshmukh & Chalmeta (2024), *Validation of system usability scale as a usability metric to evaluate voice user interfaces*, PeerJ Computer Science | 10.7717/peerj-cs.1918 | 10 / – / e1918 | `d4f4d914-ac09-36ad-bc32-841e65ab8548` | SUS (no longer used) | not cited |
| 18 | `cahyani2024tinjauan` | Cahyani & Mahdiana (2024), *Tinjauan Literatur Sistematis Penerapan Metode dalam Pengembangan Sistem Informasi*, Jurnal Teknik Informatika (JUTIF) | 10.52436/1.jutif.2024.5.4.1954 | 5 / 4 / 1001-1008 | `07d26492-34fc-393f-80cf-f14b9ae98567` | Waterfall method | P2, P3 |
| 19 | `memon2025purposive` | Memon et al. (2025), *Purposive Sampling: A Review and Guidelines for Quantitative Research*, Journal of Applied Structural Equation Modeling | 10.47263/JASEM.9(1)01 | 9 / 1 / 1-23 | `8f966f6c-ac7a-359f-8c40-9bca56f322f5` | purposive sampling | P3 |
| 20 | `baltes2022sampling` | Baltes & Ralph (2022), *Sampling in software engineering research: a critical review and guidelines*, Empirical Software Engineering | 10.1007/s10664-021-10072-8 | 27 / 4 / 94 | `bc5d7069-12e2-3c72-b438-9bea3d752d9e` | sampling in software engineering research | P3 |
| 22 | `aghili2025protecting` | Aghili et al. (2025), *Protecting Privacy in Software Logs: What Should Be Anonymized?*, Proceedings of the ACM on Software Engineering | 10.1145/3715779 | 2 / FSE / FSE060 | `3d4920fa-f51a-3ab9-9b34-fd8dc0e7740a` | log anonymisation (IP hashing) | P3 |
| 23 | `pham2025rcaeval` | Pham et al. (2025), *RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems with Telemetry Data*, Companion Proceedings of the ACM on Web Conference 2025 | 10.1145/3701716.3715290 | – / – / 777-780 | `4240602e-7812-31e3-8438-f3cd68c9dd7f` | Online Boutique benchmark (no longer used) | not cited |
| 24 | `degen2022big` | Degen (2022), *Big I Notation to Estimate the Interaction Complexity of Interaction Concepts*, International Journal of Human-Computer Interaction | 10.1080/10447318.2021.2004699 | 38 / 16 / 1504-1528 | `13845666-fe8e-3c2a-9dcc-12bff172ae35` | Keystroke-Level Model (no longer used) | not cited |
| 25 | `zhu2023loghub` | Zhu et al. (2023), *Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics*, 2023 IEEE 34th International Symposium on Software Reliability Engineering (ISSRE) | 10.1109/ISSRE59848.2023.00071 | – / – / 355-366 | `60875b48-369f-3080-b608-a87c004a2dcf` | Loghub dataset (S1) | P1, P2, P3, T4-5 |
| 26 | `jiang2024largescale` | Jiang et al. (2024), *A Large-Scale Evaluation for Log Parsing Techniques: How Far Are We?*, Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA 2024) | 10.1145/3650212.3652123 | – / – / 223-234 | `af8e0ecf-f91a-36a5-8f86-9d0198106f4b` | Loghub-2.0, log parsing (S1) | P1, P2, P3, T4-5 |
| 27 | `chua2024web` | Chua et al. (2024), *Web Traffic Anomaly Detection Using Isolation Forest*, Informatics | 10.3390/informatics11040083 | 11 / 4 / 83 | `7054eaca-5cb5-3186-bf43-d93165ccc6b2` | Zanbil dataset user (S2) | P1, P2, P3, T4-5 |
| 28 | `chu2025empirical` | Chu et al. (2025), *An Empirical Characterization of Outages and Incidents in Public Services for Large Language Models*, Proceedings of the 16th ACM/SPEC International Conference on Performance Engineering (ICPE '25) | 10.1145/3676151.3719372 | – / – / 69-80 | `274ea5a2-26cf-3595-a96e-624010d6d5aa` | public status page incidents (S3); 14.34% figure | P1, P2, P3, T4-5 |
| 29 | `benova2023web` | Benova & Hudec (2023), *Web server load prediction and anomaly detection from hypertext transfer protocol logs*, International Journal of Electrical and Computer Engineering (IJECE) | 10.11591/ijece.v13i5.pp5165-5178 | 13 / 5 / 5165-5178 | `3f62d544-6cba-318a-8ffe-e1f673f9fb39` | web access logs and HTTP status codes (S2) | P1, P2 |
| 30 | `antonelli2023aguter` | Antonelli et al. (2023), *AGUTER a platform for automated generation of user acceptance tests from requirements specifications*, Kybernetes | 10.1108/K-04-2021-0252 | 52 / 1 / 44-63 | `a5ac6fb0-4c77-3b56-9e74-5d169aac20af` | UAT derived from requirement scenarios | P1, P2, P3, T4-5 |
| 31 | `savitri2025design` | Savitri et al. (2025), *Design of Real-Time Project Monitoring Dashboard Using Kimball's Data Warehouse Approach and Google Data Studio*, Sinkron: Jurnal dan Penelitian Teknik Informatika | 10.33395/sinkron.v9i3.14801 | 9 / 3 / 1050-1061 | `b4145c12-04e9-3993-8982-aa743e87fe3d` | UAT on a data-warehouse dashboard; Kimball star schema | P1, P2, P3, T4-5 |
| 32 | `andrzejewska2022structured` | Andrzejewska & Stolińska (2022), *Do Structured Flowcharts Outperform Pseudocode? Evidence From Eye Movements*, IEEE Access | 10.1109/ACCESS.2022.3230981 | 10 / – / 132965-132975 | `8e3525af-185d-33f5-a49b-a7577e94ba16` | flowchart notation | P2 |
| 33 | `rospricilia2024pemodelan` | Rospricilia & Ma'ady (2024), *Pemodelan Integration Use Case (IUC): Perancangan Use Case Diagram (UML) untuk Sistem-sistem yang Terintegrasi*, INTEGER: Journal of Information Technology | 10.31284/j.integer.2024.v9i2.6345 | 9 / 2 / 165 | `9093d66d-7b58-363c-b3ef-e878e94b0653` | use case diagram notation (end page unknown) | P2 |
| 34 | `hampel2022creating` | Hampel (2022), *Creating the Conceptual and Logical Model of a Journal Database*, Analecta Technica Szegedinensia | 10.14232/analecta.2022.1.110-121 | 16 / 1 / 110-121 | `bf18c7f7-8ab8-38bc-9f8e-8ba7e8c5e88e` | ERD, PK/FK | P2 |
| 35 | `jongeling2025informal` | Jongeling et al. (2025), *How are informal diagrams used in software engineering? An exploratory study of open-source and industrial practices*, Software and Systems Modeling | 10.1007/s10270-024-01252-3 | 24 / 3 / 601-613 | `3d4ec13a-5d91-31eb-956c-a21180c65284` | informal architecture diagrams | P2 |
| 36 | `hassan2021survey` | Hassan et al. (2021), *Survey on serverless computing*, Journal of Cloud Computing | 10.1186/s13677-021-00253-7 | 10 / 1 / 1-29 | `4766d0ea-ac60-3218-9f25-c6c8647eaf9f` | serverless computing (Cloud Run job) | P2 |

Known gaps:
- Key 33 (Rospricilia & Ma'ady): end page unknown.
- Keys 25–36: volume, issue, and pages not yet entered in the Mendeley app.

Removed and not to be used: Google Cloud documentation pages, Bangor et al. 2008, Tarigan et al. 2018 (too old), and Li et al. 2022 "Enjoy your observability" (withdrawn).

Datasets (cited in the text, not reference-list entries):
- Loghub-2.0: Zenodo 10.5281/zenodo.8275861, cite the Loghub papers.
- Zanbil: Kaggle `eliasdabbas/web-server-access-logs`, CC0, a copy of Harvard Dataverse 10.7910/DVN/3QBYB5.
- GitHub Status API: `/api/v2/incidents.json`.
