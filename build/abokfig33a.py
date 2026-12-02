# -*- coding: utf-8 -*-
"""Vector figures 33-1 to 33-3 for ABOK Unit 33, Troubleshooting.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.399-403 / printed pp.410-414. The three printed line drawings are
redrawn as clean SVG with their verified English node labels; the caption
and aria descriptions are bilingual. Each callable returns the standard
five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (INK, GREY, GREEN, _arrow, _circle, _defs, _ellipse, _fig,
                  _line, _poly, _rect, _txt, svg)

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


def T(x, y, s, size=5.4, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_u(tag):
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


DASH = "3 2"


def link(o, pts, head, color=INK, dash=DASH):
    """Dashed orthogonal connector; the final segment carries the arrow."""
    for (x1, y1), (x2, y2) in zip(pts[:-1], pts[1:]):
        o.append(_line(x1, y1, x2, y2, sw=0.9, dash=dash, color=color))
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    o.append(_arrow(x1, y1, x2, y2, sw=0.9, dash=dash,
                    color=color, head=head))


def mlines(cx, cy, lines, fs, lh=None):
    """Centred text lines for one node."""
    lh = fs + 2.0 if lh is None else lh
    top = cy - (len(lines) - 1) * lh / 2.0 + fs * 0.35
    return [(cx, top + i * lh, s) for i, s in enumerate(lines)]


def rbox(cx, cy, w, h, lines, fs=4.8, fill="#eef3fb", stroke=INK):
    """Rectangular process step with verbatim English line labels."""
    if isinstance(lines, str):
        lines = (lines,)
    o = [_rect(cx - w / 2.0, cy - h / 2.0, w, h, fill, 0.9, stroke=stroke)]
    for x, y, s in mlines(cx, cy, lines, fs):
        o.append(T(x, y, s, fs))
    return "".join(o)


def oval(cx, cy, s, fs=4.6, rx=17, ry=8.5, color=INK,
         fill="#fdf3dc"):
    """Small rounded OK / NOT OK decision oval."""
    return (_ellipse(cx, cy, rx, ry, fill, 0.9, color)
            + T(cx, cy + fs * 0.35, s, fs, color=color, weight="600"))


def tcircle(cx, cy, lines, fs=4.6, r=28, fill="#eaf5ee"):
    """Circular terminal action with wrapped verbatim English lines."""
    o = [_circle(cx, cy, r, fill, 0.9)]
    for x, y, s in mlines(cx, cy, lines, fs):
        o.append(T(x, y, s, fs))
    return "".join(o)


# ------------------------------------------------------------------ 33-1
@_reg
def fig_f3301():
    """Figure 33-1: Specific Troubleshooting Framework Example."""
    tag = "f3301"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # --- process steps (rectangles) -----------------------------------
    o.append(rbox(340, 40, 140, 30, "CHECK LOCAL INDICATOR"))
    o.append(rbox(165, 130, 180, 38,
                  ("BLOCK AND BYPASS/ZERO TRANSMITTER,",
                   "CHECK 0% / 4 mA")))
    o.append(rbox(515, 130, 140, 30, "CHECK POWER SUPPLY VOLTAGE"))
    o.append(rbox(80, 225, 115, 38,
                  ("CHECK", "100%, 25%, 50%, 75%")))
    o.append(rbox(255, 225, 150, 38,
                  ("CHECK PROCESS CONNECTIONS", "AND TUBING")))
    o.append(rbox(400, 225, 120, 30, "MONITOR OUTPUT SIGNAL"))
    o.append(rbox(575, 225, 120, 38, "CHECK FIELD WIRING"))
    o.append(rbox(240, 380, 120, 38, "CHECK FIELD WIRING"))
    o.append(rbox(430, 320, 170, 38,
                  ("BLOCK AND BYPASS TRANSMITTER,",
                   "CHECK 0% / 4 mA")))
    o.append(rbox(575, 400, 170, 38,
                  ("POWER TRANSMITTER WITH 100%,",
                   "CHECK 0% / 4 mA")))
    o.append(rbox(390, 470, 115, 38,
                  ("CHECK", "100%, 25%, 50%, 75%")))
    o.append(rbox(550, 600, 115, 38,
                  ("CHECK", "100%, 25%, 50%, 75%")))

    # --- decision ovals ------------------------------------------------
    for x, y, s in (
        (165, 88, "OK"), (515, 88, "NOT OK"),
        (80, 180, "OK"), (255, 180, "NOT OK"),
        (445, 180, "OK"), (610, 180, "NOT OK"),
        (45, 275, "OK"), (125, 275, "NOT OK"),
        (215, 275, "OK"), (285, 275, "NOT OK"),
        (330, 275, "OK"), (455, 275, "NOT OK"),
        (545, 275, "OK"), (640, 275, "NOT OK"),
        (215, 430, "OK"), (280, 430, "NOT OK"),
        (370, 520, "OK"), (430, 520, "NOT OK"),
        (545, 450, "OK"), (640, 450, "NOT OK"),
        (515, 650, "OK"), (590, 650, "NOT OK"),
    ):
        o.append(oval(x, y, s))

    # --- terminal circles ---------------------------------------------
    rep = ("REPAIR OR", "REPLACE", "TRANSMITTER", "AS REQUIRED")
    recv = ("CHECK", "RECEIVING", "INSTRUMENTATION")
    fwire = ("REPAIR OR", "REPLACE FIELD", "WIRING AS", "REQUIRED")
    for x, y, lines in (
        (45, 320, recv), (125, 320, rep), (215, 320, rep),
        (285, 320, ("CLEAN", "PROCESS TAPS", "AND TUBING", "AS NEEDED")),
        (210, 475, ("REPAIR OR REPLACE", "LOCAL INDICATOR", "AS REQUIRED")),
        (285, 475, fwire), (475, 470, rep), (640, 320, fwire),
        (365, 560, recv), (445, 560, rep), (640, 490, rep),
        (510, 700, ("REPAIR OR REPLACE", "POWER SUPPLY", "AS REQUIRED")),
        (600, 700, rep),
    ):
        o.append(tcircle(x, y, lines))

    # --- dashed connectors: top decision ------------------------------
    link(o, [(340, 55), (340, 72), (165, 72), (165, 80)], head)
    link(o, [(340, 72), (515, 72), (515, 80)], head)
    link(o, [(165, 96), (165, 111)], head)
    link(o, [(515, 96), (515, 115)], head)

    # bypass / zero branch (OK from local indicator)
    link(o, [(165, 149), (165, 160), (80, 160), (80, 172)], head)
    link(o, [(165, 149), (165, 160), (255, 160), (255, 172)], head)
    link(o, [(80, 188), (80, 206)], head)
    link(o, [(255, 188), (255, 206)], head)
    link(o, [(80, 244), (80, 255), (45, 255), (45, 267)], head)
    link(o, [(80, 244), (80, 255), (125, 255), (125, 267)], head)
    link(o, [(45, 284), (45, 292)], head)
    link(o, [(125, 284), (125, 292)], head)
    link(o, [(255, 244), (255, 255), (215, 255), (215, 267)], head)
    link(o, [(255, 244), (255, 255), (285, 255), (285, 267)], head)
    link(o, [(215, 284), (215, 292)], head)
    link(o, [(285, 284), (285, 292)], head)

    # power-supply branch (NOT OK from local indicator)
    link(o, [(515, 145), (515, 160), (445, 160), (445, 172)], head)
    link(o, [(515, 145), (515, 160), (610, 160), (610, 172)], head)
    link(o, [(445, 188), (445, 210)], head)
    link(o, [(610, 188), (610, 206)], head)
    link(o, [(380, 240), (380, 258), (330, 258), (330, 267)], head)
    link(o, [(420, 240), (420, 258), (455, 258), (455, 267)], head)
    link(o, [(555, 244), (555, 258), (545, 258), (545, 267)], head)
    link(o, [(595, 244), (595, 258), (640, 258), (640, 267)], head)
    link(o, [(330, 284), (330, 350), (240, 350), (240, 361)], head)
    link(o, [(455, 284), (455, 301)], head)
    link(o, [(545, 284), (545, 381)], head)
    link(o, [(640, 284), (640, 292)], head)

    # monitor-output field-wiring branch
    link(o, [(240, 399), (240, 410), (215, 410), (215, 422)], head)
    link(o, [(240, 399), (240, 410), (280, 410), (280, 422)], head)
    link(o, [(215, 439), (215, 447)], head)
    link(o, [(280, 439), (280, 447)], head)

    # block-and-bypass-transmitter branch
    link(o, [(390, 339), (390, 451)], head)
    link(o, [(475, 339), (475, 442)], head)
    link(o, [(390, 489), (390, 505), (370, 505), (370, 512)], head)
    link(o, [(390, 489), (390, 505), (430, 505), (430, 512)], head)
    link(o, [(370, 529), (370, 532)], head)
    link(o, [(430, 529), (430, 532)], head)

    # power-transmitter-with-100-percent branch
    link(o, [(575, 419), (575, 435), (545, 435), (545, 442)], head)
    link(o, [(575, 419), (575, 435), (640, 435), (640, 442)], head)
    link(o, [(640, 459), (640, 462)], head)
    link(o, [(545, 459), (545, 470), (550, 470), (550, 581)], head)
    link(o, [(550, 619), (550, 630), (515, 630), (515, 642)], head)
    link(o, [(550, 619), (550, 630), (590, 630), (590, 642)], head)
    link(o, [(515, 659), (515, 672)], head)
    link(o, [(590, 659), (590, 672)], head)

    en_aria = (
        "Specific transmitter troubleshooting flowchart with dashed connectors. "
        "CHECK LOCAL INDICATOR branches OK to BLOCK AND BYPASS/ZERO TRANSMITTER, "
        "CHECK 0% / 4 mA and NOT OK to CHECK POWER SUPPLY VOLTAGE. The block and "
        "bypass step branches OK to CHECK 100%, 25%, 50%, 75% and NOT OK to CHECK "
        "PROCESS CONNECTIONS AND TUBING. CHECK PROCESS CONNECTIONS AND TUBING "
        "branches OK to REPAIR OR REPLACE TRANSMITTER AS REQUIRED and NOT OK to "
        "CLEAN PROCESS TAPS AND TUBING AS NEEDED. The first CHECK 100%, 25%, 50%, "
        "75% branches OK to CHECK RECEIVING INSTRUMENTATION and NOT OK to REPAIR "
        "OR REPLACE TRANSMITTER AS REQUIRED. CHECK POWER SUPPLY VOLTAGE branches "
        "OK to MONITOR OUTPUT SIGNAL and NOT OK to CHECK FIELD WIRING. MONITOR "
        "OUTPUT SIGNAL branches OK to CHECK FIELD WIRING and NOT OK to BLOCK AND "
        "BYPASS TRANSMITTER, CHECK 0% / 4 mA. BLOCK AND BYPASS TRANSMITTER, CHECK "
        "0% / 4 mA branches OK to CHECK 100%, 25%, 50%, 75% and NOT OK to REPAIR "
        "OR REPLACE TRANSMITTER AS REQUIRED. The first CHECK FIELD WIRING branches "
        "OK to REPAIR OR REPLACE LOCAL INDICATOR AS REQUIRED and NOT OK to REPAIR "
        "OR REPLACE FIELD WIRING AS REQUIRED. The second CHECK FIELD WIRING "
        "branches OK to POWER TRANSMITTER WITH 100%, CHECK 0% / 4 mA and NOT OK to "
        "REPAIR OR REPLACE FIELD WIRING AS REQUIRED. POWER TRANSMITTER WITH 100%, "
        "CHECK 0% / 4 mA branches OK to CHECK 100%, 25%, 50%, 75% and NOT OK to "
        "REPAIR OR REPLACE TRANSMITTER AS REQUIRED. The final CHECK 100%, 25%, 50%, "
        "75% branches OK to REPAIR OR REPLACE POWER SUPPLY AS REQUIRED and NOT OK "
        "to REPAIR OR REPLACE TRANSMITTER AS REQUIRED. CHECK RECEIVING "
        "INSTRUMENTATION is a terminal action."
    )
    vi_aria = (
        "Sơ đồ khắc phục sự cố cụ thể cho máy phát, gồm các bước kiểm tra chỉ "
        "thị tại chỗ, kiểm tra nguồn điện, theo dõi tín hiệu đầu ra, kiểm tra "
        "dây dẫn thực địa và kiểm tra 100%, 25%, 50%, 75%. Mỗi nhánh OK và NOT OK "
        "dẫn tới bước kiểm tra hoặc hành động kết thúc tương ứng, được nối bằng "
        "đường nét đứt."
    )
    return _fig(
        svg(680, 760, "".join(o), esc(vi_aria + " " + en_aria)),
        "Hình 33-1: Sơ đồ khắc phục sự cố cụ thể",
        "Figure 33-1: Specific Troubleshooting Framework Example",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 33-2
@_reg
def fig_f3302():
    """Figure 33-2: General Troubleshooting Framework Flowchart."""
    tag = "f3302"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    bx, bw, bh = 340, 220, 34
    ys = (60, 130, 200, 270, 340, 410, 480)
    boxes = (
        "DEFINE THE PROBLEM",
        ("COLLECT INFORMATION", "REGARDING PROBLEM"),
        "ANALYZE THE INFORMATION",
        "SUFFICIENT INFORMATION?",
        "PROPOSE A SOLUTION",
        "TEST PROPOSED SOLUTION",
        "REPAIR",
    )
    for y, label in zip(ys, boxes):
        o.append(rbox(bx, y, bw, bh, label, fs=8.5, fill="#fbfaf7"))
    for i, y in enumerate(ys, 1):
        o.append(_circle(170, y, 12, "#eef3fb", 0.9))
        o.append(T(170, y + 3.0, str(i), 9))

    # forward sequence
    for y1, y2 in ((77, 113), (147, 183), (217, 253), (357, 393)):
        link(o, [(bx, y1), (bx, y2)], head, color=GREEN, dash="")

    # box 4 -> box 2, labelled NO
    o.append(T(520, 262, "NO", 8.5, color="#b03a2e", weight="600"))
    link(o, [(450, 270), (560, 270), (560, 130), (450, 130)], head,
         color="#b03a2e", dash="")

    # box 4 -> box 5, labelled YES
    o.append(T(358, 306, "YES", 8.5, anchor="start", color=GREEN,
               weight="600"))
    link(o, [(bx, 287), (bx, 323)], head, color=GREEN, dash="")

    # box 6 -> box 3, labelled FAILURE
    o.append(T(88, 404, "FAILURE", 8.5, color="#b03a2e", weight="600"))
    link(o, [(230, 410), (120, 410), (120, 200), (230, 200)], head,
         color="#b03a2e", dash="")

    # box 6 -> box 7, labelled SUCCESS
    o.append(T(358, 446, "SUCCESS", 8.5, anchor="start", color=GREEN,
               weight="600"))
    link(o, [(bx, 427), (bx, 463)], head, color=GREEN, dash="")

    vi_aria = (
        "Lưu đồ bảy bước khắc phục sự cố: xác định vấn đề, thu thập thông tin, "
        "phân tích thông tin, kiểm tra thông tin đầy đủ hay không, đề xuất giải "
        "pháp, thử nghiệm giải pháp và sửa chữa. Nhánh NO quay lại bước thu thập "
        "thông tin, nhánh FAILURE quay lại bước phân tích, còn YES và SUCCESS "
        "tiếp tục xuống các bước tiếp theo."
    )
    en_aria = (
        "Seven numbered steps in a vertical flowchart: DEFINE THE PROBLEM, "
        "COLLECT INFORMATION REGARDING PROBLEM, ANALYZE THE INFORMATION, "
        "SUFFICIENT INFORMATION?, PROPOSE A SOLUTION, TEST PROPOSED SOLUTION "
        "and REPAIR. The NO branch loops from step 4 back to step 2, the FAILURE "
        "branch loops from step 6 back to step 3, while YES leads to step 5 and "
        "SUCCESS leads to step 7."
    )
    return _fig(
        svg(680, 530, "".join(o), esc(vi_aria + " " + en_aria)),
        "Hình 33-2: Lưu đồ khung khắc phục sự cố chung",
        "Figure 33-2: General Troubleshooting Framework Flowchart",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 33-3
@_reg
def fig_f3303():
    """Figure 33-3: Linear Troubleshooting Approach."""
    tag = "f3303"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Verbatim printed instruction block.
    steps = (
        "IN LINEAR ORDER:",
        "STEP #1 - CHECK PROCESS CONNECTION",
        "STEP #2 - CHECK PRESSURE TRANSMITTER",
        "STEP #3 - CHECK DCS INPUT",
        "STEP #4 - CHECK DCS",
        "STEP #5 - CHECK DCS OUTPUT",
        "STEP #6 - CHECK VALVE I/P",
        "STEP #7 - CHECK VALVE",
    )
    for i, s in enumerate(steps):
        o.append(T(40, 40 + i * 24, s, 8.5, anchor="start"))

    # Process line and its arrow.
    o.append(_line(60, 350, 612, 350, sw=1.6))
    o.append(_arrow(600, 350, 622, 350, sw=1.6, head=head))

    # Pressure transmitter and its impulse connection to the valve.
    o.append(_circle(200, 285, 22, "#fbfaf7", 1.2))
    o.append(T(200, 288, "PT 101", 7.5))
    o.append(_line(200, 307, 200, 342, sw=1.1))
    o.append(_poly([(188, 342), (188, 358), (212, 342), (212, 358)],
                   fill="#fbfaf7", sw=1.1, close=True))

    # Pressure-indicator controller with dashed signal from the transmitter.
    o.append(_rect(402, 233, 56, 34, "#eef3fb", 1.1))
    o.append(T(430, 253, "PIC 101", 7.5))
    o.append(_poly([(200, 263), (200, 225), (430, 225), (430, 233)],
                   color=GREY, sw=1.1, dash="4 3"))

    # I/P converter, control valve and positioner.
    o.append(_circle(480, 320, 14, "#fbfaf7", 1.1))
    o.append(_line(480, 334, 480, 342, sw=1.0))
    o.append(_poly([(468, 342), (468, 358), (492, 342), (492, 358)],
                   fill="#fbfaf7", sw=1.1, close=True))
    o.append(_circle(560, 320, 24, "#fbfaf7", 1.1))
    o.append(T(560, 323, "PV 101", 7.5))
    o.append(_poly([(430, 267), (430, 300), (480, 300), (480, 306)],
                   color=GREY, sw=1.1, dash="4 3"))
    o.append(_line(494, 320, 536, 320, sw=1.0, dash="4 3", color=GREY))
    o.append(T(200, 378, "FC", 7.5))

    # Numbered test points 1 to 7.
    for n, x, y in ((1, 225, 320), (2, 232, 285), (3, 330, 222),
                    (4, 470, 236), (5, 450, 290), (6, 505, 306),
                    (7, 508, 350)):
        o.append(_circle(x, y, 6.5, "#eef3fb", 0.8))
        o.append(T(x, y + 2.6, str(n), 6.5))

    vi_aria = (
        "Sơ đồ P" + AMP + "ID cách tiếp cận tuyến tính gồm đường công nghệ, van điều khiển, "
        "máy phát áp suất PT 101, bộ điều khiển PIC 101, van PV 101 và tín hiệu "
        "nét đứt. Bảy điểm thử được đánh số 1 đến 7, kèm bảng hướng dẫn IN LINEAR "
        "ORDER với các bước từ STEP #1 - CHECK PROCESS CONNECTION đến STEP #7 - "
        "CHECK VALVE."
    )
    en_aria = (
        "P" + AMP + "ID-style linear troubleshooting schematic with a process line, a "
        "control valve, PT 101, PIC 101, PV 101, FC, a dashed signal line and "
        "numbered test points 1 to 7. The printed instruction block reads IN "
        "LINEAR ORDER: STEP #1 - CHECK PROCESS CONNECTION, STEP #2 - CHECK "
        "PRESSURE TRANSMITTER, STEP #3 - CHECK DCS INPUT, STEP #4 - CHECK DCS, "
        "STEP #5 - CHECK DCS OUTPUT, STEP #6 - CHECK VALVE I/P and STEP #7 - "
        "CHECK VALVE."
    )
    return _fig(
        svg(680, 430, "".join(o), esc(vi_aria + " " + en_aria)),
        "Hình 33-3: Cách tiếp cận khắc phục sự cố tuyến tính",
        "Figure 33-3: Linear Troubleshooting Approach",
        vi_aria, en_aria)
