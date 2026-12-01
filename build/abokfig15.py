# -*- coding: utf-8 -*-
"""Vector figure for ABOK Topic 15, Environmental
(PDF pp. 205-208; printed pp. 203-206).

The single printed figure is redrawn as a simplified labelled vector diagram.
The callable returns the standard five-tuple through vfig._fig().
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import INK, _defs, _fig, _line, _poly, _txt, svg

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


# ------------------------------------------------------------------ helpers
def _t(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _bell(x0, yc, sigma, amp, y1, y2, n=81):
    """Right-opening bell curve: x = x0 + amp * exp(-(y-yc)^2 / 2 sigma^2).

    Values are canvas coordinates directly, so both tails are clamped by
    the caller's y1/y2 and can never fall outside the viewBox.
    """
    pts = []
    for i in range(n):
        y = y1 + (y2 - y1) * i / (n - 1.0)
        x = x0 + amp * math.exp(-0.5 * ((y - yc) / sigma) ** 2)
        pts.append((x, y))
    return pts


# ------------------------------------------------------------------ 15-1
@_reg
def fig_f1501():
    """Figure 15-1 · Impact of Tighter Loop Control."""
    o = [_defs()]

    X0 = 110                    # shared vertical baseline
    LIMIT_Y = 120               # Control or License Limit
    CLOSED_Y = 195              # dash-dot centre line (narrower, nearer limit)
    MANUAL_Y = 255              # solid centre line (wider, further from limit)
    DASHDOT = "8 3 1 3"

    # Vertical baseline at the left.
    o.append(_line(X0, 60, X0, 460, sw=2.0))

    # Control or License Limit, above both centre lines.
    o.append(_line(X0, LIMIT_Y, 540, LIMIT_Y, sw=1.3))
    o.append(_t(530, 110, "Control or License Limit", 10, anchor="start"))

    # Horizontal centre lines: dash-dot for Closed Loop, solid for Manual.
    o.append(_line(X0, CLOSED_Y, 548, CLOSED_Y, sw=1.1, dash=DASHDOT))
    o.append(_line(X0, MANUAL_Y, 600, MANUAL_Y, sw=1.1))

    # Two right-opening bell curves sharing the baseline.  They start just
    # above the limit line; the narrow dash-dot curve closes at y=288 while
    # the wider solid curve runs down to y=420.
    o.append(_poly(_bell(X0, CLOSED_Y, 33, 438, 116, 288),
                   sw=1.4, dash=DASHDOT))
    o.append(_poly(_bell(X0, MANUAL_Y, 60, 430, 116, 420),
                   sw=1.4))

    # Curve labels, placed just beyond each bulge / centre line.
    o.append(_t(556, 199, "Closed Loop", 9, anchor="start"))
    o.append(_t(560, 273, "Manual", 9, anchor="start"))

    # Lower-right legend repeating the two line styles.
    o.append(_line(450, 395, 505, 395, sw=1.4, dash=DASHDOT))
    o.append(_t(515, 398, "Closed Loop", 9, anchor="start"))
    o.append(_line(450, 425, 505, 425, sw=1.4))
    o.append(_t(515, 428, "Manual", 9, anchor="start"))

    return _finish(470, o,
        "Hình 15-1 · Impact of Tighter Loop Control",
        "Figure 15-1 · Impact of Tighter Loop Control")
