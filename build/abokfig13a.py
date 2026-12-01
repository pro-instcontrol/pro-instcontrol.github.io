# -*- coding: utf-8 -*-
"""Vector figures 13-1 .. 13-5 for ABOK Topic 13, Advanced Process Control
(PDF pp. 180-184; printed pp. 177-181).

Every callable returns the standard five-tuple through vfig._fig().  Labels
follow the printed notation of the brief (underscore subscripts, '*' for
multiplication, spelled-out 'and').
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


def _blk(x, y, w, h, label, size=7.5):
    """A labelled block, single-line so text pitch is never below 1.5x size."""
    return (_rect(x, y, w, h, fill="#eef3fb", sw=1.1)
            + _t(x + w / 2.0, y + h / 2.0 + size * 0.34, label, size))


def _sig(x0, x1, ya, yb, xm=0.5, k=14.0, n=48):
    """A smooth sigmoid ramp from (x0, ya) to (x1, yb)."""
    pts = []
    for i in range(n + 1):
        t = i / float(n)
        s = 1.0 / (1.0 + math.exp(-k * (t - xm)))
        pts.append((x0 + (x1 - x0) * t, ya + (yb - ya) * s))
    return pts


def _antecedent(xp, v_hi, v_lo, nam_hi, nam_lo, nam_n, nam_p, ann):
    """The two crossing triangular membership ramps of Figs 13-1 and 13-2."""
    L, R, C = 160.0, 540.0, 350.0
    T, B = 50.0, 210.0
    y_hi = T + (1.0 - v_hi) * (B - T)
    y_lo = T + (1.0 - v_lo) * (B - T)
    o = [_defs()]
    # Light construction lines at -S and +S and at the evaluation abscissa.
    o += [_line(L, T, L, B, sw=0.8, color=GREY),
          _line(R, T, R, B, sw=0.8, color=GREY),
          _line(xp, B, xp, y_hi, sw=0.7, color=GREY)]
    # Axes.
    o += [_line(120, B, 580, B, sw=1.1),
          _line(C, T, C, B, sw=1.1)]
    # The two crossing ramps and their horizontal caps.
    o += [_poly([(L, T), (R, B)], color=INK, sw=1.7),
          _poly([(L, B), (R, T)], color=INK, sw=1.7),
          _line(120, T, L, T, sw=1.7),
          _line(R, T, 580, T, sw=1.7)]
    # Evaluation dots.
    o += [_circle(xp, y_hi, 3.0, fill=INK, sw=0.8),
          _circle(xp, y_lo, 3.0, fill=INK, sw=0.8)]
    # Printed labels.
    o += [_t(120, 42, nam_hi, 8.0, anchor="start"),
          _t(580, 42, nam_lo, 8.0, anchor="end"),
          _t(358, 44, "1.0", 7.5, anchor="start"),
          _t(358, 204, "0.0", 7.5, anchor="start"),
          _t(L, 228, nam_n, 8.0),
          _t(C, 228, "0", 8.0),
          _t(R, 228, nam_p, 8.0),
          _t(xp + 9, y_hi - 4, "%.1f" % v_hi, 8.0, anchor="start"),
          _t(xp - 9, y_lo - 4, "%.1f" % v_lo, 8.0, anchor="end"),
          _t(C, 258, ann, 8.5)]
    return o


# ------------------------------------------------------------------ 13-1
@_reg
def fig_f1301():
    """Figure 13-1 · FLC Antecedent Membership for Error."""
    return _finish(278,
        _antecedent(198.0, 0.9, 0.1, "N_E", "P_E", "−S_E", "+S_E",
                    "E = −0.8*S_E"),
        "Hình 13-1 · Hàm thuộc tiền đề FLC cho sai số",
        "Figure 13-1 · FLC Antecedent Membership for Error")


# ------------------------------------------------------------------ 13-2
@_reg
def fig_f1302():
    """Figure 13-2 · FLC Antecedent Membership for Change."""
    return _finish(278,
        _antecedent(312.0, 0.6, 0.4, "N_ΔE", "P_ΔE", "−S_ΔE", "+S_ΔE",
                    "ΔE = −0.2*S_ΔE"),
        "Hình 13-2 · Hàm thuộc tiền đề FLC cho độ thay đổi sai số",
        "Figure 13-2 · FLC Antecedent Membership for Change")


# ------------------------------------------------------------------ 13-3
@_reg
def fig_f1303():
    """Figure 13-3 · FLC Consequent Membership for Change in Output."""
    L, R, C = 160.0, 540.0, 350.0
    T, B = 60.0, 210.0
    bars = ((L, 0.1, "N_ΔMV"), (C, 0.4, "Z_ΔMV"), (R, 0.6, "P_ΔMV"))
    o = [_defs(), _line(120, B, 580, B, sw=1.1)]
    for x, v, name in bars:
        yb = B - v * (B - T)
        o += [_line(x, T, x, B, sw=0.8, color=GREY),
              _line(x, B, x, yb, sw=3.0),
              _circle(x, yb, 3.4, fill=INK, sw=0.8),
              _t(x, 52, name, 8.0),
              _t(x + 10, yb - 3, "%.1f" % v, 8.0, anchor="start")]
    # Axis marks, ordinate scale and defuzzified centroid.
    o += [_t(358, 66, "1.0", 7.5, anchor="start"),
          _t(358, 204, "0.0", 7.5, anchor="start"),
          _t(L, 228, "−S_ΔMV", 8.0),
          _t(C, 228, "0", 8.0),
          _t(R, 228, "+S_ΔMV", 8.0)]
    cx = C + 0.45 * (R - C)
    o += [_circle(cx, B, 3.4, fill=INK, sw=0.8),
          _t(cx, 188, "Center of Gravity", 9.0, weight="bold"),
          _t(cx, 236, "ΔMV = 0.45*S_ΔMV", 8.5)]
    return _finish(258, o,
        "Hình 13-3 · Hàm thuộc hệ quả FLC cho độ thay đổi đầu ra",
        "Figure 13-3 · FLC Consequent Membership for Change in Output")


# ------------------------------------------------------------------ 13-4
@_reg
def fig_f1304():
    """Figure 13-4 · Adaptive Feedback and Feedforward PID Controller."""
    o = [_defs()]
    # The shared left signal bus and the long feedback return.
    o += [_line(66, 70, 66, 460, sw=1.1),
          _line(600, 235, 650, 235, sw=1.2),
          _line(650, 235, 650, 460, sw=1.2),
          _arrow(650, 460, 66, 460, sw=1.2),
          _line(66, 460, 66, 70, sw=1.2)]
    # ---- top row: feedforward model and calculations.
    o += [_blk(120, 62, 160, 44, "Feedforward Model"),
          _blk(470, 62, 160, 44, "Feedforward Calculations")]
    o += [_arrow(66, 84, 120, 84, sw=1.3),
          _arrow(280, 84, 470, 84, sw=1.3),
          _t(375, 42, "ΔCV/ΔDV process gain,", 6.5),
          _t(375, 53, "dead time, and time constant", 6.5)]
    # ---- feedforward supervisor below the model.
    o += [_blk(120, 132, 160, 44, "Feedforward Supervisor"),
          _arrow(66, 154, 120, 154, sw=1.2),
          _arrow(200, 132, 200, 106, sw=1.2)]
    # ---- feedforward calculations modify the PID input.
    o += [_line(550, 106, 550, 182, sw=1.2),
          _line(550, 182, 320, 182, sw=1.2),
          _arrow(320, 182, 320, 212, sw=1.2),
          _t(470, 120, "Feedforward Controller Gain,", 7.0),
          _t(470, 131, "Delay, and Lead-Lag", 7.0)]
    # ---- PID controller and process.
    o += [_blk(120, 212, 160, 46, "PID Controller", size=8.0),
          _blk(450, 212, 150, 46, "Process", size=8.5)]
    o += [_arrow(66, 235, 120, 235, sw=1.3),
          _t(92, 226, "ΔSP", 8.0),
          _arrow(280, 235, 450, 235, sw=1.3),
          _t(365, 226, "ΔMV", 8.0),
          _arrow(400, 258, 450, 258, sw=1.3),
          _line(400, 258, 400, 326, sw=1.2),
          _t(425, 249, "ΔDV", 8.0, anchor="start"),
          _t(625, 226, "ΔCV", 8.0)]
    # ---- feedback supervisor and model.
    o += [_blk(120, 292, 160, 44, "Feedback Supervisor"),
          _arrow(66, 314, 120, 314, sw=1.2),
          _arrow(400, 314, 280, 314, sw=1.2),
          _arrow(200, 336, 200, 372, sw=1.2)]
    o += [_blk(120, 372, 160, 44, "Feedback Model"),
          _arrow(66, 394, 120, 394, sw=1.2)]
    # ---- tuning rules close the adaptation loop back to the PID.
    o += [_blk(450, 372, 150, 44, "Feedback Tuning Rules"),
          _arrow(280, 394, 450, 394, sw=1.2),
          _t(380, 414, "ΔCV/ΔMV process gain,", 6.5),
          _t(380, 425, "dead time, and time constant", 6.5),
          _arrow(550, 372, 550, 350, sw=1.2),
          _t(610, 340, "Feedback Controller Gain", 7.0),
          _t(610, 351, "or PB, Reset, and Rate", 7.0)]
    return _finish(480, o,
        "Hình 13-4 · Bộ điều khiển PID thích ứng có phản hồi và feedforward",
        "Figure 13-4 · Adaptive Feedback and Feedforward PID Controller")


# ------------------------------------------------------------------ 13-5
@_reg
def fig_f1305():
    """Figure 13-5 · Linear Superposition of MPC Response."""
    AX, RIGHT = 150.0, 620.0
    o = [_defs()]

    def frame(top, base, name, ticks):
        s = [_line(AX, top, AX, base, sw=1.1),
             _line(AX, base, RIGHT, base, sw=1.1),
             _t(140, (top + base) / 2.0 + 3, name, 8.0, anchor="end"),
             _t(385, base + 18, "time", 8.5)]
        for tv, lab in ticks:
            s += [_line(AX - 4, tv, AX, tv, sw=0.9),
                  _t(140, tv + 3, lab, 7.5, anchor="end")]
        return s

    # Top plot - the response to MV1 alone.
    o += frame(50, 150, "ΔCV1 = f(ΔMV1)", [(120, "−2")])
    o += [_line(AX, 80, 612, 80, sw=1.7),
          _poly(_sig(AX, 612, 80, 125, xm=0.32, k=14), sw=1.8),
          _t(612, 76, "setpoint (target)", 8.0, anchor="end"),
          _t(612, 113, "process vector", 8.0, anchor="end")]

    # Middle plot - the response to MV2 alone.
    o += frame(190, 290, "ΔCV1 = f(ΔMV2)", [(215, "+4")])
    o += [_line(AX, 270, 612, 270, sw=1.7),
          _poly(_sig(AX, 612, 270, 215, xm=0.66, k=14), sw=1.8),
          _t(612, 210, "process vector", 8.0, anchor="end"),
          _t(612, 266, "setpoint", 8.0, anchor="end")]

    # Bottom plot - the linear sum of the two responses.
    o += frame(330, 430, "ΔCV1 = f(ΔMV1 + ΔMV2)",
               [(355, "+2"), (410, "−2")])
    sum_pts = (_sig(AX, 310, 375, 415, xm=0.5, k=12)
               + _sig(310, 510, 415, 350, xm=0.5, k=14)
               + [(612, 350)])
    o += [_line(AX, 375, 612, 375, sw=1.7),
          _poly(sum_pts, sw=1.8),
          _t(612, 345, "process vector", 8.0, anchor="end"),
          _t(612, 371, "setpoint (target)", 8.0, anchor="end")]
    return _finish(465, o,
        "Hình 13-5 · Chồng xếp tuyến tính đáp ứng MPC",
        "Figure 13-5 · Linear Superposition of MPC Response")
