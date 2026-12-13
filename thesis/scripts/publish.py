"""Publishes built documents (and optionally figures) to the Kuliah folder.

Usage:
    python scripts/publish.py proposal --reason "ringkas perubahan"
    python scripts/publish.py thesis --reason "ringkas perubahan"
    python scripts/publish.py proposal --reason "..." --figures
    python scripts/publish.py proposal --reason "..." --dry-run
    python scripts/publish.py proposal --reason "..." --front-matter   # also the front matter file
    python scripts/publish.py proposal --reason "..." --combined       # also the combined document

Files already in the target folder are never overwritten or deleted. They are
moved first into "_lama (<reason> <YYYY-MM-DD>)/" inside the same document folder,
keeping their subfolder (Dokumen/, Diagram/, ...).
"""
import argparse
import datetime
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'builder'))
from paths import BUILD, CONFIG, FIGURE_MANIFEST, FIGURES, KULIAH, SYMBOLS, published_figure_name  # noqa: E402


def plan(group, with_figures, with_front=False, with_combined=False):
    """Returns (source, destination subfolder, destination file name) tuples to publish.

    Figures and symbols are renamed from their workspace IDs to the published
    names defined in figures/manifest.yaml.
    """
    items = [(p, 'Dokumen', p.name) for p in sorted((BUILD / group).glob('*.docx')) + sorted((BUILD / group).glob('*.pdf'))]
    for flag, sub in ((with_front, 'front-matter'), (with_combined, 'combined')):
        if flag:
            extra = sorted((BUILD / group / sub).glob('*.docx')) + sorted((BUILD / group / sub).glob('*.pdf'))
            if not extra:
                sys.exit(f'Nothing in build/{group}/{sub}. Run scripts/build.py --{sub} first.')
            items += [(p, 'Dokumen', p.name) for p in extra]
    if with_figures:
        for kind, folder, sub in (('figures', FIGURES, 'Diagram'), ('symbols', SYMBOLS, 'Diagram/Simbol Bab II')):
            for fid in FIGURE_MANIFEST[kind]:
                for ext in ('.drawio', '.png'):
                    src = folder / f'{fid}{ext}'
                    if not src.exists():
                        sys.exit(f'Missing figure file: {src}')
                    items.append((src, sub, published_figure_name(kind, fid) + ext))
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('group', choices=sorted(CONFIG['documents']))
    ap.add_argument('--reason', required=True, help='short Indonesian label for the _lama folder')
    ap.add_argument('--figures', action='store_true', help='also publish figures and symbols')
    ap.add_argument('--front-matter', action='store_true', help='also publish the front matter file')
    ap.add_argument('--combined', action='store_true', help='also publish the combined document')
    ap.add_argument('--dry-run', action='store_true')
    opt = ap.parse_args()

    target = KULIAH / CONFIG['documents'][opt.group]['publish_dir']
    if not target.is_dir():
        sys.exit(f'Target folder not found: {target}')
    items = plan(opt.group, opt.figures, opt.front_matter, opt.combined)
    if not items:
        sys.exit('Nothing to publish. Run scripts/build.py first.')

    archive = target / f'_lama ({opt.reason} {datetime.date.today().isoformat()})'
    for src, sub, name in items:
        dest = target / sub / name
        if dest.exists():
            moved = archive / sub / name
            print(f'archive  {dest.relative_to(target)} -> {moved.relative_to(target)}')
            if not opt.dry_run:
                moved.parent.mkdir(parents=True, exist_ok=True)
                if moved.exists():
                    sys.exit(f'Archive already holds {moved}; choose another --reason.')
                shutil.move(str(dest), str(moved))
        print(f'publish  {src.name} -> {sub}/{name}')
        if not opt.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)


if __name__ == '__main__':
    main()
