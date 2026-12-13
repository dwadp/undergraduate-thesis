import html, sys
S = 'whiteSpace=wrap;html=1;fontFamily=Times New Roman;fontSize=14;fillColor=#FFFFFF;strokeColor=#111827;fontColor=#111827;'
E = 'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#111827;fontFamily=Times New Roman;fontSize=12;'
EL = 'html=1;strokeColor=#111827;fontFamily=Times New Roman;fontSize=12;'  # straight


class D:
    def __init__(s): s.c = []; s.n = 0

    def v(s, id, val, x, y, w, h, style=''):
        s.c.append(f'<mxCell id="{id}" value="{html.escape(val)}" style="{style}{S}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def e(s, a, b, val='', style='', straight=False):
        s.n += 1
        base = EL if straight else E
        s.c.append(f'<mxCell id="e{s.n}" value="{html.escape(val)}" style="{style}{base}" edge="1" parent="1" source="{a}" target="{b}"><mxGeometry relative="1" as="geometry"/></mxCell>')

    def xml(s):
        return '<mxGraphModel adaptiveColors="auto"><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(s.c) + '</root></mxGraphModel>'


def tahapan():
    d = D()
    steps = [('1. Studi Literatur dan Analisis Dokumen', 'jurnal, dokumentasi resmi GCP, alat sejenis'),
             ('2. Analisis Kondisi Eksisting', 'observasi 3 skenario insiden pada konsol GCP'),
             ('3. Analisis Kebutuhan', 'kebutuhan fungsional/nonfungsional + kuesioner validasi'),
             ('4. Perancangan Sistem', 'arsitektur, use case, ERD data mart, mockup dasbor'),
             ('5. Implementasi', 'Online Boutique, log sink, Cloud Run Job, Dataform, Looker Studio'),
             ('6. Pengujian', 'black-box, uji kualitas data dan kinerja 14 hari, uji tugas + SUS + KLM'),
             ('7. Analisis Hasil dan Penyusunan Laporan', 'pengujian hipotesis H1–H3, kesimpulan')]
    d.v('s', 'Mulai', 150, 0, 120, 40, 'ellipse;')
    y = 70
    for i, (t, sub) in enumerate(steps):
        d.v(f'n{i}', f'<b>{t}</b><br><font style="font-size:12px">{sub}</font>', 40, y, 340, 56, 'rounded=1;')
        y += 86
    d.v('f', 'Selesai', 150, y, 120, 40, 'ellipse;')
    d.e('s', 'n0')
    for i in range(6): d.e(f'n{i}', f'n{i+1}')
    d.e('n6', 'f')
    return d.xml()


def waterfall():
    d = D()
    ph = [('Analisis Kebutuhan', 'studi literatur, observasi, kuesioner validasi'), ('Desain Sistem', 'arsitektur, use case, ERD, mockup'),
          ('Implementasi', 'pipeline ETL dan dasbor'), ('Pengujian', 'black-box, H1–H3, SUS, KLM'), ('Pemeliharaan', 'perbaikan dan dokumentasi')]
    for i, (t, sub) in enumerate(ph):
        d.v(f'w{i}', f'<b>{t}</b><br><font style="font-size:12px">{sub}</font>', 20 + i * 140, 20 + i * 90, 200, 56, 'rounded=1;')
    for i in range(4):
        d.e(f'w{i}', f'w{i+1}', style='exitX=1;exitY=0.5;entryX=0.5;entryY=0;')
    return d.xml()


def arsitektur():
    d = D()
    d.v('ob', 'Online Boutique (<i>project</i> GCP lingkungan uji)', 220, 0, 560, 110, 'dashed=1;verticalAlign=top;align=left;spacingLeft=6;fontStyle=1;fontSize=13;')
    d.v('k6', 'k6<br><font style="font-size:12px">pembangkit beban</font>', 20, 40, 150, 56, 'rounded=1;')
    d.v('cr', 'Cloud Run<br><font style="font-size:12px">frontend, currencyservice</font>', 240, 40, 160, 56, 'rounded=1;')
    d.v('gke', 'GKE<br><font style="font-size:12px">9 layanan mikro</font>', 420, 40, 160, 56, 'rounded=1;')
    d.v('sql', 'Cloud SQL<br><font style="font-size:12px">PostgreSQL (keranjang)</font>', 600, 40, 160, 56, 'rounded=1;')
    d.v('lg', 'Cloud Logging', 300, 170, 180, 46, 'rounded=1;')
    d.v('mon', 'Cloud Monitoring', 520, 170, 180, 46, 'rounded=1;')
    d.v('sink', '<i>Log sink</i>', 300, 270, 180, 46, 'rounded=1;')
    d.v('job', 'Cloud Run Job<br><font style="font-size:12px">ekstraktor metrik</font>', 520, 265, 180, 56, 'rounded=1;')
    d.v('sch', 'Cloud Scheduler<br><font style="font-size:12px">tiap 15 menit</font>', 760, 265, 150, 56, 'rounded=1;')
    d.v('bq', 'BigQuery (dataset <i>observability</i>)', 220, 360, 690, 210, 'dashed=1;verticalAlign=top;align=left;spacingLeft=6;fontStyle=1;fontSize=13;')
    d.v('rl', 'raw_logs', 330, 395, 120, 66, 'shape=cylinder3;fontSize=13;')
    d.v('rm', 'raw_metrics', 550, 395, 120, 66, 'shape=cylinder3;fontSize=13;')
    d.v('df', 'Dataform (SQLX)<br><font style="font-size:12px">staging → mart + <i>assertions</i>, tiap 15 menit</font>', 360, 495, 280, 56, 'rounded=1;')
    d.v('mart', '<i>Data mart</i><br><font style="font-size:12px">+ pipeline_run, assertion_result</font>', 700, 482, 190, 80, 'shape=cylinder3;fontSize=13;')
    d.v('lk', 'Looker Studio<br><font style="font-size:12px">dasbor observability</font>', 720, 620, 150, 56, 'rounded=1;')
    d.v('ce', '<i>Cloud Engineer</i>', 560, 616, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.e('k6', 'cr', 'HTTP')
    d.e('ob', 'lg', 'log', 'exitX=0.3036;exitY=1;entryX=0.5;entryY=0;')
    d.e('ob', 'mon', 'metrik', 'exitX=0.6964;exitY=1;entryX=0.5;entryY=0;')
    d.e('lg', 'sink')
    d.e('mon', 'job', 'Monitoring API')
    d.e('sch', 'job', 'memicu')
    d.e('sink', 'rl')
    d.e('job', 'rm')
    d.e('rl', 'df', '', 'exitX=0.5;exitY=1;entryX=0.1071;entryY=0;')
    d.e('rm', 'df', '', 'exitX=0.5;exitY=1;entryX=0.8929;entryY=0;')
    d.e('df', 'mart', '', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    d.e('mart', 'lk')
    d.e('ce', 'lk', 'memantau', 'exitX=1;exitY=0.5;entryX=0;entryY=0.5;')
    return d.xml()


def usecase():
    d = D()
    d.v('sys', 'Sistem <i>Data Pipeline</i> dan Dasbor <i>Observability</i>', 200, 0, 520, 560, 'verticalAlign=top;fontStyle=1;fontSize=13;')
    L = [('u1', 'Melihat ringkasan kesehatan layanan', 60), ('u3', 'Menelusuri log terkait (<i>drill-down</i>)', 160), ('u2', 'Memfilter layanan, waktu, dan <i>severity</i>', 260), ('u4', 'Melihat status kualitas data dan eksekusi <i>pipeline</i>', 360)]
    R = [('u5', 'Mengelola transformasi dan <i>assertions</i>', 60), ('u6', 'Mengatur jadwal ekstraksi dan transformasi', 140), ('u7', 'Memantau hasil eksekusi <i>pipeline</i>', 220), ('u8', 'Mengelola hak akses dan penyamaran data', 300),
         ('u9', 'Menjalankan ekstraksi metrik', 400), ('u10', 'Menjalankan <i>workflow</i> transformasi', 480)]
    for id, t, y in L: d.v(id, t, 220, y, 220, 60, 'ellipse;fontSize=13;')
    for id, t, y in R: d.v(id, t, 470, y, 230, 60 if id not in ('u9', 'u10') else 56, 'ellipse;fontSize=13;')
    d.v('ce', '<i>Cloud Engineer</i>', 80, 190, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.v('ad', 'Administrator <i>Pipeline</i>', 800, 150, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    d.v('sc', 'Penjadwal<br><font style="font-size:12px">(Cloud Scheduler, jadwal Dataform)</font>', 800, 440, 30, 60, 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
    for id, _, _ in L: d.e('ce', id, '', 'endArrow=none;', straight=True)
    for id in ('u5', 'u6', 'u7', 'u8'): d.e('ad', id, '', 'endArrow=none;', straight=True)
    for id in ('u9', 'u10'): d.e('sc', id, '', 'endArrow=none;', straight=True)
    d.e('u3', 'u1', '«extend»', 'dashed=1;endArrow=open;exitX=0.5;exitY=0;entryX=0.5;entryY=1;', straight=True)
    return d.xml()


def erd():
    d = D()
    T = {
        'dim_layanan': (20, 170, ['<b>PK</b> layanan_key', 'nama_layanan', 'platform', 'resource_type', 'region']),
        'fact_log': (320, 20, ['<b>PK</b> log_id', '<b>FK</b> waktu_key', '<b>FK</b> layanan_key', '<b>FK</b> severity_key', 'trace_id', 'http_status', 'latensi_ms', 'pesan_tersamar', 'ip_hash', 'dimuat_pada']),
        'fact_metrik': (320, 330, ['<b>PK</b> metrik_id', '<b>FK</b> waktu_key', '<b>FK</b> layanan_key', 'nama_metrik', 'nilai', 'satuan', 'dimuat_pada']),
        'dim_severity': (620, 20, ['<b>PK</b> severity_key', 'nama_severity', 'tingkat']),
        'dim_waktu': (620, 200, ['<b>PK</b> waktu_key', 'waktu_menit', 'tanggal', 'jam']),
        'pipeline_run': (20, 560, ['<b>PK</b> run_id', 'mulai', 'selesai', 'status', 'baris_diharapkan', 'baris_dimuat']),
        'assertion_result': (320, 560, ['<b>PK</b> assertion_id', '<b>FK</b> run_id', 'nama_assertion', 'nama_tabel', 'baris_gagal', 'status']),
    }
    W = 220
    geo = {}
    for name, (x, y, rows) in T.items():
        d.v('h_' + name, name, x, y, W, 26, 'fillColor=#E5E7EB;fontStyle=1;fontSize=13;')
        bh = len(rows) * 19 + 10
        d.v(name, '<br>'.join(rows), x, y + 26, W, bh, 'align=left;verticalAlign=top;spacingLeft=6;spacingTop=3;fontSize=12;')
        geo[name] = (x, y + 26, bh)

    def link(a, b, ya):  # horizontal link at absolute y between body of a (left) and b (right)
        ax, ay, ah = geo[a]; bx, by, bh = geo[b]
        if ax < bx:
            d.e(a, b, '1 : N', f'exitX=1;exitY={(ya - ay) / ah:.4f};entryX=0;entryY={(ya - by) / bh:.4f};endArrow=none;')
        else:
            d.e(a, b, '1 : N', f'exitX=0;exitY={(ya - ay) / ah:.4f};entryX=1;entryY={(ya - by) / bh:.4f};endArrow=none;')
    link('dim_layanan', 'fact_log', 230)
    link('dim_layanan', 'fact_metrik', 0) if False else None
    ax, ay, ah = geo['dim_layanan']; bx, by, bh = geo['fact_metrik']
    d.e('dim_layanan', 'fact_metrik', '1 : N', f'exitX=0.5;exitY=1;entryX=0;entryY={(420 - by) / bh:.4f};endArrow=none;')
    link('dim_severity', 'fact_log', 80)
    link('dim_waktu', 'fact_log', 245)
    ax, ay, ah = geo['dim_waktu']; bx, by, bh = geo['fact_metrik']
    d.e('dim_waktu', 'fact_metrik', '1 : N', f'exitX=0.5;exitY=1;entryX=1;entryY={(420 - by) / bh:.4f};endArrow=none;')
    link('pipeline_run', 'assertion_result', 640)
    return d.xml()


def mockup():
    d = D()
    g = 'fillColor=#F3F4F6;'
    d.v('fr', '', 0, 0, 900, 600, '')
    d.v('hd', '<b>Dasbor Observability — Online Boutique</b>', 0, 0, 900, 44, 'fillColor=#E5E7EB;align=left;spacingLeft=12;fontSize=16;')
    for i, t in enumerate(['Layanan ▾', 'Rentang waktu ▾', 'Severity ▾']):
        d.v(f'f{i}', t, 16 + i * 170, 58, 155, 32, 'rounded=1;fontSize=13;')
    d.v('upd', '<i>Diperbarui: 10.15 · data hingga 10.00</i>', 560, 58, 324, 32, 'text;align=right;fontSize=12;strokeColor=none;')
    cards = [('Tingkat <i>error</i>', '2,4%'), ('Latensi p95', '412 ms'), ('CPU rata-rata', '38%'), ('<i>Completeness</i> data', '99,7%')]
    for i, (t, v) in enumerate(cards):
        d.v(f'c{i}', f'<font style="font-size:12px">{t}</font><br><b style="font-size:20px">{v}</b>', 16 + i * 220, 104, 206, 70, '')
    d.v('g1', '<i>Grafik deret waktu: tingkat error dan latensi per layanan<br>(klik titik grafik untuk menelusuri log)</i>', 16, 188, 560, 180, g + 'fontSize=13;')
    d.v('g2', '<i>Grafik batang: utilisasi CPU dan memori per layanan</i>', 590, 188, 294, 180, g + 'fontSize=13;')
    d.v('tb', '<b>Log error terkait</b><br><font style="font-size:12px">waktu | layanan | severity | pesan (tersamar) | trace_id</font><br><font style="font-size:12px">10.03 | frontend | ERROR | upstream connect error … | 4bf9…</font><br><font style="font-size:12px">10.03 | checkoutservice | ERROR | rpc error: code = Unavailable … | 4bf9…</font>', 16, 382, 868, 150, 'align=left;verticalAlign=top;spacingLeft=10;spacingTop=6;fontSize=13;')
    d.v('ft', '<i>Status pipeline terakhir: sukses · assertions lulus 12/12 · 96 batch hari ini</i>', 16, 546, 868, 36, g + 'align=left;spacingLeft=10;fontSize=12;')
    return d.xml()


ALL = {'Gambar 3.1 Tahapan Penelitian (Bab III)': tahapan, 'Gambar 3.3 Tahapan Metode Waterfall (Bab III)': waterfall,
       'Gambar 3.4 Arsitektur Sistem (Bab III)': arsitektur, 'Gambar 3.5 Use Case Diagram (Bab III)': usecase,
       'Gambar 3.6 Entity Relationship Diagram Data Mart (Bab III)': erd, 'Gambar 3.7 Rancangan Antarmuka Dasbor (Bab III)': mockup}

if __name__ == '__main__':
    import os
    OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'archive-revision-0')
    os.makedirs(OUTDIR, exist_ok=True)
    for name, f in ALL.items():
        x = f()
        open(f'{OUTDIR}/{name}.xml', 'w', encoding='utf-8').write(x)
        open(f'{OUTDIR}/{name}.drawio', 'w', encoding='utf-8').write(f'<mxfile host="drawio-mcp"><diagram id="d1" name="{html.escape(name.split(" (")[0])}">{x}</diagram></mxfile>')
