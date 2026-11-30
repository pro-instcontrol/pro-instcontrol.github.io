# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 7, Control Equipment (PDF pp. 99-106).

All five printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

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


def _box(x, y, w, h, label, fill="#eef3fb", size=7.2, sub="", color=INK):
    """A labelled block; `label` may contain a newline for a second line."""
    o = [_rect(x, y, w, h, fill=fill, sw=1.1)]
    lines = label.split("\n")
    cy = y + h / 2.0 + (0 if len(lines) == 1 else -size * 0.42)
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.6), ln, size, color=color))
    if sub:
        o.append(_txt(x + w / 2.0, y + h - 4.5, sub, size - 1.1, color=GREY))
    return "".join(o)


def _workstation(cx, y, label):
    """A monitor, tower and keyboard, with its printed heading above."""
    o = [_txt(cx, y, label, 8.0, weight="bold")]
    o.append(_rect(cx - 38, y + 10, 54, 40, fill="#eef3fb", sw=1.1))
    o.append(_rect(cx - 34, y + 14, 46, 30, fill="#dbe6f0", sw=0.7))
    o.append(_rect(cx + 18, y + 14, 20, 42, fill="#c9d1d8", sw=1.0))
    o.append(_line(cx - 11, y + 50, cx - 11, y + 56, sw=1.0))
    o.append(_rect(cx - 34, y + 56, 46, 5, fill="#c9d1d8", sw=0.8))
    return "".join(o)


def _rack(x, y, w, h):
    o = [_rect(x, y, w, h, fill="#3b4148", sw=1.2, stroke="#222222")]
    n = int(w // 18)
    for i in range(1, n):
        xx = x + i * (w / n)
        o.append(_line(xx, y + 4, xx, y + h - 4, sw=0.7, color="#6b7480"))
    for xx in (x + 6, x + w - 6):
        o.append(_poly([(xx, y + h - 11), (xx + 4, y + h - 4),
                        (xx - 4, y + h - 4)], fill="#e0b020", sw=0.4, close=True))
    return "".join(o)


def _field_device(cx, cy, color=BLUE, kind="tx"):
    """A small field instrument or control valve on a branch line."""
    if kind == "valve":
        o = [_poly([(cx - 8, cy - 6), (cx, cy), (cx - 8, cy + 6)],
                   fill="#eef3fb", sw=1.0, close=True),
             _poly([(cx + 8, cy - 6), (cx, cy), (cx + 8, cy + 6)],
                   fill="#eef3fb", sw=1.0, close=True),
             _line(cx, cy, cx, cy - 11, sw=1.0)]
    else:
        o = [_circle(cx, cy, 8, fill="#eef3fb", sw=1.1),
             _circle(cx, cy, 3, fill=color, sw=0.6),
             _line(cx, cy + 8, cx, cy + 15, sw=1.0, color=GREY)]
    return "".join(o)


@_reg
def fig_f701():
    """Figure 7-1 · Elements of a Modern DCS."""
    o = [_defs()]
    o.append(_workstation(130, 36, "System Workstation"))
    o.append(_workstation(340, 36, "Operator Station"))
    o.append(_workstation(550, 36, "Application Server"))

    # Red and blue control-bus runs with drops from each workstation.
    for x in (130, 340, 550):
        o.append(_line(x, 102, x, 128, sw=1.1, color=BLUE))
    o.append(_line(130, 128, 550, 128, sw=1.6, color=BLUE))
    o.append(_line(130, 134, 550, 134, sw=1.6, color=RED))
    o.append(_txt(250, 123, "Control Bus", 8.0, weight="bold"))

    # Control-module racks fed from the bus.
    for x in (130, 500):
        o.append(_line(x, 134, x, 172, sw=1.4, color=BLUE))
        o.append(_line(x + 4, 134, x + 4, 172, sw=1.4, color=RED))
    o.append(_txt(60, 166, "Control Module", 8.0, anchor="start", weight="bold"))
    o.append(_rack(58, 174, 178, 48))
    o.append(_rack(410, 174, 190, 48))

    # HART/ Classic I/O branches from the left rack.
    o.append(_line(100, 222, 100, 236, sw=1.2, color=BLUE))
    o.append(_line(100, 236, 180, 236, sw=1.2, color=BLUE))
    o.append(_line(180, 222, 180, 236, sw=1.2, color=BLUE))
    for cx in (80, 130, 180):
        o.append(_line(cx, 236, cx, 248, sw=1.0, color=BLUE))
        o.append(_field_device(cx, 258, color=BLUE))

    # H1 Fieldbus and Profibus branches from the right rack.
    o.append(_line(470, 222, 470, 236, sw=1.2, color=BLUE))
    o.append(_line(560, 222, 560, 236, sw=1.2, color=BLUE))
    o.append(_line(280, 236, 590, 236, sw=1.2, color=BLUE))
    for cx in (290, 330, 370, 410):
        o.append(_line(cx, 236, cx, 248, sw=1.0, color=GREEN))
        o.append(_field_device(cx, 258, color=GREEN,
                               kind="valve" if cx == 370 else "tx"))
    for cx in (490, 530, 570):
        o.append(_line(cx, 236, cx, 248, sw=1.0, color=RED))
        o.append(_field_device(cx, 258, color=RED))

    o.append(_txt(130, 300, "HART/ Classic I/O", 8.2, weight="bold"))
    o.append(_txt(350, 300, "H1 Fieldbus", 8.2, weight="bold"))
    o.append(_txt(535, 300, "Profibus", 8.2, weight="bold"))
    return _finish(320, o,
        "Hình 7-1 · Các thành phần của hệ thống DCS hiện đại.",
        "Figure 7-1 · Elements of a modern DCS, with workstations, the control bus, "
        "control modules and the field-device buses.")


@_reg
def fig_f702():
    """Figure 7-2 · Typical Configuration Screen."""
    o = [_defs()]
    o.append(_rect(40, 20, 600, 250, fill="#ffffff", sw=1.2))
    o.append(_rect(40, 20, 600, 17, fill="#2b4b8b", sw=0.8))
    o.append(_txt(48, 32, "FC-902-A PLC - Configuration", 7.0,
                  anchor="start", color="#ffffff", weight="bold"))
    for x in (612, 622, 632):
        o.append(_rect(x, 24, 8, 8, fill="#dfe6ee", sw=0.6))
    o.append(_txt(48, 52, "File   Edit   View   Insert   Tools   Help", 6.4,
                  anchor="start"))
    for i in range(12):
        o.append(_rect(48 + i * 16, 60, 13, 12,
                       fill="#eef3fb" if i % 3 else "#dbe6f0", sw=0.6))

    # Project navigation tree.
    o.append(_rect(48, 82, 150, 180, fill="#fbfaf7", sw=0.9))
    o.append(_line(202, 82, 202, 262, sw=0.9, color=GREY))
    tree = [("Plant 001", 56), ("Control Modules", 64), ("FC-902-A PLC", 72),
            ("FIC-301 PID", 80), ("H1 Fieldbus", 72), ("Profibus", 72)]
    for i, (lab, x) in enumerate(tree):
        yy = 98 + i * 14
        o.append(_rect(x - 5, yy - 5, 3, 3, fill=BLUE, sw=0.3))
        o.append(_txt(x, yy, lab, 6.2, anchor="start"))

    # Configuration canvas: I/O and PID control blocks with data links.
    blocks = [(222, 100, 104, 26, "Flow Transmitter"),
              (222, 152, 104, 26, "Analog Input"),
              (348, 100, 110, 26, "FIC-301 PID"),
              (348, 152, 110, 26, "PID Control"),
              (348, 204, 110, 26, "FC-902-A PLC"),
              (498, 152, 122, 26, "PID Control RC")]
    for x, y, w, h, lab in blocks:
        o.append(_box(x, y, w, h, lab, size=6.6))
    o.append(_arrow(326, 113, 348, 113, sw=1.0, color=BLUE))
    o.append(_arrow(274, 126, 274, 152, sw=1.0, color=BLUE))
    o.append(_arrow(326, 165, 348, 165, sw=1.0, color=GREEN))
    o.append(_arrow(403, 126, 403, 152, sw=1.0, color=BLUE))
    o.append(_arrow(403, 178, 403, 204, sw=1.0, color=GREEN))
    o.append(_arrow(458, 113, 498, 165, sw=1.0, color=BLUE))
    o.append(_arrow(458, 217, 498, 165, sw=1.0, color=RED))

    o.append(_line(40, 252, 640, 252, sw=0.8, color=GREY))
    o.append(_txt(48, 263, "Ready   |   OFFLINE   |   FIC-301", 6.2,
                  anchor="start", color=GREY))
    return _finish(290, o,
        "Hình 7-2 · Màn hình cấu hình điển hình với cây dự án và sơ đồ khối.",
        "Figure 7-2 · Typical configuration screen with a project tree and a block "
        "diagram linking I/O and PID control blocks.")


@_reg
def fig_f703():
    """Figure 7-3 · Typical Operator Station."""
    o = [_defs()]
    o.append(_ellipse(340, 256, 250, 13, fill="#eef1f4", sw=0))

    # A row of monitors following the curvature of the console.
    for cx, y in zip((150, 226, 302, 378, 454, 530),
                     (92, 84, 80, 80, 84, 92)):
        o.append(_rect(cx - 33, y - 28, 66, 48, fill="#c9d1d8", sw=1.0))
        o.append(_rect(cx - 29, y - 24, 58, 38, fill="#dbe7f2", sw=0.7))
        o.append(_poly([(cx - 22, y + 4), (cx - 4, y + 4), (cx - 4, y - 8),
                        (cx + 4, y - 8), (cx + 4, y + 8), (cx + 22, y + 8)],
                       fill="none", sw=1.2, color=BLUE))
        o.append(_line(cx, y + 20, cx, y + 28, sw=1.2, color="#4a5058"))
        o.append(_line(cx - 12, y + 28, cx + 12, y + 28, sw=1.6, color="#4a5058"))

    o.append(_path("M112,182 Q340,132 568,182 L568,222 Q340,172 112,222 Z",
                   fill="#cfd7de", sw=1.2))
    o.append(_path("M112,182 Q340,132 568,182", fill="none", sw=1.4,
                   color="#8b949e"))
    for cx in (170, 250, 330, 410, 490):
        o.append(_line(cx, 196, cx, 214, sw=0.7, color="#9aa4ae"))

    for cx in (250, 430):
        o.append(_rect(cx - 18, 222, 36, 26, fill="#3a4048", sw=1.0))
        o.append(_ellipse(cx, 244, 20, 7, fill="#2f353c", sw=0.8))
        o.append(_line(cx, 250, cx, 262, sw=1.4, color="#2f353c"))
        o.append(_line(cx - 12, 264, cx + 12, 264, sw=1.4, color="#2f353c"))
    return _finish(280, o,
        "Hình 7-3 · Trạm vận hành điển hình với bàn điều khiển cong và nhiều màn hình.",
        "Figure 7-3 · Typical operator station: a curved multi-screen console with "
        "operator chairs.")


@_reg
def fig_f704():
    """Figure 7-4 · Standard Display with Faceplate Display Superimposed."""
    o = [_defs()]
    o.append(_rect(30, 18, 620, 360, fill="#ffffff", sw=1.2))
    o.append(_rect(30, 18, 620, 16, fill="#2b4b8b", sw=0.8))
    o.append(_txt(38, 30, "Plant Overview - FIC-301", 6.8,
                  anchor="start", color="#ffffff", weight="bold"))
    o.append(_txt(38, 48, "File   View   Tools   Help", 6.2, anchor="start"))
    for i in range(14):
        o.append(_rect(38 + i * 14, 56, 11, 11,
                       fill="#eef3fb" if i % 4 else "#dbe6f0", sw=0.5))

    # Plant graphic: conveyor/mill, blue vessel and a vertical column.
    o.append(_rect(240, 78, 400, 240, fill="#f4e7cf", sw=1.0))
    o.append(_poly([(262, 120), (470, 98), (470, 122), (262, 144)],
                   fill="#464c53", sw=1.0, close=True))
    for i in range(8):
        o.append(_circle(276 + i * 26, 136 - i * 3, 5,
                         fill="#8b949e", sw=0.6))
    o.append(_path("M292,206 Q292,188 320,188 L372,188 Q400,188 400,206 "
                   "L400,272 Q400,288 346,288 Q292,288 292,272 Z",
                   fill="#b9d1e6", sw=1.2))
    o.append(_ellipse(346, 188, 54, 10, fill="#8fb4d4", sw=1.0))
    o.append(_ellipse(346, 250, 40, 8, fill="#e6922f", sw=0.8))
    o.append(_rect(548, 96, 48, 200, fill="#c2d6e8", sw=1.2))
    for i in range(8):
        o.append(_line(548, 110 + i * 23, 596, 110 + i * 23,
                       sw=0.7, color="#7fa3c2"))
    o.append(_line(400, 220, 548, 220, sw=2.0, color=BLUE))
    o.append(_line(470, 122, 470, 188, sw=1.6, color=GREEN))
    o.append(_arrow(452, 160, 452, 188, sw=1.2, color=GREEN))

    # Faceplate superimposed on the plant graphic.
    o.append(_rect(40, 86, 190, 220, fill="#eef3fb", sw=1.2))
    o.append(_txt(135, 106, "FIC-301 - 001", 8.0, weight="bold"))
    for i, (lab, col) in enumerate([("MAN", "#f2c14e"), ("AUTO", "#8fd19e"),
                                    ("CAS", "#9ec9e8")]):
        x = 52 + i * 58
        o.append(_rect(x, 116, 54, 16, fill=col, sw=0.8))
        o.append(_txt(x + 27, 127.5, lab, 6.4, weight="bold"))
    for i, (tag, val) in enumerate([("PV", "50.0"), ("SV", "52.5"),
                                    ("OUT", "48.2")]):
        yy = 150 + i * 22
        o.append(_rect(52, yy - 10, 166, 18, fill="#ffffff", sw=0.7))
        o.append(_txt(58, yy + 2, tag, 7.0, anchor="start", weight="bold"))
        o.append(_txt(206, yy + 2, val, 7.0, anchor="end"))
        o.append(_rect(96, yy - 6, 80, 10, fill="#dfe8f0", sw=0.5))
        o.append(_rect(96, yy - 6, 80 * (0.62, 0.71, 0.48)[i], 10,
                       fill=BLUE, sw=0))
    o.append(_rect(52, 214, 166, 56, fill="#ffffff", sw=0.7))
    for i in range(14):
        xx = 56 + i * 11
        hgt = 8 + (i * 7 % 34)
        o.append(_rect(xx, 266 - hgt, 7, hgt,
                       fill=BLUE if i < 7 else GREEN, sw=0.3))
    for i, lab in enumerate(("ACK", "RESET", "MENU", "HELP")):
        x = 48 + i * 45
        o.append(_rect(x, 278, 40, 16, fill="#dfe6ee", sw=0.8))
        o.append(_txt(x + 20, 289, lab, 6.2, weight="bold"))

    o.append(_line(30, 330, 650, 330, sw=0.9, color=GREY))
    for i, lab in enumerate(("Faceplate", "Group Display", "Unit Display",
                             "Plant Overview", "Detail Display")):
        x = 40 + i * 118
        o.append(_rect(x, 334, 112, 24, fill="#dbe6f0", sw=1.0))
        o.append(_txt(x + 56, 349, lab, 7.0, weight="bold"))
    return _finish(396, o,
        "Hình 7-4 · Màn hình tiêu chuẩn với faceplate FIC-301 - 001 chồng lên.",
        "Figure 7-4 · Standard display with the FIC-301 - 001 faceplate superimposed, "
        "showing MODE bars, PV/SV/OUT readouts and the display buttons.")


@_reg
def fig_f705():
    """Figure 7-5 · Typical Trend Display."""
    o = [_defs()]
    o.append(_rect(30, 18, 620, 362, fill="#ffffff", sw=1.2))
    o.append(_rect(30, 18, 620, 16, fill="#2b4b8b", sw=0.8))
    o.append(_txt(38, 30, "Trend Display - Plant 001", 6.8,
                  anchor="start", color="#ffffff", weight="bold"))
    o.append(_txt(38, 48, "File   View   Tools   Help", 6.2, anchor="start"))
    for i in range(12):
        o.append(_rect(38 + i * 14, 56, 11, 11,
                       fill="#eef3fb" if i % 4 else "#dbe6f0", sw=0.5))

    # Multi-pen trend plot with grid, legend and time axis.
    o.append(_rect(40, 78, 590, 180, fill="#fbfaf7", sw=1.0))
    for i in range(13):
        x = 120 + i * 40
        o.append(_line(x, 86, x, 248, sw=0.6, color="#d9dee3"))
    o.append(_line(620, 86, 620, 248, sw=0.6, color="#d9dee3"))
    for i in range(7):
        o.append(_line(120, 86 + i * 27, 620, 86 + i * 27,
                       sw=0.6, color="#d9dee3"))
    for i, lab in enumerate(("100", "80", "60", "40", "20", "0")):
        y = (86, 113, 140, 167, 194, 248)[i]
        o.append(_txt(116, y + 2, lab, 6.0, anchor="end", color=GREY))
    legend = [("FIC-301.PV 50.0", BLUE), ("FIC-301.SV 52.5", GREEN),
              ("TIC-401.PV 78.2", "#b15fa8"), ("LIC-501.PV 34.6", RED)]
    for i, (lab, col) in enumerate(legend):
        yy = 102 + i * 14
        o.append(_line(42, yy - 2, 48, yy - 2, sw=2.0, color=col))
        o.append(_txt(50, yy, lab, 6.0, anchor="start"))
    pens = [
        (BLUE, [(.0, .55), (.15, .58), (.3, .62), (.45, .68),
                (.6, .78), (.75, .84), (.9, .86), (1, .85)]),
        (GREEN, [(.0, .72), (.15, .66), (.3, .58), (.45, .50),
                 (.6, .42), (.75, .38), (.9, .35), (1, .36)]),
        ("#b15fa8", [(.0, .42), (.15, .46), (.3, .50), (.45, .56),
                     (.6, .50), (.75, .44), (.9, .40), (1, .40)]),
        (RED, [(.0, .30), (.15, .32), (.3, .30), (.45, .34),
               (.6, .30), (.75, .28), (.9, .26), (1, .27)]),
    ]
    for col, data in pens:
        o.append(_poly([(120 + t * 500, 248 - v * 162) for t, v in data],
                       fill="none", sw=1.4, color=col))
    for i, lab in enumerate(("08:00", "10:00", "12:00", "14:00", "16:00")):
        x = 120 + i * 125
        o.append(_line(x, 248, x, 252, sw=0.8, color=GREY))
        o.append(_txt(x, 266, lab, 6.0, color=GREY))
    o.append(_txt(610, 278, "Time", 6.0, anchor="end", color=GREY))

    # Alarm/event list with coloured status bars.
    o.append(_rect(40, 288, 590, 76, fill="#ffffff", sw=1.0))
    cols = [("TIME", 48), ("TAG", 120), ("DESCRIPTION", 210),
            ("STATE", 470), ("ACK", 560)]
    for lab, x in cols:
        o.append(_txt(x, 302, lab, 6.0, anchor="start", weight="bold"))
    o.append(_line(40, 308, 630, 308, sw=0.9, color=GREY))
    for xx in (112, 202, 462, 552):
        o.append(_line(xx, 288, xx, 364, sw=0.6, color="#cfd6dd"))
    events = [
        ("14:32:10", "FIC-301.PV", "HIGH ALARM", "ACTIVE", "NO", RED),
        ("14:18:05", "TIC-401.PV", "RATE ALARM", "ACTIVE", "NO", "#f2c14e"),
        ("13:57:41", "LIC-501.PV", "LOW ALARM", "CLEARED", "YES", BLUE),
    ]
    xs = [x for _, x in cols]
    for i, (tm, tag, desc, state, ack, col) in enumerate(events):
        yy = 323 + i * 14
        o.append(_rect(44, yy - 8, 6, 10, fill=col, sw=0.3))
        for val, x in zip((tm, tag, desc, state, ack), xs):
            o.append(_txt(x, yy, val, 5.8, anchor="start"))
    return _finish(400, o,
        "Hình 7-5 · Cửa sổ xu hướng điển hình với bảng cảnh báo ở bên dưới.",
        "Figure 7-5 · Typical trend display with a four-pen plot, tag legend, "
        "time axis and an alarm/event list.")
