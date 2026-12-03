# -*- coding: utf-8 -*-
"""Shared drawing helpers for FII Unit 9 (Signal Conditioning Circuits) figures."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_for(tag):
    return (_defs().replace('"a6"', '"%s_a6"' % tag)
                   .replace('"a7"', '"%s_a7"' % tag)
                   .replace('"h6"', '"%s_h6"' % tag)
                   .replace('"h7"', '"%s_h7"' % tag))


def A(tag, x1, y1, x2, y2, sw=1.2, color=BLUE, dash=""):
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash=dash,
                  head=tag + "_a6")


def _res(cx, cy, angle, length=34, amp=5, color=INK):
    """Zigzag resistor centred on (cx, cy) at `angle` degrees."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    px, py = -dy, dx
    pts = []
    for i in range(7):
        u = -length / 2.0 + length * i / 6.0
        off = 0 if i in (0, 6) else (amp if i % 2 else -amp)
        pts.append((cx + u * dx + off * px, cy + u * dy + off * py))
    return _poly(pts, sw=1.25, color=color)


def _bat(cx, cy, tag, label="Eₑₓ"):
    return (_line(cx - 30, cy, cx - 8, cy, sw=1.2)
            + _line(cx - 8, cy - 9, cx - 8, cy + 9, sw=1.6)
            + _line(cx + 8, cy - 6, cx + 8, cy + 6, sw=1.6)
            + _line(cx + 8, cy, cx + 30, cy, sw=1.2)
            + T(cx, cy + 26, label, 9))


def _coil(cx, cy, tag, turns=4, w=34, h=44, color=INK):
    """Vertical coil with `turns` semicircular loops, centred on (cx, cy)."""
    o = []
    x0 = cx - w / 2.0
    x1 = cx + w / 2.0
    step = h / float(turns)
    for i in range(turns):
        y = cy - h / 2.0 + step * (i + 0.5)
        d = ("M %s %s C %s %s %s %s %s %s"
             % (x0, y + step * 0.45, x0 - 4, y - step * 0.55,
                x1 + 4, y - step * 0.55, x1, y + step * 0.45))
        o.append(_path(d, color=color, sw=1.2))
    return "".join(o)


def _cap_across(x, y1, y2, tag, label=""):
    """Vertical capacitor on a vertical line at x between y1 and y2."""
    yc = (y1 + y2) / 2.0
    return (_line(x, y1, x, yc - 7, sw=1.2)
            + _line(x - 12, yc - 7, x + 12, yc - 7, sw=1.4)
            + _line(x - 12, yc + 7, x + 12, yc + 7, sw=1.4)
            + _line(x, yc + 7, x, y2, sw=1.2)
            + (T(x + 18, yc + 3, label, 8, anchor="start") if label else ""))


def _cap_series(x1, y, x2, tag, label=""):
    """Horizontal capacitor between x1 and x2 at y."""
    xc = (x1 + x2) / 2.0
    return (_line(x1, y, xc - 7, y, sw=1.2)
            + _line(xc - 7, y - 12, xc - 7, y + 12, sw=1.4)
            + _line(xc + 7, y - 12, xc + 7, y + 12, sw=1.4)
            + _line(xc + 7, y, x2, y, sw=1.2)
            + (T(xc, y - 18, label, 8) if label else ""))


def _opamp(cx, cy, scale=1.0):
    """Triangle op-amp pointing right, centre roughly (cx, cy)."""
    w, h = 70 * scale, 58 * scale
    pts = [(cx - w / 2, cy - h / 2), (cx - w / 2, cy + h / 2),
           (cx + w / 2, cy)]
    return (_poly(pts, fill="#eef3fb", sw=1.2)
            + T(cx - w * 0.18, cy - h * 0.18, "−", 12, anchor="middle")
            + T(cx - w * 0.18, cy + h * 0.22, "+", 11, anchor="middle"))


def _axes(x0, y0, x1, y1, xlab="x", ylab="y", color=INK):
    return (_line(x0, y0, x1, y0, sw=1.2, color=color)
            + _line(x0, y1, x0, y0, sw=1.2, color=color)
            + A("ax_%d_%d" % (x0, y0), x1 - 22, y0, x1, y0,
                sw=1.0, color=color)
            + A("ay_%d_%d" % (x0, y0), x0, y0 - 22, x0, y1,
                sw=1.0, color=color)
            + T(x1 + 12, y0 + 3, xlab, 8, anchor="start", color=color)
            + T(x0 - 6, y1 - 8, ylab, 8, anchor="end", color=color))


def _caption(svgbody, h, vi, en, aria_vi, aria_en):
    return _fig(svg(680, h, svgbody, esc(aria_en)), vi, en, aria_vi, aria_en)


def make_registry(prefix):
    figs = {}

    def reg(f):
        figs[f.__name__] = f
        return f

    return figs, reg
