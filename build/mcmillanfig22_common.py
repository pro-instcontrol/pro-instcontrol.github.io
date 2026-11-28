# -*- coding: utf-8 -*-
"""Shared helpers for the four McMillan Ch.20 vector figure suppliers.

Mirrors the proven `mcmillanfig19_common.py` contract: every public
``fig_f20NN()`` registers its evaluated 5-tuple in a module-level ``FIGS``
dict via ``@_reg`` and returns
``_fig(svg(...), cap_vi, cap_en, aria_vi, aria_en)``. Canvas helpers are
re-exported from `vfig`; `T()` enforces literal Unicode, escaped ampersands
and the 6.8-9.5 px font contract.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (_circle, _defs, _fig, _f, _line, _path, _poly, _rect,
                  _txt, svg, INK, PAPER)


def make_registry():
    figs = {}

    def reg(f):
        figs[f.__name__] = f()
        return f

    return figs, reg


def esc(s):
    """Every displayed string is literal Unicode with raw ampersands escaped."""
    return str(s).replace("&", "&amp;")


def T(x, y, s, size=7.6, **kw):
    """Plain text: clamp into the 6.8-9.5 px contract and escape ampersands."""
    size = min(9.5, max(6.8, float(size)))
    return _txt(x, y, esc(s), size, **kw)


def IT(x, y, s, size=7.6, **kw):
    """Italic text (for variables, currents and flow arrows)."""
    return T(x, y, s, size, **kw).replace('style="font:',
                                          'style="font-style:italic;font:', 1)


def wire(o, pts, sw=1.1, color=INK):
    o.append(_poly(pts, fill="none", sw=sw, color=color))


def zig(o, p0, p1, teeth=5, amp=3.4, sw=1.1):
    """A zigzag resistor / winding between two points."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy)
    if not length:
        return
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux
    pts = [p0]
    for i in range(1, teeth * 2):
        t = i / float(teeth * 2)
        off = amp if i % 2 else -amp
        pts.append((p0[0] + dx * t + nx * off, p0[1] + dy * t + ny * off))
    pts.append(p1)
    wire(o, pts, sw)


def earth(o, x, y, color=INK):
    """A small earth-rod symbol (vertical stem with three shrinking bars)."""
    o.append(_line(x, y, x, y + 18, sw=1.2, color=color))
    for i, w in enumerate((14, 9, 4)):
        yy = y + 6 + i * 4
        o.append(_line(x - w / 2.0, yy, x + w / 2.0, yy, sw=1.0, color=color))
