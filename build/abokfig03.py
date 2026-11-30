# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 3, Continuous Control (PDF pp. 39-58).

All 17 printed figures are redrawn as simplified, labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig(). Printed
tag letters stay in English; captions and aria labels are localized by fig().
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _fig, _line, _path, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    # Captions carry HTML entities for figcaption; aria labels need plain text.
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _bub(cx, cy, top, bottom="", r=15, fill="#eef3fb", size=7.4):
    o = [_circle(cx, cy, r, fill=fill)]
    if bottom:
        o.append(_txt(cx, cy - 1, top, size))
        o.append(_txt(cx, cy + 9, bottom, size - 0.8))
    else:
        o.append(_txt(cx, cy + size * 0.35, top, size))
    return "".join(o)


def _sum(cx, cy, r=12, fill="#ffffff"):
    return _circle(cx, cy, r, fill=fill) + _txt(cx, cy + 4, "Σ", 10)


def _valve(x, y, s=11):
    return _poly([(x - s, y - s), (x + s, y + s), (x + s, y - s), (x - s, y + s)],
                 fill="#f6e6c8", sw=1.0, close=True)


def _orifice(x, y, s=12):
    return _line(x, y - s, x, y + s, sw=1.4) + _line(x + 5, y - s, x + 5, y + s, sw=1.4)


def _sig(x1, y1, x2, y2, dash="4 3", color=GREY):
    return _arrow(x1, y1, x2, y2, sw=1.0, color=color, dash=dash)


def _switch(x, y):
    return (_line(x, y, x + 30, y - 10, sw=1.4)
            + _line(x + 30, y - 10, x + 38, y - 10, sw=1.4)
            + _line(x + 30, y, x + 38, y, sw=1.4))


def _note(src):
    return _txt(340, 0, src, 7.0, color=GREY)


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


@_reg
def fig_f301():
    """Figure 3-1 · Components and information flow in a feedback loop."""
    o = [_defs()]
    o.append(_rect(60, 105, 120, 48, fill="#eef3fb"))
    o.append(_txt(120, 126, "Control", 9))
    o.append(_txt(120, 139, "and HMI", 9))
    o.append(_rect(280, 30, 110, 38, fill="#eef3fb"))
    o.append(_txt(335, 54, "Actuator", 9))
    o.append(_rect(500, 105, 110, 48, fill="#eef3fb"))
    o.append(_txt(555, 126, "Process", 9))
    o.append(_txt(555, 139, "Unit", 9))
    o.append(_rect(280, 185, 110, 38, fill="#eef3fb"))
    o.append(_txt(335, 209, "Sensor", 9))
    o.append(_arrow(120, 105, 120, 49, color=BLUE))
    o.append(_arrow(120, 49, 280, 49, color=BLUE))
    o.append(_arrow(390, 49, 555, 49, color=BLUE))
    o.append(_arrow(555, 49, 555, 105, color=BLUE))
    o.append(_arrow(555, 153, 555, 205, color=GREEN))
    o.append(_arrow(555, 205, 390, 205, color=GREEN))
    o.append(_arrow(280, 205, 125, 205, color=GREEN))
    o.append(_arrow(125, 205, 125, 153, color=GREEN))
    return _finish(250, o,
        "Hình 3-1 · Vòng điều khiển phản hồi gồm bộ điều khiển và HMI, cơ cấu chấp hành, "
        "thiết bị quy trình và cảm biến; thông tin đi theo chiều kim đồng hồ.",
        "Figure 3-1 · A feedback control loop with the controller and HMI, actuator, process "
        "unit and sensor; information flows clockwise.")


@_reg
def fig_f302():
    """Figure 3-2 · P&ID for a heat exchanger."""
    o = [_defs()]
    o.append(_line(80, 210, 600, 210, sw=1.5))
    o.append(_arrow(590, 210, 610, 210, sw=1.5))
    o.append(_circle(380, 210, 45, fill="#ffffff"))
    o.append(_path("M354,188 L405,210 L354,232", sw=1.3))
    o.append(_txt(380, 272, "E-213", 8.4))
    o.append(_orifice(180, 210))
    o.append(_bub(180, 166, "FT", "213"))
    o.append(_rect(158, 100, 44, 40, fill="#eef3fb"))
    o.append(_txt(180, 120, "FIC", 8))
    o.append(_txt(180, 131, "213", 7))
    o.append(_valve(260, 210))
    o.append(_bub(260, 166, "TY", "213"))
    o.append(_rect(292, 150, 36, 30, fill="#eef3fb"))
    o.append(_txt(310, 169, "I/P", 8))
    o.append(_sig(180, 140, 180, 100))
    o.append(_sig(202, 110, 420, 110))
    o.append(_sig(420, 110, 420, 70))
    o.append(_rect(398, 50, 44, 40, fill="#eef3fb"))
    o.append(_txt(420, 70, "TIC", 8))
    o.append(_txt(420, 81, "214", 7))
    o.append(_sig(420, 90, 420, 120))
    o.append(_sig(420, 120, 310, 120))
    o.append(_sig(310, 120, 310, 150))
    o.append(_sig(260, 150, 260, 180))
    o.append(_bub(500, 166, "TT", "214"))
    o.append(_bub(560, 166, "TE", "214"))
    o.append(_sig(420, 130, 500, 130))
    o.append(_sig(500, 130, 500, 150))
    o.append(_line(500, 210, 500, 181, sw=1.2))
    o.append(_line(500, 210, 560, 210, sw=1.2))
    o.append(_line(560, 210, 560, 181, sw=1.2))
    return _finish(300, o,
        "Hình 3-2 · Sơ đồ đường ống và thiết bị (P&amp;ID) của bộ trao đổi nhiệt E-213: "
        "FT 213, FIC 213, TY 213, I/P, TV 213, TT 214, TE 214 và TIC 214.",
        "Figure 3-2 · Piping and instrumentation diagram (P&amp;ID) for heat exchanger E-213: "
        "FT 213, FIC 213, TY 213, I/P, TV 213, TT 214, TE 214 and TIC 214.")


@_reg
def fig_f303():
    """Figure 3-3 · ISA-5.1 instrument symbols."""
    o = [_defs()]
    for x, lines in ((230, ["PRIMARY LOCATION,", "NORMALLY ACCESSIBLE", "TO OPERATOR"]),
                     (400, ["FIELD", "MOUNTED"]),
                     (570, ["AUXILIARY LOCATION", "(BEHIND THE PANEL) NOT",
                            "NORMALLY ACCESSIBLE", "TO OPERATOR"])):
        for i, ln in enumerate(lines):
            o.append(_txt(x, 22 + i * 12, ln, 7.2))
    o.append(_txt(90, 108, "DISCRETE", 7.4, anchor="start"))
    o.append(_txt(90, 120, "DEVICES", 7.4, anchor="start"))
    o.append(_txt(90, 196, "SHARED DISPLAY,", 7.2, anchor="start"))
    o.append(_txt(90, 208, "SHARED CONTROL", 7.2, anchor="start"))
    for x in (230, 400, 570):
        o.append(_circle(x, 112, 22, fill="#ffffff"))
    o.append(_line(208, 112, 252, 112, sw=1.1))
    o.append(_line(548, 112, 592, 112, sw=1.1, dash="4 3"))
    for x in (230, 400, 570):
        o.append(_rect(x - 22, 180, 44, 44, fill="#ffffff"))
        o.append(_circle(x, 202, 16, fill="#ffffff"))
    o.append(_line(208, 202, 252, 202, sw=1.1))
    o.append(_line(548, 202, 592, 202, sw=1.1, dash="4 3"))
    return _finish(255, o,
        "Hình 3-3 · Ký hiệu thiết bị theo ISA-5.1-1984 (R1992) cho ba vị trí lắp đặt và hai "
        "nhóm: thiết bị rời rạc, màn hình và điều khiển dùng chung.",
        "Figure 3-3 · ISA-5.1-1984 (R1992) symbols for three installation locations and two "
        "groups: discrete devices, and shared display and shared control.")


@_reg
def fig_f304():
    """Figure 3-4 · Step response in manual mode."""
    o = [_defs()]
    o.append(_line(120, 100, 560, 100, sw=1.1))
    o.append(_line(330, 40, 330, 225, sw=1.0, color=GREY, dash="4 4"))
    pts = []
    for i in range(61):
        t = i / 60.0
        x = 120 + 440 * t
        v = 1 / (1 + math.exp(-11 * (t - 0.50)))
        pts.append((x, 100 - 52 * v))
    o.append(_poly(pts, sw=2.0, color=INK))
    o.append(_txt(390, 122, "Typical response of controlled variable", 7.8))
    o.append(_txt(390, 136, "to a step change in controller output", 7.8))
    o.append(_line(120, 220, 330, 220, sw=1.6))
    o.append(_line(330, 220, 330, 178, sw=1.6))
    o.append(_line(330, 178, 560, 178, sw=1.6))
    o.append(_txt(430, 203, "Controller Output (Manual Mode)", 8.2))
    return _finish(255, o,
        "Hình 3-4 · Đáp ứng điển hình của biến được điều khiển khi đầu ra bộ điều khiển nhảy "
        "bậc ở chế độ tay.",
        "Figure 3-4 · Typical response of the controlled variable to a step change in "
        "controller output in manual mode.")


@_reg
def fig_f305():
    """Figure 3-5 · Ideal PID block diagram."""
    o = [_defs()]
    o.append(_txt(52, 108, "Setpoint", 7.8, anchor="start"))
    o.append(_txt(52, 121, "(SP)", 7.8, anchor="start"))
    o.append(_arrow(100, 118, 138, 118))
    o.append(_sum(150, 118))
    o.append(_arrow(150, 156, 150, 130))
    o.append(_txt(130, 181, "Controlled", 7.4, anchor="start"))
    o.append(_txt(130, 193, "Variable", 7.4, anchor="start"))
    o.append(_txt(130, 205, "(CV)", 7.4, anchor="start"))
    o.append(_txt(188, 107, "Error", 7.6))
    o.append(_txt(188, 119, "(e)", 7.6))
    o.append(_arrow(162, 118, 226, 118))
    o.append(_rect(228, 103, 52, 30, fill="#eef3fb"))
    o.append(_txt(254, 123, "K<sub>C</sub>", 9))
    o.append(_line(280, 118, 438, 118, sw=1.2))
    o.append(_line(310, 118, 310, 65))
    o.append(_rect(338, 48, 72, 32, fill="#eef3fb"))
    o.append(_txt(374, 69, "1/T<sub>I</sub> ∫", 9))
    o.append(_arrow(410, 64, 438, 64))
    o.append(_line(438, 64, 438, 106))
    o.append(_line(310, 118, 310, 175))
    o.append(_rect(338, 158, 72, 32, fill="#eef3fb"))
    o.append(_txt(374, 179, "T<sub>D</sub> d/dt", 9))
    o.append(_arrow(410, 174, 438, 174))
    o.append(_line(438, 174, 438, 130))
    o.append(_sum(450, 118))
    o.append(_arrow(462, 118, 500, 118))
    o.append(_switch(500, 118))
    o.append(_txt(508, 82, "Manually Set", 7.2))
    o.append(_txt(508, 94, "Output", 7.2))
    o.append(_arrow(522, 102, 522, 111))
    o.append(_txt(522, 104, "MAN", 6.8, anchor="end"))
    o.append(_txt(520, 146, "AUTO", 6.8))
    o.append(_arrow(538, 118, 610, 118))
    o.append(_txt(620, 108, "Controller Output", 7.4, anchor="end"))
    o.append(_txt(620, 145, "(Auto or Man)", 7.4, anchor="end"))
    o.append(_txt(620, 157, "(m)", 7.4, anchor="end"))
    return _finish(275, o,
        "Hình 3-5 · Sơ đồ khối của thuật toán PID “ideal”, gồm tỉ lệ, tích phân, vi phân và "
        "công tắc AUTO/MAN.",
        "Figure 3-5 · Block diagram of the “ideal” PID algorithm with proportional, integral "
        "and derivative paths and an AUTO/MAN switch.")


@_reg
def fig_f306():
    """Figure 3-6 · Interactive PID block diagram."""
    o = [_defs()]
    o.append(_txt(52, 108, "Setpoint", 7.8, anchor="start"))
    o.append(_txt(52, 121, "(SP)", 7.8, anchor="start"))
    o.append(_arrow(100, 118, 138, 118))
    o.append(_sum(150, 118))
    o.append(_arrow(150, 156, 150, 130))
    o.append(_txt(126, 181, "Controlled", 7.4, anchor="start"))
    o.append(_txt(126, 193, "Variable", 7.4, anchor="start"))
    o.append(_txt(126, 205, "(CV)", 7.4, anchor="start"))
    o.append(_txt(186, 104, "Error", 7.4))
    o.append(_txt(186, 116, "(e)", 7.4))
    o.append(_arrow(162, 118, 226, 118))
    o.append(_rect(228, 103, 52, 30, fill="#eef3fb"))
    o.append(_txt(254, 123, "K<sub>C</sub>", 9))
    o.append(_line(280, 118, 356, 118, sw=1.2))
    o.append(_line(300, 118, 300, 174))
    o.append(_rect(322, 158, 72, 32, fill="#eef3fb"))
    o.append(_txt(358, 179, "T<sub>D</sub> d/dt", 9))
    o.append(_arrow(394, 174, 356, 174))
    o.append(_line(356, 174, 356, 130))
    o.append(_sum(368, 118))
    o.append(_line(380, 118, 450, 118, sw=1.2))
    o.append(_line(416, 118, 416, 174))
    o.append(_rect(386, 158, 72, 32, fill="#eef3fb"))
    o.append(_txt(422, 179, "1/T<sub>I</sub> ∫", 9))
    o.append(_arrow(458, 174, 450, 174))
    o.append(_line(450, 174, 450, 130))
    o.append(_sum(462, 118))
    o.append(_arrow(474, 118, 508, 118))
    o.append(_switch(508, 118))
    o.append(_txt(516, 82, "Manually Set", 7.2))
    o.append(_txt(516, 94, "Output", 7.2))
    o.append(_arrow(530, 102, 530, 111))
    o.append(_txt(530, 104, "MAN", 6.8, anchor="end"))
    o.append(_txt(528, 146, "AUTO", 6.8))
    o.append(_arrow(546, 118, 612, 118))
    o.append(_txt(622, 108, "Controller Output", 7.2, anchor="end"))
    o.append(_txt(622, 145, "(Auto or Man)", 7.2, anchor="end"))
    o.append(_txt(622, 157, "(m)", 7.2, anchor="end"))
    return _finish(275, o,
        "Hình 3-6 · Sơ đồ khối của thuật toán PID “interactive”, với vi phân và tích phân được "
        "xếp nối tiếp.",
        "Figure 3-6 · Block diagram of the interactive PID algorithm, with derivative and "
        "integral actions in series.")


@_reg
def fig_f307():
    """Figure 3-7 · Parallel PID block diagram."""
    o = [_defs()]
    o.append(_txt(52, 114, "Setpoint", 7.8, anchor="start"))
    o.append(_txt(52, 127, "(SP)", 7.8, anchor="start"))
    o.append(_arrow(100, 124, 138, 124))
    o.append(_sum(150, 124))
    o.append(_arrow(150, 162, 150, 136))
    o.append(_txt(126, 187, "Controlled", 7.4, anchor="start"))
    o.append(_txt(126, 199, "Variable", 7.4, anchor="start"))
    o.append(_txt(126, 211, "(CV)", 7.4, anchor="start"))
    o.append(_txt(186, 110, "Error", 7.4))
    o.append(_txt(186, 122, "(e)", 7.4))
    o.append(_line(162, 124, 278, 124, sw=1.2))
    o.append(_rect(280, 42, 76, 30, fill="#eef3fb"))
    o.append(_txt(318, 62, "K<sub>i</sub> ∫", 9))
    o.append(_rect(280, 109, 76, 30, fill="#eef3fb"))
    o.append(_txt(318, 129, "K<sub>P</sub>", 9))
    o.append(_rect(280, 176, 76, 30, fill="#eef3fb"))
    o.append(_txt(318, 196, "K<sub>D</sub> d/dt", 9))
    o.append(_line(278, 57, 280, 57))
    o.append(_line(278, 124, 280, 124))
    o.append(_line(278, 191, 278, 57))
    o.append(_arrow(356, 57, 438, 57))
    o.append(_arrow(356, 124, 438, 124))
    o.append(_arrow(356, 191, 438, 191))
    o.append(_line(438, 57, 438, 114))
    o.append(_line(438, 191, 438, 134))
    o.append(_sum(450, 124))
    o.append(_arrow(462, 124, 500, 124))
    o.append(_switch(500, 124))
    o.append(_txt(508, 88, "Manually Set", 7.2))
    o.append(_txt(508, 100, "Output", 7.2))
    o.append(_arrow(522, 108, 522, 117))
    o.append(_txt(522, 110, "MAN", 6.8, anchor="end"))
    o.append(_txt(520, 152, "AUTO", 6.8))
    o.append(_arrow(538, 124, 610, 124))
    o.append(_txt(620, 114, "Controller Output", 7.4, anchor="end"))
    o.append(_txt(620, 151, "(Auto or Man)", 7.4, anchor="end"))
    o.append(_txt(620, 163, "(m)", 7.4, anchor="end"))
    return _finish(285, o,
        "Hình 3-7 · Sơ đồ khối của thuật toán song song với hệ số khuếch đại riêng cho từng "
        "chế độ tỉ lệ, tích phân và vi phân.",
        "Figure 3-7 · Block diagram of the parallel PID algorithm with independent gains for "
        "the proportional, integral and derivative modes.")


@_reg
def fig_f308():
    """Figure 3-8 · Proportional and derivative on measurement."""
    o = [_defs()]
    o.append(_txt(52, 110, "Setpoint", 7.8, anchor="start"))
    o.append(_txt(52, 123, "(SP)", 7.8, anchor="start"))
    o.append(_arrow(100, 120, 138, 120))
    o.append(_sum(150, 120))
    o.append(_txt(190, 104, "Error", 7.6))
    o.append(_txt(190, 116, "(e)", 7.6))
    o.append(_arrow(162, 120, 306, 120))
    o.append(_rect(308, 102, 92, 34, fill="#eef3fb"))
    o.append(_txt(354, 124, "K<sub>C</sub> 1/T<sub>I</sub> ∫", 8.4))
    o.append(_arrow(400, 119, 438, 119))
    o.append(_arrow(150, 158, 150, 132))
    o.append(_txt(126, 186, "Controlled", 7.4, anchor="start"))
    o.append(_txt(126, 198, "Variable", 7.4, anchor="start"))
    o.append(_txt(126, 210, "(CV)", 7.4, anchor="start"))
    o.append(_line(150, 176, 150, 196))
    o.append(_line(150, 196, 226, 196))
    o.append(_arrow(226, 196, 226, 166))
    o.append(_rect(202, 136, 48, 30, fill="#eef3fb"))
    o.append(_txt(226, 156, "K<sub>C</sub>", 8.6))
    o.append(_arrow(250, 151, 438, 151))
    o.append(_line(150, 196, 278, 196))
    o.append(_rect(278, 178, 72, 32, fill="#eef3fb"))
    o.append(_txt(314, 199, "T<sub>D</sub> d/dt", 8.6))
    o.append(_arrow(350, 194, 438, 194))
    o.append(_line(438, 119, 438, 184))
    o.append(_sum(450, 155))
    o.append(_arrow(462, 155, 500, 155))
    o.append(_switch(500, 155))
    o.append(_txt(508, 106, "Manually Set", 7.2))
    o.append(_txt(508, 118, "Output", 7.2))
    o.append(_arrow(522, 132, 522, 148))
    o.append(_txt(522, 136, "MAN", 6.8, anchor="end"))
    o.append(_txt(520, 180, "AUTO", 6.8))
    o.append(_arrow(538, 155, 610, 155))
    o.append(_txt(620, 148, "Controller Output", 7.2, anchor="end"))
    o.append(_txt(620, 182, "(Auto or Man)", 7.2, anchor="end"))
    o.append(_txt(620, 194, "(m)", 7.2, anchor="end"))
    return _finish(285, o,
        "Hình 3-8 · Sơ đồ PID “ideal” với chế độ tỉ lệ và vi phân chỉ tác động lên tín hiệu đo, "
        "còn tích phân tác động lên sai số.",
        "Figure 3-8 · Ideal PID diagram with proportional and derivative action on measurement "
        "only and integral action on error.")


@_reg
def fig_f309():
    """Figure 3-9 · Decay ratio definitions."""
    o = [_defs()]
    for px, abnormal in ((40, False), (360, True)):
        o.append(_txt(px + 18, 70, "Setpoint", 7.2, anchor="start"))
        o.append(_txt(px + 18, 82, "(SP)", 7.2, anchor="start"))
        o.append(_txt(px + 18, 94, "Change", 7.2, anchor="start"))
        o.append(_line(px + 74, 190, px + 110, 190, sw=1.2))
        o.append(_line(px + 110, 190, px + 110, 112, sw=1.2))
        o.append(_line(px + 110, 112, px + 296, 112, sw=1.0, color=GREY, dash="3 3"))
        resp = [(px + 110, 190), (px + 138, 174), (px + 162, 92),
                (px + 184, 80), (px + 208, 126), (px + 238, 102),
                (px + 268, 118), (px + 296, 110)]
        o.append(_poly(resp, sw=1.8))
        if abnormal:
            o.append(_txt(px + 200, 72, "A", 8.0))
            o.append(_txt(px + 238, 138, "B", 8.0))
        else:
            o.append(_txt(px + 184, 70, "A", 8.0))
            o.append(_txt(px + 208, 138, "B", 8.0))
        o.append(_arrow(px + 184, 112, px + 184, 80, sw=0.9, color=BLUE))
        o.append(_arrow(px + 208, 112, px + 208, 126, sw=0.9, color=GREEN))
    o.append(_txt(170, 212, "Decay Ratio =", 7.4))
    o.append(_txt(170, 226, "Second deviation from SP", 7.2))
    o.append(_txt(170, 240, "First deviation from SP", 7.2))
    o.append(_txt(170, 254, "= B / A", 7.4))
    o.append(_txt(500, 212, "Decay Ratio =", 7.4))
    o.append(_txt(500, 226, "Second (peak − valley)", 7.2))
    o.append(_txt(500, 240, "First (peak − valley)", 7.2))
    o.append(_txt(500, 254, "= B / A", 7.4))
    o.append(_txt(170, 279, "a. Normal situations", 7.4))
    o.append(_txt(500, 279, "b. Abnormal situations", 7.4))
    o.append(_txt(500, 291, "(also after a disturbance)", 6.8))
    return _finish(310, o,
        "Hình 3-9 · Định nghĩa tỉ lệ suy giảm trong trường hợp bình thường và bất thường; "
        "tỉ lệ bằng B/A.",
        "Figure 3-9 · Decay ratio definitions in normal and abnormal situations; the ratio "
        "is B/A in both cases.")


@_reg
def fig_f310():
    """Figure 3-10 · FOPDT approximation of an open-loop step test."""
    o = [_defs()]
    o.append(_line(110, 170, 530, 170, sw=1.0, color=GREY))
    o.append(_line(110, 70, 530, 70, sw=1.0, color=GREY))
    pts = []
    for i in range(61):
        t = i / 60.0
        v = 1 / (1 + math.exp(-11 * (t - 0.58)))
        pts.append((110 + 420 * t, 170 - 100 * v))
    o.append(_poly(pts, sw=1.8, color=INK))
    o.append(_poly([(110, 170), (250, 170), (520, 70)], sw=1.4, color=GREY, dash="5 4"))
    o.append(_line(100, 70, 100, 170, sw=1.0))
    o.append(_line(96, 70, 104, 70, sw=1.0))
    o.append(_line(96, 170, 104, 170, sw=1.0))
    o.append(_txt(88, 124, "ΔCV", 8.0, anchor="end"))
    o.append(_line(255, 100, 255, 170, sw=1.0))
    o.append(_line(251, 100, 259, 100, sw=1.0))
    o.append(_txt(266, 138, "63% of ΔCV", 7.2, anchor="start"))
    o.append(_line(110, 182, 250, 182, sw=1.0))
    o.append(_line(110, 178, 110, 186, sw=1.0))
    o.append(_line(250, 178, 250, 186, sw=1.0))
    o.append(_txt(180, 196, "T<sub>d</sub>", 7.8))
    o.append(_line(250, 210, 520, 210, sw=1.0))
    o.append(_line(250, 206, 250, 214, sw=1.0))
    o.append(_line(520, 206, 520, 214, sw=1.0))
    o.append(_txt(385, 224, "τ<sub>p</sub>", 7.8))
    o.append(_txt(556, 100, "K<sub>p</sub> = ΔCV / Δm", 7.8, anchor="start"))
    o.append(_txt(556, 116, "(Both ΔCV and Δm", 7.0, anchor="start"))
    o.append(_txt(556, 128, "must be in percent", 7.0, anchor="start"))
    o.append(_txt(556, 140, "of span)", 7.0, anchor="start"))
    o.append(_txt(200, 246, "True response: solid line", 7.2, anchor="start"))
    o.append(_txt(200, 258, "Approximate response: dashed line", 7.2, anchor="start"))
    o.append(_line(110, 320, 530, 320, sw=1.0, color=GREY))
    o.append(_line(250, 320, 250, 278, sw=1.6))
    o.append(_line(250, 278, 530, 278, sw=1.6))
    o.append(_line(238, 278, 238, 320, sw=1.0))
    o.append(_line(234, 278, 242, 278, sw=1.0))
    o.append(_line(234, 320, 242, 320, sw=1.0))
    o.append(_txt(228, 302, "Δm", 8.0, anchor="end"))
    o.append(_txt(400, 302, "Controller Output (Manual Mode)", 7.8))
    return _finish(345, o,
        "Hình 3-10 · Xấp xỉ đáp ứng vòng hở bằng mô hình FOPDT với Kp, Td và τp; đường liền "
        "là đáp ứng thật, đường đứt nét là mô hình xấp xỉ.",
        "Figure 3-10 · Open-loop response approximated by a FOPDT model with Kp, Td and τp; "
        "the solid line is the true response and the dashed line the approximation.")


@_reg
def fig_f311():
    """Figure 3-11 · Relay test oscillation."""
    o = [_defs()]
    o.append(_line(110, 110, 600, 110, sw=1.0, color=GREY))
    pts = []
    for i in range(101):
        t = i / 100.0
        x = 110 + 490 * t
        y = 110 - 30 * math.sin(2 * math.pi * 3 * t)
        pts.append((x, y))
    o.append(_poly(pts, sw=1.8))
    o.append(_line(80, 80, 80, 140, sw=1.0))
    o.append(_line(76, 80, 84, 80, sw=1.0))
    o.append(_line(76, 140, 84, 140, sw=1.0))
    o.append(_txt(70, 114, "ΔCV", 8.0, anchor="end"))
    o.append(_line(288, 52, 428, 52, sw=1.0))
    o.append(_line(288, 48, 288, 58, sw=1.0))
    o.append(_line(428, 48, 428, 58, sw=1.0))
    o.append(_txt(358, 44, "P<sub>U</sub>", 8.0))
    wave = [(110, 250), (150, 250), (150, 205), (220, 205), (220, 250),
            (290, 250), (290, 205), (360, 205), (360, 250), (430, 250),
            (430, 205), (500, 205), (500, 250), (570, 250), (570, 205),
            (600, 205)]
    o.append(_poly(wave, sw=1.5))
    o.append(_txt(100, 209, "m(max)", 7.4, anchor="end"))
    o.append(_txt(100, 254, "m(min)", 7.4, anchor="end"))
    o.append(_line(112, 205, 112, 250, sw=1.0))
    o.append(_line(108, 205, 116, 205, sw=1.0))
    o.append(_line(108, 250, 116, 250, sw=1.0))
    o.append(_txt(134, 232, "Δm", 7.8))
    return _finish(290, o,
        "Hình 3-11 · Dao động của biến được điều khiển và đầu ra đóng–ngắt của bộ điều khiển "
        "trong thử nghiệm relay, với chu kì PU.",
        "Figure 3-11 · Oscillating controlled variable and on-off controller output in a "
        "relay test, with period PU.")


@_reg
def fig_f312():
    """Figure 3-12 · Ratio control strategy."""
    o = [_defs()]
    o.append(_line(100, 80, 580, 80, sw=1.5))
    o.append(_arrow(570, 80, 590, 80, sw=1.5))
    o.append(_orifice(350, 80))
    o.append(_txt(350, 52, '"Wild" Flow', 8.4))
    o.append(_bub(350, 124, "FT"))
    o.append(_arrow(350, 139, 350, 162))
    o.append(_rect(333, 164, 34, 34, fill="#eef3fb"))
    o.append(_txt(350, 187, "×", 12))
    for i, ln in enumerate(("Ratio set by", "Operator or by", "the Output of a",
                            "Feedback", "Controller")):
        o.append(_txt(80, 152 + i * 13, ln, 7.2, anchor="start"))
    o.append(_arrow(228, 181, 331, 181, color=BLUE))
    o.append(_arrow(350, 198, 350, 224))
    o.append(_bub(350, 240, "FFC"))
    o.append(_arrow(350, 255, 350, 280))
    o.append(_line(100, 290, 580, 290, sw=1.5))
    o.append(_arrow(570, 290, 590, 290, sw=1.5))
    o.append(_orifice(250, 290))
    o.append(_valve(350, 290))
    o.append(_bub(250, 252, "FT"))
    o.append(_sig(250, 237, 322, 240))
    o.append(_txt(350, 318, "Controlled Flow", 8.0))
    return _finish(335, o,
        "Hình 3-12 · Chiến lược điều khiển tỉ lệ: lưu lượng “wild” dẫn nhịp, FT đo và khâu nhân "
        "đặt tỉ lệ cho FFC điều khiển lưu lượng phụ.",
        "Figure 3-12 · Ratio control strategy: the wild flow sets the pace, FT measurement and "
        "a multiplier set the ratio for the FFC on the controlled flow.")


@_reg
def fig_f313():
    """Figure 3-13 · Cascade control example."""
    o = [_defs()]
    o.append(_line(100, 200, 600, 200, sw=1.5))
    o.append(_arrow(590, 200, 610, 200, sw=1.5))
    o.append(_txt(105, 190, "Process", 7.6, anchor="start"))
    o.append(_circle(400, 200, 45, fill="#ffffff"))
    o.append(_path("M374,178 L425,200 L374,222", sw=1.3))
    o.append(_line(100, 145, 400, 145, sw=1.4))
    o.append(_txt(105, 135, "Hot Oil", 7.6, anchor="start"))
    o.append(_valve(250, 145))
    o.append(_bub(200, 110, "FT"))
    o.append(_bub(250, 90, "FC"))
    o.append(_sig(200, 95, 235, 90))
    o.append(_sig(265, 90, 250, 130))
    o.append(_bub(520, 170, "TT"))
    o.append(_bub(520, 115, "TC"))
    o.append(_sig(520, 155, 520, 130))
    o.append(_sig(505, 115, 280, 115))
    o.append(_sig(280, 115, 250, 115))
    o.append(_txt(290, 88, "Secondary", 7.2, anchor="start"))
    o.append(_txt(290, 100, "Controller", 7.2, anchor="start"))
    o.append(_txt(490, 72, "Primary", 7.2, anchor="start"))
    o.append(_txt(490, 84, "Controller", 7.2, anchor="start"))
    return _finish(265, o,
        "Hình 3-13 · Ví dụ điều khiển tầng: TC đầu ra đặt giá trị cho FC lưu lượng dầu nóng, "
        "FC nhanh hơn sẽ xử lý nhiễu áp suất cấp dầu.",
        "Figure 3-13 · Cascade control example: the outlet TC sets the hot-oil FC setpoint, "
        "and the faster flow loop handles supply-pressure disturbances.")


@_reg
def fig_f314():
    """Figure 3-14 · Combined feedback-feedforward with dynamic compensation."""
    o = [_defs()]
    o.append(_line(100, 230, 600, 230, sw=1.5))
    o.append(_arrow(590, 230, 610, 230, sw=1.5))
    o.append(_txt(105, 220, "Process", 7.6, anchor="start"))
    o.append(_circle(420, 230, 42, fill="#ffffff"))
    o.append(_path("M396,209 L444,230 L396,251", sw=1.3))
    o.append(_line(100, 170, 420, 170, sw=1.4))
    o.append(_txt(105, 160, "Hot Oil", 7.6, anchor="start"))
    o.append(_valve(360, 170))
    o.append(_bub(160, 136, "FT"))
    o.append(_rect(140, 88, 42, 32, fill="#eef3fb"))
    o.append(_txt(161, 109, "DC", 8.6))
    o.append(_arrow(160, 121, 160, 120))
    o.append(_sig(160, 88, 333, 88))
    o.append(_rect(333, 72, 34, 34, fill="#eef3fb"))
    o.append(_txt(350, 95, "×", 12))
    o.append(_bub(350, 136, "FC"))
    o.append(_sig(350, 106, 350, 121))
    o.append(_sig(367, 89, 367, 130))
    o.append(_bub(560, 200, "TT"))
    o.append(_bub(560, 140, "TC"))
    o.append(_sig(560, 185, 560, 155))
    o.append(_sig(545, 140, 385, 140))
    o.append(_sig(385, 140, 350, 140))
    o.append(_txt(250, 82, "Secondary", 7.2, anchor="start"))
    o.append(_txt(250, 94, "Controller", 7.2, anchor="start"))
    o.append(_txt(488, 96, "Primary", 7.2, anchor="start"))
    o.append(_txt(488, 108, "Controller", 7.2, anchor="start"))
    o.append(_txt(80, 70, "Dynamic", 7.2, anchor="start"))
    o.append(_txt(80, 82, "Compensation", 7.2, anchor="start"))
    return _finish(275, o,
        "Hình 3-14 · Điều khiển phản hồi và trước nhìn kết hợp: tín hiệu lưu lượng quy trình qua "
        "bù động động học DC để đặt tỉ lệ cho vòng dầu nóng.",
        "Figure 3-14 · Combined feedback-feedforward control: the process flow signal passes "
        "through dynamic compensation DC to set the hot-oil ratio.")


@_reg
def fig_f315():
    """Figure 3-15 · Generic feedback-feedforward structure."""
    o = [_defs()]
    o.append(_rect(300, 62, 260, 122, fill="none", dash="6 4", stroke=GREY))
    o.append(_txt(430, 56, "PROCESS", 7.8))
    o.append(_txt(60, 92, "Disturbance", 7.6, anchor="start"))
    o.append(_arrow(140, 100, 328, 100, color=BLUE))
    o.append(_rect(330, 82, 72, 36, fill="#eef3fb"))
    o.append(_txt(366, 105, "A(s)", 9))
    o.append(_arrow(402, 100, 500, 100))
    o.append(_rect(330, 142, 72, 36, fill="#eef3fb"))
    o.append(_txt(366, 165, "B(s)", 9))
    o.append(_arrow(402, 160, 500, 160))
    o.append(_sum(512, 130))
    o.append(_arrow(524, 130, 620, 130))
    o.append(_txt(628, 116, "Controlled", 7.4, anchor="end"))
    o.append(_txt(628, 128, "Variable", 7.4, anchor="end"))
    o.append(_line(150, 100, 150, 208))
    o.append(_rect(170, 190, 72, 36, fill="#eef3fb"))
    o.append(_txt(206, 213, "C(s)", 9))
    o.append(_txt(206, 244, "Feedforward", 7.0))
    o.append(_txt(206, 256, "Controller", 7.0))
    o.append(_arrow(242, 208, 286, 208))
    o.append(_sum(298, 208))
    o.append(_arrow(310, 208, 330, 160))
    o.append(_txt(312, 184, "Control", 7.0, anchor="start"))
    o.append(_txt(312, 196, "Effort", 7.0, anchor="start"))
    o.append(_line(512, 142, 512, 272))
    o.append(_rect(450, 254, 74, 36, fill="#eef3fb"))
    o.append(_txt(487, 277, "PID", 9))
    o.append(_txt(487, 308, "Feedback", 7.0))
    o.append(_txt(487, 320, "Controller", 7.0))
    o.append(_arrow(450, 272, 298, 272))
    o.append(_arrow(298, 272, 298, 220))
    return _finish(335, o,
        "Hình 3-15 · Cấu trúc phản hồi – trước nhìn tổng quát với A(s), B(s), C(s), bộ PID và "
        "điểm cộng tín hiệu.",
        "Figure 3-15 · Generic feedback-feedforward structure with A(s), B(s), C(s), the PID "
        "controller and signal junction.")


@_reg
def fig_f316():
    """Figure 3-16 · 2x2 decoupled process."""
    o = [_defs()]
    o.append(_txt(296, 46, "Decoupler", 7.6))
    o.append(_txt(296, 58, "Elements", 7.6))
    o.append(_txt(535, 56, "PROCESS", 7.8))
    o.append(_rect(450, 70, 190, 268, fill="none", dash="6 4", stroke=GREY))
    for cy, tag in ((130, "#1"), (292, "#2")):
        o.append(_txt(42, cy - 5, "SP " + tag, 7.6, anchor="start"))
        o.append(_bub(100, cy, "PID", tag, r=18, size=7.4))
        o.append(_arrow(118, cy, 238, cy))
    o.append(_rect(250, 150, 72, 34, fill="#eef3fb"))
    o.append(_txt(286, 171, "D<sub>12</sub>(s)", 8.2))
    o.append(_rect(250, 250, 72, 34, fill="#eef3fb"))
    o.append(_txt(286, 271, "D<sub>21</sub>(s)", 8.2))
    o.append(_line(238, 130, 250, 130))
    o.append(_line(238, 167, 250, 167))
    o.append(_line(322, 167, 372, 167))
    o.append(_line(372, 167, 372, 142))
    o.append(_line(238, 292, 250, 292))
    o.append(_line(238, 267, 250, 267))
    o.append(_line(322, 267, 372, 267))
    o.append(_line(372, 267, 372, 280))
    o.append(_sum(386, 130))
    o.append(_sum(386, 292))
    o.append(_arrow(398, 130, 462, 130))
    o.append(_arrow(398, 292, 462, 292))
    for y, lab in ((104, "P<sub>11</sub>(s)"), (164, "P<sub>12</sub>(s)"),
                   (224, "P<sub>21</sub>(s)"), (284, "P<sub>22</sub>(s)")):
        o.append(_rect(464, y, 76, 32, fill="#eef3fb"))
        o.append(_txt(502, y + 21, lab, 8.2))
    o.append(_line(398, 130, 398, 180))
    o.append(_line(398, 180, 464, 180))
    o.append(_line(398, 292, 398, 240))
    o.append(_line(398, 240, 464, 240))
    o.append(_line(540, 120, 596, 120))
    o.append(_line(540, 180, 596, 180))
    o.append(_line(540, 240, 596, 240))
    o.append(_line(540, 300, 596, 300))
    o.append(_sum(606, 140))
    o.append(_sum(606, 270))
    o.append(_arrow(618, 140, 650, 140))
    o.append(_arrow(618, 270, 650, 270))
    o.append(_txt(652, 136, "CV #1", 7.4, anchor="end"))
    o.append(_txt(652, 266, "CV #2", 7.4, anchor="end"))
    o.append(_line(650, 140, 650, 330))
    o.append(_line(650, 270, 650, 330))
    o.append(_line(650, 330, 100, 330))
    o.append(_line(100, 330, 100, 310))
    o.append(_line(650, 330, 100, 350))
    o.append(_line(100, 350, 100, 310))
    o.append(_txt(630, 205, "Controlled", 7.2, anchor="start"))
    o.append(_txt(630, 217, "Variables", 7.2, anchor="start"))
    return _finish(375, o,
        "Hình 3-16 · Quy trình 2×2 với bốn phần tử Pij và các khử ghép D12, D21 để mỗi vòng "
        "điều khiển chỉ tác động lên một biến.",
        "Figure 3-16 · A 2x2 process with four Pij elements and D12/D21 decouplers so each "
        "feedback loop affects only one controlled variable.")


@_reg
def fig_f317():
    """Figure 3-17 · Selector (override) control."""
    o = [_defs()]
    o.append(_poly([(200, 70), (200, 118), (170, 148), (400, 148), (400, 72),
                    (372, 72), (372, 118)], fill="#ffffff", sw=1.2, close=True))
    o.append(_line(230, 148, 290, 208, sw=1.1))
    o.append(_line(240, 208, 400, 208, sw=1.1))
    o.append(_arrow(570, 208, 590, 208, sw=1.2))
    o.append(_bub(450, 112, "TC"))
    o.append(_txt(488, 96, "Tube Temperature", 7.4, anchor="start"))
    o.append(_txt(488, 108, "Controller", 7.4, anchor="start"))
    o.append(_bub(520, 172, "TC"))
    o.append(_txt(548, 162, "Outlet Temperature", 7.2, anchor="start"))
    o.append(_txt(548, 174, "Controller", 7.2, anchor="start"))
    o.append(_line(290, 208, 290, 252, sw=1.3))
    o.append(_valve(290, 262))
    o.append(_txt(290, 302, "Fuel", 7.8))
    o.append(_rect(392, 258, 40, 34, fill="#eef3fb"))
    o.append(_txt(412, 281, "&lt;", 12))
    o.append(_sig(450, 127, 430, 258))
    o.append(_sig(520, 187, 430, 258))
    o.append(_sig(412, 258, 412, 225, dash="4 3", color=GREEN))
    o.append(_sig(430, 258, 450, 127, dash="4 3", color=GREEN))
    o.append(_txt(400, 316, "Low Signal", 7.4))
    o.append(_txt(400, 328, "Selector", 7.4))
    o.append(_txt(560, 232, "External Reset", 7.0, anchor="start"))
    o.append(_txt(560, 244, "(dashed line)", 7.0, anchor="start"))
    o.append(_txt(560, 256, "if used", 7.0, anchor="start"))
    return _finish(345, o,
        "Hình 3-17 · Bộ chọn tín hiệu thấp cho phép bộ điều khiển nhiệt độ ống lấn át bộ điều "
        "khiển nhiệt độ đầu ra, kèm đường phản hồi đặt lại ngoài (đứt nét).",
        "Figure 3-17 · Low-signal selector lets the tube-temperature controller override the "
        "outlet-temperature controller, with optional external reset feedback shown dashed.")


__all__ = ["FIGS"] + sorted(FIGS)
