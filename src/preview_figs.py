#!/usr/bin/env python3
"""Render every booklet figure on one page, to be looked at.

    python3 src/preview_figs.py [substring]   ->  /var/tmp/figpreview.pdf

Label collisions and arcs drawn the long way round are invisible in the source
and obvious on the page, so every figure gets looked at once before it ships.
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rev_lib                       # noqa: F401  (registers the fonts)
from booklet_lib import Doc, S, figure
from reportlab.platypus import Paragraph, Spacer

MODULES = ('figs_physics', 'figs_chemistry', 'figs_maths')


def all_figures():
    out = {}
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError:
            continue
        for k, v in mod.FIGS.items():
            out[f"{m.split('_')[1]}:{k}"] = v
    return out


def main():
    want = sys.argv[1] if len(sys.argv) > 1 else ''
    figs = {k: v for k, v in all_figures().items() if want in k}
    path = '/var/tmp/figpreview.pdf'
    doc = Doc(path, 'figure preview')
    story = [Paragraph('Figure preview', S['h1'])]
    for name, fn in sorted(figs.items()):
        story.append(Paragraph(name, S['ctitle']))
        try:
            story += figure(fn())
        except Exception as e:
            story.append(Paragraph(f'FAILED: {e}', S['body']))
        story.append(Spacer(1, 3))
    doc.build(story)
    print(f'{len(figs)} figures -> {path}')


if __name__ == '__main__':
    main()
