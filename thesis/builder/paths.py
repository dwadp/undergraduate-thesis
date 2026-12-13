"""Workspace paths and settings shared by the builders and scripts."""
import os
from pathlib import Path

import yaml

THESIS = Path(__file__).resolve().parents[1]
CONFIG = yaml.safe_load((THESIS / 'config.yaml').read_text(encoding='utf-8'))

TEMPLATE = THESIS / 'template' / 'base'
REFS = THESIS / 'refs' / 'refs.json'
FIGURES = THESIS / 'figures' / 'output'
SYMBOLS = THESIS / 'figures' / 'symbols'
FIGURE_TOOLS = THESIS / 'figures' / 'tools'
BUILD = THESIS / 'build'
FIGURE_MANIFEST = yaml.safe_load((THESIS / 'figures' / 'manifest.yaml').read_text(encoding='utf-8'))

# Google Drive-synced folder where finished documents are published.
KULIAH = Path(os.path.expanduser(os.environ.get('KULIAH_DIR', CONFIG['kuliah_dir'])))


def figure_label(kind, fid):
    """Returns the document label of a figure or symbol ID from figures/manifest.yaml."""
    return FIGURE_MANIFEST[kind][fid]['label']


def published_figure_name(kind, fid):
    """Returns the published file name stem, for example 'Gambar 3.4 Arsitektur Sistem (Bab III Revisi 1)'."""
    entry = FIGURE_MANIFEST[kind][fid]
    return f"{entry['label']} (Bab {entry['chapter']} {FIGURE_MANIFEST['revision']})"


def document_name(group, chapter):
    """Returns the deliverable file name for a chapter of a document group."""
    g = CONFIG['documents'][group]
    s = CONFIG['student']
    return g['file_pattern'].format(chapter=chapter, nim=s['nim'], name=s['name'])
