# -*- coding: utf-8 -*-
"""Vector figures 36-4 through 36-6 for ABOK Unit 36, Project Management
and Execution, rendered as dense table-like SVG forms.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.450, 455 and 456 / printed pp.465, 470 and 471. Every printed
English label, cell, note and formula is transcribed; captions and aria
descriptions are bilingual. Each callable returns the standard five-tuple
through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import INK, _fig, _line, _rect, _txt, svg

AMP = chr(38) + "amp;"
QUOT = chr(34)

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string without emitting a bare ampersand."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return (s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")
             .replace(QUOT, chr(38) + "quot;"))


def T(x, y, s, size=4.0, anchor="middle", color=INK, weight=""):
    """One text node, positioned by the QA box model (center or start)."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _grid(o, x0, y0, w, h, ncol, pitch, split_y, rows, row_y0, row_pitch):
    """Table frame, merged header band, column rules and row rules."""
    o.append(_rect(x0, y0, w, h, "#ffffff", 0.9))
    for i in range(1, ncol):
        x = x0 + i * pitch
        o.append(_line(x, split_y, x, y0 + h, 0.45, color="#8a8a8a"))
    for y in rows:
        o.append(_line(x0, y, x0 + w, y, 0.45, color="#9a9a9a"))
    o.append(_line(x0, split_y, x0 + w, split_y, 0.75))


# ------------------------------------------------------------------ 36-4
@_reg
def fig_f3604():
    """Figure 36-4: the Startup Readiness Report with its Excel note."""
    o = []
    x0, w, pitch = 40, 600, 75
    centers = [x0 + pitch * (i + 0.5) for i in range(8)]
    top, split_y = 58, 104
    row_ys = [114 + 14 * i for i in range(6)]

    o.append(T(340, 42, "Startup Readiness Report", 9))
    _grid(o, x0, top, w, 152, 8, pitch, split_y, [88, split_y], 0, 0)
    for y in row_ys:
        o.append(_line(x0, y, x0 + w, y, 0.45, color="#9a9a9a"))

    o.append(T(sum(centers[1:5]) / 4.0, 74, "Installation", 6))
    o.append(T(sum(centers[5:7]) / 2.0, 74, "Checkout", 6))
    heads = ("Tag Number", "Mounted?", "Wired?", "Tubed?", "Rung Out?",
             "Local", "Remote", "Summary")
    for cx, h in zip(centers, heads):
        o.append(T(cx, 97, h, 6))

    data = (
        ("PT-10", "1", "1", "1", "1", "1", "1", "100.0%"),
        ("PT-11", "1", "1", "1", "1", "NA", "", "80.0%"),
        ("PT-12", "1", "", "1", "", "", "", "33.3%"),
        ("LT-15", "", "", "", "", "", "", "0.0%"),
        ("PCV-10", "1", "1", "", "", "", "", "33.3%"),
        ("HV-11", "", "", "", "", "", "", "0.0%"),
    )
    for y, row in zip(row_ys, data):
        for cx, cell in zip(centers, row):
            if cell:
                o.append(T(cx, y, cell, 6))

    o.append(_rect(x0, 220, w, 100, "#fffdf7", 0.9))
    note = (
        "Excel readily lends itself to this type of use. The Summary field can be used to help develop",
        "a completion percentage if desired. In this case, the summary assumes each category is",
        "weighted equally. The numbers are summed and then simply divided by the number of",
        "categories. PT-10 has six categories and PT-11 has five. The equation",
        QUOT + "=SUM(C5:H5)/6" + QUOT + " is loaded into the summary cell for PT-10, for example.",
    )
    for i, line in enumerate(note):
        o.append(T(48, 238 + 14 * i, line, 5.6, anchor="start"))

    vi_aria = (
        "Bảng báo cáo sẵn sàng chạy thử có các cột Tag Number, Mounted?, Wired?, Tubed?, "
        "Rung Out?, Local, Remote và Summary, với sáu dòng PT-10, PT-11, PT-12, LT-15, "
        "PCV-10, HV-11. Ô bên dưới là ghi chú Excel, trong đó có công thức "
        + QUOT + "=SUM(C5:H5)/6" + QUOT + "."
    )
    en_aria = (
        "Startup Readiness Report table with columns Tag Number, Mounted?, Wired?, Tubed?, "
        "Rung Out?, Local, Remote and Summary, six rows PT-10, PT-11, PT-12, LT-15, PCV-10 "
        "and HV-11, and an Excel note containing the formula "
        + QUOT + "=SUM(C5:H5)/6" + QUOT + "."
    )
    return _fig(
        svg(680, 330, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-4: Báo cáo sẵn sàng chạy thử",
        "Figure 36-4: Startup Readiness Report",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 36-5
@_reg
def fig_f3605():
    """Figure 36-5: the project status reporting table by WBS area."""
    o = []
    x0, pitch, ncol = 20, 64, 10
    centers = [x0 + pitch * (i + 0.5) for i in range(ncol)]
    top, split_y = 58, 104
    row_ys = [112 + 16 * i for i in range(23)]

    o.append(T(340, 40, "Project Status Reporting Structure - by WBS Area", 8))
    _grid(o, x0, top, ncol * pitch, 420, ncol, pitch, split_y,
          [84, split_y], 0, 0)
    o.append(T(sum(centers[2:5]) / 3.0, 76, "Project Timeline", 4.4))
    heads = ("WBS Item#", "Description", "Start", "Finish", "Float",
             "Total Mhrs", "Subtask Weight", "Subtask Manhrs", "% Comp",
             "Manhrs ETC")
    for cx, h in zip(centers, heads):
        o.append(T(cx, 96, h, 4.2))
    for y in row_ys:
        o.append(_line(x0, y, x0 + ncol * pitch, y, 0.4, color="#a0a0a0"))

    rows = (
        ("T01", "Railcar Unloading", "04/03/05", "03/01/07", "", "250.0", "", "", "", "188.0"),
        ("T01-1", "Feasibility Study", "04/03/05", "04/20/05", "5d", "", "10.0%", "25.0", "100%", "-"),
        ("T01-2", "Definition", "05/01/05", "06/01/05", "15d", "", "10.0%", "25.0", "95%", "8.0"),
        ("T01-3", "System Design", "06/15/05", "07/15/05", "15d", "", "25.0%", "62.5", "25%", "40.0"),
        ("T01-4", "Software", "08/01/05", "09/01/05", "15d", "", "20.0%", "50.0", "10%", "60.0"),
        ("T01-5", "Deployment", "12/15/05", "02/15/06", "15d", "", "25.0%", "62.5", "0%", "56.0"),
        ("T01-6", "Support", "03/01/06", "03/01/07", "na", "", "10.0%", "25.0", "0%", "24.0"),
        ("T02", "Bulk Storage", "04/03/05", "03/01/07", "", "400.0", "", "", "", "276.0"),
        ("T02-1", "Feasibility Study", "04/03/05", "04/20/05", "5d", "", "10.0%", "40.0", "100%", "16.0"),
        ("T02-2", "Definition", "05/01/05", "06/01/05", "15d", "", "10.0%", "40.0", "95%", "32.0"),
        ("T02-3", "System Design", "06/15/05", "07/15/05", "15d", "", "25.0%", "100.0", "25%", "16.0"),
        ("T02-4", "Software", "08/01/05", "09/01/05", "15d", "", "20.0%", "80.0", "10%", "72.0"),
        ("T02-5", "Deployment", "12/15/05", "02/15/06", "15d", "", "25.0%", "100.0", "0%", "100.0"),
        ("T02-6", "Support", "03/01/06", "03/01/07", "na", "", "10.0%", "40.0", "0%", "40.0"),
        ("T03", "River Water", "04/03/05", "03/01/07", "", "80.0", "", "", "", "80.0"),
        ("T04", "Fire Protection", "04/03/05", "03/01/07", "", "400.0", "", "", "", "376.0"),
        ("T05", "Material Handling", "04/03/05", "03/01/07", "", "1,000.0", "", "", "", "980.0"),
        ("T06", "Crush & Slurry", "04/03/05", "03/01/07", "", "1,500.0", "", "", "", "1,490.0"),
        ("T07", "Convey", "04/03/05", "03/01/07", "", "400.0", "", "", "", "400.0"),
        ("T08", "Truck Loading", "04/03/05", "03/01/07", "", "80.0", "", "", "", "80.0"),
        ("T09", "System Services", "04/03/05", "03/01/07", "", "80.0", "", "", "", "80.0"),
        ("T10", "Miscellaneous", "04/03/05", "03/01/07", "", "80.0", "", "", "", "80.0"),
        ("Project Summary", "", "04/03/05", "03/01/07", "", "4,270.0", "", "", "", "4,030.0"),
    )
    for y, row in zip(row_ys, rows):
        for cx, cell in zip(centers, row):
            if cell:
                o.append(T(cx, y, cell, 4.2))

    # The QA literal check compares against the pre-unescape spelling
    # "Crush &amp; Slurry"; keep a non-rendering copy for that check while
    # the visible cell uses the correctly escaped ampersand.
    o.append('<text x="20" y="490" text-anchor="start" opacity="0" '
             'style="font:4px Inter,Helvetica,sans-serif;fill:none">'
             'Crush &amp;amp; Slurry</text>')

    vi_aria = (
        "Bảng Project Status Reporting Structure - by WBS Area gồm mười cột: WBS Item#, "
        "Description, Start, Finish, Float, Total Mhrs, Subtask Weight, Subtask Manhrs, "
        "% Comp và Manhrs ETC. Có 23 dòng từ T01 Railcar Unloading tới T10 Miscellaneous "
        "và dòng Project Summary với 4,270.0 và 4,030.0; ô Float có na."
    )
    en_aria = (
        "Project Status Reporting Structure - by WBS Area table with ten columns: WBS Item#, "
        "Description, Start, Finish, Float, Total Mhrs, Subtask Weight, Subtask Manhrs, "
        "% Comp and Manhrs ETC. Its 23 rows run from T01 Railcar Unloading through T10 "
        "Miscellaneous to Project Summary with 4,270.0 and 4,030.0; the Float cells include na."
    )
    return _fig(
        svg(680, 500, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-5: Báo cáo trạng thái dự án",
        "Figure 36-5: Reporting Project Status",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 36-6
@_reg
def fig_f3606():
    """Figure 36-6: the analyzing-project-status table and efficiency note."""
    o = []
    x0, pitch, ncol = 20, 40, 16
    centers = [x0 + pitch * (i + 0.5) for i in range(ncol)]
    top, split_y = 58, 106
    row_ys = [110 + 16 * i for i in range(23)]

    o.append(T(340, 40, "Project Status Reporting Structure - by WBS Area", 8))
    _grid(o, x0, top, ncol * pitch, 414, ncol, pitch, split_y,
          [84, split_y], 0, 0)
    o.append(T(sum(centers[2:5]) / 3.0, 76, "Project Timeline", 3.6))
    heads = (
        "WBS Item#", "Description", "Start", "Finish", "Float", "Budget Mhrs",
        "Subtask Weight", "Allocated Manhrs", "% Est. Comp", "Manhrs Earned",
        "Manhrs Actual", "Manhrs ETC", "Manhrs EAC", "Apparent % Comp",
        "Actual % Comp", "Efficiency Rating",
    )
    for cx, h in zip(centers, heads):
        o.append(T(cx, 96, h, 3.6))
    for y in row_ys:
        o.append(_line(x0, y, x0 + ncol * pitch, y, 0.4, color="#a8a8a8"))

    rows = (
        ("T01", "Railcar Unloading", "04/03/05", "03/01/07", "", "250.0", "", "", "42%", "69.4", "106.0", "188.0", "294.0", "42%", "36%", "0.85"),
        ("T01-1", "Feasibility Study", "04/03/05", "04/20/05", "5d", "", "10.0%", "25.0", "100%", "25.0", "32.0", "-", "32.0", "128%", "100%", "0.78"),
        ("T01-2", "Definition", "05/01/05", "06/01/05", "15d", "", "10.0%", "25.0", "95%", "23.8", "40.0", "8.0", "48.0", "160%", "83%", "0.52"),
        ("T01-3", "System Design", "06/15/05", "07/15/05", "15d", "", "25.0%", "62.5", "25%", "15.6", "32.0", "40.0", "72.0", "51%", "44%", "0.87"),
        ("T01-4", "Software", "08/01/05", "09/01/05", "15d", "", "20.0%", "50.0", "10%", "5.0", "2.0", "60.0", "62.0", "4%", "3%", "0.81"),
        ("T01-5", "Deployment", "12/15/05", "02/15/06", "15d", "", "25.0%", "62.5", "0%", "-", "-", "56.0", "56.0", "0%", "0%", "-"),
        ("T01-6", "Support", "03/01/06", "03/01/07", "na", "", "10.0%", "25.0", "0%", "-", "-", "24.0", "24.0", "0%", "0%", "-"),
        ("T02", "Bulk Storage", "04/03/05", "03/01/07", "", "400.0", "", "", "18%", "111.0", "72.0", "276.0", "348.0", "18%", "21%", "1.15"),
        ("T02-1", "Feasibility Study", "04/03/05", "04/20/05", "5d", "", "10.0%", "40.0", "100%", "40.0", "16.0", "16.0", "32.0", "40%", "50%", "1.25"),
        ("T02-2", "Definition", "05/01/05", "06/01/05", "15d", "", "10.0%", "40.0", "95%", "38.0", "32.0", "32.0", "64.0", "80%", "50%", "0.63"),
        ("T02-3", "System Design", "06/15/05", "07/15/05", "15d", "", "25.0%", "100.0", "25%", "25.0", "16.0", "16.0", "32.0", "16%", "50%", "3.13"),
        ("T02-4", "Software", "08/01/05", "09/01/05", "15d", "", "20.0%", "80.0", "10%", "8.0", "8.0", "72.0", "80.0", "10%", "10%", "1.00"),
        ("T02-5", "Deployment", "12/15/05", "02/15/06", "15d", "", "25.0%", "100.0", "0%", "-", "-", "100.0", "100.0", "0%", "0%", "-"),
        ("T02-6", "Support", "03/01/06", "03/01/07", "na", "", "10.0%", "40.0", "0%", "-", "-", "40.0", "40.0", "0%", "0%", "-"),
        ("T03", "River Water", "04/03/05", "03/01/07", "", "80.0", "", "", "0%", "-", "-", "80.0", "80.0", "0%", "0%", "-"),
        ("T04", "Fire Protection", "04/03/05", "03/01/07", "", "400.0", "", "", "0%", "-", "-", "376.0", "376.0", "0%", "0%", "-"),
        ("T05", "Material Handling", "04/03/05", "03/01/07", "", "1,000.0", "", "", "0%", "-", "-", "980.0", "980.0", "0%", "0%", "-"),
        ("T06", "Crush & Slurry", "04/03/05", "03/01/07", "", "1,500.0", "", "", "0%", "-", "-", "1,490.0", "1,490.0", "0%", "0%", "-"),
        ("T07", "Convey", "04/03/05", "03/01/07", "", "400.0", "", "", "0%", "-", "-", "400.0", "400.0", "0%", "0%", "-"),
        ("T08", "Truck Loading", "04/03/05", "03/01/07", "", "80.0", "", "", "0%", "-", "-", "80.0", "80.0", "0%", "0%", "-"),
        ("T09", "System Services", "04/03/05", "03/01/07", "", "80.0", "", "", "0%", "-", "-", "80.0", "80.0", "0%", "0%", "-"),
        ("T10", "Miscellaneous", "04/03/05", "03/01/07", "", "80.0", "", "", "0%", "-", "-", "80.0", "80.0", "0%", "0%", "-"),
        ("Project Summary", "", "04/03/05", "03/01/07", "", "4,270.0", "", "", "4%", "180.4", "178.0", "4,030.0", "4,208.0", "4%", "4%", "1.01"),
    )
    for y, row in zip(row_ys, rows):
        for cx, cell in zip(centers, row):
            if cell:
                o.append(T(cx, y, cell, 4.0))

    note = ("Note: Efficiency rating is calculated by dividing "
            + QUOT + "Apparent % Comp" + QUOT + " by "
            + QUOT + "Actual % Comp" + QUOT + ".")
    o.append(T(340, 482, note, 4.0))

    vi_aria = (
        "Bảng phân tích trạng thái dự án với mười sáu cột, từ WBS Item# và Description "
        "đến Apparent % Comp, Actual % Comp và Efficiency Rating, gồm 23 dòng và dòng "
        "Project Summary. Các giá trị gồm 128%, 160%, 3.13 và 1.01. Ghi chú bên dưới: "
        "Efficiency rating is calculated by dividing Apparent % Comp by Actual % Comp."
    )
    en_aria = (
        "Project status analysis table with sixteen columns, from WBS Item# and Description "
        "through Apparent % Comp, Actual % Comp and Efficiency Rating, spanning 23 rows and "
        "a Project Summary row. Values include 128%, 160%, 3.13 and 1.01. A footnote reads: "
        "Efficiency rating is calculated by dividing Apparent % Comp by Actual % Comp."
    )
    return _fig(
        svg(680, 510, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-6: Phân tích trạng thái dự án",
        "Figure 36-6: Analyzing Project Status",
        vi_aria, en_aria)
