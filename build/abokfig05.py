# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 5, Analog Communications (PDF pp. 70-82).

All nine printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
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
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


def _resv(x, y0, y1, label="", amp=7, color=INK):
    pts = [(x, y0)]
    y = y0 + 6
    while y < y1 - 6:
        pts.append((x - amp if len(pts) % 2 else x + amp, y))
        y += 9
    pts.append((x, y1))
    o = [_poly(pts, sw=1.1, color=color)]
    if label:
        o.append(_txt(x + 14, (y0 + y1) / 2 + 2, label, 8.0, anchor="start", color=color))
    return "".join(o)


def _resh(x0, x1, y, label="", amp=7, color=INK):
    pts = [(x0, y)]
    x = x0 + 6
    while x < x1 - 6:
        pts.append((x, y - amp if len(pts) % 2 else y + amp))
        x += 9
    pts.append((x1, y))
    o = [_poly(pts, sw=1.1, color=color)]
    if label:
        o.append(_txt((x0 + x1) / 2, y - 12, label, 8.0, color=color))
    return "".join(o)


def _box(x, y, w, h, label, fill="#eef3fb", size=8.0):
    o = [_rect(x, y, w, h, fill=fill, sw=1.1)]
    for i, ln in enumerate(label.split("\n")):
        o.append(_txt(x + w / 2.0, y + h / 2.0 + 3 + (i - (len(label.split("\n")) - 1) / 2.0) * (size + 2),
                      ln, size))
    return "".join(o)


def _ground(x, y):
    return (_line(x, y - 8, x, y, sw=1.1)
            + _line(x - 10, y, x + 10, y, sw=1.1)
            + _line(x - 6, y + 4, x + 6, y + 4, sw=1.1)
            + _line(x - 2, y + 8, x + 2, y + 8, sw=1.1))


def _valve(x, y, s=12):
    return _poly([(x - s, y - s), (x + s, y + s), (x + s, y - s), (x - s, y + s)],
                 fill="#f6e6c8", sw=1.0, close=True)


@_reg
def fig_f501():
    """Figure 5-1 · Self-actuating controller."""
    o = [_defs()]
    o.append(_rect(80, 185, 520, 40, fill="#f0f3f5", sw=1.3))
    o.append(_arrow(100, 205, 340, 205, color=BLUE, sw=1.2))
    o.append(_rect(382, 177, 88, 56, fill="#e4e9ed", sw=1.2))
    o.append(_rect(410, 140, 32, 37, fill="#eef3f7", sw=1.1))
    o.append(_rect(392, 120, 68, 20, fill="#d9e2ea", sw=1.1))
    o.append(_line(426, 120, 426, 140, sw=1.2))
    o.append(_rect(174, 158, 12, 27, fill="#d9e2ea", sw=1.1))
    o.append(_path("M180,158 C150,96 228,68 300,74 C372,80 426,84 426,120",
                   sw=1.4, color=INK))
    o.append(_txt(130, 142, "Filled-element", 8.0, anchor="start"))
    o.append(_txt(130, 154, "Thermowell", 8.0, anchor="start"))
    o.append(_txt(426, 258, "Control Valve", 8.4))
    return _finish(280, o,
        "Hình 5-1 · Bộ tự tác động: đầu đo nhúng trực tiếp trong đường ống và ống mao dẫn nối "
        "tới cơ cấu chấp hành của van.",
        "Figure 5-1 · Self-actuating controller with a filled thermowell in the pipe and a "
        "capillary tube connected directly to the valve actuator.")


@_reg
def fig_f502():
    """Figure 5-2 · Pneumatic analog transmission."""
    o = [_defs()]
    o.append(_rect(100, 272, 480, 28, fill="#f0f3f5", sw=1.3))
    o.append(_rect(140, 214, 40, 38, fill="#eef3fb", sw=1.1))
    o.append(_line(160, 252, 160, 272, sw=1.1))
    o.append(_rect(300, 62, 52, 82, fill="#eef3fb", sw=1.3))
    o.append(_poly([(326, 78), (338, 100), (314, 100)], fill="#111111", sw=0.8, close=True))
    o.append(_rect(402, 226, 48, 30, fill="#eef3fb", sw=1.1))
    o.append(_rect(470, 206, 40, 34, fill="#e4e9ed", sw=1.1))
    o.append(_rect(476, 240, 28, 16, fill="#f6e6c8", sw=1.1))
    o.append(_line(160, 214, 160, 190))
    o.append(_path("M160,190 C190,160 240,166 300,110", sw=1.2, color=BLUE))
    o.append(_path("M326,144 C326,172 340,186 402,226", sw=1.2, color=BLUE))
    o.append(_path("M402,241 C440,268 460,260 470,240", sw=1.2, color=GREEN))
    o.append(_path("M490,206 C490,178 466,178 452,226", sw=1.2, color=GREY))
    o.append(_path("M170,290 C240,290 340,280 402,248", sw=1.2, color=GREEN))
    o.append(_txt(370, 74, "Pneumatic", 8.4, anchor="start"))
    o.append(_txt(370, 88, "Controller", 8.4, anchor="start"))
    o.append(_txt(370, 158, "Controller Output", 7.4, anchor="start"))
    o.append(_txt(370, 170, "Transmission", 7.4, anchor="start"))
    o.append(_txt(196, 168, "PV Transmission", 7.6))
    o.append(_txt(220, 202, "3-15 psi or", 7.6))
    o.append(_txt(220, 214, "20-100 kPa", 7.6))
    o.append(_txt(120, 230, "Transmitter", 7.8, anchor="end"))
    o.append(_txt(268, 266, "High Pressure Air", 7.4))
    o.append(_txt(330, 244, "Control Valve", 7.2, anchor="end"))
    o.append(_txt(330, 256, "Positioner", 7.2, anchor="end"))
    o.append(_txt(520, 194, "Valve position air", 7.2, anchor="start"))
    o.append(_txt(520, 206, "pressure", 7.2, anchor="start"))
    o.append(_txt(524, 230, "Control Valve", 7.2, anchor="start"))
    o.append(_txt(524, 242, "Actuator/Motor", 7.2, anchor="start"))
    o.append(_txt(490, 314, "Control Valve", 8.4))
    return _finish(330, o,
        "Hình 5-2 · Truyền tín hiệu tương tự khí nén: máy phát, bộ điều khiển, vị trí van và "
        "khí áp suất cao.",
        "Figure 5-2 · Pneumatic analog transmission with transmitter, controller, valve "
        "positioner and high-pressure air.")


@_reg
def fig_f503():
    """Figure 5-3 · Electronic analog transmission."""
    o = [_defs()]
    o.append(_rect(100, 272, 480, 28, fill="#f0f3f5", sw=1.3))
    o.append(_rect(140, 214, 40, 38, fill="#eef3fb", sw=1.1))
    o.append(_line(160, 252, 160, 272, sw=1.1))
    o.append(_rect(300, 62, 52, 82, fill="#eef3fb", sw=1.3))
    o.append(_poly([(326, 78), (338, 100), (314, 100)], fill="#111111", sw=0.8, close=True))
    o.append(_rect(402, 226, 48, 30, fill="#eef3fb", sw=1.1))
    o.append(_rect(470, 206, 40, 34, fill="#e4e9ed", sw=1.1))
    o.append(_rect(476, 240, 28, 16, fill="#f6e6c8", sw=1.1))
    o.append(_path("M160,214 C160,176 220,180 300,116", sw=1.2, color=BLUE, dash="5 4"))
    o.append(_path("M326,144 C326,180 350,190 402,226", sw=1.2, color=BLUE, dash="5 4"))
    o.append(_path("M402,241 C440,268 460,260 470,240", sw=1.2, color=GREEN))
    o.append(_path("M490,206 C490,178 466,178 452,226", sw=1.2, color=GREY))
    o.append(_path("M170,290 C240,290 340,280 402,248", sw=1.2, color=GREEN))
    o.append(_txt(370, 74, "Electronic", 8.4, anchor="start"))
    o.append(_txt(370, 88, "Controller", 8.4, anchor="start"))
    o.append(_txt(370, 158, "Controller Output", 7.4, anchor="start"))
    o.append(_txt(370, 170, "Transmission", 7.4, anchor="start"))
    o.append(_txt(196, 168, "PV Transmission", 7.6))
    o.append(_txt(236, 202, "4-20 mA DC", 7.8))
    o.append(_txt(120, 230, "Transmitter", 7.8, anchor="end"))
    o.append(_txt(268, 266, "High Pressure Air", 7.4))
    o.append(_txt(330, 244, "Control Valve", 7.2, anchor="end"))
    o.append(_txt(330, 256, "Positioner", 7.2, anchor="end"))
    o.append(_txt(520, 194, "Valve position air", 7.2, anchor="start"))
    o.append(_txt(520, 206, "pressure", 7.2, anchor="start"))
    o.append(_txt(524, 230, "Control Valve", 7.2, anchor="start"))
    o.append(_txt(524, 242, "Actuator/Motor", 7.2, anchor="start"))
    o.append(_txt(490, 314, "Control Valve", 8.4))
    return _finish(330, o,
        "Hình 5-3 · Truyền tín hiệu tương tự điện tử: tín hiệu 4–20 mA DC trên hai dây dẫn đến "
        "vị trí van điều khiển.",
        "Figure 5-3 · Electronic analog transmission using a 4-20 mA DC signal on two wires "
        "to the control valve positioner.")


@_reg
def fig_f504():
    """Figure 5-4 · Loop-powered devices."""
    o = [_defs()]
    o.append(_rect(100, 250, 480, 30, fill="#f0f3f5", sw=1.3))
    o.append(_rect(140, 216, 38, 32, fill="#eef3fb", sw=1.1))
    o.append(_line(159, 248, 159, 250, sw=1.1))
    o.append(_circle(200, 160, 28, fill="#ffffff", sw=1.3))
    o.append(_arrow(200, 160, 216, 143, sw=1.6))
    o.append(_box(310, 92, 52, 68, "Panel-Mounted\nController/\nIndicator", size=6.6))
    o.append(_rect(500, 124, 58, 52, fill="#eef3fb", sw=1.2))
    o.append(_circle(529, 148, 10, fill="#ffffff", sw=1.1))
    o.append(_line(523, 142, 535, 154, sw=1.0))
    o.append(_line(535, 142, 523, 154, sw=1.0))
    o.append(_rect(470, 220, 56, 38, fill="#e4e9ed", sw=1.1))
    o.append(_rect(486, 258, 24, 12, fill="#f6e6c8", sw=1.1))
    o.append(_path("M159,216 C159,196 176,188 200,188", sw=1.2))
    o.append(_path("M228,160 C258,160 280,170 310,146", sw=1.2))
    o.append(_path("M336,146 C390,146 440,150 500,148", sw=1.2))
    o.append(_path("M500,148 C452,206 360,238 178,232", sw=1.2))
    o.append(_path("M362,150 C400,150 420,176 470,230", sw=1.2, color=BLUE))
    o.append(_txt(140, 124, "Field", 7.8, anchor="end"))
    o.append(_txt(140, 136, "Indicator", 7.8, anchor="end"))
    o.append(_txt(132, 220, "Field", 7.6, anchor="end"))
    o.append(_txt(132, 232, "Transmitter", 7.6, anchor="end"))
    o.append(_txt(374, 100, "Panel-Mounted", 7.2, anchor="start"))
    o.append(_txt(374, 112, "Controller/Indicator", 7.2, anchor="start"))
    o.append(_txt(568, 130, "24 vDC", 7.6, anchor="start"))
    o.append(_txt(568, 142, "Power Supply", 7.6, anchor="start"))
    return _finish(300, o,
        "Hình 5-4 · Các thiết bị cấp nguồn qua vòng lặp 4–20 mA: nguồn 24 V, bộ điều khiển, "
        "chỉ thị tại hiện trường, máy phát và van.",
        "Figure 5-4 · Loop-powered devices on a 4-20 mA loop: 24 V supply, panel controller, "
        "field indicator, field transmitter and control valve.")


@_reg
def fig_f505():
    """Figure 5-5 · Wet leg."""
    o = [_defs()]
    o.append(_rect(200, 50, 130, 190, fill="#eef3f7", sw=1.4))
    o.append(_rect(202, 160, 126, 78, fill="#c6d6e2", sw=0))
    o.append(_line(202, 160, 328, 160, sw=1.0, color=BLUE))
    o.append(_txt(265, 88, "vapor", 7.8))
    o.append(_txt(265, 100, "pressure", 7.8))
    o.append(_txt(188, 86, "100%", 7.8, anchor="end"))
    o.append(_txt(188, 210, "0%", 7.8, anchor="end"))
    o.append(_path("M330,212 L390,212 L390,240", sw=1.2))
    o.append(_path("M330,60 L466,60 L466,240", sw=1.2, color=GREEN))
    o.append(_circle(410, 250, 20, fill="#ffffff", sw=1.3))
    o.append(_txt(410, 254, "dP", 8.0))
    o.append(_txt(396, 235, "Hi", 7.6, anchor="end"))
    o.append(_txt(430, 235, "Lo", 7.6, anchor="start"))
    o.append(_txt(428, 130, "wet leg", 8.0, anchor="start", color=GREEN))
    o.append(_txt(410, 290, "dP Transmitter", 8.2))
    return _finish(310, o,
        "Hình 5-5 · Bình áp lực với cột ẩm nối vào cổng thấp của máy phát áp suất chênh; "
        "cổng cao nối ở đáy bình.",
        "Figure 5-5 · Pressurized vessel with a wet leg connected to the low side of a "
        "differential-pressure transmitter and a process tap to the high side.")


@_reg
def fig_f506():
    """Figure 5-6 · Weighted resistor network."""
    o = [_defs()]
    bits = [("LSB", "1", "0", "8R", 140), ("", "2", "0", "4R", 250),
            ("", "4", "0", "2R", 360), ("MSB", "8", "1", "R", 470)]
    for top, weight, bit, res, x in bits:
        if top:
            o.append(_txt(x + 25, 52, top, 7.8))
        o.append(_txt(x + 25, 66, weight, 7.8))
        o.append(_rect(x, 72, 50, 34, fill="#eef3fb", sw=1.1))
        o.append(_txt(x + 25, 95, bit, 11))
        o.append(_resv(x + 25, 106, 214, res))
    o.append(_line(140, 214, 495, 214, sw=1.3))
    o.append(_resv(495, 214, 264, "R"))
    o.append(_ground(495, 272))
    o.append(_line(495, 214, 560, 214, sw=1.0))
    o.append(_line(560, 214, 560, 264, sw=1.0))
    o.append(_txt(572, 240, "Vout", 8.4, anchor="start"))
    return _finish(290, o,
        "Hình 5-6 · Mạng điện trở trọng số cho D/A bốn bit: các khoá 0 0 0 1 và điện trở "
        "8R, 4R, 2R, R.",
        "Figure 5-6 · Weighted resistor network for a four-bit D/A converter with switches "
        "0 0 0 1 and resistors 8R, 4R, 2R and R.")


@_reg
def fig_f507():
    """Figure 5-7 · R-2R ladder."""
    o = [_defs()]
    o.append(_txt(68, 76, "Vref", 8.0, anchor="start"))
    o.append(_line(100, 86, 160, 86, sw=1.2))
    for i, (top, bit, x) in enumerate((("LSB", "0", 160), ("", "0", 270), ("MSB", "1", 380))):
        if top:
            o.append(_txt(x + 25, 52, top, 7.8))
        o.append(_rect(x, 68, 50, 34, fill="#eef3fb", sw=1.1))
        o.append(_txt(x + 25, 91, bit, 11))
        o.append(_resv(x + 25, 102, 172, "2R"))
    o.append(_resh(185, 295, 172, "R"))
    o.append(_resh(295, 405, 172, "R"))
    o.append(_resv(405, 172, 246, "2R"))
    o.append(_ground(405, 254))
    o.append(_line(405, 172, 452, 172, sw=1.0))
    o.append(_txt(462, 176, "V out", 8.4, anchor="start"))
    for i, ln in enumerate(("Switch = 1, 5V", "Switch = 0, 0V", "0V is Ground")):
        o.append(_txt(500, 92 + i * 14, ln, 7.4, anchor="start"))
    return _finish(280, o,
        "Hình 5-7 · Thang R-2R ba bit với Vref, các khoá 0 0 1, hai điện trở R và đầu ra Vout.",
        "Figure 5-7 · Three-bit R-2R ladder with Vref, switches 0 0 1, two R resistors and "
        "a Vout output.")


@_reg
def fig_f508():
    """Figure 5-8 · Successive approximation block diagram."""
    o = [_defs()]
    o.append(_box(60, 92, 110, 42, "signal\nconditioning", size=7.2))
    o.append(_box(202, 92, 100, 42, "low-pass\nfilter", size=7.2))
    o.append(_box(334, 92, 100, 42, "sample\nand hold", size=7.2))
    o.append(_poly([(480, 92), (480, 138), (548, 115)], fill="#ffffff", sw=1.2, close=True))
    o.append(_txt(476, 104, "+", 8.0, anchor="end"))
    o.append(_txt(476, 132, "−", 8.0, anchor="end"))
    o.append(_txt(514, 82, "comparator", 8.0))
    o.append(_box(452, 148, 100, 40, "D/A", size=9.0))
    o.append(_box(452, 202, 100, 42, "timing and\ncontrol", size=7.4))
    o.append(_box(452, 258, 100, 38, "output\nregister", size=7.4))
    o.append(_line(170, 113, 202, 113, sw=1.2))
    o.append(_line(302, 113, 334, 113, sw=1.2))
    o.append(_line(434, 113, 480, 113, sw=1.2))
    o.append(_path("M548,115 L596,115 L596,222 L552,222", sw=1.2))
    o.append(_path("M480,126 L452,126 L452,148", sw=1.2))
    o.append(_line(502, 188, 502, 202, sw=1.2))
    o.append(_line(502, 244, 502, 258, sw=1.2))
    o.append(_line(552, 222, 560, 222, sw=1.0))
    return _finish(310, o,
        "Hình 5-8 · Sơ đồ khối chuyển đổi xấp xỉ liên tiếp gồm lọc, giữ mẫu, bộ so sánh, D/A, "
        "điều khiển thời gian và thanh ghi đầu ra.",
        "Figure 5-8 · Successive-approximation A/D block diagram with filter, sample and hold, "
        "comparator, D/A reference, timing control and output register.")


@_reg
def fig_f509():
    """Figure 5-9 · Flash A/D conversion."""
    o = [_defs()]
    o.append(_txt(60, 76, "Reference", 7.6, anchor="start"))
    o.append(_txt(60, 88, "Voltage", 7.6, anchor="start"))
    o.append(_line(132, 84, 170, 84, sw=1.2))
    x = 170
    taps = []
    for i in range(5):
        taps.append(84 + i * 36)
        if i < 4:
            o.append(_resv(x, 84 + i * 36, 84 + (i + 1) * 36, amp=5))
    o.append(_ground(x, 240))
    for i in range(4):
        y = taps[i] + 10
        o.append(_path("M182,%d L236,%d L182,%d Z" % (y - 14, y, y + 14),
                       fill="#ffffff", sw=1.1))
        o.append(_line(236, y, 380, y, sw=1.0))
    o.append(_txt(60, 190, "analog", 7.6, anchor="start"))
    o.append(_txt(60, 202, "input signal", 7.6, anchor="start"))
    o.append(_line(132, 196, 232, 196, sw=1.2))
    o.append(_rect(380, 92, 100, 130, fill="#eef3fb", sw=1.2))
    o.append(_txt(430, 164, "Decoder", 9.0))
    for i in range(5):
        o.append(_line(480, 112 + i * 20, 520, 112 + i * 20, sw=1.0))
    o.append(_txt(530, 160, "digital out", 7.8, anchor="start"))
    o.append(_txt(300, 264, "comparators", 7.8))
    return _finish(290, o,
        "Hình 5-9 · Chuyển đổi A/D song song (flash) với dãy điện trở, bốn bộ so sánh và bộ giải mã.",
        "Figure 5-9 · Flash (parallel) A/D conversion with a resistor ladder, four comparators "
        "and a decoder.")


__all__ = ["FIGS"] + sorted(FIGS)
