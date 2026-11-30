# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 15 (PDF pp. 128-140).

Six simplified vector redrawings of printed diagrams: the paraxylene plant
process schematic (p. 128), the partial oxidation reactor (p. 130), the phenol
reactor section (p. 134), the Business.FLEX PKS planning hierarchy (p. 136)
and the generic nonlinear-model artwork used for olefins NL Planner (p. 138)
and for refining PETRO (p. 140).  Each public function returns the standard
5-tuple ``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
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
    o.append(_txt(340, 28, esc(en), 10.4, color=INK, weight="600"))
    o.append(_txt(340, 45, esc(sub), 7.0, color=GREY))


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


def _panel(x, y, w, h, title, items, dark=False, size=6.4):
    """A module with a bold heading and a short bullet list."""
    fill = "#2f6f9e" if dark else "#eef3fb"
    col = "#ffffff" if dark else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.2, stroke=BLUE)]
    o.append(_txt(x + w / 2.0, y + 16, esc(title), 8.4, color=col,
                  weight="600"))
    o.append(_line(x + 9, y + 22, x + w - 9, y + 22, sw=0.7, color=col))
    yy = y + 34
    for it in items:
        o.append(_txt(x + 9, yy, esc("• " + it), size, anchor="start",
                      color=col))
        yy += size + 4.4
    return "".join(o)


def _hx(cx, cy, r=9):
    """Shell-and-tube exchanger symbol: a circle crossed by a diagonal."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1, color=INK)
            + _line(cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7,
                    sw=0.9, color=INK)
            + _line(cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7,
                    sw=0.9, color=INK))


def _vessel(cx, cy, w=18, h=46):
    o = [_rect(cx - w / 2.0, cy - h / 2.0, w, h, fill="#ffffff",
               sw=1.1, stroke=INK)]
    o.append(_line(cx - w / 2.0, cy - h / 2.0 + 4,
                   cx + w / 2.0, cy - h / 2.0 + 4, sw=0.8, color=GREY))
    o.append(_line(cx - w / 2.0, cy + h / 2.0 - 4,
                   cx + w / 2.0, cy + h / 2.0 - 4, sw=0.8, color=GREY))
    return "".join(o)


def _fired(cx, cy, h=54):
    return (_rect(cx - 10, cy - h / 2.0, 20, h, fill="#ffffff",
                  sw=1.1, stroke=INK)
            + _poly([(cx, cy - h / 2.0 - 7), (cx + 5, cy - h / 2.0 + 1),
                     (cx - 5, cy - h / 2.0 + 1)],
                    fill="#f7d9a6", sw=0.9, color=RED, close=True))


def _cyl(x, cy, w=16, h=44):
    return (_rect(x - w / 2.0, cy - h / 2.0, w, h, fill="#ffffff",
                  sw=1.0, stroke=INK)
            + _ellipse(x, cy - h / 2.0, w / 2.0, 3,
                       fill="#ffffff", sw=0.9, color=INK)
            + _ellipse(x, cy + h / 2.0, w / 2.0, 3,
                       fill="#ffffff", sw=0.9, color=INK))


def _tag(x, y, lab, w=26):
    return (_rect(x, y, w, 16, fill="#eef3fb", sw=0.9, stroke=BLUE)
            + _txt(x + w / 2.0, y + 11.5, esc(lab), 6.8,
                   color=INK, weight="600"))


def _furnace(x, y):
    return _poly([(x - 12, y + 12), (x - 12, y - 4), (x, y - 14),
                  (x + 12, y - 4), (x + 12, y + 12)],
                 fill="#ffffff", sw=1.0, color=INK, close=True)


# ------------------------------------------------------------------ 15.1
@_reg
def fig_f151():
    """Figure 15.1 - Paraxylene plant process schematic (p. 128)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 426, fill="#e8f6f7",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PARAXYLENE PLANT - GEOMETRIC PROCESS CONTROL",
           "Feed vaporization, two parallel vaporizer and heat trains, fired "
           "heaters, reactor and downstream crystallizer/centrifuge trains")

    # hot-effluent heat-recovery loop across the top of the printed schematic
    o.append(_line(70, 92, 636, 92, sw=1.1, color=GREY))
    o.append(_arrow(70, 92, 70, 152, sw=1.1, color=GREY))
    o.append(_line(636, 92, 636, 174, sw=1.0, color=GREY))
    o.append(_txt(354, 85, esc("Hot effluent heat recovery"), 6.6,
                  color=GREY))

    # feed and the first exchanger pair
    o.append(_txt(30, 183, esc("Feed"), 7.0, color=INK, anchor="start",
                  weight="600"))
    o.append(_arrow(30, 190, 56, 190, sw=1.3, color=INK))
    o.append(_hx(70, 190))
    o.append(_line(79, 190, 95, 190, sw=1.3, color=INK))
    o.append(_hx(104, 190))
    o.append(_arrow(113, 190, 140, 190, sw=1.3, color=INK))
    o.append(_arrow(140, 190, 140, 128, sw=1.2, color=INK))
    o.append(_arrow(140, 190, 140, 292, sw=1.2, color=INK))

    # two parallel vaporizer and heat trains
    for yy in (128, 292):
        o.append(_arrow(140, yy, 178, yy, sw=1.2, color=INK))
        o.append(_hx(190, yy))
        o.append(_line(199, yy, 215, yy, sw=1.2, color=INK))
        o.append(_hx(226, yy))
        o.append(_arrow(235, yy, 262, yy, sw=1.2, color=INK))
        o.append(_vessel(272, yy, w=18, h=42))
        o.append(_arrow(281, yy, 312, yy, sw=1.2, color=INK))
        o.append(_fired(322, yy, h=54))
        o.append(_arrow(332, yy, 440, yy, sw=1.2, color=BLUE))

    # merge into the reactor
    o.append(_arrow(430, 128, 430, 190, sw=1.2, color=BLUE))
    o.append(_arrow(430, 190, 452, 190, sw=1.2, color=BLUE))
    o.append(_arrow(440, 292, 440, 250, sw=1.2, color=BLUE))
    o.append(_arrow(440, 250, 452, 250, sw=1.2, color=BLUE))
    o.append(_rect(452, 166, 26, 126, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_txt(465, 308, esc("Reactor"), 6.8, color=GREY))

    # downstream crystallizer and centrifuge trains
    o.append(_arrow(465, 166, 465, 120, sw=1.2, color=BLUE))
    o.append(_line(465, 120, 548, 120, sw=1.2, color=BLUE))
    o.append(_arrow(548, 120, 548, 148, sw=1.2, color=BLUE))
    o.append(_vessel(548, 174, w=18, h=52))
    o.append(_arrow(465, 292, 465, 330, sw=1.2, color=BLUE))
    o.append(_line(465, 330, 548, 330, sw=1.2, color=BLUE))
    o.append(_arrow(548, 330, 548, 304, sw=1.2, color=BLUE))
    o.append(_vessel(548, 278, w=18, h=52))
    o.append(_line(557, 174, 640, 174, sw=1.1, color=BLUE))
    for x in (592, 616, 640):
        o.append(_cyl(x, 174, w=16, h=44))
    o.append(_line(648, 174, 648, 350, sw=1.0, color=GREY))
    o.append(_arrow(648, 350, 566, 350, sw=1.0, color=GREY))
    o.append(_txt(548, 220, esc("Crystallizer"), 6.4, color=GREY))
    o.append(_txt(616, 214, esc("Centrifuges"), 6.4, color=GREY))

    o.append(_txt(340, 410,
                  esc("Blue: process flow   ·   grey: heat recovery and recycle links"),
                  6.6, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified paraxylene process schematic with feed exchangers, "
                "two parallel vaporizer and heat trains, fired heaters, a "
                "central reactor, downstream crystallizer and centrifuge "
                "trains, and an overhead heat-recovery loop; not a data chart"))
    return _fig(
        s,
        "Hình 15.1 · Sơ đồ quy trình nhà máy paraxylene được bản vẽ lại dạng vector và đã đơn giản hóa: nguyên liệu đi qua các trao đổi nhiệt trước khi tách thành hai dàn bay hơi và gia nhiệt song song, mỗi dàn có bình bay hơi và lò đốt, rồi góp vào lò phản ứng và hai dàn kết tinh, ly tâm ở cuối; vòng hồi lưu nóng đi ngược qua các trao đổi nhiệt. Văn bản in gọi đây là biểu đồ bên dưới, nhưng hình in thực chất là sơ đồ quy trình, không phải biểu đồ dữ liệu.",
        "Figure 15.1 · Simplified vector redrawing of the paraxylene plant process flow: feed passes through exchangers before splitting into two parallel vaporizer and heat trains, each with a vaporizer vessel and fired heater, then joins the reactor and the downstream crystallizer and centrifuge trains, with hot effluent returning through the exchangers. The printed prose calls this the plot below, but the printed artwork is a process schematic rather than a data chart.",
        "Sơ đồ quy trình paraxylene gồm hai dàn bay hơi và gia nhiệt song song, lò phản ứng ở giữa và các dàn kết tinh, ly tâm bên phải, có vòng hồi lưu nhiệt phía trên.",
        "Paraxylene process schematic with two parallel vaporizer and heat trains, a central reactor, downstream crystallizer and centrifuge trains, and an overhead heat-recovery loop")


# ------------------------------------------------------------------ 15.2
@_reg
def fig_f152():
    """Figure 15.2 - Partial oxidation reactor (p. 130)."""
    w, h = 680, 400
    o = [_defs()]
    o.append(_rect(14, 12, 652, 364, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PARTIAL OXIDATION REACTOR - FEED, STEAM AND O2 CONTROL",
           "Printed instrument tags and the listed manipulated and controlled variables")

    # feed line with SC and M tags and the pump symbol
    o.append(_txt(30, 112, esc("Feed"), 7.2, color=INK, anchor="start",
                  weight="600"))
    o.append(_arrow(30, 120, 72, 120, sw=1.3, color=INK))
    o.append(_tag(72, 88, "SC"))
    o.append(_circle(85, 120, 10, fill="#ffffff", sw=1.1, color=INK))
    o.append(_txt(85, 123, esc("M"), 7.4, color=INK, weight="600"))
    o.append(_circle(120, 120, 12, fill="#ffffff", sw=1.1, color=INK))
    o.append(_line(111, 111, 129, 129, sw=1.0, color=INK))
    o.append(_arrow(132, 120, 292, 120, sw=1.3, color=INK))
    o.append(_arrow(292, 120, 292, 160, sw=1.3, color=INK))

    # steam and O2 with their FC valves
    for yy, lab in ((220, "Steam"), (280, "O2")):
        o.append(_txt(30, yy - 8, esc(lab), 7.2, color=INK,
                      anchor="start", weight="600"))
        o.append(_arrow(30, yy, 150, yy, sw=1.3, color=INK))
        o.append(_tag(150, yy - 30, "FC"))
        o.append(_poly([(158, yy - 6), (170, yy), (158, yy + 6)],
                       fill="#ffffff", sw=1.0, color=INK, close=True))
        o.append(_arrow(170, yy, 270, yy, sw=1.3, color=INK))

    # reactor, TI tags and boiler
    o.append(_rect(270, 160, 44, 160, fill="#ffffff", sw=1.3, stroke=INK))
    for yy in (180, 216, 252, 288):
        o.append(_tag(318, yy - 8, "TI"))
    o.append(_txt(292, 338, esc("Reactor"), 6.8, color=GREY))

    o.append(_arrow(292, 160, 292, 104, sw=1.2, color=BLUE))
    o.append(_line(292, 104, 448, 104, sw=1.2, color=BLUE))
    o.append(_tag(440, 72, "PC"))
    o.append(_poly([(448, 98), (460, 104), (448, 110)],
                   fill="#ffffff", sw=1.0, color=BLUE, close=True))
    o.append(_arrow(460, 104, 590, 104, sw=1.2, color=BLUE))
    o.append(_txt(596, 108, esc("HP steam"), 7.2, color=INK,
                  anchor="start", weight="600"))

    o.append(_arrow(292, 320, 292, 344, sw=1.2, color=INK))
    o.append(_line(292, 344, 462, 344, sw=1.2, color=INK))
    o.append(_arrow(462, 320, 462, 344, sw=1.2, color=INK))
    o.append(_rect(440, 190, 44, 130, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_poly([(450, 220), (474, 232), (450, 244), (474, 256),
                    (450, 268), (474, 280), (450, 292)],
                   sw=1.0, color=RED))
    o.append(_txt(462, 182, esc("Boiler"), 6.8, color=GREY))
    o.append(_arrow(484, 344, 600, 344, sw=1.2, color=INK))
    o.append(_txt(606, 334, esc("Raw syngas to H2S"), 6.4, color=INK,
                  anchor="start"))
    o.append(_txt(606, 360, esc("removal and shift"), 6.4, color=INK,
                  anchor="start"))

    # printed MV and CV lists
    o.append(_panel(500, 150, 154, 66, "MVs",
                    ["Feed charge (pump speed)", "Steam (to O2 ratio)",
                     "O2 flow"], size=6.4))
    o.append(_panel(500, 224, 154, 96, "CVs",
                    ["Maximum reactor temperature", "Syngas CH4 composition",
                     "HP steam flow", "Syngas vapor velocity",
                     "Downstream capacity limits"], size=6.0))

    o.append(_txt(340, 366,
                  esc("Blue: overhead steam line   ·   red: boiler coil   ·   "
                      "black: feed, steam, O2 and syngas"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified partial oxidation reactor diagram with Feed, "
                "Steam and O2 inlets, SC, M, FC, PC and TI instrument tags, "
                "a Boiler producing HP steam, a raw syngas outlet to H2S "
                "removal and shift, and the printed MV and CV lists"))
    return _fig(
        s,
        "Hình 15.2 · Lò phản ứng oxy hóa một phần được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Feed, Steam và O2 đi vào lò qua các van FC, có nhãn SC và M trên đường Feed, bốn nhãn TI dọc thân lò, van PC trên đường đỉnh dẫn tới HP steam, còn đáy nối sang Boiler và dòng Raw syngas to H2S removal and shift. Bên phải liệt kê các MV Feed charge (pump speed), Steam (to O2 ratio), O2 flow và các CV Maximum reactor temperature, Syngas CH4 composition, HP steam flow, Syngas vapor velocity, Downstream capacity limits.",
        "Figure 15.2 · Simplified vector redrawing of the partial oxidation reactor from the printed artwork: Feed, Steam and O2 enter the reactor through FC valves, with SC and M tags on the feed line, four TI tags along the vessel, a PC valve on the overhead line to HP steam, and the bottom stream passing to the Boiler and then to Raw syngas to H2S removal and shift. The listed MVs are Feed charge (pump speed), Steam (to O2 ratio) and O2 flow, and the CVs are Maximum reactor temperature, Syngas CH4 composition, HP steam flow, Syngas vapor velocity and Downstream capacity limits.",
        "Sơ đồ lò oxy hóa một phần có Feed, Steam và O2 vào lò, bốn nhãn TI, Boiler, HP steam cùng danh sách ba MV và năm CV.",
        "Partial oxidation reactor diagram with Feed, Steam and O2 inlets, four TI tags, a Boiler, HP steam and the MV and CV lists")


# ------------------------------------------------------------------ 15.3
@_reg
def fig_f153():
    """Figure 15.3 - Phenol reactor section (p. 134)."""
    w, h = 680, 380
    o = [_defs()]
    o.append(_rect(14, 12, 652, 344, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PHENOL REACTOR SECTION - FOUR REACTORS IN SERIES",
           "Emerson MPC annotations: temperature and air MVs, concentration "
           "and excess oxygen CVs")

    xs = (160, 280, 400, 520)
    # series flow across the tops of the four vessels
    o.append(_line(160, 155, 160, 140, sw=1.1, color=BLUE))
    for i in range(3):
        o.append(_arrow(xs[i], 140, xs[i + 1], 140, sw=1.1, color=BLUE))
        o.append(_line(xs[i + 1], 140, xs[i + 1], 155, sw=1.1, color=BLUE))

    for i, cx in enumerate(xs, 1):
        o.append(_rect(cx - 15, 155, 30, 70, fill="#ffffff",
                       sw=1.2, stroke=INK))
        o.append(_rect(cx - 10, 165, 8, 50, fill="#eef3fb",
                       sw=0.9, stroke=INK))
        o.append(_rect(cx + 2, 165, 8, 50, fill="#eef3fb",
                       sw=0.9, stroke=INK))
        o.append(_txt(cx, 246, esc("R-%d" % i), 7.0, color=INK,
                      weight="600"))

        # temperature MV from the left
        o.append(_txt(cx - 70, 190, esc("Temp. (MV)"), 6.4,
                      color=INK, anchor="start"))
        o.append(_arrow(cx - 70, 205, cx - 15, 205, sw=1.1, color=BLUE))

        # air MV from below
        o.append(_txt(cx, 300, esc("Air (MV)"), 6.4, color=INK))
        o.append(_arrow(cx, 294, cx, 225, sw=1.1, color=BLUE))

        # concentration and excess oxygen CVs leaving to the right
        o.append(_line(cx + 15, 215, cx + 56, 215, sw=1.0, color=GREY))
        o.append(_arrow(cx + 56, 215, cx + 56, 92, sw=1.0, color=GREY))
        o.append(_arrow(cx + 56, 118, cx + 92, 118, sw=1.0, color=GREY))
        o.append(_arrow(cx + 56, 92, cx + 108, 92, sw=1.0, color=GREY))
        o.append(_txt(cx + 60, 110, esc("Concentration (CV)"), 6.2,
                      color=INK, anchor="start"))
        o.append(_txt(cx + 60, 84, esc("Excess oxygen (CV)"), 6.2,
                      color=INK, anchor="start"))

    # product, fresh feed and recycle feed
    o.append(_arrow(535, 190, 606, 190, sw=1.3, color=INK))
    o.append(_txt(604, 183, esc("Product"), 7.2, color=INK,
                  anchor="start", weight="600"))
    o.append(_rect(60, 300, 40, 28, fill="#ffffff", sw=1.1, stroke=INK))
    o.append(_txt(30, 310, esc("Fresh feed"), 6.4, color=INK,
                  anchor="start"))
    o.append(_txt(30, 320, esc("(flow DV)"), 6.4, color=INK,
                  anchor="start"))
    o.append(_arrow(30, 322, 60, 322, sw=1.1, color=INK))
    o.append(_arrow(100, 314, 132, 314, sw=1.1, color=BLUE))
    o.append(_arrow(132, 314, 132, 230, sw=1.1, color=BLUE))
    o.append(_arrow(132, 230, 145, 230, sw=1.1, color=BLUE))
    o.append(_txt(104, 290, esc("Recycle feed"), 6.4, color=INK,
                  anchor="start"))
    o.append(_txt(104, 300, esc("(conc. DV)"), 6.4, color=INK,
                  anchor="start"))

    o.append(_txt(340, 352, esc("Phenol reactor section"), 6.8,
                  color=GREY, weight="600"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified phenol reactor section with four reactors R-1 to "
                "R-4 in series, temperature and air MVs, concentration and "
                "excess oxygen CVs, fresh and recycle feed DVs and a product "
                "outlet"))
    return _fig(
        s,
        "Hình 15.3 · Đoạn lò phản ứng phenol được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: bốn lò R-1, R-2, R-3, R-4 nối tiếp nhau, mỗi lò có Temp. (MV) và Air (MV) đi vào cùng Concentration (CV) và Excess oxygen (CV) đi ra; Fresh feed (flow DV) và Recycle feed (conc. DV) cấp liệu cho R-1, còn Product rời R-4. Một số nhãn Concentration (CV) trong ảnh in bị gãy dòng thành Concen-tration (CV) và được viết gọn lại thành một dòng để dễ đọc.",
        "Figure 15.3 · Simplified vector redrawing of the phenol reactor section from the printed artwork: four reactors R-1, R-2, R-3 and R-4 run in series, each with Temp. (MV) and Air (MV) inputs and Concentration (CV) and Excess oxygen (CV) outputs; Fresh feed (flow DV) and Recycle feed (conc. DV) enter R-1 and Product leaves R-4. Some printed Concentration (CV) labels are broken across lines as Concen-tration (CV) in the artwork and are written on one line here for legibility.",
        "Sơ đồ bốn lò phenol nối tiếp R-1 đến R-4, có Temp. (MV), Air (MV), Concentration (CV), Excess oxygen (CV), hai dòng DV ở đầu và Product ở cuối.",
        "Phenol reactor section with four reactors R-1 to R-4 in series, temperature and air MVs, concentration and excess oxygen CVs, feed DVs and a product outlet")


# ------------------------------------------------------------------ 15.4
@_reg
def fig_f154():
    """Figure 15.4 - Business.FLEX PKS planning hierarchy (p. 136)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 394, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "BUSINESS.FLEX PKS - PLANNING AND SCHEDULING HIERARCHY",
           "Supply and distribution, RPMS planning, blending, assay "
           "evaluation, scheduling and advanced control")

    o.append(_blk(260, 70, 160, 34, "SAND: supply\nand distribution",
                  hi=True, size=7.2))
    o.append(_blk(260, 132, 160, 34, "Production planner (RPMS)",
                  dark=True, size=7.4))
    o.append(_blk(52, 132, 148, 34, "Production analyst", size=7.4))
    o.append(_blk(470, 132, 160, 34, "BLEND: blend planning", size=7.4))
    o.append(_blk(52, 198, 148, 34, "ASSAY2: feedstock\nevaluation", size=7.0))
    o.append(_blk(260, 198, 160, 34, "Production scheduler",
                  hi=True, size=7.4))
    o.append(_blk(52, 264, 148, 34, "Production balance", size=7.4))
    o.append(_blk(260, 264, 160, 34, "Operating instructions", size=7.4))
    o.append(_blk(470, 330, 160, 54,
                  "Advanced process control\nand optimization", size=7.2))

    # planning flow
    o.append(_arrow(340, 104, 340, 132, sw=1.2, color=BLUE))
    o.append(_arrow(200, 147, 260, 147, sw=1.1, color=BLUE))
    o.append(_arrow(260, 155, 200, 155, sw=1.0, color=BLUE))
    o.append(_arrow(420, 149, 470, 149, sw=1.2, color=BLUE))
    o.append(_arrow(340, 166, 340, 198, sw=1.2, color=BLUE))
    o.append(_arrow(260, 182, 200, 198, sw=1.1, color=BLUE))
    o.append(_arrow(340, 232, 340, 264, sw=1.2, color=BLUE))
    o.append(_arrow(260, 281, 200, 281, sw=1.1, color=BLUE))
    o.append(_arrow(126, 264, 126, 166, sw=1.1, color=BLUE))

    # feedback from advanced control
    o.append(_line(470, 350, 220, 350, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(220, 350, 220, 298, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(200, 215, 260, 172, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(260, 185, 230, 198, sw=1.0, color=GREY, dash="4 3"))

    o.append(_txt(340, 400,
                  esc("Blue: planning and instruction flow   ·   "
                      "grey dashed: feedback from advanced control"),
                  6.6, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Business.FLEX PKS planning hierarchy with SAND "
                "supply and distribution, Production planner (RPMS), "
                "Production analyst, BLEND blend planning, ASSAY2 feedstock "
                "evaluation, Production scheduler, Operating instructions, "
                "Production balance and Advanced process control and "
                "optimization"))
    return _fig(
        s,
        "Hình 15.4 · Hệ thống lập kế hoạch và điều độ Business.FLEX PKS được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: SAND supply and distribution dẫn tới Production planner (RPMS), khối này nối với Production analyst, BLEND blend planning và ASSAY2 feedstock evaluation, rồi đi xuống Production scheduler, Operating instructions và Production balance, trong khi Advanced process control and optimization nối ngược lên Production analyst. Mũi tên xanh là luồng kế hoạch, mũi tên xám đứt nét là phản hồi từ điều khiển tiến trình.",
        "Figure 15.4 · Simplified vector redrawing of the Business.FLEX PKS planning and scheduling hierarchy from the printed artwork: SAND supply and distribution leads to Production planner (RPMS), which links to Production analyst, BLEND blend planning and ASSAY2 feedstock evaluation before passing down through Production scheduler and Operating instructions to Production balance, while Advanced process control and optimization feeds back toward Production analyst. Solid blue arrows show the planning flow and dashed grey arrows show feedback from advanced control.",
        "Sơ đồ thứ bậc lập kế hoạch PKS gồm SAND, Production planner (RPMS), BLEND, ASSAY2, Production scheduler, Operating instructions, Production balance, Production analyst và Advanced process control and optimization.",
        "Business.FLEX PKS planning hierarchy with SAND, RPMS planner, BLEND, ASSAY2, scheduler, operating instructions, balance, analyst and advanced control boxes")


# ------------------------------------------------------- 15.5 and 15.6 art
def _nonlinear_art(o, title, sub):
    """The generic nonlinear-model artwork shared by p. 138 and p. 140."""
    _title(o, title, sub)

    # three printed inputs
    o.append(_blk(36, 66, 150, 36, "Feedstock avails\nand cost",
                  dark=True, size=7.0))
    o.append(_blk(266, 66, 148, 36, "Plant constraints",
                  dark=True, size=7.0))
    o.append(_blk(494, 66, 150, 36, "Product price\nand constraints",
                  dark=True, size=7.0))
    o.append(_arrow(111, 102, 150, 136, sw=2.0, color=BLUE))
    o.append(_arrow(340, 102, 340, 136, sw=2.0, color=BLUE))
    o.append(_arrow(569, 102, 540, 136, sw=2.0, color=BLUE))

    # oval enclosing the first-principles model
    o.append(_ellipse(340, 220, 250, 90, fill="#ffffff",
                      sw=1.4, color=BLUE))
    o.append(_txt(180, 160, esc("Furnaces"), 7.2, color=INK,
                  weight="600"))
    for fy in (178, 210, 242):
        o.append(_furnace(150, fy))

    # simplified furnace and fractionation chain
    for bx, by, bw in ((210, 180, 24), (260, 180, 24), (310, 190, 24),
                       (360, 180, 24)):
        o.append(_rect(bx, by, bw, 14, fill="#eef3fb", sw=1.0, stroke=INK))
    for cx in (240, 290, 430):
        o.append(_rect(cx, 205, 12, 34, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_rect(460, 190, 12, 44, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_arrow(162, 185, 210, 187, sw=1.0, color=INK))
    o.append(_arrow(234, 187, 260, 187, sw=1.0, color=INK))
    o.append(_arrow(284, 187, 310, 197, sw=1.0, color=INK))
    o.append(_arrow(334, 197, 360, 187, sw=1.0, color=INK))
    o.append(_arrow(384, 187, 430, 205, sw=1.0, color=INK))
    o.append(_arrow(436, 239, 466, 239, sw=1.0, color=INK))
    o.append(_arrow(172, 205, 240, 220, sw=1.0, color=INK))
    o.append(_arrow(296, 220, 310, 197, sw=1.0, color=INK))
    o.append(_arrow(466, 234, 466, 250, sw=1.0, color=INK))
    o.append(_txt(450, 292, esc("Fractionation"), 7.2, color=INK,
                  weight="600"))
    o.append(_txt(150, 282, esc("First-principles,"), 7.0,
                  color=INK, anchor="start"))
    o.append(_txt(150, 293, esc("Equation-based model"), 7.0,
                  color=INK, anchor="start"))

    # printed outputs
    o.append(_arrow(520, 292, 560, 318, sw=2.0, color=BLUE))
    o.append(_blk(500, 318, 150, 54,
                  "Feedrates\nProduct rate\nOperating conditions",
                  dark=True, size=7.0))


# ------------------------------------------------------------------ 15.5
@_reg
def fig_f155():
    """Figure 15.5 - Generic nonlinear model, olefins NL Planner (p. 138)."""
    w, h = 680, 400
    o = [_defs()]
    o.append(_rect(14, 12, 652, 364, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _nonlinear_art(o, "NL PLANNER - NONLINEAR PLANNING FOR OLEFINS",
                   "First-principles, equation-based model linking feedstock, "
                   "plant and product data to plant operating conditions")
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Generic nonlinear planning model for olefins NL Planner with "
                "Feedstock avails and cost, Plant constraints and Product "
                "price and constraints feeding an oval of Furnaces and "
                "Fractionation labelled First-principles, Equation-based "
                "model, and outputs Feedrates, Product rate and Operating "
                "conditions"))
    return _fig(
        s,
        "Hình 15.5 · Mô hình phi tuyến dùng cho NL Planner trong ngữ cảnh olefin được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Feedstock avails and cost, Plant constraints và Product price and constraints đi vào hình elip chứa Furnaces và Fractionation, mang nhãn First-principles, Equation-based model; đầu ra là Feedrates, Product rate và Operating conditions.",
        "Figure 15.5 · Simplified vector redrawing of the generic nonlinear model used by NL Planner in the olefins context: Feedstock avails and cost, Plant constraints and Product price and constraints feed the oval containing Furnaces and Fractionation, labelled First-principles, Equation-based model, and the outputs are Feedrates, Product rate and Operating conditions.",
        "Sơ đồ mô hình phi tuyến NL Planner cho olefin có ba đầu vào, elip Furnaces và Fractionation cùng nhãn First-principles, Equation-based model và ba đầu ra.",
        "Olefins NL Planner nonlinear model diagram with three inputs, a Furnaces and Fractionation oval labelled First-principles, Equation-based model and three outputs")


# ------------------------------------------------------------------ 15.6
@_reg
def fig_f156():
    """Figure 15.6 - Same artwork, refining PETRO context (p. 140)."""
    w, h = 680, 400
    o = [_defs()]
    o.append(_rect(14, 12, 652, 364, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _nonlinear_art(o, "PETRO - NONLINEAR PLANNING FOR REFINING",
                   "The same generic first-principles model artwork captioned "
                   "here for refinery planning with PETRO")
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("The generic nonlinear planning model artwork in the refining "
                "PETRO context, with Feedstock avails and cost, Plant "
                "constraints and Product price and constraints feeding an "
                "oval of Furnaces and Fractionation labelled First-principles, "
                "Equation-based model, and outputs Feedrates, Product rate "
                "and Operating conditions"))
    return _fig(
        s,
        "Hình 15.6 · Cùng bản vẽ mô hình phi tuyến chung với Hình 15.5 nhưng đặt trong ngữ cảnh lập kế hoạch lọc dầu PETRO: Feedstock avails and cost, Plant constraints và Product price and constraints đi vào elip chứa Furnaces và Fractionation, có nhãn First-principles, Equation-based model, rồi cho ra Feedrates, Product rate và Operating conditions.",
        "Figure 15.6 · The same generic nonlinear-model artwork as Figure 15.5 but captioned here for the refining PETRO context: Feedstock avails and cost, Plant constraints and Product price and constraints feed the oval containing Furnaces and Fractionation, labelled First-principles, Equation-based model, and produce Feedrates, Product rate and Operating conditions.",
        "Sơ đồ mô hình phi tuyến cho lập kế hoạch lọc dầu PETRO với ba đầu vào, elip Furnaces và Fractionation và ba đầu ra Feedrates, Product rate, Operating conditions.",
        "Refining PETRO nonlinear model diagram with three inputs, a Furnaces and Fractionation oval and outputs Feedrates, Product rate and Operating conditions")
