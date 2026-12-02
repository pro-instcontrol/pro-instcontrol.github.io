# -*- coding: utf-8 -*-
"""Vector figures 35-5 through 35-8 for ABOK Unit 35, Automation Benefits
and Project Justifications.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.434, 435 and 437 / printed pp.448, 449 and 451. The four printed
drawings are redrawn as XML-valid inline SVG with their verified printed
English labels; captions and aria descriptions are bilingual. Each callable
returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, INK, _arrow, _defs, _ellipse, _fig, _line,
                  _poly, _rect, _txt, svg)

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
    """Local marker definitions with ids unique to one figure."""
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def _sub_npv(x, y, size=10):
    """NPV with the printed subscript-style YEL as one text element."""
    return _txt(x, y, "NPV<sub>YEL</sub>", size, weight="600")


# ------------------------------------------------------------------ 35-5
@_reg
def fig_f3505():
    """Figure 35-5: the lifecycle economic model with two green ellipses."""
    tag = "f3505"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    o.append(T(340, 40, "Economic Profile = Lifecycle Benefits- Lifecycle "
               "Costs", 13, weight="600"))

    # Upper ellipse: NPV(YEL) of annual manufacturing cost and production.
    o.append(_ellipse(226, 128, 165, 46, fill="#b9efb9", sw=1.3, color=GREEN))
    o.append(_sub_npv(100, 136, 12))
    o.append(T(138, 132, "(", 28))
    o.append(T(196, 112, "Annual Mfg. Cost +", 9))
    o.append(T(196, 132, "Savings", 9))
    o.append(T(305, 112, "Annual Production", 9))
    o.append(T(305, 132, "Increases", 9))
    o.append(T(365, 132, ")", 28))

    # Lower ellipse: project cost plus NPV(YEL) of annual operating costs.
    o.append(_ellipse(350, 240, 325, 47, fill="#b9efb9", sw=1.3, color=GREEN))
    o.append(T(72, 240, "System Price", 7.2))
    o.append(T(105, 240, "+", 11))
    o.append(T(150, 240, "Initial Eng. Costs", 7.2))
    o.append(T(196, 240, "+", 11))
    o.append(T(245, 240, "Installation Costs", 7.2))
    o.append(T(291, 240, "+", 11))
    o.append(_sub_npv(325, 240, 10))
    o.append(T(352, 240, "(", 22))
    o.append(T(395, 240, "Annual Eng. Costs", 7.2))
    o.append(T(437, 240, "+", 11))
    o.append(T(480, 240, "Annual Ops. Costs", 7.2))
    o.append(T(522, 240, "+", 11))
    o.append(T(570, 240, "Annual Maint. Costs", 7.2))
    o.append(T(620, 240, ")", 22))

    # Printed arrows run from the title terms down into the two ellipses.
    o.append(_arrow(445, 58, 350, 108, sw=1.4, head=head))
    o.append(_arrow(545, 58, 470, 197, sw=1.4, head=head))

    vi_aria = (
        "Mô hình kinh tế vòng đời có tiêu đề in đậm Economic Profile = "
        "Lifecycle Benefits- Lifecycle Costs, gồm hai hình elip màu xanh lá. "
        "Elip trên chứa NPV với YEL dạng chỉ số dưới và các nhãn Annual Mfg. "
        "Cost +, Savings, Annual Production, Increases. Elip dưới chứa System "
        "Price, Initial Eng. Costs, Installation Costs, NPV với YEL dạng chỉ "
        "số dưới, Annual Eng. Costs, Annual Ops. Costs và Annual Maint. Costs. "
        "Hai mũi tên đen đi từ các thuật ngữ trong tiêu đề xuống hai elip."
    )
    en_aria = (
        "Lifecycle economic model headed in bold Economic Profile = "
        "Lifecycle Benefits- Lifecycle Costs, with two green ellipses. The "
        "upper ellipse holds NPV with subscript-style YEL and the labels "
        "Annual Mfg. Cost +, Savings, Annual Production and Increases. The "
        "lower ellipse holds System Price, Initial Eng. Costs, Installation "
        "Costs, NPV with subscript-style YEL, Annual Eng. Costs, Annual Ops. "
        "Costs and Annual Maint. Costs. Two black arrows run from the terms "
        "in the title down into the two ellipses."
    )
    return _fig(
        svg(680, 320, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-5: Mô hình kinh tế vòng đời",
        "Figure 35-5: Lifecycle Economic Model",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-6
@_reg
def fig_f3506():
    """Figure 35-6: the actual lifecycle capital economic profile."""
    o = []
    base = 400
    o.append(_line(130, 108, 130, base, sw=1.6))
    o.append(_line(130, base, 645, base, sw=1.6))
    o.append(T(105, 250, "$", 12))
    o.append(T(385, 440, "Time", 13))

    # Tall first bar with its grey Price segment and black cap.
    o.append(_rect(150, 330, 30, 70, fill="#e8e8e8", sw=0.9))
    o.append(_rect(150, 145, 30, 185, fill="#111111", sw=0.8))
    dy = "0 12 12 12 12"
    o.append('<text x="165" y="346" dy="%s" text-anchor="middle" '
             'style="font:8.5px Inter,Helvetica,sans-serif;fill:#111">Price</text>'
             % dy)

    for x, top in zip((204, 258, 312, 366, 420, 474, 528, 582),
                      (285, 320, 316, 318, 320, 310, 302, 288)):
        o.append(_rect(x, top, 30, base - top, fill="#111111", sw=0.8))
    o.append(T(290, 300, "Lifecycle Cost", 11))

    # The measured benefit declines continuously across the profile.
    o.append(_poly([(205, 175), (600, 255)], color=BLUE, sw=2.4, dash="9 6"))
    o.append(T(400, 150, "Lifecycle Benefit", 12, color=BLUE,
               weight="600"))

    vi_aria = (
        "Hồ sơ kinh tế vốn vòng đời thực tế có trục dọc mang nhãn $ và trục "
        "ngang mang nhãn Time. Thanh đầu tiên rất cao gồm đoạn dưới màu xám "
        "mang nhãn Price và phần trên màu đen; các thanh màu đen tiếp theo "
        "mang nhãn Lifecycle Cost. Đường gạch đứt màu xanh dương mang nhãn "
        "Lifecycle Benefit dốc liên tục xuống từ trái sang phải."
    )
    en_aria = (
        "Actual lifecycle capital economic profile with a vertical axis "
        "labelled $ and a horizontal axis labelled Time. The first tall bar "
        "has a grey lower segment labelled Price and a black cap; the "
        "following black bars are labelled Lifecycle Cost. A blue dashed "
        "line labelled Lifecycle Benefit slopes continuously downward from "
        "left to right."
    )
    return _fig(
        svg(680, 470, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-6: Hồ sơ kinh tế vốn vòng đời thực tế",
        "Figure 35-6: Actual Lifecycle Capital Economic Profile",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-7
@_reg
def fig_f3507():
    """Figure 35-7: the printed seven-column lifecycle cost breakdown grid."""
    o = []
    x0, x1 = 10, 165
    edges = [x0, x1, 249, 333, 417, 501, 585, 669]
    o.append(_rect(x0, 60, 659, 122, fill="#ffffff", sw=1.4))
    for x in edges[1:-1]:
        o.append(_line(x, 60, x, 182, sw=0.9))
    o.append(_line(x0, 132, 669, 132, sw=1.1))

    # First header cell is blank; the remaining six carry printed headers.
    headers = (
        (207, ("System", "Price"), (84, 104)),
        (291, ("Initial Eng.", "Costs"), (78, 98)),
        (375, ("Installation", "Costs"), (78, 98)),
        (459, ("Annual", "Eng.", "Costs"), (72, 90, 108)),
        (543, ("Annual", "Ops.", "Costs"), (72, 90, 108)),
        (627, ("Annual", "Maint.", "Costs"), (72, 90, 108)),
    )
    for cx, lines, ys in headers:
        for label, y in zip(lines, ys):
            o.append(T(cx, y, label, 8, weight="600"))

    o.append(T(87, 145, "Average first 5-", 7.5))
    o.append(T(87, 163, "year % of cost", 7.5))
    for cx, value in zip((207, 291, 375, 459, 543, 627),
                         ("23.2%", "28.5%", "16.1%", "9.3%", "7.6%",
                          "15.3%")):
        o.append(T(cx, 157, value, 8.5, weight="600"))

    vi_aria = (
        "Bảng vector bảy cột có ô tiêu đề đầu tiên để trống. Các tiêu đề in "
        "theo thứ tự System Price, Initial Eng. Costs, Installation Costs, "
        "Annual Eng. Costs, Annual Ops. Costs và Annual Maint. Costs. Nhãn "
        "dòng là Average first 5- year % of cost. Các giá trị in theo thứ tự "
        "cột từ trái sang phải là 23.2%, 28.5%, 16.1%, 9.3%, 7.6% và 15.3%."
    )
    en_aria = (
        "Seven-column vector grid with the first header cell blank. The "
        "printed headers in order are System Price, Initial Eng. Costs, "
        "Installation Costs, Annual Eng. Costs, Annual Ops. Costs and Annual "
        "Maint. Costs. The row label is Average first 5- year % of cost. The "
        "printed values in left-to-right column order are 23.2%, 28.5%, "
        "16.1%, 9.3%, 7.6% and 15.3%."
    )
    return _fig(
        svg(680, 220, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-7: Phân tích chi phí vòng đời",
        "Figure 35-7: Lifecycle Cost Breakdown",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-8
@_reg
def fig_f3508():
    """Figure 35-8: real time accounting hierarchy over a process plant."""
    tag = "f3508"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # One Plant Finance box at the top.
    o.append(_rect(290, 18, 100, 36, fill="#f3f3f3", sw=1.1))
    o.append(T(340, 32, "Plant", 9, weight="600"))
    o.append(T(340, 46, "Finance", 9, weight="600"))

    # Three Area Activity Accounting boxes below it.
    areas = (150, 340, 530)
    for cx in areas:
        o.append(_rect(cx - 67, 92, 134, 44, fill="#f3f3f3", sw=1.1))
        o.append(T(cx, 105, "Area", 7.5))
        o.append(T(cx, 117, "Activity", 7.5))
        o.append(T(cx, 129, "Accounting", 7.5))
    o.append(_line(340, 54, 340, 76, sw=1.0))
    o.append(_line(150, 76, 530, 76, sw=1.0))
    for cx in areas:
        o.append(_line(cx, 76, cx, 92, sw=1.0))

    # Eight Dynamic Perf. Meas. boxes.
    dyn = (55, 135, 215, 295, 375, 455, 535, 615)
    for cx in dyn:
        o.append(_rect(cx - 35, 168, 70, 38, fill="#f3f3f3", sw=1.0))
        o.append(T(cx, 179, "Dynamic", 6.5))
        o.append(T(cx, 190, "Perf.", 6.5))
        o.append(T(cx, 201, "Meas.", 6.5))
    for cx, targets in zip(areas, (dyn[:3], dyn[3:6], dyn[6:])):
        for tx in targets:
            o.append(_line(cx, 136, tx, 168, sw=0.8))

    # Simple process-plant schematic: tanks, columns and horizontal flow.
    o.append(_rect(70, 232, 540, 130, fill="#ffffff", sw=1.2))
    o.append(_arrow(14, 297, 70, 297, sw=1.6, head=head))
    o.append(_arrow(610, 297, 666, 297, sw=1.6, head=head))
    o.append(_line(70, 297, 610, 297, sw=1.2))

    for cx, cy, rx, ry, bottom in ((132, 270, 22, 7, 300),
                                   (132, 326, 20, 6, 350),
                                   (252, 272, 27, 6, 292),
                                   (252, 326, 25, 6, 348),
                                   (510, 272, 24, 7, 296),
                                   (510, 326, 22, 6, 350)):
        o.append(_ellipse(cx, cy, rx, ry, fill="#fbfaf7", sw=1.1))
        o.append(_line(cx - rx, cy, cx - rx, bottom, sw=1.1))
        o.append(_line(cx + rx, cy, cx + rx, bottom, sw=1.1))
        o.append(_ellipse(cx, bottom, rx, ry, fill="#fbfaf7", sw=1.1))

    for cx, cy, w, h in ((346, 250, 26, 56), (430, 258, 22, 48)):
        o.append(_rect(cx - w / 2.0, cy, w, h, fill="#fbfaf7", sw=1.1))
        o.append(_ellipse(cx, cy, w / 2.0, 6, fill="#fbfaf7", sw=1.1))
        o.append(_line(cx, cy + 12, cx, cy + h - 10, sw=0.7))

    for y in (264, 312, 334):
        o.append(_arrow(154, y, 232, y, sw=1.0, head=head))
        o.append(_arrow(370, y, 488, y, sw=1.0, head=head))
    for cx in dyn:
        o.append(_line(cx, 206, cx, 232, sw=0.7))

    vi_aria = (
        "Hệ thống kế toán thời gian thực có một ô Plant Finance ở trên cùng, "
        "ba ô Area Activity Accounting ở hàng giữa và tám ô Dynamic Perf. "
        "Meas. ở hàng thứ ba, nối xuống sơ đồ nhà máy gồm các bình, cột tháp "
        "và các mũi tên dòng chảy ngang."
    )
    en_aria = (
        "Real time accounting hierarchy with one Plant Finance box at the "
        "top, three Area Activity Accounting boxes in the middle row and "
        "eight Dynamic Perf. Meas. boxes below them, linking down to a "
        "process-plant schematic with tanks, columns and horizontal flow "
        "arrows."
    )
    return _fig(
        svg(680, 380, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-8: Kế toán thời gian thực",
        "Figure 35-8: Real Time Accounting",
        vi_aria, en_aria)
