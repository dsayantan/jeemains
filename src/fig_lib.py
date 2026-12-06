#!/usr/bin/env python3
"""A small drawing toolkit for the revision booklets.

reportlab cannot place SVG, so the figures are built from reportlab's own
graphics primitives.  `Fig` wraps a Drawing in a plain (x, y) coordinate system
with y upward and the origin at the bottom left, and adds the handful of things
these diagrams need: arrows, dimension lines, arcs that never sweep the wrong
way, dashed construction lines, axes, and labels that can carry a subscript.

The house rule from the Physics revision work applies here too: **look at every
figure once**.  `python3 src/preview_figs.py [substring]` lays them all out on
one page, which is the only reliable way to catch a label sitting on top of a
line or an arc drawn the long way round.
"""
import math
from reportlab.graphics.shapes import (Circle, Drawing, Ellipse, Group, Line,
                                       Polygon, PolyLine, Rect, String, Path)
from reportlab.lib import colors

INK = colors.HexColor("#111418")
MUTED = colors.HexColor("#6B7280")
ACCENT = colors.HexColor("#8C2F16")
FILL = colors.HexColor("#EDF1F6")
WARM = colors.HexColor("#FBEAE3")


class Fig:
    """A figure in user units; `scale` converts to points when it is emitted."""

    def __init__(self, w, h, scale=1.0, caption=None):
        self.w, self.h, self.scale, self.caption = w, h, scale, caption
        self.items = []

    # ---- primitives -----------------------------------------------------
    def line(self, x1, y1, x2, y2, color=INK, width=0.8, dash=None):
        ln = Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width)
        if dash:
            ln.strokeDashArray = dash
        self.items.append(ln)
        return self

    def dash(self, x1, y1, x2, y2, color=MUTED, width=0.6):
        return self.line(x1, y1, x2, y2, color, width, dash=[2.2, 2.2])

    def rect(self, x, y, w, h, color=INK, fill=None, width=0.8, dash=None):
        r = Rect(x, y, w, h, strokeColor=color, strokeWidth=width,
                 fillColor=fill)
        if dash:
            r.strokeDashArray = dash
        self.items.append(r)
        return self

    def circle(self, x, y, r, color=INK, fill=None, width=0.8):
        self.items.append(Circle(x, y, r, strokeColor=color, strokeWidth=width,
                                 fillColor=fill))
        return self

    def dot(self, x, y, r=1.7, color=INK):
        return self.circle(x, y, r, color=color, fill=color)

    def ellipse(self, x, y, rx, ry, color=INK, fill=None, width=0.8):
        self.items.append(Ellipse(x, y, rx, ry, strokeColor=color,
                                  strokeWidth=width, fillColor=fill))
        return self

    def poly(self, pts, color=INK, fill=None, width=0.8, closed=True):
        flat = [c for p in pts for c in p]
        if closed:
            self.items.append(Polygon(flat, strokeColor=color, strokeWidth=width,
                                      fillColor=fill))
        else:
            self.items.append(PolyLine(flat, strokeColor=color, strokeWidth=width))
        return self

    def curve(self, pts, color=INK, width=0.8, dash=None):
        """A smooth-enough curve: a polyline through sampled points."""
        pl = PolyLine([c for p in pts for c in p], strokeColor=color,
                      strokeWidth=width)
        if dash:
            pl.strokeDashArray = dash
        self.items.append(pl)
        return self

    def fn(self, f, x0, x1, n=60, color=INK, width=0.9, dash=None):
        step = (x1 - x0) / n
        pts = []
        for i in range(n + 1):
            x = x0 + i * step
            try:
                pts.append((x, f(x)))
            except Exception:
                pass
        return self.curve(pts, color, width, dash)

    # ---- arrows and angles ----------------------------------------------
    def arrow(self, x1, y1, x2, y2, color=INK, width=0.9, head=3.4, both=False):
        self.line(x1, y1, x2, y2, color, width)
        self._head(x1, y1, x2, y2, color, head)
        if both:
            self._head(x2, y2, x1, y1, color, head)
        return self

    def _head(self, x1, y1, x2, y2, color, head):
        a = math.atan2(y2 - y1, x2 - x1)
        for s in (+1, -1):
            b = a + s * math.radians(158)
            self.items.append(Line(x2, y2, x2 + head * math.cos(b),
                                   y2 + head * math.sin(b),
                                   strokeColor=color, strokeWidth=0.9))

    def mid_arrow(self, x1, y1, x2, y2, color=INK, width=0.9, at=0.55, head=3.2):
        """A line with the head partway along -- for ray and current diagrams."""
        self.line(x1, y1, x2, y2, color, width)
        mx, my = x1 + at * (x2 - x1), y1 + at * (y2 - y1)
        self._head(x1, y1, mx, my, color, head)
        return self

    def arc(self, cx, cy, r, a1, a2, color=INK, width=0.7, dash=None):
        """Arc from a1 to a2 in degrees, always by the short way round.

        The bug this exists to prevent: feeding two atan2 results that landed on
        different branches makes a naive arc sweep the reflex angle, drawing a
        near-full circle through the middle of the figure.
        """
        d = (a2 - a1) % 360
        if d > 180:
            d -= 360
        n = max(6, int(abs(d) / 6))
        pts = [(cx + r * math.cos(math.radians(a1 + d * i / n)),
                cy + r * math.sin(math.radians(a1 + d * i / n)))
               for i in range(n + 1)]
        return self.curve(pts, color, width, dash)

    def angle(self, cx, cy, r, a1, a2, label=None, color=MUTED, size=6.2):
        self.arc(cx, cy, r, a1, a2, color=color, width=0.6)
        if label:
            d = (a2 - a1) % 360
            if d > 180:
                d -= 360
            m = math.radians(a1 + d / 2)
            self.text(cx + (r + 4.5) * math.cos(m), cy + (r + 4.5) * math.sin(m),
                      label, size=size, anchor="middle", color=color)
        return self

    def dim(self, x1, y1, x2, y2, label, off=0, size=6.2, color=MUTED):
        """A dimension line with the measurement written on it."""
        self.arrow(x1, y1, x2, y2, color=color, width=0.55, head=2.4, both=True)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        self.text(mx, my + off + 1.6, label, size=size, anchor="middle", color=color)
        return self

    # ---- text -----------------------------------------------------------
    def text(self, x, y, s, size=6.6, anchor="start", color=INK, font="DJS",
             italic=False):
        t = String(x, y, s, fontSize=size, fillColor=color,
                   fontName=("DJS-I" if italic else font))
        t.textAnchor = anchor
        self.items.append(t)
        return self

    def label(self, x, y, s, **kw):
        return self.text(x, y, s, **kw)

    # ---- frames ---------------------------------------------------------
    def axes(self, x0, y0, xlen, ylen, xlabel=None, ylabel=None, size=6.2):
        self.arrow(x0, y0, x0 + xlen, y0, color=MUTED, width=0.7, head=2.8)
        self.arrow(x0, y0, x0, y0 + ylen, color=MUTED, width=0.7, head=2.8)
        # An axis label goes just past its arrow tip, which is right for the
        # one- and two-character ones -- but "mole fraction of B" ran off the
        # right edge of its canvas and "vapour pressure" off the left, and a
        # clipped label is invisible rather than obviously wrong.  So a label
        # that will not fit is pushed back inside instead.
        if xlabel:
            wd = 0.58 * len(xlabel) * size
            if x0 + xlen + 2 + wd > self.w - 1:
                self.text(self.w - 1, y0 - 1.5, xlabel, size=size,
                          anchor="end", color=MUTED)
            else:
                self.text(x0 + xlen + 2, y0 - 1.5, xlabel, size=size,
                          color=MUTED)
        if ylabel:
            wd = 0.58 * len(ylabel) * size
            if x0 - 2 - wd < 1:
                self.text(1, y0 + ylen + 3, ylabel, size=size, color=MUTED)
            else:
                self.text(x0 - 2, y0 + ylen + 3, ylabel, size=size,
                          anchor="end", color=MUTED)
        return self

    def hatch(self, x, y, w, h, n=9, color=MUTED):
        """A hatched band -- ground, wall, or a fixed support."""
        self.line(x, y + h, x + w, y + h, color, 0.8)
        for i in range(n):
            xx = x + i * w / (n - 1)
            self.line(xx, y + h, xx - h * 0.8, y, color, 0.5)
        return self

    # ---- emit -----------------------------------------------------------
    def drawing(self):
        d = Drawing(self.w * self.scale, self.h * self.scale)
        g = Group(*self.items)
        g.scale(self.scale, self.scale)
        d.add(g)
        return d
