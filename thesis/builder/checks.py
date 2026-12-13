"""Checks table and figure numbering and cross-references across all chapter files.

Usage:
    python builder/checks.py          # prints problems; exit code 1 when there are any

Rules:
- Captions start with "Tabel <chapter>.<n>" or "Gambar <chapter>.<n>", and the chapter
  number matches the chapter the caption is in.
- Within a chapter, tables and figures are numbered 1, 2, 3, ... without gaps or repeats.
- Every "Tabel x.y" or "Gambar x.y" mentioned in the text refers to a caption that exists
  in some chapter of any document group.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import parse  # noqa: E402
from paths import CONFIG, THESIS  # noqa: E402

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6}
CAPTION = re.compile(r'^(Tabel|Gambar) (\d+)\.(\d+)\b')
MENTION = re.compile(r'\b(Tabel|Gambar) (\d+)\.(\d+)\b')


def texts(calls):
    """Yields (function, text) for every piece of visible text in a chapter."""
    for fn, kw in calls:
        if fn in ('P', 'NOTE', 'LI', 'CAP_T', 'CAP_F'):
            yield fn, kw.get('s', '')
        elif fn in ('H2', 'H3', 'SUB'):
            yield fn, kw.get('title', '')
        elif fn == 'TABLE':
            for row in kw['rows']:
                cells = [row['section']] if isinstance(row, dict) else row
                for c in cells:
                    if isinstance(c, str):
                        yield fn, c
                    elif isinstance(c, list):
                        yield from ((fn, x) for x in c)
        elif fn == 'BOX':
            yield from ((fn, t) for t, _ in kw['paras'])


def collect():
    """Returns (captions, mentions) for every chapter file in config.yaml."""
    captions, mentions = [], []
    for group, spec in CONFIG['documents'].items():
        for ch in spec['chapters']:
            path = THESIS / ch['source']
            _, calls = parse(path)
            num = ROMAN[ch['id']]
            for fn, text in texts(calls):
                plain = text.replace('*', '')
                if fn in ('CAP_T', 'CAP_F'):
                    m = CAPTION.match(plain)
                    kind = 'Tabel' if fn == 'CAP_T' else 'Gambar'
                    captions.append((path.name, group, num, kind, m, plain))
                else:
                    for m in MENTION.finditer(plain):
                        mentions.append((path.name, m.group(0), (m.group(1), int(m.group(2)), int(m.group(3)))))
    return captions, mentions


def problems():
    """Returns a list of human-readable numbering and reference problems."""
    out = []
    captions, mentions = collect()
    seen = {}
    for name, group, num, kind, m, plain in captions:
        if not m or m.group(1) != kind:
            out.append(f'{name}: caption does not start with "{kind} {num}.<n>": {plain[:60]}')
            continue
        chap, n = int(m.group(2)), int(m.group(3))
        if chap != num:
            out.append(f'{name}: "{m.group(0)}" is in chapter {num}')
        seen.setdefault((group, kind, chap), []).append(n)
    for (group, kind, chap), nums in sorted(seen.items()):
        if nums != list(range(1, len(nums) + 1)):
            out.append(f'{group} chapter {chap}: {kind} numbers are {nums}, expected 1..{len(nums)}')
    existing = {(k, c, n) for (g, k, c), nums in seen.items() for n in nums}
    for name, label, key in mentions:
        if key not in existing:
            out.append(f'{name}: "{label}" is mentioned but no such caption exists')
    return out


if __name__ == '__main__':
    found = problems()
    for p in found:
        print('numbering:', p)
    if not found:
        print('numbering: all table and figure numbers and references are consistent')
    sys.exit(1 if found else 0)
