# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 17 (PDF pp. 175-205).

Eight simplified vector redrawings of the printed process-index diagrams:
plant operations management (p. 176), plant performance management (p. 182),
plant production management (p. 184), the FORWARD refinery scheduling Gantt
screenshot (p. 187), polycarbonate monomers (p. 191), the polycarbonate plant
(p. 192), the polyethylene reactor (p. 194) and production accounting (p. 202).
Each public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _f, _fig, _line, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


# ---------------------------------------------------------------- helpers
def _title(o, en, sub):
    o.append(_txt(340, 28, esc(en), 10.0, color=INK, weight="600"))
    o.append(_txt(340, 45, esc(sub), 6.7, color=GREY))


def _foot(o, h):
    o.append(_txt(340, h - 12,
                  esc("Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"),
                  6.6, color=GREY))


def _blk(x, y, w, h, label, hi=False, fill=None, size=7.4, dark=False):
    """A labelled box; `dark` gives white text on a blue field."""
    fill = fill or ("#2f6f9e" if dark else ("#dbeafe" if hi else "#eef3fb"))
    stroke = BLUE if (hi or dark) else INK
    col = "#ffffff" if dark else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.5) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.5), esc(ln), size,
                      color=col, weight="600" if (hi or dark) else ""))
    return "".join(o)


def _tag(x, y, lab, w=26):
    return (_rect(x, y, w, 16, fill="#eef3fb", sw=0.9, stroke=BLUE)
            + _txt(x + w / 2.0, y + 11.5, esc(lab), 6.8,
                   color=INK, weight="600"))


def _oval(cx, cy, rx, ry, label, dark=False, size=7.0):
    fill = "#2f6f9e" if dark else "#ffffff"
    col = "#ffffff" if dark else INK
    o = [_ellipse(cx, cy, rx, ry, fill=fill, sw=1.1,
                  color=BLUE if dark else INK)]
    lines = [ln for ln in label.split("\n") if ln]
    cy0 = cy - (len(lines) - 1) * (size + 1.2) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(cx, cy0 + i * (size + 1.2), esc(ln), size, color=col))
    return "".join(o)


def _valve(cx, cy, color=INK):
    return _poly([(cx - 6, cy - 5), (cx + 6, cy), (cx - 6, cy + 5)],
                 fill="#ffffff", sw=1.0, color=color, close=True)


# ------------------------------------------------------------------ 17.1
@_reg
def fig_f171():
    """Figure 17.1 - Business.FLEX PKS plant operations management (p. 176)."""
    w, h = 680, 440
    o = [_defs()]
    o.append(_rect(14, 12, 652, 396, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PLANT OPERATIONS MANAGEMENT - BUSINESS.FLEX PKS",
           "RPMS planning, ASSAY feedstock selection, scheduling, operating "
           "instructions, advanced control, operations monitoring, logbook "
           "and event monitoring")

    o.append(_blk(50, 76, 160, 40, "RPMS: plant\nplanning", size=7.2))
    o.append(_blk(470, 76, 180, 40, "ASSAY: feedstock\nselection", size=7.2))
    o.append(_arrow(210, 92, 470, 92, sw=1.1, color=BLUE))
    o.append(_arrow(470, 100, 210, 100, sw=1.1, color=BLUE))

    o.append(_blk(50, 156, 160, 40, "Scheduling", size=7.4))
    o.append(_blk(470, 156, 180, 40, "LIMS: quality and\nproduct data", size=7.0))

    o.append(_blk(50, 246, 160, 44, "Operating\ninstructions",
                  dark=True, size=7.4))
    o.append(_blk(250, 246, 180, 44, "Operations\nmonitoring",
                  dark=True, size=7.4))
    o.append(_blk(470, 246, 180, 44, "Operations\nlogbook",
                  dark=True, size=7.4))

    o.append(_blk(90, 344, 180, 44, "Advanced process control\nand optimization",
                  size=7.0))
    o.append(_blk(470, 344, 180, 44, "Event\nmonitoring",
                  dark=True, size=7.4))

    # main planning and instruction flow
    o.append(_arrow(130, 116, 130, 156, sw=1.2, color=BLUE))
    o.append(_arrow(130, 196, 130, 246, sw=1.2, color=BLUE))
    o.append(_arrow(180, 290, 180, 344, sw=1.2, color=BLUE))
    o.append(_line(270, 366, 300, 366, sw=1.1, color=BLUE))
    o.append(_arrow(300, 366, 300, 290, sw=1.1, color=BLUE))
    o.append(_arrow(270, 366, 470, 366, sw=1.1, color=BLUE))

    # ASSAY, LIMS and logbook data into operations monitoring
    o.append(_line(490, 116, 455, 116, sw=1.0, color=GREY))
    o.append(_line(455, 116, 455, 268, sw=1.0, color=GREY))
    o.append(_arrow(455, 268, 430, 268, sw=1.0, color=GREY))
    o.append(_line(490, 196, 490, 232, sw=1.0, color=GREY))
    o.append(_line(490, 232, 400, 232, sw=1.0, color=GREY))
    o.append(_arrow(400, 232, 400, 246, sw=1.0, color=GREY))
    o.append(_arrow(470, 268, 430, 268, sw=1.0, color=GREY))

    # event monitoring back to the logbook
    o.append(_arrow(560, 344, 560, 290, sw=1.0, color=GREY))

    o.append(_txt(340, 402,
                  esc("Blue: planning and instruction flow   ·   "
                      "grey: data and feedback links"),
                  6.5, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ vận hành nhà máy Business.FLEX PKS: RPMS, ASSAY, "
                "Scheduling, Operating instructions, điều khiển tiến trình, "
                "Operations monitoring, logbook và Event monitoring — Plant "
                "operations management scheme with RPMS, ASSAY, scheduling, "
                "operating instructions, advanced control, operations "
                "monitoring, logbook and event monitoring"))
    return _fig(
        s,
        "Hình 17.1 · Sơ đồ quản lý vận hành nhà máy Business.FLEX PKS được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: RPMS plant planning liên kết hai chiều với ASSAY feedstock selection rồi đi qua Scheduling, Operating instructions và Advanced process control and optimization tới Operations monitoring; LIMS quality and product data, Operations logbook và Event monitoring cũng dẫn vào Operations monitoring, trong khi Event monitoring nối ngược lại với Operations logbook.",
        "Figure 17.1 · Simplified vector redrawing of the Business.FLEX PKS plant operations management scheme from the printed artwork: RPMS plant planning links both ways with ASSAY feedstock selection and then passes through Scheduling, Operating instructions and Advanced process control and optimization to Operations monitoring; LIMS quality and product data, Operations logbook and Event monitoring also feed Operations monitoring, while Event monitoring connects back to Operations logbook.",
        "Sơ đồ vận hành nhà máy PKS gồm RPMS, ASSAY, Scheduling, Operating instructions, điều khiển tiến trình, Operations monitoring, logbook và Event monitoring.",
        "Plant operations management scheme with RPMS, ASSAY, scheduling, operating instructions, advanced control, operations monitoring, logbook and event monitoring")


# ------------------------------------------------------------------ 17.2
@_reg
def fig_f172():
    """Figure 17.2 - Plant performance management / KPI Manager (p. 182)."""
    w, h = 680, 480
    o = [_defs()]
    o.append(_rect(14, 12, 652, 434, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PLANT PERFORMANCE MANAGEMENT - BUSINESS.FLEX PKS",
           "KPI Manager fed by third-party data, Business Highway ERP "
           "integration, blend management, batch tracking, production "
           "balance, operations monitoring, analyst and Uniformance PHD")

    o.append(_blk(240, 124, 200, 48, "KPI Manager", dark=True, size=9.0))
    o.append(_blk(480, 70, 160, 36, "Third party data", size=7.2))

    left = [(196, 44, "Business Hway:\nERP Integration"),
            (266, 40, "Blend\nmanagement"),
            (326, 40, "Batch tracking\nlot tracing"),
            (386, 40, "Production\nbalance")]
    right = [(196, 44, "Operations\nMonitoring"),
             (266, 40, "Production\nanalyst"),
             (326, 40, "Blend\nmanagement"),
             (386, 40, "Uniformance\nPHD")]
    for yy, hh, lab in left:
        o.append(_blk(40, yy, 160, hh, lab, size=7.1))
    for yy, hh, lab in right:
        o.append(_blk(480, yy, 160, hh, lab, size=7.1))

    # third party data into the top of KPI Manager
    o.append(_line(540, 106, 540, 116, sw=1.0, color=GREY))
    o.append(_line(540, 116, 340, 116, sw=1.0, color=GREY))
    o.append(_arrow(340, 116, 340, 124, sw=1.0, color=GREY))

    # left bus feeding the manager
    o.append(_line(225, 406, 225, 148, sw=1.0, color=BLUE))
    for yy, hh, _lab in left:
        o.append(_arrow(200, yy + hh / 2.0, 225, yy + hh / 2.0,
                        sw=1.0, color=BLUE))
    o.append(_arrow(225, 148, 240, 148, sw=1.1, color=BLUE))

    # right bus feeding the manager
    o.append(_line(455, 406, 455, 148, sw=1.0, color=BLUE))
    for yy, hh, _lab in right:
        o.append(_arrow(480, yy + hh / 2.0, 455, yy + hh / 2.0,
                        sw=1.0, color=BLUE))
    o.append(_arrow(455, 148, 440, 148, sw=1.1, color=BLUE))

    o.append(_txt(340, 430,
                  esc("Blue: data feeds into KPI Manager   ·   "
                      "grey: third-party data link"),
                  6.5, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ quản lý hiệu suất nhà máy với KPI Manager nhận dữ liệu từ Third party data, ERP, Blend management, Batch tracking, Production balance, Operations Monitoring, Production analyst và Uniformance PHD — Plant performance management scheme with a central KPI Manager fed by third-party data, ERP integration, blend management, batch tracking, production balance, operations monitoring, production analyst and Uniformance PHD"))
    return _fig(
        s,
        "Hình 17.2 · Sơ đồ quản lý hiệu suất nhà máy được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Third party data và tám khối Business Hway ERP Integration, Blend management, Batch tracking lot tracing, Production balance, Operations Monitoring, Production analyst, Blend management và Uniformance PHD đều dẫn dữ liệu vào KPI Manager trung tâm.",
        "Figure 17.2 · Simplified vector redrawing of the plant performance management scheme from the printed artwork: Third party data and the eight blocks Business Hway ERP Integration, Blend management, Batch tracking lot tracing, Production balance, Operations Monitoring, Production analyst, Blend management and Uniformance PHD all feed the central KPI Manager.",
        "Sơ đồ KPI Manager nhận dữ liệu từ Third party data và tám khối ERP, Blend management, Batch tracking, Production balance, Operations Monitoring, Production analyst, Blend management và Uniformance PHD.",
        "KPI Manager diagram fed by third-party data, ERP integration, blend management, batch tracking, production balance, operations monitoring, production analyst and Uniformance PHD")


# ------------------------------------------------------------------ 17.3
@_reg
def fig_f173():
    """Figure 17.3 - Plant production management (p. 184)."""
    w, h = 680, 500
    o = [_defs()]
    o.append(_rect(14, 12, 652, 454, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PLANT PRODUCTION MANAGEMENT - BUSINESS.FLEX PKS",
           "Planning and scheduling, Business Highway ERP integration, LIMS "
           "data, production balance, batch tracking, production tracker, "
           "tank composition, movement control, inventory, KPI and costing")

    o.append(_blk(40, 78, 130, 40, "Planning", size=7.6))
    o.append(_blk(210, 78, 170, 40, "Business Hway:\nERP Integration", size=7.1))
    o.append(_blk(450, 78, 170, 40, "KPI\nmanager", dark=True, size=7.4))
    o.append(_blk(210, 150, 170, 40, "LIMS: quality and\nproduct data", size=7.0))
    o.append(_blk(450, 150, 170, 40, "Production\ncosting", dark=True, size=7.4))
    o.append(_blk(210, 220, 170, 40, "Production\nbalance", dark=True, size=7.4))
    o.append(_blk(40, 290, 130, 40, "Scheduling", size=7.6))
    o.append(_blk(210, 290, 170, 40, "Batch tracking\nhot tracing", dark=True,
                  size=7.1))
    o.append(_blk(450, 290, 170, 40, "Tank composition\ntracking", dark=True,
                  size=7.1))
    o.append(_blk(210, 360, 170, 40, "Production\ntracker", dark=True, size=7.4))
    o.append(_blk(210, 430, 170, 36, "Movement control\nand automation", size=7.0))
    o.append(_blk(450, 430, 170, 36, "Inventory\nmonitoring", size=7.2))

    # planning and scheduling
    o.append(_line(105, 118, 105, 286, sw=1.1, color=BLUE))
    o.append(_arrow(105, 286, 105, 290, sw=1.1, color=BLUE))
    o.append(_arrow(170, 98, 210, 98, sw=1.1, color=BLUE))
    o.append(_arrow(380, 98, 450, 98, sw=1.1, color=BLUE))

    # data into production balance
    o.append(_arrow(295, 190, 295, 220, sw=1.1, color=BLUE))
    o.append(_arrow(295, 290, 295, 260, sw=1.1, color=BLUE))
    o.append(_line(380, 380, 390, 380, sw=1.0, color=GREY))
    o.append(_line(390, 380, 390, 240, sw=1.0, color=GREY))
    o.append(_arrow(390, 240, 380, 240, sw=1.0, color=GREY))

    # scheduling, movement and inventory into the tracker
    o.append(_line(170, 310, 200, 310, sw=1.0, color=BLUE))
    o.append(_line(200, 310, 200, 380, sw=1.0, color=BLUE))
    o.append(_arrow(200, 380, 210, 380, sw=1.0, color=BLUE))
    o.append(_arrow(295, 430, 295, 400, sw=1.0, color=BLUE))
    o.append(_line(450, 310, 400, 310, sw=1.0, color=GREY))
    o.append(_line(400, 310, 400, 380, sw=1.0, color=GREY))
    o.append(_arrow(400, 380, 380, 380, sw=1.0, color=GREY))
    o.append(_arrow(535, 430, 535, 330, sw=1.0, color=BLUE))

    # balance to KPI manager and costing
    o.append(_line(380, 240, 420, 240, sw=1.0, color=GREY))
    o.append(_line(420, 240, 420, 98, sw=1.0, color=GREY))
    o.append(_arrow(420, 98, 450, 98, sw=1.0, color=GREY))
    o.append(_line(380, 240, 435, 240, sw=1.0, color=GREY))
    o.append(_line(435, 240, 435, 170, sw=1.0, color=GREY))
    o.append(_arrow(435, 170, 450, 170, sw=1.0, color=GREY))

    o.append(_txt(340, 452,
                  esc("Blue: planning and material flow   ·   "
                      "grey: data and KPI links"),
                  6.5, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ quản lý sản xuất nhà máy gồm Planning, Scheduling, Business Hway ERP Integration, LIMS, Production balance, Batch tracking hot tracing, Production tracker, Tank composition tracking, Movement control, Inventory monitoring, KPI manager và Production costing — Plant production management scheme with planning, scheduling, ERP integration, LIMS data, production balance, batch tracking, production tracker, tank composition, movement control, inventory monitoring, KPI manager and production costing"))
    return _fig(
        s,
        "Hình 17.3 · Sơ đồ quản lý sản xuất nhà máy được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Planning dẫn tới Scheduling và Business Hway ERP Integration; LIMS quality and product data, Production balance, Batch tracking hot tracing, Production tracker, Tank composition tracking, Movement control and automation và Inventory monitoring nối liền với KPI manager và Production costing.",
        "Figure 17.3 · Simplified vector redrawing of the plant production management scheme from the printed artwork: Planning leads to Scheduling and Business Hway ERP Integration, while LIMS quality and product data, Production balance, Batch tracking hot tracing, Production tracker, Tank composition tracking, Movement control and automation and Inventory monitoring connect with KPI manager and Production costing.",
        "Sơ đồ quản lý sản xuất với Planning, Scheduling, ERP, LIMS, Production balance, Batch tracking, Production tracker, Tank composition, Movement control, Inventory monitoring, KPI manager và Production costing.",
        "Plant production management scheme with planning, scheduling, ERP, LIMS, production balance, batch tracking, production tracker, tank composition, movement control, inventory monitoring, KPI manager and production costing")


# ------------------------------------------------------------------ 17.4
@_reg
def fig_f174():
    """Figure 17.4 - FORWARD refinery scheduling Gantt (p. 187)."""
    w, h = 680, 460
    o = [_defs()]
    o.append(_rect(14, 12, 652, 416, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "FORWARD - REFINERY SCHEDULING GANTT CHART",
           "Schematic vector redrawing of the printed Gantt Chart view: task "
           "rows, coloured bars, a time axis and event markers; tiny interface "
           "text is not reproduced")

    # chart frame and label column
    o.append(_rect(60, 78, 580, 290, fill="#ffffff", sw=1.2, stroke=BLUE))
    o.append(_rect(60, 78, 140, 290, fill="#eef3fb", sw=1.0, stroke=BLUE))
    for gx in (274, 348, 421, 495, 568):
        o.append(_line(gx, 78, gx, 368, sw=0.7, color="#c8d2dc"))
    for i in range(11):
        ry = 96 + i * 24
        o.append(_line(60, ry, 640, ry, sw=0.6, color="#d6dde5"))

    rows = ["Crude receipts", "CDU unit 1", "CDU unit 2", "Reformer",
            "Cat cracker", "Alkylation", "Blend pool A", "Blend pool B",
            "Product liftings", "Tank transfers"]
    for i, lab in enumerate(rows):
        o.append(_txt(68, 96 + i * 24 + 16, esc(lab), 6.6,
                      anchor="start", color=INK))

    def bar(x1, x2, row, color):
        o.append(_rect(x1, 96 + row * 24 + 6, x2 - x1, 12,
                       fill=color, sw=0.6, stroke=color))

    bar(210, 330, 0, GREEN)
    bar(240, 420, 1, GREEN)
    bar(280, 500, 2, GREEN)
    bar(200, 260, 3, "#b45309")
    bar(300, 460, 3, GREEN)
    bar(360, 540, 4, GREEN)
    bar(230, 310, 5, BLUE)
    bar(430, 520, 5, BLUE)
    bar(320, 470, 6, BLUE)
    bar(380, 560, 7, BLUE)
    bar(260, 380, 8, GREEN)
    bar(480, 600, 8, GREEN)
    bar(210, 300, 9, BLUE)
    bar(400, 520, 9, GREEN)

    # event markers
    o.append(_line(421, 78, 421, 368, sw=1.0, color=RED, dash="4 3"))
    o.append(_poly([(411, 78), (431, 78), (421, 89)],
                   fill=RED, sw=0.6, color=RED, close=True))
    o.append(_line(568, 78, 568, 368, sw=1.0, color=RED, dash="4 3"))
    o.append(_poly([(558, 78), (578, 78), (568, 89)],
                   fill=RED, sw=0.6, color=RED, close=True))

    for gx, lab in ((200, "0"), (274, "5"), (348, "10"), (421, "15"),
                    (495, "20"), (568, "25"), (640, "30 d")):
        o.append(_txt(gx, 382, esc(lab), 6.6, color=GREY))
    o.append(_txt(420, 398, esc("Time axis (days, schematic)"),
                  6.8, color=INK, weight="600"))
    o.append(_txt(340, 414,
                  esc("green: process operations   ·   blue: blending   "
                      "·   gold: maintenance   ·   red: event marker"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ Gantt lập lịch lọc dầu FORWARD: mười dòng tác vụ, thanh màu trên trục thời gian và các mốc sự kiện — FORWARD refinery scheduling Gantt panel with ten task rows, coloured bars on a time axis and event markers"))
    return _fig(
        s,
        "Hình 17.4 · Biểu đồ Gantt lập lịch lọc dầu FORWARD được bản vẽ lại dạng vector và đã đơn giản hóa thành một bảng Gantt dễ đọc với các dòng tác vụ, thanh màu theo trục thời gian và các mốc sự kiện; các dòng chữ giao diện nhỏ trong ảnh in không được sao chép lại.",
        "Figure 17.4 · Simplified vector redrawing of the FORWARD refinery scheduling Gantt screenshot as a legible schematic Gantt panel with task rows, coloured bars on a time axis and event markers; the tiny interface text of the printed screenshot is not reproduced.",
        "Bảng Gantt FORWARD gồm mười dòng tác vụ, thanh màu xanh lá, xanh dương và vàng trên trục thời gian cùng các mốc sự kiện màu đỏ.",
        "FORWARD Gantt panel with ten task rows, green blue and gold bars on a time axis, and red event markers")


# ------------------------------------------------------------------ 17.5
@_reg
def fig_f175():
    """Figure 17.5 - Polycarbonate monomers (p. 191)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 426, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "POLYCARBONATE MONOMERS - CO, DMC AND DPC MVC CONTROL",
           "Natural gas and O2 to syngas and CO, methanol/DMC, DMC reactor "
           "and distillation, phenol, DPC unit and DPC product, with MVC "
           "controllers no. 1, 2 and 3 plus recycle streams")

    # printed controller regions
    o.append(_rect(90, 66, 160, 130, fill="none", sw=0.9,
                   stroke=BLUE, dash="4 3"))
    o.append(_rect(290, 66, 170, 130, fill="none", sw=0.9,
                   stroke=BLUE, dash="4 3"))
    o.append(_rect(380, 210, 290, 140, fill="none", sw=0.9,
                   stroke=BLUE, dash="4 3"))

    o.append(_blk(100, 76, 120, 40, "Syngas\nunit", size=7.2))
    o.append(_blk(300, 76, 150, 40, "Methanol/DMC", size=7.4))
    o.append(_blk(510, 76, 130, 40, "DMC\nreactor", size=7.4))
    o.append(_blk(100, 150, 140, 40, "MVC controller\nno. 1", dark=True,
                  size=7.0))
    o.append(_blk(300, 150, 150, 40, "MVC controller\nno. 2", dark=True,
                  size=7.0))
    o.append(_blk(200, 300, 140, 44, "DMC\ndistillation", size=7.4))
    o.append(_blk(390, 220, 150, 44, "MVC controller\nno. 3", dark=True,
                  size=7.0))
    o.append(_blk(390, 300, 110, 44, "DPC\nunit", size=7.4))
    o.append(_blk(560, 300, 100, 44, "DPC\nproduct", size=7.4))

    # gas feed and the CO chain
    o.append(_txt(30, 96, esc("Natural gas"), 6.8, anchor="start", color=INK))
    o.append(_arrow(30, 100, 100, 100, sw=1.1, color=INK))
    o.append(_txt(160, 64, esc("O2"), 6.8, color=INK))
    o.append(_arrow(160, 68, 160, 76, sw=1.1, color=INK))
    o.append(_txt(260, 86, esc("CO"), 6.8, color=INK))
    o.append(_arrow(220, 96, 300, 96, sw=1.2, color=BLUE))
    o.append(_txt(575, 64, esc("O2"), 6.8, color=INK))
    o.append(_arrow(575, 68, 575, 76, sw=1.1, color=INK))
    o.append(_arrow(450, 96, 510, 96, sw=1.2, color=BLUE))

    # recycled hydrogen back to the syngas section
    o.append(_txt(70, 234, esc("Recycle H2"), 6.8, anchor="start", color=GREY))
    o.append(_line(300, 250, 80, 250, sw=0.9, color=GREY))
    o.append(_line(80, 250, 80, 110, sw=0.9, color=GREY))
    o.append(_arrow(80, 110, 100, 110, sw=0.9, color=GREY))

    # controller links
    o.append(_line(170, 150, 170, 116, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(375, 150, 375, 116, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(465, 264, 445, 300, sw=0.9, color=GREY, dash="4 3"))

    # reactor recycle to distillation
    o.append(_line(575, 116, 575, 280, sw=1.0, color=GREY))
    o.append(_line(575, 280, 270, 280, sw=1.0, color=GREY))
    o.append(_arrow(270, 280, 270, 300, sw=1.0, color=GREY))
    o.append(_txt(420, 272, esc("Recycle"), 6.8, color=GREY))

    # distillation feeds and the DPC chain
    o.append(_txt(40, 316, esc("H2O"), 6.8, anchor="start", color=INK))
    o.append(_arrow(40, 320, 200, 320, sw=1.0, color=INK))
    o.append(_txt(40, 344, esc("HCL"), 6.8, anchor="start", color=INK))
    o.append(_arrow(40, 344, 200, 344, sw=1.0, color=INK))
    o.append(_txt(350, 326, esc("Phenol"), 6.8, color=INK))
    o.append(_arrow(340, 322, 390, 322, sw=1.2, color=BLUE))
    o.append(_arrow(500, 322, 560, 322, sw=1.2, color=BLUE))

    o.append(_txt(340, 422,
                  esc("Blue: process flow   ·   grey dashed: recycle and "
                      "MVC controller links"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ monomer polycarbonate: Syngas unit, Methanol/DMC, DMC reactor, DMC distillation, Phenol, DPC unit và DPC product với MVC controller no. 1, 2, 3 và các dòng hồi lưu — Polycarbonate monomers scheme with syngas, methanol/DMC, DMC reactor and distillation, DPC unit, three MVC controllers and recycle streams"))
    return _fig(
        s,
        "Hình 17.5 · Sơ đồ monomer polycarbonate được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Natural gas và O2 đi qua Syngas unit thành CO rồi tới Methanol/DMC, DMC reactor, DMC distillation, Phenol, DPC unit và DPC product, với MVC controller no. 1, no. 2 và no. 3 cùng các dòng Recycle H2 và Recycle.",
        "Figure 17.5 · Simplified vector redrawing of the polycarbonate monomers scheme from the printed artwork: Natural gas and O2 pass through the Syngas unit to CO, then to Methanol/DMC, the DMC reactor, DMC distillation, Phenol, the DPC unit and DPC product, with MVC controller no. 1, no. 2 and no. 3 and the Recycle H2 and Recycle streams.",
        "Sơ đồ monomer polycarbonate có Syngas unit, Methanol/DMC, DMC reactor, DMC distillation, DPC unit cùng ba MVC controller và các dòng hồi lưu.",
        "Polycarbonate monomers scheme with syngas unit, methanol/DMC, DMC reactor and distillation, DPC unit, three MVC controllers and recycle streams")


# ------------------------------------------------------------------ 17.6
@_reg
def fig_f176():
    """Figure 17.6 - Polycarbonate plant (p. 192)."""
    w, h = 680, 460
    o = [_defs()]
    o.append(_rect(14, 12, 652, 416, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "POLYCARBONATE PLANT - APCS FOR MELTER, REACTORS AND GRANULATOR",
           "BPA melter, PC reactors, MC flusher, PC granulator and MC "
           "strippers with CDC reactor, CO reformer, feed streams and "
           "water/MC recycles")

    o.append(_blk(140, 72, 120, 44, "BPA\nmelter", size=7.4))
    o.append(_blk(330, 72, 120, 44, "PC\nreactors", size=7.4))
    o.append(_blk(520, 72, 120, 44, "MC\nflusher", size=7.4))
    o.append(_blk(140, 212, 120, 44, "CO\nreformer", size=7.4))
    o.append(_blk(330, 212, 120, 44, "CDC\nreactor", size=7.4))
    o.append(_blk(520, 212, 120, 44, "PC\ngranulator", size=7.4))
    o.append(_blk(520, 310, 120, 44, "MC\nstrippers", size=7.4))

    # melter feeds
    for lab, yy in (("Demin. water", 78), ("Caustic", 98), ("BPA powder", 118)):
        o.append(_txt(30, yy, esc(lab), 6.8, anchor="start", color=INK))
        o.append(_arrow(30, yy + 4, 140, yy + 4, sw=1.0, color=INK))
    o.append(_txt(285, 88, esc("BPA feed"), 6.8, color=INK))
    o.append(_arrow(260, 94, 330, 94, sw=1.2, color=BLUE))

    # MCP and methylene chloride loop
    o.append(_txt(390, 58, esc("Methylene chloride"), 6.8, color=INK))
    o.append(_arrow(390, 62, 390, 72, sw=1.0, color=INK))
    o.append(_arrow(450, 94, 520, 94, sw=1.2, color=BLUE))
    o.append(_txt(485, 86, esc("MC"), 6.6, color=GREY))
    o.append(_line(560, 72, 560, 54, sw=0.9, color=GREY))
    o.append(_line(560, 54, 420, 54, sw=0.9, color=GREY))
    o.append(_arrow(420, 54, 420, 72, sw=0.9, color=GREY))

    # granulator and strippers
    o.append(_arrow(580, 116, 580, 212, sw=1.2, color=BLUE))
    o.append(_txt(600, 170, esc("MC"), 6.6, anchor="start", color=GREY))
    o.append(_txt(626, 222, esc("PC product"), 6.8, color=INK))
    o.append(_arrow(640, 234, 664, 234, sw=1.2, color=INK))
    o.append(_arrow(580, 256, 580, 310, sw=1.2, color=BLUE))
    o.append(_txt(600, 284, esc("MC"), 6.6, anchor="start", color=GREY))
    o.append(_txt(620, 326, esc("Water"), 6.8, color=INK))
    o.append(_arrow(640, 332, 664, 332, sw=1.0, color=INK))

    # reformer feeds and the CO/CDC link
    for lab, yy in (("Flue gas", 204), ("LPG", 224), ("Steam", 244),
                    ("Naphtha", 264), ("Comb. air", 284)):
        o.append(_txt(30, yy, esc(lab), 6.8, anchor="start", color=INK))
        o.append(_arrow(30, yy + 4, 140, yy + 4, sw=1.0, color=INK))
    o.append(_txt(285, 226, esc("CO"), 6.8, color=INK))
    o.append(_arrow(260, 234, 330, 234, sw=1.2, color=BLUE))
    o.append(_arrow(390, 212, 390, 116, sw=1.1, color=BLUE))
    o.append(_txt(410, 170, esc("CDC"), 6.6, anchor="start", color=GREY))

    o.append(_txt(340, 410,
                  esc("Blue: process streams   ·   grey: feed and recycle "
                      "labels"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ nhà máy polycarbonate gồm BPA melter, PC reactors, MC flusher, PC granulator, MC strippers, CDC reactor và CO reformer với các dòng cấp liệu và hồi lưu — Polycarbonate plant scheme with BPA melter, PC reactors, MC flusher, granulator, strippers, CDC reactor and CO reformer with feed and recycle streams"))
    return _fig(
        s,
        "Hình 17.6 · Sơ đồ nhà máy polycarbonate được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: BPA powder, Caustic và Demin. water vào BPA melter rồi qua BPA feed tới PC reactors, MC flusher, PC granulator và PC product, trong khi CO reformer cấp CO cho CDC reactor, còn Methylene chloride, MC strippers và Water tạo thành các vòng hồi lưu.",
        "Figure 17.6 · Simplified vector redrawing of the polycarbonate plant scheme from the printed artwork: BPA powder, Caustic and Demin. water enter the BPA melter and pass through BPA feed to the PC reactors, MC flusher, PC granulator and PC product, while the CO reformer supplies CO to the CDC reactor and Methylene chloride, MC strippers and Water form the recycle loops.",
        "Sơ đồ nhà máy polycarbonate gồm BPA melter, PC reactors, MC flusher, PC granulator, MC strippers, CDC reactor và CO reformer với các dòng cấp liệu và hồi lưu.",
        "Polycarbonate plant scheme with BPA melter, PC reactors, MC flusher, granulator, strippers, CDC reactor and CO reformer with feed and recycle streams")


# ------------------------------------------------------------------ 17.7
@_reg
def fig_f177():
    """Figure 17.7 - Polyethylene reactor (p. 194)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 426, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "POLYETHYLENE REACTOR - DYNAMIC INFORMATION SYSTEM AND APCS",
           "Reactor loop with co-monomer, recycle diluent, hydrogen and "
           "ethylene FC controls, product separation, CRT displays, operating "
           "reports, product quality correlations and advanced reactor controls")

    o.append(_blk(60, 70, 120, 36, "CRT displays", size=7.2))
    o.append(_blk(60, 140, 120, 36, "Operating\nreports", size=7.0))
    o.append(_blk(240, 86, 170, 48, "Dynamic information\nsystem",
                  dark=True, size=7.6))
    o.append(_blk(470, 70, 160, 44, "Product quality\ncorrelations",
                  dark=True, size=7.2))
    o.append(_blk(470, 160, 160, 56,
                  "Advanced reactor controls\n(MVC or DCS)",
                  dark=True, size=7.0))

    o.append(_arrow(180, 88, 240, 100, sw=1.1, color=BLUE))
    o.append(_arrow(180, 158, 240, 125, sw=1.1, color=BLUE))
    o.append(_arrow(410, 100, 470, 92, sw=1.1, color=BLUE))
    o.append(_arrow(410, 125, 470, 170, sw=1.1, color=BLUE))
    o.append(_poly([(325, 134), (250, 210), (400, 210)],
                   fill="#dbeafe", sw=1.1, color=BLUE, close=True))
    o.append(_txt(550, 238, esc("Regulatory loops"), 6.8, color=GREY))
    o.append(_arrow(550, 216, 550, 232, sw=1.0, color=BLUE))

    # the reactor vessel and its circulation loop
    o.append(_rect(310, 250, 110, 70, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_ellipse(310, 285, 10, 35, fill="#ffffff", sw=1.2, color=INK))
    o.append(_ellipse(420, 285, 10, 35, fill="#ffffff", sw=1.2, color=INK))
    o.append(_txt(365, 282, esc("Polyethylene"), 7.4, color=INK, weight="600"))
    o.append(_txt(365, 293, esc("reactor"), 7.4, color=INK, weight="600"))
    o.append(_line(440, 300, 440, 250, sw=1.0, color=BLUE))
    o.append(_line(440, 250, 290, 250, sw=1.0, color=BLUE))
    o.append(_line(290, 250, 290, 300, sw=1.0, color=BLUE))
    o.append(_arrow(290, 300, 310, 300, sw=1.0, color=BLUE))
    o.append(_arrow(420, 300, 440, 300, sw=1.0, color=BLUE))
    o.append(_circle(470, 285, 14, fill="#ffffff", sw=1.1, color=INK))
    o.append(_txt(470, 289, esc("M"), 7.4, color=INK, weight="600"))
    o.append(_arrow(440, 285, 456, 285, sw=1.0, color=INK))

    # four FC feed controls
    feeds = [("Co-monomer", 262), ("Recycle diluent", 300),
             ("Hydrogen", 342), ("Ethylene", 384)]
    for lab, yy in feeds:
        o.append(_txt(30, yy - 4, esc(lab), 6.8, anchor="start", color=INK))
        o.append(_arrow(30, yy, 140, yy, sw=1.1, color=INK))
        o.append(_tag(140, yy - 16, "FC"))
        o.append(_valve(164, yy))
        o.append(_arrow(170, yy, 250, yy, sw=1.1, color=INK))
    o.append(_line(250, 262, 250, 384, sw=1.1, color=INK))
    o.append(_arrow(250, 285, 310, 285, sw=1.1, color=INK))

    # product separation
    o.append(_arrow(365, 320, 365, 390, sw=1.1, color=INK))
    o.append(_line(365, 390, 500, 390, sw=1.1, color=INK))
    o.append(_arrow(500, 390, 560, 390, sw=1.1, color=INK))
    o.append(_txt(570, 386, esc("To product separation"), 6.8,
                  anchor="start", color=INK))

    o.append(_txt(340, 424,
                  esc("Blue: information and control links   ·   "
                      "black: process and regulatory loops"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ lò polyethylene có vòng reactor trung tâm, bốn dòng cấp liệu FC, To product separation, CRT displays, Operating reports, Dynamic information system và Advanced reactor controls — Polyethylene reactor scheme with central loop, four FC feed controls, product separation, CRT displays, operating reports, dynamic information system and advanced reactor controls"))
    return _fig(
        s,
        "Hình 17.7 · Sơ đồ lò phản ứng polyethylene được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: vòng lò trung tâm nhận Co-monomer, Recycle diluent, Hydrogen và Ethylene qua các van FC rồi dẫn tới To product separation, trong khi CRT displays, Operating reports, Dynamic information system, Product quality correlations và Advanced reactor controls (MVC or DCS) nối qua Regulatory loops.",
        "Figure 17.7 · Simplified vector redrawing of the polyethylene reactor scheme from the printed artwork: the central reactor loop takes Co-monomer, Recycle diluent, Hydrogen and Ethylene through FC valves and leads To product separation, while CRT displays, Operating reports, the Dynamic information system, Product quality correlations and Advanced reactor controls (MVC or DCS) connect through Regulatory loops.",
        "Sơ đồ lò polyethylene có vòng reactor trung tâm, bốn dòng cấp liệu FC, To product separation, CRT displays, Operating reports, Dynamic information system và Advanced reactor controls.",
        "Polyethylene reactor scheme with central loop, four FC feed controls, product separation, CRT displays, operating reports, dynamic information system and advanced reactor controls")


# ------------------------------------------------------------------ 17.8
@_reg
def fig_f178():
    """Figure 17.8 - Production accounting / oil movement management (p. 202)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 426, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PRODUCTION ACCOUNTING - OIL MOVEMENT MANAGEMENT (S-TMS)",
           "Tank info, flow meters, lab data, weighbridge and manual data "
           "entry feed the real-time historian and S-TMS, which links to "
           "planning, ERP, data reconciliation and reports")

    o.append(_oval(120, 84, 55, 18, "Tank info"))
    o.append(_oval(340, 84, 55, 18, "Flow meters"))
    o.append(_oval(560, 84, 55, 18, "Lab data"))
    o.append(_oval(430, 160, 80, 22, "Real-time\nhistorian", dark=True))
    o.append(_oval(360, 248, 70, 22, "S-TMS", dark=True, size=8.0))
    o.append(_oval(560, 230, 55, 18, "Weighbridge"))
    o.append(_oval(560, 300, 62, 22, "Manual\ndata entry"))
    o.append(_oval(100, 230, 50, 18, "Reports"))
    o.append(_oval(100, 310, 50, 18, "Planning"))
    o.append(_oval(100, 380, 50, 18, "ERP"))
    o.append(_oval(410, 360, 60, 22, "Data rec", dark=True))
    o.append(_oval(560, 380, 50, 18, "Reports"))

    # measurements into the historian and S-TMS
    o.append(_arrow(150, 95, 350, 155, sw=1.1, color=BLUE))
    o.append(_arrow(340, 102, 400, 142, sw=1.1, color=BLUE))
    o.append(_arrow(540, 95, 470, 155, sw=1.1, color=BLUE))
    o.append(_arrow(430, 182, 370, 226, sw=1.1, color=BLUE))
    o.append(_arrow(505, 234, 430, 246, sw=1.1, color=INK))
    o.append(_arrow(500, 300, 430, 262, sw=1.1, color=INK))

    # S-TMS outputs
    o.append(_arrow(290, 244, 150, 232, sw=1.1, color=INK))
    o.append(_arrow(290, 258, 150, 306, sw=1.1, color=INK))
    o.append(_arrow(310, 268, 150, 376, sw=1.1, color=INK))
    o.append(_arrow(370, 270, 395, 338, sw=1.0, color=BLUE))
    o.append(_arrow(425, 338, 400, 270, sw=1.0, color=BLUE))
    o.append(_arrow(470, 360, 510, 378, sw=1.1, color=INK))

    o.append(_txt(340, 424,
                  esc("Blue: measurement and data reconciliation links   "
                      "·   black: S-TMS planning, ERP and report links"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ kế toán sản xuất S-TMS với Tank info, Flow meters, Lab data, Weighbridge, Manual data entry, Real-time historian, Planning, ERP, Data rec và Reports — Production accounting scheme with tank info, flow meters, lab data, weighbridge, manual entry, real-time historian, S-TMS, planning, ERP, data reconciliation and reports"))
    return _fig(
        s,
        "Hình 17.8 · Sơ đồ kế toán sản xuất, quản lý vận chuyển dầu, được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Tank info, Flow meters, Lab data, Weighbridge và Manual data entry vào Real-time historian và S-TMS, rồi S-TMS nối với Planning, ERP, Data rec và Reports.",
        "Figure 17.8 · Simplified vector redrawing of the production accounting and oil movement management scheme from the printed artwork: Tank info, Flow meters, Lab data, Weighbridge and Manual data entry feed the Real-time historian and S-TMS, which then links to Planning, ERP, Data rec and Reports.",
        "Sơ đồ kế toán sản xuất S-TMS với Tank info, Flow meters, Lab data, Weighbridge, Manual data entry, Real-time historian, Planning, ERP, Data rec và Reports.",
        "Production accounting scheme with tank info, flow meters, lab data, weighbridge, manual entry, real-time historian, S-TMS, planning, ERP, data reconciliation and reports")
