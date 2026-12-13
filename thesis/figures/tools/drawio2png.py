"""Render a draw.io file (basic shapes, containers drawn as cells, orthogonal or
straight edges) to PNG via a local HTML page and a Chrome screenshot.
Supported: rect (rounded), ellipse, rhombus, parallelogram, document, cylinder3,
umlActor, text cells; vertex dashed/fill/fontStyle/align/verticalAlign;
edges orthogonal (L-shaped) or straight, dashed, endArrow none/open/block/classic,
exitX/Y + entryX/Y, middle labels. Coordinates are absolute (parent="1")."""
import sys, math, html, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright

src, out = sys.argv[1], sys.argv[2]
model = ET.parse(src).getroot().find('.//mxGraphModel')


def st(s):
    d = {}
    for p in (s or '').split(';'):
        if '=' in p:
            k, v = p.split('=', 1); d[k] = v
        elif p:
            d[p] = True
    return d


V, E, order = {}, [], []
for c in model.iter('mxCell'):
    g = c.find('mxGeometry'); s = st(c.get('style'))
    if c.get('vertex') == '1':
        V[c.get('id')] = dict(x=float(g.get('x', 0)), y=float(g.get('y', 0)), w=float(g.get('width')), h=float(g.get('height')), s=s, v=c.get('value', ''))
        order.append(('v', c.get('id')))
    elif c.get('edge') == '1':
        E.append(dict(src=c.get('source'), tgt=c.get('target'), s=s, v=c.get('value', '')))
PAD = 16
def ext(v):
    if v['s'].get('shape') == 'umlActor':
        return v['x'] - 60, v['y'], v['x'] + v['w'] + 60, v['y'] + v['h'] + 38
    return v['x'], v['y'], v['x'] + v['w'], v['y'] + v['h']
X = [ext(v) for v in V.values()]
minx = min(e[0] for e in X) - PAD; miny = min(e[1] for e in X) - PAD
W = max(e[2] for e in X) + PAD - minx
H = max(e[3] for e in X) + PAD - miny
for v in V.values():
    v['x'] -= minx; v['y'] -= miny
SVG, LBL = [], []
FONT = "'Times New Roman','Liberation Serif',serif"


def label(x, y, w, h, val, s, pad=4):
    if not val:
        return
    fs = s.get('fontSize', '12'); fst = int(s.get('fontStyle', '0'))
    al = s.get('align', 'center'); va = s.get('verticalAlign', 'middle')
    jc = {'left': 'flex-start', 'right': 'flex-end'}.get(al, 'center')
    ai = {'top': 'flex-start', 'bottom': 'flex-end'}.get(va, 'center')
    sl = float(s.get('spacingLeft', 0)); stp = float(s.get('spacingTop', 0))
    css = (f"position:absolute;left:{x + pad + sl}px;top:{y + 2 + stp}px;width:{max(w - 2 * pad - sl, 1)}px;height:{max(h - 4 - stp, 1)}px;"
           f"display:flex;align-items:{ai};justify-content:{jc};text-align:{al};font-family:{FONT};font-size:{fs}px;"
           f"color:{s.get('fontColor', '#111827')};line-height:1.18;{'font-weight:bold;' if fst & 1 else ''}{'font-style:italic;' if fst & 2 else ''}")
    LBL.append(f'<div style="{css}"><div>{val}</div></div>')


for kind, k in order:
    v = V[k]; s = v['s']; x, y, w, h = v['x'], v['y'], v['w'], v['h']
    sc = s.get('strokeColor', '#111827'); fc = s.get('fillColor', '#FFFFFF')
    if sc == 'none': sc = 'none'
    if fc == 'none': fc = 'none'
    dash = ' stroke-dasharray="6 4"' if s.get('dashed') == '1' else ''
    a = f'fill="{fc}" stroke="{sc}" stroke-width="{s.get("strokeWidth", "1.3")}"{dash}'
    sh = s.get('shape')
    if 'text' in s:
        pass
    elif 'ellipse' in s:
        SVG.append(f'<ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w / 2}" ry="{h / 2}" {a}/>')
    elif 'rhombus' in s:
        SVG.append(f'<polygon points="{x + w / 2},{y} {x + w},{y + h / 2} {x + w / 2},{y + h} {x},{y + h / 2}" {a}/>')
    elif sh == 'parallelogram':
        o = 20; SVG.append(f'<polygon points="{x + o},{y} {x + w},{y} {x + w - o},{y + h} {x},{y + h}" {a}/>')
    elif sh == 'document':
        dd = h * 0.15
        SVG.append(f'<path d="M{x},{y} H{x + w} V{y + h - dd} Q{x + w * 0.75},{y + h - 2.5 * dd} {x + w / 2},{y + h - dd} T{x},{y + h - dd} Z" {a}/>')
    elif sh == 'cylinder3':
        e = min(12, h * 0.18)
        SVG.append(f'<path d="M{x},{y + e} A{w / 2},{e} 0 0 1 {x + w},{y + e} V{y + h - e} A{w / 2},{e} 0 0 1 {x},{y + h - e} Z" {a}/>')
        SVG.append(f'<path d="M{x},{y + e} A{w / 2},{e} 0 0 0 {x + w},{y + e}" fill="none" stroke="{sc}" stroke-width="1.3"/>')
    elif sh == 'umlActor':
        cx = x + w / 2; r = h * 0.12
        SVG.append(f'<circle cx="{cx}" cy="{y + r}" r="{r}" {a}/>')
        SVG.append(f'<path d="M{cx},{y + 2 * r} V{y + h * 0.62} M{x},{y + h * 0.36} H{x + w} M{cx},{y + h * 0.62} L{x},{y + h} M{cx},{y + h * 0.62} L{x + w},{y + h}" fill="none" stroke="{sc}" stroke-width="1.3"/>')
    else:
        rx = 8 if s.get('rounded') == '1' else 0
        SVG.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {a}/>')
    if sh == 'umlActor':
        label(x - 60, y + h + 2, w + 120, 36, v['v'], {**s, 'verticalAlign': 'top'}, pad=0)
    elif sh == 'parallelogram':
        label(x + 20, y, w - 40, h, v['v'], s)
    elif 'rhombus' in s:
        label(x + w * 0.18, y, w * 0.64, h, v['v'], s)
    elif sh == 'document':
        label(x, y, w, h * 0.85, v['v'], s)
    elif sh == 'cylinder3':
        label(x, y + 10, w, h - 10, v['v'], s)
    elif 'ellipse' in s:
        label(x + w * 0.1, y, w * 0.8, h, v['v'], s)
    else:
        label(x, y, w, h, v['v'], s)


def cxy(v): return v['x'] + v['w'] / 2, v['y'] + v['h'] / 2


def side(v, nm): return {'top': (v['x'] + v['w'] / 2, v['y']), 'bottom': (v['x'] + v['w'] / 2, v['y'] + v['h']), 'left': (v['x'], v['y'] + v['h'] / 2), 'right': (v['x'] + v['w'], v['y'] + v['h'] / 2)}[nm]


def rel(v, fx, fy): return (v['x'] + fx * v['w'], v['y'] + fy * v['h'])


def clip(v, tx, ty):
    """point on v's boundary toward (tx,ty)"""
    cx, cy = cxy(v); dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0: return cx, cy
    s = v['s']
    if 'ellipse' in s:
        a, b = v['w'] / 2, v['h'] / 2
        t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
    else:
        hw, hh = v['w'] / 2, v['h'] / 2
        if s.get('shape') == 'umlActor': hh += 18
        t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    return cx + dx * t, cy + dy * t


MK = {}


def marker(kind):
    if kind in MK: return MK[kind]
    mid = f'm{len(MK)}'
    if kind in ('open',):
        d = f'<marker id="{mid}" markerWidth="12" markerHeight="10" refX="11" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L11,5 L0,10" fill="none" stroke="#111827" stroke-width="1.3"/></marker>'
    else:
        d = f'<marker id="{mid}" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,4 L0,8 Z" fill="#111827"/></marker>'
    MK[kind] = (mid, d); return MK[kind]


for e in E:
    a, b = V[e['src']], V[e['tgt']]; s = e['s']
    if 'edgeStyle' not in s:
        if 'exitX' in s: p1 = rel(a, float(s['exitX']), float(s['exitY']))
        else: p1 = clip(a, *cxy(b))
        if 'entryX' in s: p2 = rel(b, float(s['entryX']), float(s['entryY']))
        else: p2 = clip(b, *cxy(a))
        pts = [p1, p2]
    else:
        dx, dy = cxy(b)[0] - cxy(a)[0], cxy(b)[1] - cxy(a)[1]
        p1 = rel(a, float(s['exitX']), float(s['exitY'])) if 'exitX' in s else side(a, ('bottom' if dy > 0 else 'top') if abs(dy) >= abs(dx) else ('right' if dx > 0 else 'left'))
        p2 = rel(b, float(s['entryX']), float(s['entryY'])) if 'entryX' in s else side(b, ('top' if dy > 0 else 'bottom') if abs(dy) >= abs(dx) else ('left' if dx > 0 else 'right'))
        def odir(fx, fy, default):
            if fx is None: return default
            if fx in (0.0, 1.0) and fy not in (0.0, 1.0): return 'h'
            if fy in (0.0, 1.0) and fx not in (0.0, 1.0): return 'v'
            return default
        dflt = 'v' if abs(dy) >= abs(dx) else 'h'
        de = odir(float(s['exitX']) if 'exitX' in s else None, float(s['exitY']) if 'exitY' in s else None, dflt)
        dn = odir(float(s['entryX']) if 'entryX' in s else None, float(s['entryY']) if 'entryY' in s else None, dflt)
        if abs(p1[0] - p2[0]) < 1 or abs(p1[1] - p2[1]) < 1: pts = [p1, p2]
        elif de == 'h' and dn == 'h':
            mx = (p1[0] + p2[0]) / 2; pts = [p1, (mx, p1[1]), (mx, p2[1]), p2]
        elif de == 'v' and dn == 'v':
            my = (p1[1] + p2[1]) / 2; pts = [p1, (p1[0], my), (p2[0], my), p2]
        elif de == 'v': pts = [p1, (p1[0], p2[1]), p2]
        else: pts = [p1, (p2[0], p1[1]), p2]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    ea = s.get('endArrow', 'classic'); sa = s.get('startArrow', 'none')
    me = '' if ea == 'none' else f' marker-end="url(#{marker(ea)[0]})"'
    dash = ' stroke-dasharray="6 4"' if s.get('dashed') == '1' else ''
    SVG.append(f'<path d="{d}" fill="none" stroke="{s.get("strokeColor", "#111827")}" stroke-width="1.3"{dash}{me}/>')
    if e['v']:
        seg = max(range(len(pts) - 1), key=lambda i: abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]))
        (x1, y1), (x2, y2) = pts[seg], pts[seg + 1]
        lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
        fs = s.get('fontSize', '12'); fst = int(s.get('fontStyle', '0'))
        LBL.append(f'<div style="position:absolute;left:{lx - 90}px;top:{ly - int(fs) * 0.7}px;width:180px;text-align:center;font-family:{FONT};font-size:{fs}px;{"font-style:italic;" if fst & 2 else ""}"><span style="background:#fff;padding:1px 6px">{e["v"]}</span></div>')
defs = ''.join(m[1] for m in MK.values())
page = (f'<html><body style="margin:0;background:#fff"><div id="c" style="position:relative;width:{W}px;height:{H}px;background:#fff">'
        f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0"><defs>{defs}</defs>{"".join(SVG)}</svg>{"".join(LBL)}</div></body></html>')
import os, tempfile
_fd, _html = tempfile.mkstemp(suffix='.html')
os.close(_fd)
open(_html, 'w', encoding='utf-8').write(page)
with sync_playwright() as pw:
    # CHROME_PATH selects a local Chrome; otherwise Playwright's bundled Chromium is used.
    _chrome = os.environ.get('CHROME_PATH')
    br = pw.chromium.launch(executable_path=_chrome) if _chrome else pw.chromium.launch()
    pg = br.new_page(device_scale_factor=3, viewport={'width': int(W) + 10, 'height': int(H) + 10})
    pg.goto('file://' + _html); pg.locator('#c').screenshot(path=out); br.close()
os.remove(_html)
print('ok', W, H)
