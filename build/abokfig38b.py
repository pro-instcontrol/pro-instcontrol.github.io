# -*- coding: utf-8 -*-
"""Vector figures A-5 through A-8 for ABOK Unit 38 / Appendix A.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
Appendix A "Control Equipment Structure" by Sam Herb, PDF pp.502-505 =
printed pp.486-489. The printed diagrams are redrawn as clean inline SVG.
Printed labels stay in English; captions and aria text are bilingual.
Each callable returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string without writing a bare ampersand."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=6.8, anchor="middle", color=INK, weight=""):
    """One contiguous, escaped text node."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _blk(x, y, w, h, lines, size=7, fill="#eef3fb", color=INK, weight="600"):
    """A labelled block; `lines` may be a string or a list of lines."""
    o = [_rect(x, y, w, h, fill, 1.1)]
    if isinstance(lines, str):
        lines = [lines]
    n = len(lines)
    for i, ln in enumerate(lines):
        cy = y + h / 2.0 + (i - (n - 1) / 2.0) * (size + 2.0) + size * 0.3
        o.append(T(x + w / 2.0, cy, ln, size, color=color, weight=weight))
    return "".join(o)


def _defs_t(tag):
    """vfig markers/patterns with figure-specific IDs (no duplicate DOM IDs)."""
    return (_defs().replace('"a6"', '"%s_a6"' % tag)
                   .replace('"a7"', '"%s_a7"' % tag)
                   .replace('"h6"', '"%s_h6"' % tag)
                   .replace('"h7"', '"%s_h7"' % tag))


def _ar(tag, x1, y1, x2, y2, sw=1.1, color=INK, dash=""):
    """An arrow that uses this figure's private marker."""
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash=dash,
                  head=tag + "_a6")


def _worker(x, feet, s=1.0):
    """A small stick-figure operator, standing with feet at (x, feet)."""
    o = [_circle(x, feet - 25 * s, 3.6 * s, fill="#ffffff", sw=1.0)]
    o.append(_line(x, feet - 21 * s, x, feet - 9 * s, sw=1.0))
    o.append(_line(x, feet - 9 * s, x - 4.5 * s, feet, sw=1.0))
    o.append(_line(x, feet - 9 * s, x + 4.5 * s, feet, sw=1.0))
    o.append(_line(x, feet - 18 * s, x - 5 * s, feet - 12 * s, sw=1.0))
    o.append(_line(x, feet - 18 * s, x + 5 * s, feet - 12 * s, sw=1.0))
    return "".join(o)


def _gauge(cx, cy, r, color=INK):
    """A small instrument dial with a needle."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=0.9)
            + _line(cx, cy, cx + r * 0.6, cy - r * 0.55, sw=0.8, color=color))


@_reg
def fig_f3805():
    """Figure A-5: Limitations of a Single-Loop Control in Large Plants."""
    tag = "f3805"
    o = [_defs_t(tag)]

    # ---- upper stage: a plant floor watched from a control room --------
    o.append(_poly([(40, 150), (250, 150), (285, 120), (75, 120)],
                   fill="#f4f6fa", sw=1.2, close=True))
    for i in range(1, 4):
        xx = 75 + i * 44
        o.append(_line(xx, 150, xx + 35, 120, sw=0.6, color="#bbbbbb"))
    # vessels and pipework on the plant floor
    for mx, my, mw, mh in ((92, 92, 26, 40), (140, 100, 22, 32),
                           (188, 94, 28, 38), (226, 108, 18, 24)):
        o.append(_rect(mx, my, mw, mh, "#eef3fb", 1.0))
        o.append(_ellipse(mx + mw / 2.0, my, mw / 2.0, 4,
                          fill="#eef3fb", sw=1.0))
    o.append(_line(118, 112, 140, 116, sw=1.0, color=GREY))
    o.append(_line(162, 116, 188, 113, sw=1.0, color=GREY))
    o.append(_line(216, 113, 226, 120, sw=1.0, color=GREY))
    # operators touring the plant
    o.append(_worker(112, 152, 0.62))
    o.append(_worker(206, 152, 0.62))
    o.append(_worker(258, 143, 0.55))

    # control room with an instrument board
    o.append(_rect(400, 55, 205, 125, "#ffffff", 1.3))
    o.append(T(502, 45, "CONTROL ROOM", 9, weight="600"))
    for px in (415, 480, 545):
        o.append(_rect(px, 68, 48, 48, "#f7f9fc", 1.0))
        for gx, gy in ((px + 13, 82), (px + 35, 82), (px + 24, 101)):
            o.append(_gauge(gx, gy, 7))
    for wx in (425, 470, 515, 560):
        o.append(_worker(wx, 180, 0.75))

    # the touring path between the two stages
    o.append(_ar(tag, 295, 137, 393, 137, sw=2.0))
    o.append(T(344, 124, "Touring the plant", 8, weight="600"))
    o.append(_ar(tag, 393, 168, 295, 168, sw=1.0, color=GREY, dash="4 3"))

    # ---- lower stage: two generations of panel -------------------------
    o.append(T(190, 232, "Pneumatic transmission", 8, weight="600"))
    o.append(T(475, 232, "Electronic miniaturization", 7.5, weight="600"))
    o.append(_ar(tag, 195, 182, 190, 243, sw=1.0, color=GREY))
    o.append(_ar(tag, 500, 182, 475, 243, sw=1.0, color=GREY))

    o.append(_rect(100, 248, 180, 86, "#ffffff", 1.2))
    for px in (120, 165, 210, 255):
        o.append(_rect(px, 260, 32, 34, "#f7f9fc", 0.9))
        o.append(_gauge(px + 16, 275, 9, color=BLUE))
        o.append(_line(px + 6, 288, px + 26, 288, sw=0.7, color=GREY))
    o.append(_worker(140, 334, 0.62))
    o.append(_worker(235, 334, 0.62))

    o.append(_rect(385, 248, 180, 86, "#ffffff", 1.2))
    for px in (400, 456, 512):
        o.append(_rect(px, 260, 44, 34, "#f7f9fc", 0.9))
        o.append(_rect(px + 5, 266, 34, 8, "#dbe6f1", 0.7))
        for k in range(4):
            o.append(_line(px + 8 + k * 8, 280, px + 8 + k * 8, 286,
                           sw=0.9, color=GREEN))
    o.append(_worker(425, 334, 0.62))
    o.append(_worker(520, 334, 0.62))

    return _fig(
        svg(680, 360, "".join(o),
            esc("Figure A-5: plant floor, touring path and control-room panels")),
        "Hình A-5: Giới hạn của điều khiển vòng đơn trong nhà máy lớn",
        "Figure A-5: Limitations of a Single-Loop Control in Large Plants",
        "Sơ đồ ba giai đoạn: sàn nhà máy có người đi tuần, đường mũi tên Touring the plant "
        "dẫn tới phòng CONTROL ROOM với bảng đồng hồ; bên dưới là hai bảng điều khiển "
        "ứng với Pneumatic transmission và Electronic miniaturization.",
        "Three stages: a plant floor with operators, a Touring the plant arrow leading to "
        "a CONTROL ROOM with instrument panels, and two lower panels for Pneumatic "
        "transmission and Electronic miniaturization")


@_reg
def fig_f3806():
    """Figure A-6: Central Computer with Analog Backup."""
    tag = "f3806"
    o = [_defs_t(tag)]

    # upper path: direct digital computer to process
    o.append(_blk(60, 52, 170, 46, ["Direct Digital", "Computer"], 7.5))
    o.append(_blk(450, 52, 140, 46, "Process", 7.5))
    o.append(_ar(tag, 232, 75, 446, 75, sw=1.6))
    o.append(_ar(tag, 448, 75, 234, 75, sw=1.6))
    o.append(_line(340, 98, 340, 128, sw=1.2, color=GREY))
    o.append(_ar(tag, 340, 116, 340, 140, sw=1.4))

    # redundant computer feeds the analog back-up
    o.append(_blk(60, 140, 160, 44, ["Or Redundant", "Computer"], 7.5))
    o.append(_ar(tag, 222, 162, 248, 162, sw=1.6))
    o.append(_blk(250, 140, 130, 44, "Analog Back-up", 7.5,
                  fill="#fdf3e3"))
    o.append(T(400, 158, "Computer Tracking", 7.5, anchor="start",
               color=GREY))
    o.append(_line(385, 162, 397, 162, sw=0.9, color=GREY))

    # lower path: supervisory computer through analog panel to process
    o.append(_blk(60, 240, 160, 46, ["Supervisory", "Computer"], 7.5))
    o.append(_blk(250, 240, 130, 46, "Analog Panel", 7.5,
                  fill="#fdf3e3"))
    o.append(_blk(450, 240, 140, 46, "Process", 7.5))
    o.append(_ar(tag, 222, 263, 248, 263, sw=1.6))
    o.append(_ar(tag, 248, 269, 222, 269, sw=1.2, color=GREY))
    o.append(_ar(tag, 382, 263, 448, 263, sw=1.6))
    o.append(_ar(tag, 448, 269, 382, 269, sw=1.2, color=GREY))

    return _fig(
        svg(680, 310, "".join(o),
            esc("Figure A-6: central computer with analog back-up")),
        "Hình A-6: Máy tính trung tâm có dự phòng tương tự",
        "Figure A-6: Central Computer with Analog Backup",
        "Hai hàng khối: hàng trên là Direct Digital Computer nối hai chiều với Process, "
        "có Or Redundant Computer đi vào Analog Back-up và nhãn Computer Tracking; "
        "hàng dưới là Supervisory Computer nối qua Analog Panel tới Process.",
        "Two rows of blocks: the upper Direct Digital Computer links both ways with "
        "Process, fed by an Or Redundant Computer into Analog Back-up with Computer "
        "Tracking; the lower row links Supervisory Computer through Analog Panel to "
        "Process")


@_reg
def fig_f3807():
    """Figure A-7: Typical PLC System Configuration."""
    tag = "f3807"
    o = [_defs_t(tag)]

    # PC as HMI above a de facto network line
    o.append(_blk(40, 28, 92, 40, "PC as HMI", 7.5))
    o.append(_line(86, 68, 86, 120, sw=1.1))
    o.append(T(350, 100,
               "Network usually a de facto Physical & Communication Standard",
               7.5, weight="600"))
    o.append(_line(30, 120, 650, 120, sw=1.4))
    o.append(_ar(tag, 30, 120, 646, 120, sw=1.2))
    o.append(_ar(tag, 650, 120, 34, 120, sw=1.2))

    # four individually configured PLCs
    for cx in (140, 280, 420, 560):
        o.append(_line(cx, 120, cx, 130, sw=1.0))
        o.append(_blk(cx - 30, 130, 60, 26, "PLC", 7.5,
                      fill="#e8f1e9"))
    o.append(T(430, 180, "Each Individually Configured", 7.5,
               anchor="start", color=GREY))
    o.append(_ar(tag, 500, 173, 555, 157, sw=0.9, color=GREY))

    # configuration note with a leader back to the HMI
    o.append(T(40, 215,
               "Must configure to communicate with each PLC, to link views, etc.",
               7.5, anchor="start", color=GREY))
    o.append(_poly([(46, 208), (46, 80), (40, 72)],
                   fill="none", sw=0.9, color=GREY))

    return _fig(
        svg(680, 250, "".join(o),
            esc("Figure A-7: PC as HMI over a network of four PLCs")),
        "Hình A-7: Cấu hình hệ thống PLC điển hình",
        "Figure A-7: Typical PLC System Configuration",
        "Ô PC as HMI nối xuống một đường mạng có hai mũi tên, mang nhãn Network usually "
        "a de facto Physical and Communication Standard; bốn ô PLC treo bên dưới, "
        "có chú thích Each Individually Configured và Must configure to communicate "
        "with each PLC, to link views, etc.",
        "A PC as HMI box above a double-headed network line labelled Network usually "
        "a de facto Physical and Communication Standard, with four PLC boxes below "
        "and the notes Each Individually Configured and Must configure to communicate "
        "with each PLC, to link views, etc.")


@_reg
def fig_f3808():
    """Figure A-8: SCADA is for Applications Over Long Distances."""
    tag = "f3808"
    o = [_defs_t(tag)]

    # ---- remote terminal units, satellite and land lines --------------
    for ry in (30, 48, 66):
        o.append(_blk(30, ry, 44, 16, "RTU", 5.5, fill="#eef3fb"))
        o.append(_line(74, ry + 8, 100, 55, sw=0.8, color=GREY))
    o.append(_blk(100, 45, 76, 20, "SATELLITE", 6, fill="#e8f1e9"))
    o.append(_ar(tag, 178, 55, 193, 55, sw=1.0))
    o.append(_blk(195, 45, 50, 20, "COMM", 6, fill="#fdf3e3"))
    o.append(_ar(tag, 247, 55, 338, 55, sw=1.1))

    o.append(_line(340, 30, 340, 330, sw=1.6))
    o.append(_ar(tag, 343, 55, 428, 55, sw=1.1))
    o.append(_blk(430, 45, 50, 20, "COMM", 6, fill="#fdf3e3"))
    o.append(_ar(tag, 482, 55, 498, 55, sw=1.0))
    o.append(_blk(500, 45, 76, 20, "LAND LINES", 6, fill="#e8f1e9"))
    for ry in (26, 42, 58, 74, 90, 106):
        o.append(_blk(600, ry, 44, 14, "RTU", 5.5, fill="#eef3fb"))
        o.append(_line(576, ry + 7, 600, ry + 7, sw=0.8, color=GREY))
    o.append(_line(576, 26, 576, 113, sw=0.8, color=GREY))
    o.append(_line(576, 55, 576, 55, sw=0.8, color=GREY))

    # ---- offices, radio link and mass memories ------------------------
    for oy, lab in ((160, "HEAD OFFICE"), (180, "ACCOUNT OFFICE"),
                    (200, "GOVT. OFFICE")):
        o.append(_blk(30, oy, 80, 16, lab, 5.5, fill="#f7f9fc"))
        o.append(_line(110, oy + 8, 300, oy + 8, sw=0.7, color="#cccccc"))
    o.append(_blk(300, 180, 50, 18, "COMM", 6, fill="#fdf3e3"))
    o.append(_ar(tag, 352, 189, 388, 189, sw=1.0))
    o.append(T(462, 189, "RADIO", 6, anchor="middle", color=GREY))
    o.append(_poly([(475, 185), (501, 169), (501, 209), (475, 193)],
                   fill="none", sw=0.8, color=GREY))
    for ry in (42, 58, 74, 90, 106):
        o.append(_poly([(576, 55), (600, ry + 7)],
                       fill="none", sw=0.7, color="#bbbbbb"))

    for cx in (240, 440):
        o.append(_ellipse(cx, 270, 14, 5, fill="#dbe6f1", sw=1.0))
        o.append(_rect(cx - 14, 270, 28, 24, "#eef3fb", 1.0))
        o.append(_ellipse(cx, 294, 14, 5, fill="#dbe6f1", sw=1.0))
        o.append(T(cx, 303, "MASS MEMORY", 5.5, color=GREY))

    # ---- the local area network and its stations ----------------------
    o.append(T(340, 330, "LAN", 6, weight="600"))
    o.append(_blk(280, 348, 44, 22, "MTU", 6, fill="#e8f1e9"))
    o.append(_blk(360, 348, 44, 22, "MTU", 6, fill="#e8f1e9"))
    o.append(_line(120, 359, 640, 359, sw=2.0))
    o.append(_line(120, 359, 120, 418, sw=1.4))
    o.append(_line(640, 359, 640, 452, sw=1.4))

    for py, lab in ((330, "APPLICATION COMPUTER"), (356, "ALARM LOGGER"),
                    (382, "REPORT PRINTER"), (408, "GRAPHICS PRINTER")):
        o.append(_blk(30, py, 110, 20, lab, 5.5, fill="#f7f9fc"))
        if py > 330:
            o.append(_line(140, py + 10, 120, py + 10, sw=0.8, color=GREY))

    def _station(x, y, label, w=100):
        s = [_rect(x, y, w, 20, "#ffffff", 1.0)]
        s.append(_rect(x + w / 2.0 - 12, y + 3, 24, 9, "#dbe6f1", 0.8))
        s.append(_line(x + w / 2.0 - 9, y + 14, x + w / 2.0 + 9, y + 14,
                       sw=0.8, color=GREY))
        s.append(T(x + w / 2.0, y + 30, label, 5.5))
        s.append(_line(x + w / 2.0, y, x + w / 2.0, y - 8, sw=0.7,
                       color=GREY))
        return "".join(s)

    o.append(_station(170, 400, "OPERATOR STATION"))
    o.append(_station(300, 400, "OPERATOR STATION"))
    o.append(_station(430, 400, "MANAGER STATION"))
    o.append(_station(300, 440, "ACCOUNTANT STATION", 110))
    for ey in (380, 410, 440):
        o.append(_station(560, ey, "ENGINEER STATION"))

    return _fig(
        svg(680, 480, "".join(o),
            esc("Figure A-8: SCADA network over long distances")),
        "Hình A-8: SCADA dành cho các ứng dụng trên khoảng cách xa",
        "Figure A-8: SCADA is for Applications Over Long Distances",
        "Mạng SCADA đường dài: các RTU nối qua SATELLITE, COMM, LAND LINES và RADIO "
        "tới HEAD OFFICE, ACCOUNT OFFICE, GOVT. OFFICE, các MASS MEMORY, hai MTU trên "
        "LAN cùng APPLICATION COMPUTER, ALARM LOGGER, REPORT PRINTER, GRAPHICS PRINTER "
        "và các trạm OPERATOR, MANAGER, ACCOUNTANT, ENGINEER.",
        "Long-distance SCADA network: RTUs linked through SATELLITE, COMM, LAND "
        "LINES and RADIO to HEAD OFFICE, ACCOUNT OFFICE, GOVT. OFFICE, mass memories, "
        "two MTUs on a LAN with APPLICATION COMPUTER, ALARM LOGGER, REPORT PRINTER, "
        "GRAPHICS PRINTER and operator, manager, accountant and engineer stations")
