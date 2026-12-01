# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 12, Process Modeling
(PDF pp. 169-175; printed pp. 166-172).

All seven printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _poly, _rect, _txt, svg)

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
def _t(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _m(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    """Text using <sub>/<sup> markup (rendered as tspan by vfig._txt)."""
    return _txt(x, y, s, size, anchor=anchor, color=color, weight=weight)


def _dot(x, y, r=3.0, fill=INK):
    return _circle(x, y, r, fill=fill, sw=0.4)


# ------------------------------------------------------------------ 12-1
@_reg
def fig_f1201():
    """Figure 12-1 · Dynamic and Steady State Model Fidelity."""
    o = [_defs()]
    # Three stacked model / process boxes.
    o += [_rect(250, 26, 200, 66, fill="#fbfaf7", sw=1.2),
          _t(350, 46, "Dynamic Model", 10, weight="bold"),
          _t(350, 62, "ΔCV1*n = f (ΔX1n,ΔX2n,t)", 8.2),
          _t(350, 78, "CV1*n = ΔCV1*n + CVn-1", 8.2),
          _t(178, 50, "ΔX1n", 8, anchor="end"),
          _t(178, 69, "ΔX2n", 8, anchor="end"),
          _arrow(183, 47, 248, 47, sw=1.1),
          _arrow(183, 66, 248, 66, sw=1.1),
          _arrow(452, 59, 520, 59, sw=1.1),
          _t(528, 63, "CV1*n", 9, anchor="start")]

    o += [_rect(250, 118, 200, 54, fill="#fbfaf7", sw=1.2),
          _t(350, 137, "Steady State Model", 10, weight="bold"),
          _t(350, 157, "CV1ss = f (X1ss,X2ss)", 8.4),
          _t(178, 137, "X1ss", 8, anchor="end"),
          _t(178, 156, "X2ss", 8, anchor="end"),
          _arrow(183, 134, 248, 134, sw=1.1),
          _arrow(183, 153, 248, 153, sw=1.1),
          _arrow(452, 146, 520, 146, sw=1.1),
          _t(528, 150, "CV1ss", 9, anchor="start")]

    o += [_rect(250, 200, 200, 48, fill="#fbfaf7", sw=1.2),
          _t(350, 229, "Process", 10, weight="bold"),
          _t(178, 217, "X1n", 8, anchor="end"),
          _t(178, 237, "X2n", 8, anchor="end"),
          _arrow(183, 214, 248, 214, sw=1.1),
          _arrow(183, 234, 248, 234, sw=1.1),
          _arrow(452, 225, 520, 225, sw=1.1),
          _t(528, 229, "PV1n", 9, anchor="start")]

    # Fidelity statements and the printed equalities.
    o += [_t(340, 280,
             "Indication of Model Fidelity for Process Design is the Steady State Error, "
             "E1ss = | PV1ss − CV1ss |", 8.3, weight="bold"),
          _t(340, 297,
             "For a continuous process at a steady state, the values of successive "
             "measurement scans or model executions are equal", 7.2, color=GREY),
          _t(340, 314, "PV1ss = PV1n = PV1n-1 = PV1n-2 ......", 7.6),
          _t(340, 331, "CV1ss = CV1n = CV1*n = CV1n-2 ......", 7.6),
          _t(340, 348, "X1ss = X1n = X1*n = X1n-2 ......", 7.6),
          _t(340, 365, "X2ss = X2n = X2*n = X2n-2 ......", 7.6),
          _t(340, 395,
             "Indication of Model Fidelity for Control System Design is a Dynamic "
             "Delta Error ΔE1n = | ΔPV1n − ΔCV1*n |", 8.3, weight="bold"),
          _t(340, 412,
             "For a batch or disturbed process in a transient, the delta between "
             "successive measurement scans or model executions is important",
             7.2, color=GREY),
          _t(340, 430, "ΔPV1n = PV1n − PV1n-1", 7.6),
          _t(340, 447, "ΔCV1*n = CV1*n − CV1*n-1", 7.6)]
    return _finish(465, o,
        "Hình 12-1 · Độ trung thực của mô hình động và trạng thái ổn định",
        "Figure 12-1 · Dynamic and Steady State Model Fidelity")


# ------------------------------------------------------------------ 12-2
@_reg
def fig_f1202():
    """Figure 12-2 · Linear Dynamic Estimator."""
    o = [_defs(), _rect(100, 80, 500, 190, fill="#fbfaf7", sw=1.2)]
    # Incremental path.
    o += [_rect(150, 108, 280, 52, fill="#ffffff", sw=1.1),
          _t(290, 128, "ΔCV1n = K11 * ΔX1n + K12 * ΔX2n + K1fb * E1n", 8.2),
          _t(290, 146, "Where: E1n = (PV1n − CV1*n)", 8.2),
          _t(88, 123, "ΔX1n", 8, anchor="end"),
          _t(88, 144, "ΔX2n", 8, anchor="end"),
          _arrow(92, 120, 148, 120, sw=1.1),
          _arrow(92, 141, 148, 141, sw=1.1)]
    for x, lab in ((200, "K11"), (270, "K12"), (340, "K1fb"), (400, "PV1n")):
        o += [_t(x, 74, lab, 7.8), _arrow(x, 80, x, 106, sw=1.0)]
    o += [_rect(465, 112, 120, 46, fill="#ffffff", sw=1.1),
          _t(525, 140, "CV1n = ΔCV1n + CVn-1", 7.6),
          _arrow(432, 135, 463, 135, sw=1.1),
          _t(449, 128, "ΔCV1n", 7.2),
          _t(525, 74, "CV1n-1", 7.8),
          _arrow(525, 80, 525, 110, sw=1.0),
          _arrow(585, 135, 638, 135, sw=1.1),
          _t(644, 140, "CV1n", 8.5, anchor="start")]
    # Feedback from CV1n into the Delta block.
    o += [_line(592, 135, 592, 190, sw=0.9, color=GREY),
          _line(592, 190, 140, 190, sw=0.9, color=GREY),
          _arrow(140, 190, 140, 213, sw=1.0, color=GREY)]
    # Lower loop.
    o += [_rect(115, 215, 50, 30, fill="#eef3fb", sw=1.1),
          _t(140, 235, "Delta", 8),
          _rect(245, 215, 80, 30, fill="#eef3fb", sw=1.1),
          _t(285, 235, "Delay", 8),
          _rect(395, 215, 80, 30, fill="#eef3fb", sw=1.1),
          _t(435, 235, "Filter", 8),
          _rect(495, 210, 100, 40, fill="#ffffff", sw=1.1),
          _t(545, 234, "CV1*n = ΔCV1*n + CV10", 7.0),
          _arrow(167, 230, 243, 230, sw=1.1),
          _arrow(327, 230, 393, 230, sw=1.1),
          _t(455, 220, "ΔCV1*n", 6.8),
          _arrow(477, 230, 493, 230, sw=1.1),
          _arrow(597, 230, 638, 230, sw=1.1),
          _t(644, 235, "CV1*n", 8.5, anchor="start")]
    for x, lab in ((140, "CV10"), (285, "τd1"), (435, "τo1"), (545, "CV10")):
        o += [_t(x, 284, lab, 7.8), _arrow(x, 270, x, 248, sw=1.0)]
    return _finish(315, o,
        "Hình 12-2 · Bộ ước lượng động tuyến tính",
        "Figure 12-2 · Linear Dynamic Estimator")


# ------------------------------------------------------------------ 12-3
@_reg
def fig_f1203():
    """Figure 12-3 · Tieback Model."""
    o = [_defs(), _rect(130, 80, 470, 120, fill="#fbfaf7", sw=1.2)]
    o += [_rect(150, 112, 160, 50, fill="#ffffff", sw=1.1),
          _t(230, 142, "%PV1 = K1 * %MV1", 9),
          _t(230, 74, "K1", 7.8),
          _arrow(230, 80, 230, 110, sw=1.0),
          _arrow(100, 137, 148, 137, sw=1.1),
          _t(124, 129, "%MV1", 8.5),
          _arrow(312, 137, 363, 137, sw=1.1),
          _t(338, 129, "%PV1", 7.8),
          _rect(365, 120, 80, 35, fill="#eef3fb", sw=1.1),
          _t(405, 143, "Delay", 8.5),
          _t(405, 74, "τd1", 7.8),
          _arrow(405, 80, 405, 118, sw=1.0),
          _arrow(447, 137, 498, 137, sw=1.1),
          _rect(500, 120, 80, 35, fill="#eef3fb", sw=1.1),
          _t(540, 143, "Filter", 8.5),
          _t(540, 74, "τo1", 7.8),
          _arrow(540, 80, 540, 118, sw=1.0),
          _arrow(582, 137, 638, 137, sw=1.1),
          _t(644, 142, "%CV1*", 8.5, anchor="start")]
    # Outer feedback from %CV1* to the PID input, and tieback to %MV1.
    o += [_poly([(602, 137), (602, 225), (250, 225), (250, 265)],
                sw=0.9, color=GREY),
          _t(272, 257, "%CV1*", 8),
          _arrow(250, 265, 298, 265, sw=1.1),
          _rect(300, 245, 80, 40, fill="#ffffff", sw=1.1),
          _t(340, 271, "PID", 10, weight="bold"),
          _arrow(382, 265, 450, 265, sw=1.1),
          _t(416, 257, "%MV1", 8),
          _poly([(450, 265), (450, 300), (100, 300), (100, 137)],
                sw=0.9, color=GREY)]
    return _finish(325, o,
        "Hình 12-3 · Mô hình Tieback",
        "Figure 12-3 · Tieback Model")


# ------------------------------------------------------------------ 12-4
@_reg
def fig_f1204():
    """Figure 12-4 · Reduction from 3 Inputs to 2 Principal Components."""
    o = [_defs()]
    # Three input axes.
    o += [_arrow(340, 210, 620, 210, sw=1.3),
          _t(630, 215, "X2", 10, anchor="start"),
          _arrow(340, 210, 340, 55, sw=1.3),
          _t(340, 44, "X3", 10),
          _arrow(340, 210, 180, 290, sw=1.3),
          _t(170, 300, "X1", 10, anchor="end")]
    # Scatter of process-input observations.
    for x, y in ((400, 96), (441, 158), (470, 186), (500, 151), (506, 197),
                 (494, 231), (472, 258), (426, 179), (360, 120), (319, 146),
                 (294, 166), (331, 186), (362, 194), (289, 236), (316, 256),
                 (350, 267), (391, 274), (250, 259), (266, 285), (231, 301),
                 (281, 312), (330, 302), (479, 298)):
        o.append(_dot(x, y, 3.0))
    # Principal-component directions.
    o += [_arrow(340, 210, 500, 105, sw=1.8, color=BLUE, dash="7 5"),
          _t(510, 100, "PC1", 10, anchor="start", color=BLUE),
          _arrow(340, 210, 510, 275, sw=1.8, color=BLUE, dash="7 5"),
          _t(520, 281, "PC2", 10, anchor="start", color=BLUE)]
    return _finish(330, o,
        "Hình 12-4 · Giảm từ 3 đầu vào xuống 2 thành phần chính",
        "Figure 12-4 · Reduction from 3 Inputs to 2 Principal Components")


# ------------------------------------------------------------------ 12-5
@_reg
def fig_f1205():
    """Figure 12-5 · Worm Plot for 2 Principal Components."""
    o = [_defs(), _rect(150, 60, 440, 240, fill="#ffffff", sw=1.1)]
    # PC1 / PC2 score axes, -20..10 and -5..5.
    o += [_line(150, 185, 590, 185, sw=0.9, color=GREY, dash="6 5"),
          _line(443, 70, 443, 300, sw=0.9, color=GREY, dash="6 5")]
    for pc1 in range(-20, 11, 5):
        px = 150 + (pc1 + 20) / 30.0 * 440
        o += [_line(px, 300, px, 305, sw=0.8),
              _t(px, 316, str(pc1), 7.3)]
    for pc2 in range(-5, 6):
        py = 300 - (pc2 + 5) / 10.0 * 230
        o += [_line(145, py, 150, py, sw=0.8),
              _t(138, py + 2.5, str(pc2), 7.0, anchor="end")]
    o += [_t(370, 340, "PC1 Scores", 10, weight="bold"),
          _t(88, 185, "PC2 Scores", 10, weight="bold")]
    # Confidence circles.
    o += [_circle(443, 185, 110, fill="none", sw=1.1, color=GREY),
          _circle(443, 185, 75, fill="none", sw=1.1, color=GREY)]
    # Worm points n-9 ... n.
    worm = [(-1.5, 0.3), (-2.0, -0.8), (-2.8, 0.2), (-1.6, 1.0),
            (-0.8, 0.8), (1.2, 0.8), (2.0, -0.5), (2.3, -1.3),
            (2.7, -2.0), (3.3, -3.2)]
    pos = [(443 + a * 440 / 30.0, 185 - b * 23.0) for a, b in worm]
    o.append(_poly(pos, sw=1.0, color=INK))
    labels = [(0, "n-9", 410, 168, "end"), (1, "n-8", 402, 208, "end"),
              (2, "n-7", 390, 175, "end"), (3, "n-6", 415, 150, "middle"),
              (4, "n-5", 446, 155, "middle"), (5, "n-4", 474, 153, "middle"),
              (6, "n-3", 482, 190, "start"), (7, "n-2", 488, 214, "start"),
              (8, "n-1", 494, 231, "start"), (9, "n", 502, 256, "start")]
    for idx, lab, x, y, anc in labels:
        o += [_dot(pos[idx][0], pos[idx][1], 2.6),
              _t(x, y, lab, 7.0, anchor=anc, color=BLUE)]
    # Head and outlier callouts.
    o += [_t(580, 245, "PV1n", 8.5, anchor="start"),
          _t(580, 258, "(head", 8.5, anchor="start"),
          _t(580, 271, "of worm)", 8.5, anchor="start"),
          _line(493, 258, 576, 250, sw=0.8, color=GREY),
          _dot(179, 107, 3.0, fill=RED),
          _t(180, 80, "PV1n-x", 8, color=RED),
          _t(180, 93, "(outlier)", 8, color=RED),
          _line(179, 103, 180, 97, sw=0.8, color=GREY)]
    return _finish(360, o,
        "Hình 12-5 · Đồ thị Worm cho 2 thành phần chính",
        "Figure 12-5 · Worm Plot for 2 Principal Components")


# ------------------------------------------------------------------ 12-6
@_reg
def fig_f1206():
    """Figure 12-6 · Neural Network with One Hidden Layer."""
    o = [_defs()]
    for x, a, b in ((160, "Delays to", "Address"),
                    (300, "Input", "Layer"),
                    (480, "Hidden", "Layer"),
                    (600, "Output", "Layer")):
        o += [_t(x, 42, a, 8.5, weight="bold"),
              _t(x, 55, b, 8.5, weight="bold")]
    o.append(_t(160, 68, "Dynamics", 8.5, weight="bold"))
    rows = [(110, "X1", "τd1"), (170, "X2", "τd2"),
            (230, "Xi", "τdi"), (290, "Xn", "τdn")]
    for y, lab, dly in rows:
        o += [_t(108, y + 3, lab, 9, anchor="end"),
              _rect(120, y - 15, 60, 30, fill="#fbfaf7", sw=1.1),
              _m(150, y + 3, dly, 9),
              _arrow(110, y, 118, y, sw=1.1),
              _arrow(182, y, 282, y, sw=1.1),
              _circle(300, y, 16, fill="#ffffff", sw=1.2)]
    o += [_t(150, 150, "...", 10, color=GREY),
          _t(150, 262, "...", 10, color=GREY),
          _m(300, 88, "W<sub>11</sub>", 8),
          _m(300, 322, "W<sub>ij</sub>", 8)]
    # Hidden layer and full interconnection.
    for y in (110, 170, 230, 290):
        o += [_circle(480, y, 16, fill="#ffffff", sw=1.2)]
        for sy in (110, 170, 230, 290):
            o.append(_line(316, sy, 464, y, sw=0.6, color="#9aa0a6"))
    o += [_t(480, 200, "...", 12, color=GREY),
          _t(480, 258, "...", 12, color=GREY),
          _t(480, 113, "S1", 8.5),
          _t(480, 293, "Sj", 8.5)]
    # Output layer.
    o += [_circle(600, 200, 18, fill="#ffffff", sw=1.2),
          _t(628, 205, "CV1*", 9, anchor="start")]
    for y in (110, 170, 230, 290):
        o.append(_arrow(496, y, 582, 200, sw=0.8, color=GREY))
    o += [_t(548, 152, "h1", 8.5, color=BLUE),
          _t(548, 264, "hj", 8.5, color=BLUE)]
    # Printed sigmoid equations.
    o += [_m(430, 352,
             "S<sub>j</sub> = Σ<sub>i</sub> w<sub>ji</sub> x<sub>i</sub>", 12),
          _m(320, 392, "h<sub>j</sub> =", 13, anchor="end"),
          _m(420, 380, "1 − e<sup>−S<sub>j</sub></sup>", 13),
          _line(360, 386, 480, 386, sw=1.0),
          _m(420, 406, "1 + e<sup>−S<sub>j</sub></sup>", 13)]
    return _finish(425, o,
        "Hình 12-6 · Mạng nơ-ron với một lớp ẩn",
        "Figure 12-6 · Neural Network with One Hidden Layer")


# ------------------------------------------------------------------ 12-7
@_reg
def fig_f1207():
    """Figure 12-7 · First Principal Dynamic and Steady State Level Models."""
    o = [_defs()]
    # Dynamic level model.
    o += [_rect(120, 50, 330, 150, fill="#fbfaf7", sw=1.2),
          _t(285, 76, "Dynamic Model", 10.5, weight="bold"),
          _m(285, 102, "F3<sub>n</sub> = f (ΔP, %MV, C<sub>vmax</sub>)", 9),
          _m(285, 120, "ΔM<sub>Ln</sub>/Δt = F1<sub>n</sub> + "
             "F2<sub>n</sub> − F3<sub>n</sub>", 9),
          _m(285, 138, "M<sub>Ln</sub> = ΔM<sub>Ln</sub>/Δt * Δt + "
             "M<sub>Ln-1</sub>", 9),
          _m(285, 156, "L<sub>Ln</sub> = M<sub>Ln</sub> / "
             "(A<sub>v</sub> * ρ<sub>L</sub>)", 9),
          _t(112, 111, "F1n", 8.5, anchor="end"),
          _t(112, 141, "F2n", 8.5, anchor="end"),
          _arrow(116, 108, 118, 108, sw=1.1),
          _arrow(116, 138, 118, 138, sw=1.1)]
    # Valve symbol and outlet signals.
    o += [_t(535, 42, "%MV", 8.5),
          _arrow(535, 48, 535, 66, sw=1.0),
          _ellipse(535, 70, 14, 5, fill="#ffffff", sw=1.0),
          _line(535, 70, 535, 90, sw=1.0),
          _poly([(518, 90), (552, 90), (535, 106)],
                fill="#ffffff", sw=1.0, close=True),
          _poly([(518, 122), (552, 122), (535, 106)],
                fill="#ffffff", sw=1.0, close=True),
          _line(452, 112, 516, 112, sw=0.9, color=GREY),
          _t(535, 141, "ΔP", 8.5),
          _arrow(535, 125, 535, 136, sw=1.0),
          _arrow(554, 106, 578, 106, sw=1.1),
          _t(584, 110, "F3n", 8.5, anchor="start"),
          _arrow(452, 160, 484, 160, sw=1.1),
          _t(490, 164, "LLn", 8.5, anchor="start")]
    # Steady state model.
    o += [_rect(120, 240, 330, 130, fill="#fbfaf7", sw=1.2),
          _t(285, 266, "Steady State Model", 10.5, weight="bold"),
          _m(285, 292, "F3<sub>n</sub> = F1<sub>n</sub> + F2<sub>n</sub>", 9),
          _m(285, 310, "ΔM<sub>Ln</sub>/Δt = 0", 9),
          _m(285, 328, "M<sub>Ln</sub> = M<sub>Ln-1</sub>", 9),
          _m(285, 346, "L<sub>Ln</sub> = L<sub>Ln-1</sub>", 9),
          _t(112, 301, "F1n", 8.5, anchor="end"),
          _t(112, 331, "F2n", 8.5, anchor="end"),
          _arrow(116, 298, 118, 298, sw=1.1),
          _arrow(116, 328, 118, 328, sw=1.1),
          _arrow(452, 300, 484, 300, sw=1.1),
          _t(490, 304, "F3n", 8.5, anchor="start"),
          _arrow(452, 335, 484, 335, sw=1.1),
          _t(490, 339, "LLn", 8.5, anchor="start")]
    return _finish(395, o,
        "Hình 12-7 · Mô hình mức động và trạng thái ổn định theo nguyên lý đầu tiên",
        "Figure 12-7 · First Principal Dynamic and Steady State Level Models")
