# -*- coding: utf-8 -*-
"""Vector figure for Hydrocarbon Processing Handbook, Unit 19 (PDF p. 215).

One simplified vector redrawing of the printed waste-incinerator allocation
diagram: three incinerators above multiple liquid and vapor waste-flow headers
fed from process units and waste storage. Returns the standard 5-tuple.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (GREY, INK, _circle, _defs, _fig, _line, _poly, _rect,
                  _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


@_reg
def fig_f191():
    """Figure 19.1 - Waste incinerator load allocation (p. 215)."""
    w, h = 680, 360
    o = [_defs()]
    o.append(_rect(14, 12, 652, 336, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    o.append(_txt(340, 28, esc("WASTE INCINERATOR LOAD OPTIMIZATION"),
                  10.0, color=INK, weight="600"))
    o.append(_txt(340, 45,
                  esc("Mixed integer allocation of liquid and vapor waste flows"),
                  6.7, color=GREY))
    o.append(_txt(340, 76, esc("Multiple waste incinerators"),
                  8.4, color=INK, weight="600"))

    # Three incinerator boxes; the printed artwork leaves them blank.
    for x in (140, 312, 484):
        o.append(_rect(x, 88, 56, 72, fill="#ffffff", sw=1.2, stroke=INK))
        o.append(_txt(x + 28, 119, esc("Waste"), 6.4,
                      color=INK, weight="600"))
        o.append(_txt(x + 28, 131, esc("incinerator"), 6.4,
                      color=INK, weight="600"))

    # Three waste-flow headers with end dots.
    for y in (202, 226, 250):
        o.append(_line(60, y, 620, y, sw=1.2, color=INK))
        o.append(_circle(60, y, 2.6, fill=INK, sw=0.6, color=INK))
        o.append(_circle(620, y, 2.6, fill=INK, sw=0.6, color=INK))

    # Faint alternative connection points, then the chosen optimizer connections.
    for x in (170, 230, 290, 350, 410, 470, 530):
        o.append(_line(x, 196, x, 256, sw=0.8, color="#9fc4d6"))
    for x, y in ((168, 226), (340, 226), (512, 250)):
        o.append(_line(x, 160, x, y, sw=1.1, color=INK))
        o.append(_poly([(x - 6, y), (x, y - 6), (x + 6, y), (x, y + 6)],
                       fill=INK, sw=0.6, color=INK, close=True))

    o.append(_txt(246, 284, esc("From process units"), 6.8, color=INK))
    o.append(_txt(456, 300, esc("From waste storage"), 6.8, color=INK))
    o.append(_txt(340, 320, esc("Multiple liquid and vapor waste flows"),
                  7.4, color=INK, weight="600"))
    o.append(_txt(340, 340,
                  esc("Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"),
                  6.6, color=GREY))

    s = svg(w, h, "".join(o),
            esc("Sơ đồ phân bổ tải lò đốt chất thải: ba lò đốt ở phía trên nối tới các đầu cuối dòng chất thải lỏng và hơi từ process units và waste storage; các điểm nối được bộ tối ưu số nguyên hỗn hợp chọn — Waste incinerator allocation scheme with three incinerators above liquid and vapor waste headers from process units and waste storage and optimizer-selected connection points"))
    return _fig(
        s,
        "Hình 19.1 · Sơ đồ được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: ba lò đốt chất thải ở phía trên nối xuống các đầu cuối dòng chất thải lỏng và hơi, với các dòng từ process units và waste storage được phân bổ tới các điểm nối do bộ tối ưu số nguyên hỗn hợp lựa chọn.",
        "Figure 19.1 · Simplified vector redrawing of the printed diagram: three waste incinerators sit above multiple liquid and vapor waste-flow headers, with streams from process units and waste storage allocated to connection points selected by the mixed integer optimizer.",
        "Sơ đồ ba lò đốt chất thải nối tới ba đầu cuối dòng chất thải, có nhãn From process units và From waste storage cùng các điểm nối hình thoi.",
        "Diagram of three waste incinerators connected to three waste-flow headers labeled From process units and From waste storage, with diamond connection points")
