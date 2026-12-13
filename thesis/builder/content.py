"""Renders a chapter written in the thesis Markdown dialect into a .docx.

Usage:
    python builder/content.py content/proposal/chapter-3.md <start page>

The dialect is documented in thesis/content/README.md. Each block maps to one
element function in wx.py, so the output matches the campus template exactly.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yaml  # noqa: E402

import wx  # noqa: E402
from paths import BUILD, FIGURE_MANIFEST, FIGURES, REFS, SYMBOLS, THESIS, document_name, figure_label  # noqa: E402

CITEKEYS = {v['citekey']: int(k) for k, v in json.loads(REFS.read_text(encoding='utf-8')).items()}
CITE = re.compile(r'\[(@[^\]]+)\]')
ATTRS = re.compile(r'(\w+)=("[^"]*"|\S+)')


class ContentError(Exception):
    """Raised for malformed content, with the file and line number."""


def cite(text, where):
    """Turns [@key] and [@a; @b] into the builder's citation markers."""
    def repl(m):
        keys = [k.strip().lstrip('@') for k in m.group(1).split(';')]
        missing = [k for k in keys if k not in CITEKEYS]
        if missing:
            raise ContentError(f'{where}: unknown citekey {", ".join(missing)} (see refs/refs.json)')
        return '⟦C:' + ','.join(str(CITEKEYS[k]) for k in keys) + '⟧'
    return CITE.sub(repl, text)


def attrs(text):
    """Parses `key=value key="quoted value"` attribute lists."""
    return {k: v.strip('"') for k, v in ATTRS.findall(text or '')}


def half_points(size_pt):
    """Converts a font size in points to Word half-points."""
    return int(round(float(size_pt) * 2))


def symbol(fid):
    """Returns the table-cell image tuple for a Chapter II symbol ID from figures/manifest.yaml."""
    from PIL import Image
    if fid not in FIGURE_MANIFEST['symbols']:
        raise ContentError(f'unknown symbol {fid} (see figures/manifest.yaml)')
    path = SYMBOLS / f'{fid}.png'
    if not path.exists():
        raise ContentError(f'symbol image not found: {path.name}')
    return ('IMG', str(path), round(Image.open(path).size[0] * 0.007, 2), figure_label('symbols', fid))


def table_cell(value, where):
    """Converts one YAML or Markdown cell into the form wx.TABLE expects."""
    if isinstance(value, dict) and 'symbol' in value:
        return symbol(value['symbol'])
    if isinstance(value, list):
        return [cite(str(v), where) for v in value]
    return cite('' if value is None else str(value), where)


def table_from_yaml(path, where):
    """Reads a table file and returns (caption, wx.TABLE keyword arguments)."""
    data = yaml.safe_load(path.read_text(encoding='utf-8'))
    cols = data['columns']
    header = [c['name'] for c in cols]
    rows = []
    for r in data['rows']:
        if 'section' in r and len(r) == 1:
            rows.append({'section': cite(r['section'], where)})
        else:
            unknown = set(r) - set(header)
            if unknown:
                raise ContentError(f'{path.name}: unknown column {", ".join(sorted(unknown))}')
            rows.append([table_cell(r.get(h), where) for h in header])
    kw = dict(widths=[c['width'] for c in cols], header=header, rows=rows,
              sz=half_points(data.get('font_size', 9)),
              center_cols=tuple(i for i, c in enumerate(cols) if c.get('center')),
              gap=data.get('blank_line_after', True))
    return data.get('caption'), kw


def split_pipe_row(line):
    """Splits a Markdown pipe-table row, honouring escaped pipes."""
    cells = re.split(r'(?<!\\)\|', line.strip())[1:-1]
    return [c.strip().replace('\\|', '|') for c in cells]


def table_from_markdown(lines, opts, where):
    """Reads an inline pipe table and returns (caption, wx.TABLE keyword arguments)."""
    caption = None
    if lines and not lines[0].startswith('|'):
        caption = lines[0]
        lines = [x for x in lines[1:] if x.strip()]
    header = split_pipe_row(lines[0])
    rows = [[cite(c, where) for c in split_pipe_row(x)] for x in lines[2:]]
    widths = [int(w) for w in opts['widths'].split(',')]
    center = tuple(int(i) for i in opts['center'].split(',')) if opts.get('center') else ()
    kw = dict(widths=widths, header=header, rows=rows, sz=half_points(opts.get('font_size', 9)),
              center_cols=center, gap=opts.get('blank_line_after', 'true') != 'false')
    return caption, kw


def blocks(text):
    """Splits the body into blocks; fenced ::: blocks may contain blank lines."""
    out, cur, fence = [], [], False
    for no, line in enumerate(text.split('\n'), 1):
        if fence:
            cur.append((no, line))
            if line.strip() == ':::':
                out.append(cur)
                cur, fence = [], False
            continue
        if line.startswith(':::') and line.strip() != ':::':
            if cur:
                out.append(cur)
            cur, fence = [(no, line)], True
        elif not line.strip():
            if cur:
                out.append(cur)
            cur = []
        else:
            cur.append((no, line))
    if fence:
        raise ContentError(f'line {cur[0][0]}: unclosed ::: block')
    if cur:
        out.append(cur)
    return out


def parse(path):
    """Parses a chapter file into (metadata, list of (function name, kwargs))."""
    raw = path.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---\n', raw, re.S)
    if not m:
        raise ContentError(f'{path}: missing front matter')
    meta = yaml.safe_load(m.group(1))
    body_start = raw[:m.end()].count('\n')
    calls = [('BAB', dict(n=meta['chapter'], title=meta['title']))]
    for blk in blocks(raw[m.end():]):
        no = blk[0][0] + body_start
        where = f'{path.name}:{no}'
        lines = [x for _, x in blk]
        first = lines[0]
        try:
            calls.extend(parse_block(first, lines, where, path))
        except ContentError:
            raise
        except Exception as e:  # report the location of unexpected parse errors
            raise ContentError(f'{where}: {e}') from e
    return meta, calls


def parse_block(first, lines, where, path):
    """Parses one block into element calls."""
    if first.startswith('#### '):
        label, title = first[5:].split(' ', 1)
        return [('SUB', dict(label=label, title=cite(title, where)))]
    if first.startswith('### '):
        num, title = first[4:].split(' ', 1)
        return [('H3', dict(num=num, title=cite(title, where)))]
    if first.startswith('## '):
        num, title = first[3:].split(' ', 1)
        return [('H2', dict(num=num, title=cite(title, where)))]
    if first == '{{gap}}':
        return [('GAP', {})]
    if first.startswith('- [') or first.startswith('  - ['):
        out = []
        for ln in lines:
            mm = re.match(r'( *)- \[([^\]]+)\](\{keep\})? (.*)$', ln)
            if not mm:
                raise ContentError(f'{where}: list item must look like "- [label] text"')
            level = 2 if len(mm.group(1)) >= 2 else 1
            out.append(('LI', dict(label=mm.group(2), s=cite(mm.group(4), where), level=level, keep=bool(mm.group(3)))))
        return out
    if first.startswith('!['):
        mm = re.match(r'!\[(.*)\]\(<?([^<>()]+?)>?\)\{width=([\d.]+)\}$', first)
        if not mm:
            raise ContentError(f'{where}: figure must look like ![caption](figure-id.png){{width=13}}')
        cap, file, width = mm.group(1), mm.group(2), float(mm.group(3))
        img = FIGURES / file
        if not img.exists():
            raise ContentError(f'{where}: figure file not found: {file}')
        width = int(width) if width.is_integer() else width
        return [('IMG', dict(path=str(img), width_cm=width, name=cite(cap, where))), ('CAP_F', dict(s=cite(cap, where)))]
    if first.startswith(':::'):
        head = first[3:].strip()
        kind, _, rest = head.partition(' ')
        opts = attrs(rest.strip().strip('{}'))
        inner = lines[1:-1]
        if kind == 'table':
            if 'src' in opts:
                caption, kw = table_from_yaml(THESIS / opts['src'], where)
                body = [x for x in inner if x.strip()]
                if body:
                    caption = ' '.join(body)
            else:
                caption, kw = table_from_markdown([x for x in inner if x.strip() or False], opts, where)
            out = [('CAP_T', dict(s=cite(caption, where)))] if caption else []
            return out + [('TABLE', kw)]
        if kind == 'screenshot':
            data = yaml.safe_load('\n'.join(inner))
            return [('GAP', {}),
                    ('BOX', dict(paras=[('', 'center'), (f'«Tempel tangkapan layar: {data["shows"]}»', 'center'), ('', 'center')], width=8503, sz=20)),
                    ('CAP_F', dict(s=cite(data['caption'], where)))]
        if kind == 'box':
            paras = []
            for ln in inner:
                mm = re.match(r'\[(left|center|right|both)\] ?(.*)$', ln)
                if not mm:
                    raise ContentError(f'{where}: box lines must start with [left], [center], [right], or [both]')
                paras.append((cite(mm.group(2), where), mm.group(1)))
            return [('BOX', dict(paras=paras, width=int(opts.get('width', 8503)), sz=half_points(opts.get('font_size', 10))))]
        if kind == 'note':
            return [('NOTE', dict(s=cite(' '.join(inner), where)))]
        if kind == 'figure-caption':
            return [('CAP_F', dict(s=cite(' '.join(inner), where)))]
        if kind == 'table-caption':
            return [('CAP_T', dict(s=cite(' '.join(inner), where)))]
        if kind == 'equation':
            return [('EQ', dict(markup=cite(' '.join(inner), where), num=opts['number']))]
        raise ContentError(f'{where}: unknown block ::: {kind}')
    # Paragraph: lines are joined with single spaces; an optional last line holds attributes.
    keep = False
    if re.fullmatch(r'\{keep\}', lines[-1].strip()):
        keep = True
        lines = lines[:-1]
    return [('P', dict(s=cite(' '.join(x.strip() for x in lines), where), keep=keep))]


def elements(path):
    """Parses a chapter file and returns (metadata, list of WordprocessingML elements)."""
    meta, calls = parse(path)
    return meta, [getattr(wx, fn)(**kw) for fn, kw in calls]


def render(path, start):
    """Builds the .docx for one chapter file and returns wx.write_docx's result."""
    meta, body = elements(path)
    group = meta['document']
    out = BUILD / group
    out.mkdir(parents=True, exist_ok=True)
    return wx.write_docx(str(out / document_name(group, meta['chapter'])), body, start, images=wx.IMGS)


if __name__ == '__main__':
    try:
        print(render(Path(sys.argv[1]).resolve(), int(sys.argv[2])))
    except ContentError as e:
        sys.exit(f'content error: {e}')
