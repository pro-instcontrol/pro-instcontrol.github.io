# -*- coding: utf-8 -*-
"""Vector figures 13-6 .. 13-11 for ABOK Topic 13, Advanced Process Control
(PDF pp. 185-190; printed pp. 182-187).

Every callable returns the standard five-tuple through vfig._fig().  The
layouts and labels follow the printed page renders, which govern where a
survey note disagrees with the artwork.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _fig, _line, _poly,
                  _rect, _txt, svg)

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


def _ti(x, y, s, size=7, anchor="middle", color=INK):
    """One escaped italic text element."""
    return ('<text x="%s" y="%s" text-anchor="%s" style="font:italic %spx '
            'Inter,Helvetica,sans-serif;fill:%s;">%s</text>'
            % (x, y, anchor, size, color, esc(s)))


def _rot(x, y, s, deg=-90, size=7, anchor="middle", color=INK, italic=False):
    """One escaped, optionally rotated, text element."""
    st = "font:%s%spx Inter,Helvetica,sans-serif;fill:%s;" % (
        "italic " if italic else "", size, color)
    return ('<text x="%s" y="%s" text-anchor="%s" style="%s" '
            'transform="rotate(%s %s %s)">%s</text>'
            % (x, y, anchor, st, deg, x, y, esc(s)))


def _blk(x, y, w, h, label, size=7.5, fill="#eef3fb"):
    """A small block with one printed symbol."""
    return (_rect(x, y, w, h, fill=fill, sw=1.0)
            + _t(x + w / 2.0, y + h / 2.0 + size * 0.34, label, size))


def _sig(x0, x1, ya, yb, xm=0.5, k=14.0, n=48, up=False):
    """A smooth sigmoid ramp from (x0, ya) to (x1, yb)."""
    pts = []
    for i in range(n + 1):
        t = i / float(n)
        s = 1.0 / (1.0 + math.exp(-k * (t - xm)))
        pts.append((x0 + (x1 - x0) * t, ya + (yb - ya) * s))
    return pts if not up else list(reversed(pts))


def _resp(x0, y0, w, h, up=True):
    """A small step-response curve inside a matrix cell."""
    return _poly(_sig(x0, x0 + w, y0 + h, y0, xm=0.5, k=15), sw=1.5)


# ------------------------------------------------------------------ 13-6
@_reg
def fig_f1306():
    """Figure 13-6 · Shift of Process Vector and Mirror Image Control."""
    AX, RIGHT = 170.0, 620.0
    o = [_defs()]

    def frame(top, base, tp, tn):
        s = [_line(AX, top, AX, base, sw=1.1),
             _line(AX, base, RIGHT, base, sw=1.1),
             _line(AX - 5, tp, AX + 5, tp, sw=0.9),
             _line(AX - 5, tn, AX + 5, tn, sw=0.9),
             _t(AX - 12, tp + 3, "+1", 7.5, anchor="end"),
             _t(AX - 12, tn + 3, "−1", 7.5, anchor="end"),
             _t(390, base + 17, "time", 8.5)]
        return s

    # ---- first plot: predicted against actual CV.
    o += frame(46, 150, 72, 110)
    o += [_t(107, 69, "predicted CV", 8.5, anchor="end"),
          _arrow(112, 66, 143, 66, sw=1.0),
          _t(108, 107, "actual CV", 8.5, anchor="end"),
          _arrow(112, 104, 143, 104, sw=1.0)]
    o += [_line(AX, 110, 606, 110, sw=1.7)]
    o += [_poly(_sig(AX, 350, 72, 125, xm=0.52, k=12, n=60)
                + _sig(350, 606, 125, 58, xm=0.5, k=15, n=60), sw=1.8)]
    o += [_t(604, 55, "process vector", 8.2, anchor="end"),
          _t(604, 104, "setpoint (target)", 8.2, anchor="end")]

    # ---- second plot: the shift vector removes the model error.
    o += frame(176, 280, 202, 240)
    o += [_t(133, 200, "shift vector", 8.0, anchor="end"),
          _t(133, 212, "to correct", 8.0, anchor="end"),
          _t(133, 224, "model error", 8.0, anchor="end"),
          _arrow(147, 199, 147, 230, sw=1.0)]
    o += [_line(AX, 212, 606, 212, sw=1.7)]
    o += [_poly(_sig(AX, 360, 205, 258, xm=0.5, k=13, n=60)
                + _sig(360, 606, 258, 190, xm=0.5, k=14, n=60), sw=1.8)]
    o += [_t(604, 188, "process vector", 8.2, anchor="end"),
          _t(604, 208, "setpoint (target)", 8.2, anchor="end")]

    # ---- third plot: the mirror-image control vector.
    o += frame(306, 410, 332, 370)
    for i, ln in enumerate(("compute future", "moves for a", "mirror image",
                            "vector to bring", "process to set", "point trajectory")):
        o.append(_t(140, 320 + i * 11, ln, 7.0, anchor="end"))
    o += [_line(AX, 356, 606, 356, sw=1.7)]
    o += [_poly(_sig(AX, 355, 340, 392, xm=0.5, k=13, n=60)
                + _sig(355, 606, 392, 324, xm=0.5, k=14, n=60), sw=1.8)]
    o += [_poly(_sig(AX, 360, 340, 324, xm=0.45, k=13, n=60)
                + _sig(360, 606, 324, 394, xm=0.5, k=12, n=60),
                sw=1.7, dash="6 4")]
    o += [_t(604, 322, "process vector", 8.2, anchor="end"),
          _t(604, 352, "setpoint (target)", 8.2, anchor="end"),
          _t(604, 390, "control vector", 8.2, anchor="end")]
    return _finish(438, o,
        "Hình 13-6 · Dịch chuyển vectơ quá trình và điều khiển ảnh gương",
        "Figure 13-6 · Shift of Process Vector and Mirror Image Control")


# ------------------------------------------------------------------ 13-7
@_reg
def fig_f1307():
    """Figure 13-7 · MPC Setup for a Batch Reactor."""
    X0, X1 = 95.0, 290.0
    CW = 90.0
    TOP = 40.0
    RH = 48.0
    o = [_defs()]
    # Frame, header band and column dividers.
    o += [_rect(X0, TOP, 555, 6 * RH, fill="#ffffff", sw=1.2),
          _line(X1, TOP, X1, TOP + 6 * RH, sw=2.6),
          _line(X0, TOP + RH, X0 + 555, TOP + RH, sw=2.4)]
    for g in (3, 5):
        o.append(_line(X0, TOP + g * RH, X0 + 555, TOP + g * RH, sw=2.0))
    for g in (1, 2, 4):
        o.append(_line(X0, TOP + g * RH, X0 + 555, TOP + g * RH, sw=0.8))
    for k in range(1, 4):
        o.append(_line(X1 + k * CW, TOP, X1 + k * CW, TOP + 6 * RH, sw=0.8))
    o += [_ti(192, 78, "MPC", 11.0),
          _t(470, 50, "manipulated", 8.0),
          _t(470, 60, "variables", 8.0)]
    for k, lab in enumerate(("Condenser", "Reactant feed", "Reactor",
                             "Reactant feed")):
        o.append(_ti(X1 + (k + 0.5) * CW, 72,
                     lab, 6.5))
        o.append(_ti(X1 + (k + 0.5) * CW, 84,
                     ("temperature SP", "ratio SP", "temperature SP",
                      "lead flow SP")[k], 6.5))

    # Vertical group titles and the two "maximize" arrows.
    o += [_rot(111, 143, "controlled variable", size=6.8),
          _rot(111, 239, "optimization variable", size=6.8),
          _rot(111, 335, "constraint variables", size=6.8)]
    for y in (217, 265):
        o += [_ti(42, y - 3, "maximize", 7.0, anchor="start"),
              _arrow(48, y, 92, y, sw=1.0)]

    rows = (
        ("Vapor reactant", "concentration PV", 119, 131),
        ("Reactor product", "concentration PV", 167, 179),
        ("Reactor", "temperature SP", 215, 227),
        ("Reactant feed", "lead flow SP", 263, 275),
        ("Condenser", "valve position", 311, 323),
        ("Jacket", "valve position", 359, 371),
    )
    for a, b, ya, yb in rows:
        o += [_ti(205, ya, a, 6.8), _ti(205, yb, b, 6.8)]

    # Response curves and null cells.  The two optimisation rows carry a
    # diagonal "own variable" dash and null entries everywhere else.
    for r in range(6):
        ry = TOP + r * RH
        for c in range(4):
            cx = X1 + c * CW
            if r in (2, 3):
                if r - 2 == c:
                    o.append(_line(cx + 22, ry + RH / 2.0,
                                   cx + CW - 22, ry + RH / 2.0, sw=1.7))
                else:
                    o.append(_ti(cx + CW / 2.0, ry + RH / 2.0 + 2.5,
                                 "null", 7.0))
            else:
                down = (r, c) in ((1, 0), (4, 0), (5, 2))
                o.append(_resp(cx + 14, ry + 17, CW - 28, 16, up=not down))
    return _finish(392, o,
        "Hình 13-7 · Thiết lập MPC cho lò phản ứng mẻ",
        "Figure 13-7 · MPC Setup for a Batch Reactor")


# ------------------------------------------------------------------ 13-8
@_reg
def fig_f1308():
    """Figure 13-8 · Linear Program Optimization of a 2 Dimensional System."""
    o = [_defs()]
    # Constraint lines.
    o += [_line(210, 66, 210, 392, sw=1.2, color=GREY),      # MV1min
          _line(555, 66, 555, 392, sw=1.2, color=GREY),      # MV1max
          _line(112, 350, 590, 350, sw=1.2, color=GREY),     # MV2min
          _line(112, 120, 590, 120, sw=1.2, color=GREY),     # MV2max
          _line(150, 88, 336, 392, sw=1.3),                  # CV1min
          _line(352, 88, 588, 392, sw=1.3),                  # CV1max
          _line(180, 372, 500, 216, sw=1.3),                 # CV2min
          _line(140, 250, 448, 104, sw=1.3)]                 # CV2max
    # Feasible polygon.
    poly = [(216, 178), (398, 126), (548, 226),
            (482, 282), (312, 322), (196, 266)]
    o.append(_poly(poly, fill="#dcdcdc", sw=1.2, close=True))
    for dx, dy in ((0, 0), (-52, -34), (10, -40), (-4, 48)):
        o.append(_arrow(372 + dx, 228 + dy, 372 + dx * 0.55, 228 + dy * 0.55,
                        sw=0.9))
    # Axes.
    o += [_arrow(120, 380, 610, 380, sw=1.3),
          _arrow(120, 380, 120, 68, sw=1.3),
          _t(614, 384, "MV1", 9.0, anchor="end"),
          _t(128, 66, "MV2", 9.0, anchor="start")]
    # Constraint labels.
    o += [_rot(226, 268, "MV1min", size=7.2),
          _rot(570, 268, "MV1max", size=7.2),
          _t(430, 344, "MV2min", 7.6),
          _t(468, 114, "MV2max", 7.6),
          _rot(204, 154, "CV1min", deg=-61, size=7.6),
          _rot(534, 196, "CV1max", deg=-51, size=7.6),
          _rot(286, 320, "CV2min", deg=-26, size=7.6),
          _rot(392, 116, "CV2max", deg=-25, size=7.6)]
    o += [_t(372, 218, "Region of feasible", 8.0, weight="bold"),
          _t(372, 232, "solutions. Optimal solution", 8.0, weight="bold"),
          _t(372, 246, "is in one of the vertices", 8.0, weight="bold")]
    return _finish(410, o,
        "Hình 13-8 · Tối ưu lập trình tuyến tính cho hệ thống hai chiều",
        "Figure 13-8 · Linear Program Optimization of a 2 Dimensional System")


# ------------------------------------------------------------------ 13-9
@_reg
def fig_f1309():
    """Figure 13-9 · Non-intrusive Adaptation of a High Fidelity Process
    Model by an MPC."""
    o = [_defs()]
    BX, BW = 350.0, 180.0
    # Four stacked blocks.
    o += [_blk(BX, 40, BW, 54, "High Fidelity\nProcess Model", 8.0),
          _blk(BX, 146, BW, 50, "Virtual DCS", 9.0),
          _blk(BX, 286, BW, 54, "Model Predictive\nControl", 8.0),
          _blk(BX, 392, BW, 48, "Actual DCS", 9.0)]
    # Model <-> Virtual DCS AI / AO pair.
    o += [_arrow(366, 146, 366, 94, sw=1.1),
          _arrow(432, 94, 432, 146, sw=1.1),
          _t(356, 126, "AO", 7.0, anchor="end"),
          _t(441, 126, "AI", 7.0, anchor="start"),
          _t(441, 106, "Model PV", 7.2, anchor="start"),
          _t(441, 118, "(PID, MPC CV)", 7.2, anchor="start"),
          _t(540, 56, "Model will initialize AO", 7.4, anchor="start")]
    # Right-hand AO / PID SP return path from the field.
    o += [_arrow(362, 286, 362, 196, sw=1.1),
          _t(352, 238, "New Model Parameter", 7.2, anchor="end"),
          _t(352, 250, "(MPC MV)", 7.2, anchor="end"),
          _t(540, 162, "Virtual DCS", 7.2, anchor="start"),
          _t(540, 174, "(PID MV)", 7.2, anchor="start"),
          _t(540, 186, "AO", 7.2, anchor="start")]
    o += [_line(530, 416, 662, 416, sw=1.1),
          _line(662, 416, 662, 171, sw=1.1),
          _arrow(662, 171, 530, 171, sw=1.1),
          _t(560, 408, "Field Set Point", 7.2, anchor="start"),
          _t(610, 165, "PID SP", 7.2, anchor="start")]
    # Virtual DCS outputs back to the MPC (AI / AO links).
    o += [_line(350, 160, 190, 160, sw=1.1),
          _line(190, 160, 190, 300, sw=1.1),
          _arrow(190, 300, 350, 300, sw=1.1),
          _t(255, 153, "AO", 7.0),
          _t(270, 292, "Model PV (MPC CV)", 7.2)]
    o += [_line(350, 182, 250, 182, sw=1.1),
          _line(250, 182, 250, 316, sw=1.1),
          _arrow(250, 316, 350, 316, sw=1.1),
          _t(300, 177, "AI", 7.0)]
    o += [_line(350, 264, 156, 264, sw=1.1),
          _line(156, 264, 156, 312, sw=1.1),
          _arrow(156, 312, 350, 312, sw=1.1),
          _t(254, 257, "Present Model Parameter", 7.2)]
    # MPC field link to / from the real DCS.
    o += [_arrow(440, 392, 440, 340, sw=1.1),
          _t(450, 368, "Field PV (MPC target)", 7.2, anchor="start")]
    # Both long printed note lines.
    for i, ln in enumerate((
            "MPC sends each MV to and gets each CV from the virtual DCS, which in turn",
            "via its AO (analog output) blocks sends a MV for each flow manipulated by",
            "a virtual PID and each model parameter manipulated by MPC and gets via its",
            "AI (analog input) blocks a key model PV for each virtual PID CV and MPC CV")):
        o.append(_t(60, 474 + i * 12, ln, 7.0, anchor="start"))
    for i, ln in enumerate((
            "Virtual Loops will run in the RCAS mode with the set points used in the Actual Loops except",
            "that the Virtual Loops that control the MPC CV must be in manual "
            "(secondary Virtual loops go to RCAS)")):
        o.append(_t(60, 530 + i * 12, ln, 7.0, anchor="start"))
    return _finish(552, o,
        "Hình 13-9 · Thích ứng không xâm lấn mô hình quá trình độ trung thực cao bằng MPC",
        "Figure 13-9 · Non-intrusive Adaptation of a High Fidelity Process Model by an MPC")


# ------------------------------------------------------------------ 13-10
@_reg
def fig_f1310():
    """Figure 13-10 · Block Diagram of the Gains, Dead Times (Delays), and
    Time Constants (Lags) in a Control Loop."""
    BW, BH = 33.0, 23.0
    o = [_defs()]
    # Load Upset branch above the four quadrants.
    o += [_blk(190, 26, BW, BH, "τdL", 7.0),
          _blk(245, 26, BW, BH, "τL", 7.0),
          _blk(300, 26, BW, BH, "K_L", 7.0),
          _arrow(223, 37, 245, 37, sw=1.1),
          _arrow(278, 37, 300, 37, sw=1.1),
          _arrow(333, 37, 480, 37, sw=1.1),
          _t(175, 20, "Delay", 6.6),
          _t(261, 20, "Lag", 6.6),
          _t(317, 20, "Gain", 6.6),
          _t(416, 31, "ΔDV", 7.2),
          _line(480, 37, 480, 112, sw=1.2),
          _arrow(480, 92, 480, 112, sw=1.2),
          _t(487, 70, "F1", 7.2, anchor="start"),
          _t(255, 76, "Load Upset", 9.0)]

    # Quadrant frame.
    o += [_rect(60, 95, 605, 275, fill="none", sw=1.0,
                dash="3 3"),
          _line(60, 232, 665, 232, sw=0.8, dash="3 3"),
          _line(420, 95, 420, 370, sw=0.8, dash="3 3")]

    # Valve and process chain.
    o += [_blk(75, 115, BW, BH, "τdv", 7.0),
          _blk(130, 115, BW, BH, "τv", 7.0),
          _blk(185, 115, BW, BH, "Kmv", 7.0),
          _arrow(108, 126, 130, 126, sw=1.1),
          _arrow(163, 126, 185, 126, sw=1.1),
          _arrow(218, 126, 380, 126, sw=1.1),
          _t(91, 109, "Delay", 6.6),
          _t(146, 109, "Lag", 6.6),
          _t(201, 109, "Gain", 6.6),
          _t(300, 120, "ΔMV", 7.2)]
    o += [_blk(380, 115, BW, BH, "τdp1", 7.0),
          _blk(420, 115, BW, BH, "τp1", 7.0),
          _arrow(413, 126, 420, 126, sw=1.1),
          _t(416, 150, "F_r", 7.0),
          _arrow(453, 126, 495, 126, sw=1.1),
          _blk(495, 115, BW, BH, "τdp2", 7.0),
          _blk(540, 115, BW, BH, "τp2", 7.0),
          _arrow(528, 126, 540, 126, sw=1.1),
          _t(519, 109, "Delay", 6.6),
          _t(563, 109, "Lag", 6.6),
          _t(585, 120, "ΔFR", 7.2),
          _arrow(573, 126, 595, 126, sw=1.1),
          _blk(595, 115, BW, BH, "Kpv", 7.0),
          _t(610, 109, "Gain", 6.6)]
    o += [_line(627, 138, 627, 255, sw=1.2),
          _arrow(627, 240, 627, 255, sw=1.2),
          _t(620, 200, "ΔPV", 7.2, anchor="end"),
          _t(220, 178, "Valve", 10.0),
          _t(500, 178, "Process", 10.0)]

    # Measurement chain, flowing right to left.
    o += [_blk(595, 255, BW, BH, "τdm1", 7.0),
          _blk(555, 255, BW, BH, "τm1", 7.0),
          _blk(515, 255, BW, BH, "τdm2", 7.0),
          _blk(475, 255, BW, BH, "τm2", 7.0),
          _blk(435, 255, BW, BH, "Kcv", 7.0),
          _arrow(595, 266, 588, 266, sw=1.1),
          _arrow(555, 266, 548, 266, sw=1.1),
          _arrow(515, 266, 508, 266, sw=1.1),
          _arrow(475, 266, 468, 266, sw=1.1),
          _arrow(435, 266, 407, 266, sw=1.1),
          _t(614, 249, "Delay", 6.6),
          _t(574, 249, "Lag", 6.6),
          _t(534, 249, "Delay", 6.6),
          _t(494, 249, "Lag", 6.6),
          _t(454, 249, "Gain", 6.6)]

    # Controller chain and PID.
    o += [_blk(375, 255, BW, BH, "τc1", 7.0),
          _blk(335, 255, BW, BH, "τdc", 7.0),
          _blk(295, 255, BW, BH, "τc2", 7.0),
          _arrow(375, 266, 368, 266, sw=1.1),
          _arrow(335, 266, 328, 266, sw=1.1),
          _arrow(295, 266, 260, 266, sw=1.1),
          _t(390, 249, "Lag", 6.6),
          _t(350, 249, "Delay", 6.6),
          _t(310, 291, "Lag", 6.6),
          _t(540, 300, "Measurement", 10.0),
          _t(220, 300, "Controller", 10.0)]
    # PID block with Kc, Ti, Td.
    o += [_rect(190, 190, 120, 28, fill="#eef3fb", sw=1.1),
          _line(230, 190, 230, 218, sw=0.9),
          _line(270, 190, 270, 218, sw=0.9),
          _t(210, 209, "Kc", 7.5),
          _t(250, 209, "Ti", 7.5),
          _t(290, 209, "Td", 7.5),
          _t(165, 210, "PID", 10.0, anchor="end"),
          _arrow(330, 204, 310, 204, sw=1.1),
          _t(336, 200, "Local", 7.0, anchor="start"),
          _t(336, 211, "Set Point", 7.0, anchor="start")]
    o += [_line(200, 190, 93, 190, sw=1.2),
          _arrow(93, 190, 93, 138, sw=1.2),
          _t(112, 180, "ΔCO", 7.2, anchor="start"),
          _arrow(260, 255, 260, 218, sw=1.2),
          _t(270, 242, "ΔCV", 7.2, anchor="start")]
    return _finish(390, o,
        "Hình 13-10 · Sơ đồ khối hệ số khuếch đại, thời gian chết (trễ) "
        "và hằng số thời gian (trễ) trong một vòng điều khiển",
        "Figure 13-10 · Block Diagram of the Gains, Dead Times (Delays), "
        "and Time Constants (Lags) in a Control Loop")


# ------------------------------------------------------------------ 13-11
@_reg
def fig_f1311():
    """Figure 13-11 · MPC and PID Views."""
    o = [_defs()]
    # Long italic note above the plot.
    for i, ln in enumerate((
            "MPC sees future trajectory based on past moves of",
            "manipulated variables (ΔMV) and present changes in",
            "disturbance variables (ΔDV) as inputs to a linear",
            "model. It provides an integral-only type of control.")):
        o.append(_ti(350, 40 + i * 12, ln, 7.8))
    # Two stacked callouts with arrows to the setpoint.
    for i, ln in enumerate(("PID", "loop", "only", "sees", "this")):
        o.append(_t(248, 146 + i * 12, ln, 7.2))
    o.append(_arrow(252, 202, 252, 255, sw=1.0))
    for i, ln in enumerate(("PID dead time", "compensator sees one", "dead time ahead")):
        o.append(_ti(332, 148 + i * 12, ln, 7.4, anchor="start"))
    o.append(_arrow(336, 188, 336, 255, sw=1.0))
    # Axes and traces.
    o += [_line(200, 130, 200, 310, sw=1.2),
          _line(200, 310, 640, 310, sw=1.2),
          _t(188, 226, "response", 8.0, anchor="end"),
          _t(420, 328, "time", 9.0),
          _line(200, 258, 640, 258, sw=1.6),
          _t(634, 252, "setpoint", 8.2, anchor="end"),
          _poly(_sig(282, 452, 258, 210, xm=0.48, k=15, n=70)
                + [(640, 210)], sw=1.9),
          _t(560, 196, "controlled variable (CV)", 8.2, anchor="end"),
          _t(560, 208, "or constraint variable (AV)", 8.2, anchor="end"),
          _poly([(200, 286), (256, 286), (256, 278), (640, 278)], sw=1.7),
          _t(560, 272, "manipulated variable (MV)", 8.2, anchor="end")]
    o += [_arrow(250, 390, 250, 312, sw=1.0),
          _t(250, 404, "present", 7.6),
          _t(250, 416, "time", 7.6)]
    # Lower italic note.
    for i, ln in enumerate((
            "PID has rate action that is helpful for lag",
            "dominated single loops with large frequent",
            "unmeasured upsets, severe unknown operating",
            "point nonlinearities, and runaway responses.")):
        o.append(_ti(350, 438 + i * 12, ln, 7.8))
    return _finish(490, o,
        "Hình 13-11 · Góc nhìn MPC và PID",
        "Figure 13-11 · MPC and PID Views")
