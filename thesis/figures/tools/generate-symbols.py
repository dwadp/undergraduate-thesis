"""Generates the notation symbol images for the Chapter II symbol tables, in the same black-and-white Times New Roman style as the figures."""
import html, os, subprocess
import sys
from pathlib import Path
# Makes drawio_base and the shared paths module importable.
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'builder'))
from drawio_base import D, S
from paths import SYMBOLS, figure_label

OUT = str(SYMBOLS)
RENDER = str(Path(__file__).resolve().parent / 'drawio2png.py')


class DS(D):
    def p(s, id, x, y):  # titik tak terlihat sebagai ujung garis
        s.c.append(f'<mxCell id="{id}" value="" style="{S}strokeColor=none;fillColor=none;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="2" height="2" as="geometry"/></mxCell>')


def one(style, w=120, h=60, val=''):
    def f():
        d = DS(); d.v('a', val, 0, 0, w, h, style); return d.xml()
    return f


def line(style='', val='', L=120):
    def f():
        d = DS(); d.p('a', 0, 20); d.p('b', L, 20); d.e('a', 'b', val, style, straight=True); return d.xml()
    return f


def entitas():
    d = DS()
    d.v('h', 'nama_tabel', 0, 0, 130, 26, 'fillColor=#E5E7EB;fontStyle=1;fontSize=14;')
    d.v('b', '<b>PK</b> id<br>atribut', 0, 26, 130, 48, 'align=left;verticalAlign=top;spacingLeft=6;spacingTop=3;fontSize=14;')
    return d.xml()


def baris(t):
    return one('align=left;spacingLeft=6;fontSize=14;', 140, 26, t)


def grup():
    d = DS(); d.v('g', 'Kelompok', 0, 0, 130, 70, 'dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontSize=13;'); return d.xml()


def batas():
    d = DS(); d.v('g', 'Nama sistem', 0, 0, 130, 80, 'verticalAlign=top;spacingTop=8;fontStyle=1;fontSize=13;'); return d.xml()


P = 'shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;'
ACT = 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;'
ALL = {
    'flowchart-terminal': one('ellipse;', 120, 50),
    'flowchart-input-output': one(P, 130, 50),
    'flowchart-process': one('rounded=0;', 120, 50),
    'flowchart-decision': one('rhombus;', 110, 70),
    'flowchart-document': one('shape=document;boundedLbl=1;', 120, 60),
    'flowchart-flow-line': line(),
    'architecture-component': one('rounded=1;', 130, 50),
    'architecture-data-store': one('shape=cylinder3;', 90, 66),
    'architecture-service-group': grup,
    'architecture-user': one(ACT, 30, 60, 'Pengguna'),
    'architecture-data-flow': line(val='label'),
    'use-case-actor': one(ACT, 30, 60, 'Aktor'),
    'use-case-use-case': one('ellipse;', 130, 56, 'Nama <i>use case</i>'),
    'use-case-association': line('endArrow=none;'),
    'use-case-extend': line('dashed=1;endArrow=open;', '«extend»', 130),
    'use-case-system-boundary': batas,
    'erd-entity': entitas,
    'erd-primary-key': baris('<b>PK</b> nama_kunci'),
    'erd-foreign-key': baris('<b>FK</b> nama_kunci'),
    'erd-attribute': baris('nama_atribut'),
    'erd-one-to-many': line('endArrow=none;', '1 : N', 120),
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fid, f in ALL.items():
        x = f()
        p = f'{OUT}/{fid}.drawio'
        # The diagram page keeps the document label as its name.
        open(p, 'w', encoding='utf-8').write(f'<mxfile host="drawio-mcp"><diagram id="d1" name="{html.escape(figure_label("symbols", fid))}">{x}</diagram></mxfile>')
        r = subprocess.run([sys.executable, RENDER, p, f'{OUT}/{fid}.png'], capture_output=True, text=True)
        print(fid, r.stdout.strip(), r.stderr.strip()[-300:])
