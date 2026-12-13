import html, os, subprocess
import sys
from pathlib import Path
# Makes drawio_base and the shared paths module importable.
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'builder'))
from drawio_base import D
from paths import FIGURES, figure_label

OUT = str(FIGURES)
RENDER = str(Path(__file__).resolve().parent / 'drawio2png.py')
F12 = '<font style="font-size:12px">{}</font>'


def box(t, sub=None):
    return f'<b>{t}</b>' + (f'<br>{F12.format(sub)}' if sub else '')


def kerangka():
    d = D()
    d.v('m', box('Masalah', 'Data <i>error</i> tersebar di tiga sumber publik berformat berbeda (CSV, teks log, JSON); format waktu dan <i>severity</i> tidak seragam; kualitas data belum terukur; belum ada tampilan terpadu'), 20, 0, 470, 96, 'rounded=1;')
    d.v('g', box('Celah penelitian sebelumnya', 'satu jenis data atau server tunggal, kualitas data tidak diukur, dasbor belum diuji pengguna'), 520, 0, 300, 96, 'rounded=1;')
    d.v('tg', 'Landasan teori', 10, 140, 820, 142, 'dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=13;')
    T = [('Log dan data <i>error</i>', 'data yang diolah'), ('ETL/ELT, <i>data warehouse</i>, skema bintang, GCP', 'arsitektur solusi'),
         ('Kualitas data', 'aturan pemeriksaan data'), ('Waterfall dan notasi pemodelan', 'cara merancang'),
         ('Dasbor dan pengujian', 'penyajian, <i>black-box</i>, UAT')]
    for i, (t, sub) in enumerate(T):
        d.v(f't{i}', box(t, sub), 25 + i * 160, 172, 150, 96, 'rounded=1;')
    d.v('s', box('Solusi: <i>data pipeline</i> ETL berbasis Dataform', 'Cloud Storage → BigQuery raw → staging → mart (fact_error_event) + <i>assertions</i> → dasbor Looker Studio'), 150, 322, 540, 72, 'rounded=1;')
    d.v('hg', 'Hipotesis', 10, 432, 820, 112, 'dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=13;')
    H = [('H1', 'semua baris sumber terlacak (dimuat atau ditolak)'), ('H2', 'mart lolos semua <i>assertion</i>, baris bermasalah berkurang dari staging'), ('H3', 'semua kasus <i>black-box</i> lulus, semua skenario UAT diterima')]
    for i, (t, sub) in enumerate(H):
        d.v(f'h{i}', box(t, sub), 25 + i * 270, 462, 250, 66, 'rounded=1;')
    d.v('r', box('Hasil yang diharapkan', 'data <i>error</i> terpadu yang bersih dan terukur dalam satu dasbor'), 200, 582, 440, 60, 'rounded=1;')
    d.e('m', 'tg', '', f'exitX=0.5;exitY=1;entryX={(255-10)/820:.5f};entryY=0;')
    d.e('g', 'tg', '', f'exitX=0.5;exitY=1;entryX={(670-10)/820:.5f};entryY=0;')
    d.e('tg', 's', '', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    d.e('s', 'hg', '', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    d.e('hg', 'r', '', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    return d.xml()


def tahapan():
    d = D()
    steps = [('1. Studi Literatur dan Penelusuran Sumber Data', 'jurnal, dokumentasi layanan, dataset publik'),
             ('2. Analisis Kondisi Eksisting', 'profil data sumber dan proses analisis <i>error</i> manual'),
             ('3. Analisis Kebutuhan', 'kebutuhan fungsional dan nonfungsional'),
             ('4. Perancangan Sistem', 'arsitektur, <i>use case</i>, ERD, rancangan dasbor'),
             ('5. Implementasi', 'Cloud Storage, BigQuery, Dataform, Cloud Run Job, Looker Studio'),
             ('6. Pengujian', 'rekonsiliasi muat, kualitas data, <i>black-box</i>, UAT'),
             ('7. Analisis Hasil dan Penyusunan Laporan', 'pengujian hipotesis H1–H3, kesimpulan')]
    d.v('s', 'Mulai', 150, 0, 120, 40, 'ellipse;')
    y = 70
    for i, (t, sub) in enumerate(steps):
        d.v(f'n{i}', box(t, sub), 40, y, 340, 56, 'rounded=1;')
        y += 86
    d.v('f', 'Selesai', 150, y, 120, 40, 'ellipse;')
    d.e('s', 'n0')
    for i in range(6): d.e(f'n{i}', f'n{i+1}')
    d.e('n6', 'f')
    return d.xml()


def flowchart():
    d = D()
    P = 'shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;'
    d.v('n1', '1. Mulai', 130, 20, 140, 50, 'ellipse;')
    d.v('n2', '2. Mengunduh dan membuka data dari tiga sumber (CSV, teks log, JSON)', 40, 110, 320, 60, P)
    d.v('n3', '3. Membaca struktur setiap sumber secara terpisah', 40, 210, 320, 60, 'rounded=0;')
    d.v('n4', '4. Menyaring entri <i>error</i> secara manual (<i>grep</i> atau filter <i>spreadsheet</i>)', 40, 310, 320, 70, 'rounded=0;')
    d.v('n5', '5. Menyamakan format waktu, zona waktu, dan istilah <i>severity</i> secara manual', 40, 420, 320, 70, 'rounded=0;')
    d.v('n6', '6. Menggabungkan hasil ke satu <i>spreadsheet</i>', 40, 530, 320, 60, 'rounded=0;')
    d.v('n7', '7. Data lengkap<br>dan konsisten?', 90, 625, 220, 100, 'rhombus;')
    d.v('n8', '8. Memperbaiki atau mencari ulang data yang kurang', 420, 645, 200, 60, 'rounded=0;')
    d.v('n9', '9. Menyusun ringkasan <i>error</i> secara manual', 40, 770, 320, 70, 'shape=document;boundedLbl=1;')
    d.v('n10', '10. Selesai', 130, 880, 140, 50, 'ellipse;')
    for a, b in [('n1', 'n2'), ('n2', 'n3'), ('n3', 'n4'), ('n4', 'n5'), ('n5', 'n6'), ('n6', 'n7')]: d.e(a, b)
    d.e('n7', 'n8', 'Tidak')
    d.e('n8', 'n4', '', 'exitX=0.5;exitY=0;entryX=1;entryY=0.5;')
    d.e('n7', 'n9', 'Ya')
    d.e('n9', 'n10')
    return d.xml()


def waterfall():
    d = D()
    ph = [('Analisis Kebutuhan', 'studi literatur, profil data sumber'), ('Desain Sistem', 'arsitektur, <i>use case</i>, ERD, rancangan dasbor'),
          ('Implementasi', '<i>pipeline</i> ETL dan dasbor'), ('Pengujian', 'rekonsiliasi, kualitas data, <i>black-box</i>, UAT'), ('Pemeliharaan', 'perbaikan dan dokumentasi')]
    for i, (t, sub) in enumerate(ph):
        d.v(f'w{i}', box(t, sub), 20 + i * 140, 20 + i * 90, 210, 56, 'rounded=1;')
    for i in range(4):
        d.e(f'w{i}', f'w{i+1}', style='exitX=1;exitY=0.5;entryX=0.5;entryY=0;')
    return d.xml()


def arsitektur():
    d = D()
    d.v('src', 'Sumber data publik', 0, 0, 240, 290, 'dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=13;')
    d.v('s1', box('Loghub-2.0 (Zenodo)', 'log Apache dan OpenSSH · CSV'), 20, 34, 200, 56, 'rounded=1;')
    d.v('s2', box('Zanbil (Kaggle)', 'log akses Nginx · teks'), 20, 120, 200, 56, 'rounded=1;')
    d.v('s3', box('GitHub Status API', 'incidents.json · JSON'), 20, 206, 200, 56, 'rounded=1;')
    d.v('gcs', box('Cloud Storage', '<i>bucket</i> data mentah'), 360, 34, 190, 56, 'rounded=1;')
    d.v('job', box('Cloud Run Job', 'pengambil API (Python)'), 360, 206, 190, 56, 'rounded=1;')
    d.v('sch', box('Cloud Scheduler', 'harian'), 360, 330, 190, 56, 'rounded=1;')
    d.v('bq', 'BigQuery', 660, -6, 520, 406, 'dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=13;')
    d.v('raw', box('raw', 'teks apa adanya'), 690, 29, 180, 66, 'shape=cylinder3;')
    d.v('stg', box('staging', 'parse, tipe data, rejected_row'), 690, 150, 180, 56, 'rounded=1;')
    d.v('mart', box('mart', 'fact_error_event + dimensi'), 690, 262, 180, 76, 'shape=cylinder3;')
    d.v('qa', box('audit', 'load_audit, rejected_row, quality_result'), 975, 136, 180, 84, 'shape=cylinder3;')
    d.v('lk', box('Looker Studio', 'dasbor log <i>error</i>'), 975, 500, 180, 56, 'rounded=1;')
    d.v('ce', '<i>Cloud Engineer</i>', 790, 498, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.e('s1', 'gcs', 'unduh', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    d.e('s2', 'gcs', 'unduh', 'exitX=1;exitY=0.5;entryX=0.25;entryY=1;')
    d.e('s3', 'job', 'HTTP GET', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    d.e('job', 'gcs', 'JSON', 'exitX=0.5;exitY=0;entryX=0.5;entryY=1;')
    d.e('sch', 'job', 'memicu', 'exitX=0.5;exitY=0;entryX=0.5;entryY=1;')
    d.e('gcs', 'raw', '<i>bq load</i>', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    d.e('raw', 'stg', 'Dataform', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    d.e('stg', 'mart', 'Dataform', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    d.e('stg', 'qa', '<i>assertions</i>', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    d.e('mart', 'lk', '', 'exitX=0.5;exitY=1;entryX=0.2;entryY=0;')
    d.e('qa', 'lk', '', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')
    d.e('ce', 'lk', 'memantau', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    return d.xml()


def usecase():
    d = D()
    d.v('sys', 'Sistem <i>Data Pipeline</i> dan Dasbor Log <i>Error</i>', 190, 0, 590, 570, 'verticalAlign=top;spacingTop=8;fontStyle=1;fontSize=13;')
    L = [('u1', 'Melihat tren <i>error</i> per sumber', 60), ('u3', 'Melihat rincian entri <i>error</i> (<i>drill&#8209;down</i>)', 160),
         ('u2', 'Memfilter sumber, waktu, <i>severity</i>, dan kategori', 260), ('u4', 'Melihat hasil pemeriksaan kualitas data (<i>staging</i> dan <i>mart</i>)', 360)]
    R = [('u5', 'Memuat data sumber ke BigQuery', 50), ('u6', 'Mengelola transformasi dan <i>assertions</i>', 140),
         ('u7', 'Memantau rekonsiliasi dan hasil eksekusi', 230), ('u8', 'Mengelola hak akses dan <i>hashing</i> data pribadi', 320),
         ('u9', 'Mengambil data GitHub Status', 410), ('u10', 'Menjalankan <i>workflow</i> Dataform', 490)]
    for id, t, y in L: d.v(id, t, 205, y, 270, 64, 'ellipse;fontSize=13;')
    for id, t, y in R: d.v(id, t, 495, y, 270, 64 if id not in ('u9', 'u10') else 56, 'ellipse;fontSize=13;')
    d.v('ce', '<i>Cloud Engineer</i>', 80, 210, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.v('ad', 'Administrator <i>Pipeline</i>', 890, 180, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.v('sc', 'Penjadwal<br><font style="font-size:12px">(Cloud Scheduler, jadwal Dataform)</font>', 890, 450, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    for id, _, _ in L: d.e('ce', id, '', 'endArrow=none;', straight=True)
    for id in ('u5', 'u6', 'u7', 'u8'): d.e('ad', id, '', 'endArrow=none;', straight=True)
    for id in ('u9', 'u10'): d.e('sc', id, '', 'endArrow=none;', straight=True)
    d.e('u3', 'u1', '«extend»', 'dashed=1;endArrow=open;exitX=0.5;exitY=0;entryX=0.5;entryY=1;', straight=True)
    return d.xml()


def erd():
    d = D()
    T = {
        'dim_source': (20, 20, ['<b>PK</b> source_key', 'source_name', 'format', 'origin', 'license']),
        'fact_error_event': (320, 20, ['<b>PK</b> event_id', '<b>FK</b> source_key', '<b>FK</b> date_key', '<b>FK</b> severity_key', '<b>FK</b> category_key',
                                       'event_ts_utc', 'component', 'severity_raw', 'error_code', 'message', 'client_hash', 'record_hash', 'loaded_at']),
        'dim_date': (640, 20, ['<b>PK</b> date_key', 'date', 'month', 'year']),
        'dim_severity': (640, 140, ['<b>PK</b> severity_key', 'severity_norm', 'severity_rank']),
        'dim_category': (640, 260, ['<b>PK</b> category_key', 'error_category', 'description']),
        'load_audit': (20, 380, ['<b>PK</b> run_id', '<b>FK</b> source_key', 'file_name', 'loaded_at', 'source_rows', 'raw_rows', 'loaded_rows', 'rejected_rows']),
        'quality_result': (320, 380, ['<b>PK</b> result_id', '<b>FK</b> run_id', 'layer', 'dimension', 'rule_name', 'checked_rows', 'violation_rows', 'status']),
    }
    W = 220
    geo = {}
    for name, (x, y, rows) in T.items():
        d.v('h_' + name, name, x, y, W, 26, 'fillColor=#E5E7EB;fontStyle=1;fontSize=13;')
        bh = len(rows) * 19 + 10
        d.v(name, '<br>'.join(rows), x, y + 26, W, bh, 'align=left;verticalAlign=top;spacingLeft=6;spacingTop=3;fontSize=12;')
        geo[name] = (x, y + 26, bh)

    def link(a, b, ya):
        ax, ay, ah = geo[a]; bx, by, bh = geo[b]
        if ax < bx:
            d.e(a, b, '1 : N', f'exitX=1;exitY={(ya - ay) / ah:.4f};entryX=0;entryY={(ya - by) / bh:.4f};endArrow=none;')
        else:
            d.e(a, b, '1 : N', f'exitX=0;exitY={(ya - ay) / ah:.4f};entryX=1;entryY={(ya - by) / bh:.4f};endArrow=none;')
    link('dim_source', 'fact_error_event', 100)
    link('dim_date', 'fact_error_event', 90)
    link('dim_severity', 'fact_error_event', 200)
    link('dim_category', 'fact_error_event', 300)
    d.e('dim_source', 'h_load_audit', '1 : N', 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;endArrow=none;')
    link('load_audit', 'quality_result', 470)
    return d.xml()


def mockup():
    d = D()
    g = 'fillColor=#F3F4F6;'
    d.v('fr', '', 0, 0, 900, 590, '')
    d.v('hd', '<b>Dasbor Log <i>Error</i> Multisumber</b>', 0, 0, 900, 44, 'fillColor=#E5E7EB;align=left;spacingLeft=12;fontSize=16;')
    for i, t in enumerate(['Sumber ▾', 'Rentang waktu ▾', 'Severity ▾', 'Kategori ▾']):
        d.v(f'f{i}', t, 16 + i * 140, 58, 128, 32, 'rounded=1;fontSize=13;')
    d.v('upd', '<i>Data dimuat: 01.00 UTC</i>', 600, 58, 284, 32, 'text;align=right;fontSize=12;strokeColor=none;')
    cards = [('Total entri <i>error</i>', '128.450'), ('HTTP 5xx', '3.912'), ('Insiden layanan', '27'), ('Baris gagal <i>assertion</i> (mart)', '0')]
    for i, (t, v) in enumerate(cards):
        d.v(f'c{i}', f'<font style="font-size:12px">{t}</font><br><b style="font-size:20px">{v}</b>', 16 + i * 220, 104, 206, 70, '')
    d.v('g1', '<i>Grafik deret waktu: jumlah entri error per sumber<br>(klik titik grafik untuk melihat rincian)</i>', 16, 188, 520, 170, g + 'fontSize=13;')
    d.v('g2', '<i>Grafik batang: distribusi kategori error</i>', 550, 188, 334, 170, g + 'fontSize=13;')
    d.v('q', '<b>Pemeriksaan kualitas data</b><br><font style="font-size:12px">baris bermasalah | staging | mart<br>Kelengkapan | 2.814 | 0<br>Validitas | 7.530 | 0<br>Keunikan | 1.672 | 0<br>Zona waktu UTC | 88.016 | 0</font>',
        16, 372, 330, 150, 'align=left;verticalAlign=top;spacingLeft=10;spacingTop=6;fontSize=13;')
    d.v('tb', '<b>Rincian entri error</b><br><font style="font-size:12px">waktu (UTC) | sumber | severity | kode | pesan<br>2019-01-22 00:26 | zanbil_nginx | ERROR | 502 | GET /image/…<br>2005-12-04 04:47 | loghub_apache | ERROR | E3 | mod_jk child workerEnv in error state …<br>12-10 06:55 (tahun asumsi) | loghub_openssh | WARN | E13 | Invalid user … from [hash]<br>2027-02-10 14:02 | github_status | ERROR | major | Incident with Actions …</font>',
        360, 372, 524, 150, 'align=left;verticalAlign=top;spacingLeft=10;spacingTop=6;fontSize=13;')
    d.v('ft', '<b>Rekonsiliasi baris</b> (sumber = dimuat + ditolak) · Apache 51.977 = 51.977 + 0 · OpenSSH 638.946 = 638.890 + 56 · Zanbil dan GitHub Status: cocok', 16, 538, 868, 36, g + 'align=left;spacingLeft=10;fontSize=12;')
    return d.xml()


ALL = {
    'thinking-framework': kerangka,
    'research-stages': tahapan,
    'manual-error-analysis-flowchart': flowchart,
    'waterfall-stages': waterfall,
    'system-architecture': arsitektur,
    'use-case-diagram': usecase,
    'data-mart-erd': erd,
    'dashboard-mockup': mockup,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fid, f in ALL.items():
        x = f()
        open(f'{OUT}/{fid}.xml', 'w', encoding='utf-8').write(x)
        p = f'{OUT}/{fid}.drawio'
        # The diagram page keeps the document label as its name.
        open(p, 'w', encoding='utf-8').write(f'<mxfile host="drawio-mcp"><diagram id="d1" name="{html.escape(figure_label("figures", fid))}">{x}</diagram></mxfile>')
        r = subprocess.run([sys.executable, RENDER, p, f'{OUT}/{fid}.png'], capture_output=True, text=True)
        print(fid, r.stdout.strip(), r.stderr.strip()[-200:])
