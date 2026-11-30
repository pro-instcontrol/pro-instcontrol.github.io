# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 6, Control System Documentation (PDF pp. 83-96).

All thirteen printed figures are redrawn as simplified labelled vector diagrams.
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


def _box(x, y, w, h, label, fill="#eef3fb", size=7.2, sub=""):
    o = [_rect(x, y, w, h, fill=fill, sw=1.1)]
    lines = label.split("\n")
    cy = y + h / 2.0 + (0 if len(lines) == 1 else -size * 0.42)
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.6), ln, size))
    if sub:
        o.append(_txt(x + w / 2.0, y + h - 4.5, sub, size - 1.1, color=GREY))
    return "".join(o)


def _bubble(cx, cy, tag, num="", r=14, size=6.8, fill="#eef3fb"):
    o = [_circle(cx, cy, r, fill=fill, sw=1.0)]
    if num:
        o.append(_txt(cx, cy - 2.5, tag, size))
        o.append(_txt(cx, cy + 6.5, num, size))
    else:
        o.append(_txt(cx, cy + size * 0.35, tag, size))
    return "".join(o)


def _panel(cx, cy, tag, num="", w=42, h=30):
    o = [_rect(cx - w / 2.0, cy - h / 2.0, w, h, fill="#e4e9ed", sw=1.1, dash="4 3")]
    if num:
        o.append(_txt(cx, cy - 2.0, tag, 6.8))
        o.append(_txt(cx, cy + 7.0, num, 6.8))
    else:
        o.append(_txt(cx, cy + 2.5, tag, 6.8))
    return "".join(o)


def _valve(x, y, s=8):
    return _poly([(x - s, y - s * 0.7), (x, y), (x - s, y + s * 0.7)],
                 fill="#f6e6c8", sw=1.0) + \
           _poly([(x + s, y - s * 0.7), (x, y), (x + s, y + s * 0.7)],
                 fill="#f6e6c8", sw=1.0)


def _pump(cx, cy, r=11):
    return (_circle(cx, cy, r, fill="#eef3fb", sw=1.1)
            + _poly([(cx - 3, cy - 5), (cx + 5, cy), (cx - 3, cy + 5)],
                    fill=INK, sw=0.6, close=True))


def _table(x, y, widths, row_h, headers, rows, size=6.1, hsize=6.0):
    total = sum(widths)
    o = [_rect(x, y, total, row_h * (len(rows) + 1), fill="#fff", sw=1.0)]
    cx = x
    for w in widths:
        o.append(_line(cx, y, cx, y + row_h * (len(rows) + 1), sw=0.8, color=GREY))
        cx += w
    o.append(_line(x, y + row_h * (len(rows) + 1), x + total, y + row_h * (len(rows) + 1),
                   sw=0.8, color=GREY))
    for r in range(len(rows) + 2):
        yy = y + r * row_h
        o.append(_line(x, yy, x + total, yy, sw=0.8, color=GREY))
    for r, row in enumerate([headers] + rows):
        yy = y + r * row_h + row_h / 2.0 + (hsize if r == 0 else size) * 0.35
        xx = x
        for c, val in enumerate(row):
            o.append(_txt(xx + widths[c] / 2.0, yy, str(val),
                          hsize if r == 0 else size, weight="bold" if r == 0 else ""))
            xx += widths[c]
    return "".join(o)


def _vessel(x, y, w, h, label):
    xm, xr = x + w / 2.0, x + w
    d = ("M%s,%s Q%s,%s %s,%s Q%s,%s %s,%s L%s,%s "
         "Q%s,%s %s,%s Q%s,%s %s,%s Z"
         % (x, y + 18, x, y, xm, y, xr, y, xr, y + 18, xr, y + h - 18,
            xr, y + h, xm, y + h, x, y + h, x, y + h - 18))
    o = [_path(d, fill="#fbfaf7", sw=1.2)]
    o.append(_txt(x + w / 2.0, y + h / 2.0, label, 7.5))
    return "".join(o)


@_reg
def fig_f601():
    """Figure 6-1 · Instrument Drawing Schedule."""
    o = [_defs()]
    o.append(_rect(40, 24, 600, 316, fill="#fff", sw=1.3))
    o.append(_txt(340, 40, "Time Intervals", 8.2, weight="bold"))
    x0, cw = 190, 34
    for i in range(12):
        o.append(_line(x0 + i * cw, 50, x0 + i * cw, 246, sw=0.6, color=GREY))
        o.append(_txt(x0 + i * cw + cw / 2.0, 63, str(i + 1), 6.8))
    o.append(_line(x0 + 12 * cw, 50, x0 + 12 * cw, 246, sw=0.6, color=GREY))
    rows = ["Process Diagram", "P&ID", "Instrument List", "Specification Form",
            "Logic Diagram", "Location Plans", "Installation Details", "Loop Diagrams"]
    for i, row in enumerate(rows):
        yy = 50 + i * 24.5
        o.append(_txt(x0 - 8, yy + 16, esc(row), 7.0, anchor="end"))
        o.append(_line(40, yy + 24.5, 640, yy + 24.5, sw=0.6, color=GREY))
    o.append(_line(40, 246, 640, 246, sw=0.9))
    o.append(_line(410, 246, 410, 340, sw=0.9))
    marks = [
        (0, 0, "c"), (1, 0, "s"),
        (1, 1, "c"), (3, 1, "e"), (6, 1, "s"),
        (3, 2, "c"), (8, 2, "d"), (11, 2, "s"),
        (3, 3, "c"), (6, 3, "s"),
        (4, 4, "c"), (5, 4, "s"),
        (6, 5, "c"), (9, 5, "s"),
        (8, 6, "c"), (9, 6, "s"),
        (6, 7, "c"), (9, 7, "s"),
    ]
    for col, row, kind in marks:
        cx = x0 + col * cw + cw / 2.0
        cy = 50 + row * 24.5 + 12.25
        if kind == "c":
            o.append(_circle(cx, cy, 4.2, fill="#fff", sw=1.0))
        elif kind == "s":
            o.append(_rect(cx - 4, cy - 4, 8, 8, fill="#eef3fb", sw=1.0))
        elif kind == "d":
            o.append(_poly([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)],
                           fill="#fff", sw=1.0, close=True))
        else:
            o.append(_poly([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)],
                           fill="#fff", sw=1.0, close=True))
            o.append(_txt(cx, cy + 2, "E", 5.4))
    o.append(_txt(220, 262, "Typical % of Control Systems Engr. Hours", 7.0, weight="bold"))
    pct = [("P&IDs", "25%", "Installation Details", "5%"),
           ("Instrument List", "5%", "Loop Diagrams", "25%"),
           ("Spec. Forms", "25%", "", ""),
           ("Logic Diagrams", "10%", "", ""),
           ("Location Plans", "5%", "", "")]
    for i, (a, b, c, d) in enumerate(pct):
        yy = 278 + i * 12
        o.append(_txt(70, yy, esc(a), 6.4, anchor="start"))
        o.append(_txt(215, yy, b, 6.4, anchor="end"))
        if c:
            o.append(_txt(275, yy, esc(c), 6.4, anchor="start"))
            o.append(_txt(395, yy, d, 6.4, anchor="end"))
    o.append(_txt(525, 262, "Legend", 7.0, weight="bold"))
    o.append(_circle(430, 279, 4.2, fill="#fff", sw=1.0))
    o.append(_txt(442, 281, "Start of Activity", 6.4, anchor="start"))
    o.append(_poly([(430, 296), (435, 301), (430, 306), (425, 301)],
                   fill="#fff", sw=1.0, close=True))
    o.append(_txt(430, 299, "E", 5.2))
    o.append(_txt(442, 303, "Issued for Engineering", 6.4, anchor="start"))
    o.append(_poly([(430, 318), (435, 323), (430, 328), (425, 323)],
                   fill="#fff", sw=1.0, close=True))
    o.append(_txt(442, 325, "Issued for Information", 6.4, anchor="start"))
    o.append(_rect(426, 333, 8, 8, fill="#eef3fb", sw=1.0))
    o.append(_txt(442, 340, "Issued for Construction", 6.4, anchor="start"))
    return _finish(355, o,
        "Hình 6-1 · Lịch phát triển tài liệu theo 12 khoảng thời gian và tỉ lệ giờ kỹ sư điển hình.",
        "Figure 6-1 · Instrument drawing schedule across twelve time intervals, with the "
        "typical share of control-systems engineering hours.")


@_reg
def fig_f602():
    """Figure 6-2 · Process Flow Diagram."""
    o = [_defs()]
    o.append(_rect(40, 20, 600, 262, fill="#fff", sw=1.2))
    o.append(_vessel(245, 76, 110, 116, "D-001"))
    o.append(_arrow(60, 154, 245, 154, color=BLUE, sw=1.3))
    o.append(_circle(124, 154, 10, fill="#fff", sw=1.0))
    o.append(_txt(124, 157, "1", 7.2))
    o.append(_line(300, 76, 300, 60, sw=1.2))
    o.append(_arrow(300, 60, 560, 60, color=BLUE, sw=1.3))
    o.append(_circle(368, 60, 10, fill="#fff", sw=1.0))
    o.append(_txt(368, 63, "3", 7.2))
    o.append(_txt(500, 50, "TO FLARE", 7.6))
    o.append(_arrow(300, 192, 300, 214, color=GREEN, sw=1.3))
    o.append(_pump(300, 226, 12))
    o.append(_txt(300, 249, "G-005", 7.0))
    o.append(_arrow(312, 226, 560, 226, color=GREEN, sw=1.3))
    o.append(_circle(430, 226, 10, fill="#fff", sw=1.0))
    o.append(_txt(430, 229, "2", 7.2))
    o.append(_txt(505, 216, "TO SEPARATOR", 7.6))
    widths = [42, 62, 118, 62, 52, 56]
    rows = [
        ("1", "10,000#/Hr", "WET GAS", "90°-180° F", "20 psi", "-"),
        ("2", "1,000#/Hr", "DEGASSED MATERIAL", "70°-170° F", "50 psi", "0.9 AT 60°F"),
        ("3", "9,000#/Hr", "LIGHT ENDS TO FLARE", "80°-140° F", "4 psi", "-"),
    ]
    o.append(_table(58, 248, widths, 11,
                    ["STREAM\nNUMBER", "FLOW", "DESCRIPTION", "TEMP", "PRESSURE", "SP GRAVITY"],
                    rows, size=5.9, hsize=5.5))
    o.append(_rect(452, 248, 176, 34, fill="#fbfaf7", sw=1.0))
    for i, ln in enumerate(["ISA COURSE FG15", "PROCESS FLOW DIAGRAM",
                            "PLANT 001 KNOCKOUT DRUM 0-001", "DRG #PFD-1"]):
        o.append(_txt(540, 255 + i * 7.5, ln, 6.2))
    return _finish(296, o,
        "Hình 6-2 · Sơ đồ dòng quá trình của bình tách D-001 và bơm G-005, kèm bảng dòng.",
        "Figure 6-2 · Process flow diagram of knockout drum D-001 and pump G-005 with the "
        "stream table.")


@_reg
def fig_f603():
    """Figure 6-3 · P&ID."""
    o = [_defs()]
    o.append(_vessel(275, 118, 105, 176, ""))
    o.append(_txt(327, 176, "01-D-001", 7.4))
    o.append(_txt(327, 194, "KO DRUM", 7.0))
    o.append(_txt(327, 210, "6' DIA x 10' T/T", 6.4))
    o.append(_txt(327, 226, "50 PSIG / 400°F", 6.4))
    o.append(_arrow(48, 104, 275, 104, color=BLUE, sw=1.2))
    o.append(_txt(48, 92, "FROM C-101", 6.8, anchor="start"))
    o.append(_valve(230, 104, 8))
    o.append(_bubble(150, 104, "FT", "100"))
    o.append(_bubble(195, 104, "FY", "100"))
    o.append(_panel(100, 58, "FRC", "100"))
    o.append(_line(100, 73, 100, 104, sw=0.9, dash="3 3"))
    o.append(_arrow(380, 146, 590, 146, color=BLUE, sw=1.2))
    o.append(_txt(590, 134, "PP TO SEPARATOR", 6.8, anchor="end"))
    o.append(_bubble(520, 116, "PIT", "100"))
    o.append(_panel(578, 116, "PIC", "100"))
    o.append(_valve(578, 168, 8))
    o.append(_bubble(520, 168, "PV", "100"))
    o.append(_arrow(327, 294, 327, 318, color=GREEN, sw=1.2))
    o.append(_pump(500, 326, 12))
    o.append(_txt(500, 350, "01-G-005", 6.8))
    o.append(_txt(500, 361, "5 GPM @ 50 psi", 6.2))
    o.append(_bubble(430, 246, "LT", "100"))
    o.append(_panel(492, 246, "LIC", "100"))
    o.append(_bubble(430, 282, "LY", "100"))
    o.append(_valve(492, 282, 8))
    o.append(_bubble(492, 282, "LV", "100"))
    o.append(_line(492, 261, 492, 274, sw=0.9, dash="3 3"))
    o.append(_box(390, 372, 250, 52,
                  "FIELD PANEL: HS-400, ZL-400, HS-401,\n"
                  "HL-401, HS-402, HL-402   |   LG-1, PI-1, PI-2\n"
                  "TE-100, TI-100, PSV-600, LAH-300, LAL-301", fill="#fbfaf7", size=6.4))
    o.append(_box(38, 372, 330, 52,
                  "PIPING: 10\", 8\" x 10\", 2\", 1-1/2\", 3/4\"\n"
                  "CS 001-005  |  BYPASS LV-100  |  INSULATION 1-1/2\" PP\n"
                  "Typical for drains #1-#7", fill="#fbfaf7", size=6.4))
    return _finish(440, o,
        "Hình 6-3 · Sơ đồ P&amp;ID của bình D-001 với các vòng FRC-100, LIC-100 và PIC-100.",
        "Figure 6-3 · P&amp;ID for drum D-001 with the FRC-100, LIC-100 and PIC-100 loops "
        "and local panel devices.")


@_reg
def fig_f604():
    """Figure 6-4 · Level Loop LIC-100."""
    o = [_defs()]
    o.append(_vessel(48, 66, 108, 158, "D-001"))
    o.append(_line(156, 96, 430, 96, sw=1.2))
    o.append(_line(156, 194, 430, 194, sw=1.2))
    o.append(_valve(206, 96, 7))
    o.append(_valve(372, 96, 7))
    o.append(_valve(206, 194, 7))
    o.append(_valve(372, 194, 7))
    o.append(_bubble(430, 136, "LT", "100"))
    o.append(_bubble(430, 170, "LI", "100"))
    o.append(_panel(510, 153, "LIC", "100"))
    o.append(_line(444, 136, 489, 145, sw=0.9, dash="3 3"))
    o.append(_line(444, 170, 489, 161, sw=0.9, dash="3 3"))
    o.append(_line(510, 168, 510, 214, sw=0.9, dash="3 3"))
    o.append(_bubble(430, 228, "LY", "100"))
    o.append(_txt(462, 220, "I/P", 6.8, anchor="start"))
    o.append(_valve(510, 228, 9))
    o.append(_bubble(510, 228, "LV", "100"))
    o.append(_txt(510, 250, "AT LV 100 BYPASS", 6.4))
    o.append(_txt(100, 86, "2\"", 6.4))
    o.append(_txt(340, 86, "1-1/2\"", 6.4))
    o.append(_txt(100, 184, "2\"", 6.4))
    o.append(_txt(340, 184, "1-1/2\"", 6.4))
    o.append(_txt(320, 266, "1\" 300S   |   2\" 150 CS 005", 6.6))
    return _finish(282, o,
        "Hình 6-4 · Vòng mức LIC-100 với máy phát LT-100, chỉ thị LI-100, bộ I/P LY-100 và van LV-100.",
        "Figure 6-4 · Level loop LIC-100 with transmitter LT-100, indicator LI-100, "
        "I/P converter LY-100 and valve LV-100.")


@_reg
def fig_f605():
    """Figure 6-5 · Instrument Numbering."""
    o = [_defs()]
    o.append(_txt(60, 50, "Use Basic Number if project is small and there are no area, unit, or plant numbers:",
                  7.4, anchor="start", weight="bold"))
    o.append(_txt(82, 70, "Basic Number  FT-2 or FT-02 or FT-002", 7.4, anchor="start"))
    o.append(_txt(60, 112, "If project has a few areas, units, or plants (9 or less), use the first digit"
                  " of the plant number:", 7.4, anchor="start", weight="bold"))
    o.append(_txt(82, 132, "FT-102   (1 = area, unit, or plant number)", 7.4, anchor="start"))
    o.append(_txt(60, 174, "If project is divided into area, units, or plants:", 7.4,
                  anchor="start", weight="bold"))
    o.append(_txt(82, 194, "1-FT002", 7.4, anchor="start"))
    o.append(_txt(82, 212, "01-FT002", 7.4, anchor="start"))
    o.append(_txt(82, 230, "001-FT002", 7.4, anchor="start"))
    o.append(_rect(370, 42, 260, 202, fill="#fbfaf7", sw=1.0))
    o.append(_txt(500, 62, "Tag number structure", 7.6, weight="bold"))
    o.append(_box(392, 82, 96, 34, "AREA / UNIT\n001", size=7.0))
    o.append(_txt(500, 99, "-", 9.0))
    o.append(_box(514, 82, 96, 34, "SERVICE\nFT", size=7.0))
    o.append(_txt(566, 126, "-", 9.0))
    o.append(_box(514, 142, 96, 34, "LOOP\n002", size=7.0))
    o.append(_txt(500, 202, "Parallel: one sequence per variable", 6.8))
    o.append(_txt(500, 220, "Serial: one sequence for all variables", 6.8))
    return _finish(260, o,
        "Hình 6-5 · Ba cách đánh số tag theo quy mô dự án và cấu trúc số hiệu kênh đo.",
        "Figure 6-5 · Three tag-numbering schemes by project size and the structure of a "
        "loop tag.")


@_reg
def fig_f606():
    """Figure 6-6 · A Typical Instrument List."""
    o = [_defs()]
    widths = [48, 112, 40, 56, 42, 58, 62, 72]
    rows = [
        ("LG-1", "D-001-K.O. Drum", "1", "L-1", "L-1", "-", "-", "ISO-010"),
        ("LG-2", "D-001 Distil. Column", "2", "L-1", "L-1", "-", "-", "ISO-015"),
        ("LG-3", "C-002 Stripper", "3", "L-1", "L-1", "-", "-", "ISO-016"),
        ("LT-100", "D-001 K.O. Drum", "1", "L-100", "T-1", "LP-1", "ID-001", "ISO-010"),
        ("LI-100", "D-001 K.O. Drum", "1", "I-100", "I-1", "LP-1", "ID-002", "-"),
        ("LT-101", "C-001- Distil. Column", "2", "L-100", "T-1", "LP-4", "ID-001", "ISO-015"),
        ("LT-102", "C-002 Stripper", "3", "L-100", "T-1", "LP-5", "ID-001", "ISO-016"),
    ]
    o.append(_table(58, 42, widths, 26,
                    ["Tag #", "Desc.", "P&amp;ID #", "Spec\nForm #", "REQ #",
                     "Location\nPlan #", "Install.\nDetail", "Piping Drawing"],
                    rows, size=6.2, hsize=6.0))
    o.append(_txt(340, 275, "Figure 6-6 values are a partial list of the tag-marked devices on D-001.",
                  6.8))
    return _finish(292, o,
        "Hình 6-6 · Bảng danh mục thiết bị điển hình với bảy tag và các tài liệu tham chiếu.",
        "Figure 6-6 · A typical instrument list with seven tags and their drawing references.")


@_reg
def fig_f607():
    """Figure 6-7 · Level Instrument - Specification Form."""
    o = [_defs()]
    o.append(_rect(40, 18, 600, 446, fill="#fff", sw=1.2))
    o.append(_rect(40, 18, 300, 66, fill="#fbfaf7", sw=1.0))
    o.append(_txt(190, 36, "ISA FORM S20.26", 8.0, weight="bold"))
    o.append(_txt(190, 50, "LEVEL INSTRUMENTS", 7.0))
    o.append(_txt(190, 62, "(DISPLACER OR FLOAT)", 7.0))
    o.append(_txt(190, 76, "SHEET 1 OF 1   SPEC. NO. 321   REV. 0", 6.4))
    o.append(_rect(340, 18, 300, 66, fill="#fbfaf7", sw=1.0))
    o.append(_txt(490, 36, "NO  BY  DATE  REVISION", 6.6))
    o.append(_txt(490, 50, "0  FAM  12/15/2003", 6.6))
    o.append(_txt(490, 64, "CONTRACT J-6   REQ.-P.O. 1/3/2003", 6.6))
    o.append(_txt(490, 78, "BY FAM   CHK'D CAM   APPR. LF", 6.6))
    rows = [
        ("1", "Tag Number", "LT-100"),
        ("2", "Service", "K.O. DRUM"),
        ("3", "Line Number / Vessel Number", "01-D-001"),
        ("4", "Body or Cage Material", "C.S."),
        ("5", "Rating", "300 psi"),
        ("6", "Conn Size & Location Upper", "1-1/2\" TOP"),
        ("7", "Type", "300 psi FLG"),
        ("8", "Conn Size & Location Lower", "1-1/2\" BTM"),
        ("9", "Case Mounting", "SIDE"),
        ("10", "Rotatable Head", "NOT REQ"),
        ("11", "Orientation", "LEFT HAND"),
        ("12", "Cooling Extension", "NOT REQ"),
        ("13", "Insertion Depth", "48\""),
        ("14", "Disp. or Float Material", "304 S.S."),
        ("15", "Function", "TRANSMITTER"),
        ("16", "Output", "4-20 mAdc"),
        ("17", "Output Action: Level Rise", "INCREASE"),
        ("18", "Mounting", "INTEGRAL"),
        ("19", "Enclosure Class", "NEMA 8"),
        ("20", "Elec. Power or Air Supply", "24Vdc from shared display"),
        ("21", "Upper Liquid", "WET GAS"),
        ("22", "Lower Liquid", "DEGASSED MTL."),
        ("23", "Sp. Gr.: Upper / Lower", ".9 @ 60 F"),
        ("24", "Press. Max. / Normal", "50 PSI / 4 PSI"),
        ("25", "Temp. Max. / Normal", "400 F / 90-150 F"),
        ("26", "Manufacturer / Model", "LATER"),
    ]
    y = 90
    rh = 12.6
    o.append(_line(40, y, 640, y, sw=1.0))
    for i, (n, field, val) in enumerate(rows):
        yy = y + i * rh
        o.append(_line(40, yy, 640, yy, sw=0.5, color=GREY))
        o.append(_txt(50, yy + 8.8, n, 6.0, anchor="start"))
        o.append(_txt(88, yy + 8.8, esc(field), 6.0, anchor="start"))
        o.append(_txt(330, yy + 8.8, esc(val), 6.0, anchor="start"))
        o.append(_line(80, yy, 80, yy + rh, sw=0.5, color=GREY))
        o.append(_line(318, yy, 318, yy + rh, sw=0.5, color=GREY))
    o.append(_line(40, y + len(rows) * rh, 640, y + len(rows) * rh, sw=1.0))
    o.append(_txt(470, 118, "SECTIONS", 7.0, weight="bold"))
    for i, s in enumerate(["BODY/CAGE", "DISPLACER OR FLOAT", "XMTR/CONT.",
                           "SERVICE", "OPTIONS"]):
        o.append(_txt(470, 136 + i * 18, s, 6.6, anchor="start"))
    o.append(_txt(470, 236, "NOTES:", 6.6, anchor="start"))
    o.append(_txt(470, 250, "Gage glass not required", 6.2, anchor="start"))
    o.append(_txt(470, 264, "Insertion depth 48\"", 6.2, anchor="start"))
    o.append(_txt(470, 436, "© 1981 ISA", 6.2, anchor="start"))
    return _finish(478, o,
        "Hình 6-7 · Phiếu đặc tả ISA Form S20.26 cho máy phát mức LT-100.",
        "Figure 6-7 · Completed ISA Form S20.26 specification sheet for level transmitter "
        "LT-100.")


@_reg
def fig_f608():
    """Figure 6-8 · Binary Logic Symbols - AND & OR."""
    o = [_defs()]
    o.append(_txt(180, 34, "AND", 8.4, weight="bold"))
    o.append(_line(180, 60, 180, 142, sw=1.4))
    o.append(_line(110, 78, 180, 78, sw=1.2))
    o.append(_line(110, 124, 180, 124, sw=1.2))
    o.append(_txt(104, 81, "A", 7.4, anchor="end"))
    o.append(_txt(104, 127, "B", 7.4, anchor="end"))
    o.append(_rect(180, 89, 26, 22, fill="#eef3fb", sw=1.2))
    o.append(_txt(193, 104, "A", 7.4))
    o.append(_arrow(206, 100, 262, 100, sw=1.2))
    o.append(_txt(272, 103, "C", 7.4, anchor="start"))
    o.append(_txt(180, 162, "\"C\" exists if, and only if,", 6.8))
    o.append(_txt(180, 176, "\"A\" and \"B\" exist.", 6.8))
    o.append(_txt(500, 34, "OR", 8.4, weight="bold"))
    o.append(_line(500, 60, 500, 142, sw=1.4))
    o.append(_line(430, 78, 500, 78, sw=1.2))
    o.append(_line(430, 124, 500, 124, sw=1.2))
    o.append(_txt(424, 81, "A", 7.4, anchor="end"))
    o.append(_txt(424, 127, "B", 7.4, anchor="end"))
    o.append(_rect(500, 89, 32, 22, fill="#eef3fb", sw=1.2))
    o.append(_txt(516, 104, "OR", 7.4))
    o.append(_arrow(532, 100, 582, 100, sw=1.2))
    o.append(_txt(592, 103, "C", 7.4, anchor="start"))
    o.append(_txt(500, 162, "\"C\" exists if, and only if,", 6.8))
    o.append(_txt(500, 176, "\"A\" and/or \"B\" exist.", 6.8))
    return _finish(196, o,
        "Hình 6-8 · Ký hiệu logic nhị phân ISA cho AND và OR kèm điều kiện đầu ra.",
        "Figure 6-8 · ISA binary logic symbols for AND and OR with their output conditions.")


@_reg
def fig_f609():
    """Figure 6-9 · Binary Logic Symbols - NOT & MEMORY (FLIP-FLOP)."""
    o = [_defs()]
    o.append(_txt(200, 34, "NOT", 8.4, weight="bold"))
    o.append(_line(100, 82, 242, 82, sw=1.2))
    o.append(_circle(258, 82, 16, fill="#fff", sw=1.3))
    o.append(_line(274, 82, 380, 82, sw=1.2))
    o.append(_txt(94, 85, "A", 7.4, anchor="end"))
    o.append(_txt(390, 85, "B", 7.4, anchor="start"))
    o.append(_txt(200, 120, "\"B\" exists if and only if", 6.8))
    o.append(_txt(200, 134, "\"A\" does not exist.", 6.8))
    o.append(_txt(510, 34, "MEMORY (FLIP-FLOP)", 8.4, weight="bold"))
    o.append(_rect(470, 68, 74, 72, fill="#eef3fb", sw=1.2))
    o.append(_line(470, 104, 544, 104, sw=1.0))
    o.append(_txt(494, 88, "S", 7.4))
    o.append(_txt(494, 124, "R", 7.4))
    o.append(_line(414, 80, 470, 80, sw=1.2))
    o.append(_line(414, 128, 470, 128, sw=1.2))
    o.append(_line(544, 80, 620, 80, sw=1.2))
    o.append(_line(544, 128, 620, 128, sw=1.2))
    o.append(_txt(408, 83, "A", 7.4, anchor="end"))
    o.append(_txt(408, 131, "B", 7.4, anchor="end"))
    o.append(_txt(630, 83, "C", 7.4, anchor="start"))
    o.append(_txt(630, 131, "D", 7.4, anchor="start"))
    o.append(_txt(510, 156, "S - SET MEMORY     R - RESET MEMORY", 6.6))
    o.append(_txt(510, 178, "\"C\" exists as soon as \"A\" exists and continues", 6.4))
    o.append(_txt(510, 190, "independently of \"A\" until \"B\" exists.", 6.4))
    o.append(_txt(510, 206, "\"D\" exists when \"C\" does not. If A and B exist", 6.4))
    o.append(_txt(510, 218, "simultaneously, an override is desired: circle S", 6.4))
    o.append(_txt(510, 230, "if A overrides B; circle R if B overrides A.", 6.4))
    return _finish(244, o,
        "Hình 6-9 · Ký hiệu logic nhị phân ISA cho NOT và MEMORY (FLIP-FLOP).",
        "Figure 6-9 · ISA binary logic symbols for NOT and MEMORY (FLIP-FLOP) with the "
        "set/reset conditions.")


@_reg
def fig_f610():
    """Figure 6-10 · Motor Start Logic."""
    o = [_defs()]
    o.append(_txt(60, 34, "ELEMENTARY", 7.4, weight="bold", anchor="start"))
    o.append(_line(60, 72, 620, 72, sw=1.2))
    for x, lab in ((110, "STOP\nBUTTON"), (210, "START\nBUTTON"),
                   (340, "CI COIL\nCONTACT"), (470, "OVERLOAD RELAY\nCONTACTS")):
        o.append(_circle(x - 12, 72, 2.4, fill="#fff", sw=1.0))
        o.append(_circle(x + 12, 72, 2.4, fill="#fff", sw=1.0))
        o.append(_line(x - 12, 72, x + 4, 60, sw=1.0))
        o.append(_txt(x, 44, lab.replace("\n", " "), 6.2))
    o.append(_txt(60, 136, "LOGIC", 7.4, weight="bold", anchor="start"))
    o.append(_circle(95, 160, 12, fill="#fff", sw=1.1))
    o.append(_line(107, 160, 410, 160, sw=1.1))
    o.append(_txt(58, 150, "PUMP", 6.6, anchor="start"))
    o.append(_txt(58, 162, "START", 6.6, anchor="start"))
    o.append(_circle(95, 202, 12, fill="#fff", sw=1.1))
    o.append(_circle(125, 202, 9, fill="#fff", sw=1.1))
    o.append(_line(107, 202, 410, 202, sw=1.1))
    o.append(_txt(58, 192, "PUMP", 6.6, anchor="start"))
    o.append(_txt(58, 204, "STOP", 6.6, anchor="start"))
    o.append(_line(170, 244, 230, 244, sw=1.1))
    o.append(_rect(230, 228, 28, 32, fill="#eef3fb", sw=1.1))
    o.append(_txt(238, 240, "S", 6.8))
    o.append(_txt(238, 253, "R", 6.8))
    o.append(_circle(285, 244, 9, fill="#fff", sw=1.1))
    o.append(_line(258, 244, 410, 244, sw=1.1))
    o.append(_txt(58, 228, "MOTOR STARTER, PUMP MOTOR", 6.4, anchor="start"))
    o.append(_txt(58, 240, "OVERLOAD", 6.4, anchor="start"))
    o.append(_txt(58, 262, "MOTOR STARTER, RESET PUMP", 6.4, anchor="start"))
    o.append(_rect(410, 178, 26, 52, fill="#eef3fb", sw=1.2))
    o.append(_txt(423, 207, "A", 7.6))
    o.append(_arrow(436, 204, 520, 204, sw=1.2))
    o.append(_txt(532, 207, "PUMP STARTS", 7.0, anchor="start"))
    return _finish(280, o,
        "Hình 6-10 · Mạch khởi động máy bơm dưới dạng sơ đồ logic ISA và sơ đồ phần tử.",
        "Figure 6-10 · Motor start circuit shown as ISA logic and as an elementary diagram.")


@_reg
def fig_f611():
    """Figure 6-11 · Location Plan, Approach A."""
    o = [_defs()]
    o.append(_rect(60, 58, 560, 218, fill="#fff", sw=1.2))
    o.append(_circle(170, 48, 12, fill="#fff", sw=1.1))
    o.append(_txt(170, 51, "S", 7.6))
    o.append(_circle(510, 48, 12, fill="#fff", sw=1.1))
    o.append(_txt(510, 51, "T", 7.6))
    o.append(_arrow(182, 48, 498, 48, sw=1.0))
    o.append(_txt(340, 40, "30'-0\"", 7.0))
    o.append(_txt(340, 78, "FLOOR ELEV. 110'-0\"", 6.8))
    o.append(_ellipse(312, 164, 82, 40, fill="#fbfaf7", sw=1.2))
    o.append(_txt(312, 158, "D-001 and", 7.2))
    o.append(_txt(312, 170, "N-1070'-0\"", 7.2))
    o.append(_txt(312, 184, "01-D-001", 6.8))
    tags = [
        (120, 100, "TE-100\nEL-113'-0\""),
        (270, 96, "PIT-100\nEL-119'-0\""),
        (430, 100, "PIC-100\nEL-114'-8\""),
        (140, 208, "FV-100\nEL-120'-0\""),
        (250, 210, "LT-100\nEL-116'"),
        (340, 214, "LSL-301\nEL-111'-6\""),
        (420, 210, "LSH-300\nEL-116'-6\""),
        (470, 178, "PV-100\nEL-120'-0\""),
    ]
    for x, y, lab in tags:
        o.append(_box(x, y, 88, 26, lab, size=6.2))
    o.append(_line(90, 70, 90, 264, sw=1.0))
    o.append(_txt(76, 170, "20'-0\"", 6.8, anchor="end"))
    o.append(_rect(558, 96, 56, 120, fill="#fbfaf7", sw=1.0))
    for i in range(6):
        o.append(_line(558, 112 + i * 18, 614, 112 + i * 18, sw=0.7, color=GREY))
    o.append(_txt(586, 90, "DOWN", 6.6))
    o.append(_box(274, 238, 130, 30, "INSTRUMENT AIR\nMANIFOLD 6 CONNECT", size=6.2))
    o.append(_txt(596, 232, "COLUMN", 6.2, anchor="end"))
    o.append(_txt(596, 244, "N-1080'-0\"", 6.2, anchor="end"))
    return _finish(292, o,
        "Hình 6-11 · Mặt bằng vị trí thiết bị theo cách tiếp cận A, kèm cao độ và đường dẫn khí.",
        "Figure 6-11 · Instrument location plan, approach A, with elevations, tags, air "
        "manifold and tubing routes.")


@_reg
def fig_f612():
    """Figure 6-12 · Installation Detail, Type 2 - Flow Transmitter."""
    o = [_defs()]
    o.append(_rect(40, 20, 600, 372, fill="#fff", sw=1.2))
    o.append(_txt(250, 44, "D/P FLOW TRANSMITTER", 8.0, weight="bold"))
    o.append(_rect(112, 130, 46, 168, fill="#fbfaf7", sw=1.2))
    o.append(_line(135, 130, 135, 298, sw=0.9, color=GREY))
    o.append(_rect(104, 202, 62, 26, fill="#eef3fb", sw=1.1))
    o.append(_txt(135, 219, "FLOW", 6.4))
    o.append(_arrow(135, 126, 135, 90, color=BLUE, sw=1.2))
    o.append(_txt(135, 82, "FLOW", 6.6))
    o.append(_line(162, 212, 250, 212, sw=1.1))
    o.append(_line(162, 236, 250, 236, sw=1.1))
    o.append(_txt(205, 204, "LOW PRESSURE SIDE", 6.6))
    o.append(_txt(205, 250, "HIGH PRESSURE SIDE", 6.6))
    o.append(_box(390, 78, 130, 62, "D/P FLOW\nTRANSMITTER", size=7.2))
    o.append(_path("M250,212 C310,212 330,150 390,108", sw=1.1, color=BLUE))
    o.append(_path("M250,236 C326,236 340,176 390,124", sw=1.1, color=GREEN))
    o.append(_valve(292, 212, 6))
    o.append(_valve(292, 236, 6))
    o.append(_txt(286, 196, "BY PIPING", 6.2, anchor="end"))
    o.append(_txt(300, 258, "BY INSTR", 6.2, anchor="start"))
    o.append(_txt(374, 158, "MATERIAL LIST", 7.0, weight="bold"))
    o.append(_table(374, 166, [36, 138, 48], 19,
                    ["QUANTITY", "DESCRIPTION", "MATL"],
                    [("2", "1/2 X 3\" THRD. NIP", "SCH 40 CS"),
                     ("2", "1/2\" THRD. TEE", "-"),
                     ("2", "1/2\" THRD. BAR STICK", "-"),
                     ("4", "1/2 X 1/2\" MALE CONNECTOR", "316 SS"),
                     ("50 ft", "1/2\" TUBING .027 WALL", "316 SS"),
                     ("1", "THREE VALVE MANIFOLD", "316 SS")],
                    size=5.9, hsize=5.7))
    o.append(_rect(374, 314, 254, 62, fill="#fbfaf7", sw=1.0))
    for i, ln in enumerate(["ISA COURSE FG15", "D/P FLOW TRANSMITTER",
                            "GAS SERVICE - REMOTE MOUNTED", "INSTALLATION DETAIL",
                            "DRG ID - 101   REV 0   ISSUED FOR CONSTRUCTION"]):
        o.append(_txt(501, 322 + i * 10.5, ln, 6.2))
    return _finish(404, o,
        "Hình 6-12 · Chi tiết lắp đặt kiểu 2 cho máy phát lưu lượng D/P, kèm danh mục vật tư.",
        "Figure 6-12 · Installation detail, type 2, for a remote-mounted D/P flow "
        "transmitter with its material list.")


@_reg
def fig_f613():
    """Figure 6-13 · Loop Diagram, Electronic Control."""
    o = [_defs()]
    zones = [(40, 140, "FIELD PROCESS AREA BLDG 21"),
             (180, 120, "CABLE SPREADING ROOM"),
             (300, 130, "COMPUTER I/O CABINET 26"),
             (430, 110, "PANEL REAR"),
             (540, 100, "PANEL FRONT NO. 4")]
    for x, w, lab in zones:
        o.append(_rect(x, 34, w, 258, fill="#fff", sw=1.0))
        o.append(_txt(x + w / 2.0, 46, lab, 6.2))
    o.append(_circle(84, 88, 12, fill="#fff", sw=1.1))
    o.append(_txt(84, 91, "FE", 6.4))
    o.append(_txt(84, 98, "301", 5.8))
    o.append(_txt(84, 68, "P-370", 6.0))
    o.append(_bubble(84, 138, "FT", "301"))
    o.append(_bubble(84, 190, "FY", "301A"))
    o.append(_bubble(140, 190, "FY", "301B"))
    o.append(_bubble(84, 244, "FS", "301"))
    o.append(_panel(84, 286, "FIC", "301"))
    o.append(_arrow(96, 138, 176, 138, color=BLUE, sw=1.1))
    o.append(_arrow(96, 190, 176, 190, color=BLUE, sw=1.1))
    o.append(_arrow(96, 244, 176, 244, color=GREEN, sw=1.1))
    for i, lab in enumerate(["PR-1", "PR-2", "PR-14", "PR-15"]):
        x = 200 + i * 26
        o.append(_line(x, 100, x, 278, sw=1.0, color=GREY))
        o.append(_txt(x, 92, lab, 6.0))
    o.append(_rect(312, 96, 108, 170, fill="#fbfaf7", sw=1.0))
    o.append(_txt(366, 110, "CABLE 1-5 VDC", 6.2))
    o.append(_txt(366, 128, "FY-301A (1-5V)", 6.2))
    o.append(_txt(366, 148, "PR-20  4-20mA", 6.2))
    o.append(_txt(366, 168, "TT-301-2 (1B)", 6.2))
    o.append(_txt(366, 188, "PR-15  4-20mA", 6.2))
    o.append(_txt(366, 208, "CABLE 30", 6.2))
    o.append(_txt(366, 228, "FY-301A (1B)", 6.2))
    o.append(_txt(366, 248, "4-20mA DC", 6.2))
    for y in (130, 180, 230):
        o.append(_rect(440, y, 76, 22, fill="#eef3fb", sw=1.0))
        o.append(_txt(478, y + 14, "TS  21-26", 6.0))
    o.append(_bubble(578, 116, "FAL", "301"))
    o.append(_bubble(578, 168, "FS", "301"))
    o.append(_panel(578, 220, "FIC", "301"))
    o.append(_txt(578, 268, "ES 115V 60HZ", 6.0))
    o.append(_txt(340, 306, "FRESH FEED FLOW CONTROL TO UNIT 3", 7.0, weight="bold"))
    widths = [52, 110, 90, 62, 66, 70, 62, 66]
    rows = [
        ("FE-301", "ORIFICE PLATE", "-", "0.586 IN", "-", "-", "-", "-"),
        ("FIC-301", "CONTROLLER/ALARM", "-", "0-50 GPM", "-", "-", "-", "-"),
        ("FT-301", "TRANSMITTER", "-", "0-100 IN", "-", "-", "-", "-"),
        ("FV-301", "CONTROL VALVE", "-", "-", "-", "-", "-", "-"),
        ("FY-301A/B", "TRANSDUCER", "-", "-", "-", "-", "-", "-"),
        ("I/P FY-301", "ANALOG INPUT CARD", "-", "-", "-", "-", "-", "-"),
        ("FY-301", "MANIFOLD VALVE", "20 PSIG", "-", "-", "-", "-", "-"),
        ("FCV-301", "AIR SET", "-", "-", "-", "-", "-", "-"),
        ("FY-301C", "RESISTOR", "250 DEC.", "-", "-", "-", "-", "-"),
        ("FSL-301", "ALARM SWITCH", "-", "-", "-", "-", "-", "-"),
    ]
    o.append(_table(40, 320, widths, 13,
                    ["TAG NO.", "DESCRIPTION", "MANUFACTURER", "CALIBRATION",
                     "INSTALL DETAIL", "LOCATION", "PURCHASE ORDER", "P&amp;ID DWG"],
                    rows, size=5.4, hsize=5.2))
    return _finish(474, o,
        "Hình 6-13 · Sơ đồ vòng điều khiển điện tử FIC-301 gồm thiết bị hiện trường, tủ I/O và bảng điều khiển.",
        "Figure 6-13 · Electronic control loop diagram FIC-301 spanning the field, cable "
        "spreading room, I/O cabinet and control panels.")
