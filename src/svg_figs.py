#!/usr/bin/env python3
"""Turn the booklet's reportlab figures into inline SVG for the web decks.

The figures in figs_{physics,chemistry,maths}.py are built from reportlab
graphics primitives because reportlab cannot place SVG.  For the web the same
drawings are exported the other way, with renderSVG, so **one set of drawings
serves both the PDFs and the site** and a diagram cannot say one thing in the
booklet and another on the page.

renderSVG emits a standalone document with an XML declaration and a DTD, fixed
pixel width and height, and a black default fill.  All of that is stripped here:
what comes back is a bare <svg> with a viewBox, scalable, and carrying
`currentColor` nowhere -- the figures already choose their own colours.
"""
import re

_DECL = re.compile(r'<\?xml.*?\?>\s*|<!DOCTYPE.*?>\s*', re.S)
_WH = re.compile(r'(<svg\b[^>]*?)\swidth="[\d.]+"\s+height="[\d.]+"')

# renderSVG writes the reportlab font name straight into the style attribute --
# "font-family: DJS" -- which no browser has, so every label silently falls back
# to the default serif.  Map the registered names onto real CSS stacks, longest
# first so DJS-B is not eaten by DJS.
SANS = "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
_FONTS = [
    ("DJS-B", f"font-family:{SANS};font-weight:700"),
    ("DJS-I", f"font-family:{SANS};font-style:italic"),
    ("DJR-B", f"font-family:{SERIF};font-weight:700"),
    ("DJM-B", f"font-family:{MONO};font-weight:700"),
    ("DJM-I", f"font-family:{MONO};font-style:italic"),
    ("DJS", f"font-family:{SANS}"),
    ("DJR", f"font-family:{SERIF}"),
    ("DJM", f"font-family:{MONO}"),
]


def to_svg(fig, cls="fig"):
    """A Fig -> an inline <svg> string that scales to its container."""
    from reportlab.graphics import renderSVG
    s = renderSVG.drawToString(fig.drawing())
    s = _DECL.sub('', s).strip()
    m = re.search(r'viewBox="([\d.\s-]+)"', s)
    vb = m.group(1) if m else None
    s = _WH.sub(r'\1', s, count=1)
    # give the root a class and let CSS size it
    for name, css in _FONTS:
        s = s.replace(f"font-family: {name};", css + ";")
    s = re.sub(r'<svg\b', f'<svg class="{cls}" role="img"', s, count=1)
    if vb and 'viewBox' not in s.split('>', 1)[0]:
        s = re.sub(r'<svg\b', f'<svg viewBox="{vb}"', s, count=1)
    return s
