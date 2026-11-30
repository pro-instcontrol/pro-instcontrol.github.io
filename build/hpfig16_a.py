# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 16, supplier A.

Eight simplified vector redrawings of the printed diagrams and dashboard
screenshots in the plant-information entries on PDF pp. 143-153:

  1. p. 143  IndustryBest operational performance benchmarking
  2. p. 145  ProcessGuard alarm and event collection dashboard
  3. p. 147  DATREC real-time data reconciliation
  4. p. 148  WEB*VMI inbound chemical management
  5. p. 150  KPI management three-dimensional indicator chart
  6. p. 151  GERA mass balance flowsheet
  7. p. 152  Offsite data management storage tanks
  8. p. 153  ProcessMORe automated missed-opportunity report

These are legible schematic redrawings, not raster embeds or exact facsimiles.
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


def _win(o, x, y, w, h, title):
    """A schematic application window; returns the inner drawing rectangle."""
    o.append(_rect(x, y, w, h, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_rect(x, y, w, 22, fill=BLUE, sw=0))
    o.append(_txt(x + 10, y + 15, esc(title), 7.6, anchor="start",
                  color="#ffffff", weight="600"))
    for dx in (w - 16, w - 28):
        o.append(_rect(x + dx, y + 5, 8, 12, fill="#dbeafe", sw=0.6,
                       stroke="#ffffff"))
    o.append(_line(x, y + 22, x + w, y + 22, sw=0.6, color=GREY))
    return x + 8, y + 26, w - 16, h - 30


def _value_block(x, y, w, h, lines, size=6.4):
    """A dark printed data block with one tag/description per line."""
    o = [_rect(x, y, w, h, fill="#2f6f9e", sw=1.0, stroke=BLUE)]
    yy = y + 12
    for ln in lines:
        o.append(_txt(x + 8, yy, esc(ln), size, anchor="start",
                      color="#ffffff"))
        yy += size + 3.6
    return "".join(o)


def _tank(cx, cy, w=36, h=96):
    """A cylindrical storage tank seen in slight perspective."""
    o = [_rect(cx - w / 2.0, cy - h / 2.0, w, h,
               fill="#d9dee6", sw=1.0, stroke=INK)]
    o.append(_ellipse(cx, cy - h / 2.0, w / 2.0, 5,
                      fill="#eef1f5", sw=1.0, color=INK))
    o.append(_ellipse(cx, cy + h / 2.0, w / 2.0, 5,
                      fill="#c3c9d3", sw=1.0, color=INK))
    o.append(_line(cx - w / 2.0 + 5, cy - h / 2.0 + 12,
                   cx - w / 2.0 + 5, cy + h / 2.0 - 7,
                   sw=0.6, color="#ffffff"))
    return "".join(o)


def _col3d(o, x, ybase, w, hgt, top, side, face, dep=8):
    """One column of a small three-dimensional chart."""
    o.append(_rect(x, ybase - hgt, w, hgt, fill=face, sw=0.8, stroke=INK))
    o.append(_poly([(x, ybase - hgt), (x + dep, ybase - hgt - dep),
                    (x + w + dep, ybase - hgt - dep), (x + w, ybase - hgt)],
                   fill=top, sw=0.8, color=INK, close=True))
    o.append(_poly([(x + w, ybase - hgt), (x + w + dep, ybase - hgt - dep),
                    (x + w + dep, ybase - dep), (x + w, ybase)],
                   fill=side, sw=0.8, color=INK, close=True))


# ------------------------------------------------------------------ 16.1
@_reg
def fig_f161():
    """Figure 16.1 - IndustryBest benchmarking (p. 143)."""
    w, h = 680, 390
    o = [_defs()]
    o.append(_rect(14, 12, 652, 354, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "INDUSTRYBEST - OPERATIONAL PERFORMANCE BENCHMARKING",
           "Plant data, secure VPN, Industrial Evolution data center and "
           "Solomon Associates experts")

    # dashed feedback path carrying results back to the plant
    o.append(_line(496, 138, 496, 64, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(496, 64, 121, 64, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(121, 64, 121, 80, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(340, 58,
                  esc("Solomon / competitive indicators and performance reports"),
                  6.6, color=GREY))

    # plant panel
    o.append(_rect(36, 80, 170, 250, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(121, 98, esc("Plant / oil refinery"), 8.2,
                  color=INK, weight="600"))
    o.append(_blk(52, 108, 138, 34, "Corporate data sources", size=7.0))
    o.append(_blk(52, 152, 138, 34, "Onsite data sources", size=7.0))
    o.append(_poly([(72, 268), (72, 238), (88, 248), (88, 232),
                    (104, 244), (104, 226), (120, 238), (120, 268)],
                   fill="#dbeafe", sw=1.0, color=BLUE, close=True))
    o.append(_txt(121, 286, esc("Oil refinery"), 7.2, color=INK,
                  weight="600"))
    o.append(_txt(121, 312, esc("350+ plant systems"), 6.4, color=GREY))

    # central data center
    o.append(_rect(256, 80, 190, 250, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(351, 98, esc("Industrial Evolution"), 8.2,
                  color=INK, weight="600"))
    o.append(_txt(351, 110, esc("data center"), 8.2,
                  color=INK, weight="600"))
    for sx in (318, 351, 384):
        o.append(_rect(sx - 12, 150, 24, 60, fill="#ffffff",
                       sw=1.0, stroke=INK))
        o.append(_ellipse(sx, 150, 12, 4, fill="#dbeafe",
                          sw=0.9, color=INK))
        o.append(_ellipse(sx, 210, 12, 4, fill="#ffffff",
                          sw=0.9, color=INK))
        o.append(_line(sx - 8, 166, sx + 8, 166, sw=0.6, color=GREY))
    o.append(_txt(351, 244, esc("Real-time database,"), 7.0, color=INK))
    o.append(_txt(351, 256, esc("catalyst vendor application(s)"), 6.6,
                  color=INK))
    o.append(_blk(276, 276, 150, 38, "IndustryBest\nbenchmarking",
                  hi=True, size=7.2))

    # experts panel
    o.append(_rect(496, 80, 148, 250, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(570, 98, esc("Solomon Associates"), 8.0,
                  color=INK, weight="600"))
    o.append(_txt(570, 110, esc("experts"), 8.0, color=INK, weight="600"))
    for px in (520, 548, 576, 604, 632):
        o.append(_circle(px, 158, 8, fill="#dbeafe", sw=0.9, color=INK))
        o.append(_rect(px - 10, 170, 20, 24, fill="#eef3fb",
                       sw=0.9, stroke=INK))
    o.append(_txt(570, 226, esc("Benchmarking"), 7.0, color=INK))
    o.append(_txt(570, 238, esc("studies and norms"), 6.8, color=INK))
    o.append(_txt(570, 296, esc("Expert validation"), 6.4, color=GREY))

    # secure data links
    o.append(_arrow(206, 196, 256, 196, sw=1.4, color=BLUE))
    o.append(_txt(231, 188, esc("Secure VPN"), 6.2, color=INK))
    o.append(_txt(231, 200, esc("connection(s)"), 6.0, color=INK))
    o.append(_arrow(446, 168, 496, 168, sw=1.4, color=BLUE))
    o.append(_txt(471, 160, esc("validated"), 5.8, color=GREY))
    o.append(_txt(471, 170, esc("data"), 5.8, color=GREY))

    o.append(_txt(340, 340,
                  esc("Blue: secure data flow   |   grey dashed: benchmark results to the plant"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified IndustryBest benchmarking schematic with a plant "
                "data panel feeding an Industrial Evolution data center "
                "through a secure VPN, Solomon Associates experts above and "
                "a dashed feedback path carrying competitive indicators and "
                "performance reports back to the plant"))
    return _fig(
        s,
        "Hình 16.1 · Sơ đồ IndustryBest về đánh giá hiệu quả hoạt động được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: dữ liệu từ Corporate data sources, Onsite data sources và nhà máy lọc dầu đi qua Secure VPN connection(s) tới Industrial Evolution data center, nơi có Real-time database và các ứng dụng của nhà cung cấp xúc tác; Solomon Associates experts kiểm chứng dữ liệu rồi gửi lại các chỉ tiêu cạnh tranh cùng báo cáo hiệu quả cho nhà máy. Đường xám đứt nét là luồng kết quả đánh giá quay về nhà máy.",
        "Figure 16.1 · Simplified vector redrawing of the IndustryBest operational performance benchmarking diagram from the printed artwork: data from Corporate data sources, Onsite data sources and the oil refinery travel through Secure VPN connection(s) to the Industrial Evolution data center and its Real-time database and catalyst vendor applications; Solomon Associates experts validate the data and return competitive indicators and performance reports to the plant. The dashed grey path carries benchmarking results back to the site.",
        "Sơ đồ IndustryBest có panel dữ liệu nhà máy đi qua VPN tới trung tâm dữ liệu Industrial Evolution, chuyên gia Solomon Associates và đường phản hồi kết quả đánh giá.",
        "IndustryBest benchmarking schematic with a plant data panel, a secure VPN link to the Industrial Evolution data center, Solomon Associates experts and a dashed feedback path for performance reports")


# ------------------------------------------------------------------ 16.2
@_reg
def fig_f162():
    """Figure 16.2 - ProcessGuard dashboard (p. 145)."""
    w, h = 680, 420
    o = [_defs()]
    o.append(_rect(14, 12, 652, 392, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PROCESSGUARD - ALARM AND EVENT COLLECTION",
           "Schematic dashboard redrawn from the printed screenshot: "
           "navigation, alarm/event matrix and trend strip")
    ix, iy, iw, ih = _win(o, 36, 62, 608, 322,
                          "ProcessGuard - Station alarm and event analysis")
    for j, lab in enumerate(("Station", "Areas", "Alarms", "Events", "Reports")):
        o.append(_blk(ix + 6 + j * 82, iy + 2, 78, 18, lab,
                      size=6.4, fill="#eef3fb"))

    # navigation tree
    o.append(_rect(48, 112, 118, 258, fill="#f7fbff", sw=1.0, stroke=BLUE))
    o.append(_txt(107, 128, esc("Navigation"), 8.0, color=INK, weight="600"))
    o.append(_line(56, 134, 158, 134, sw=0.6, color=GREY))
    for k, lab in enumerate(("Station", "Areas", "Top 10 alarms", "KPIs",
                             "Sequence of events", "Alarm history",
                             "Incident review")):
        yy = 150 + k * 30
        o.append(_rect(56, yy - 9, 10, 10, fill="#dbeafe",
                       sw=0.6, stroke=BLUE))
        o.append(_txt(72, yy, esc(lab), 6.8, anchor="start", color=INK))

    # alarm / event matrix
    o.append(_rect(176, 112, 296, 160, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_txt(324, 128, esc("Alarm / event matrix"), 8.0,
                  color=INK, weight="600"))
    o.append(_rect(184, 136, 280, 14, fill="#eef3fb", sw=0.6, stroke=GREY))
    for c in range(8):
        o.append(_txt(260 + c * 27, 146, esc("T%d" % (c + 1)), 5.8,
                      color=GREY))
    mcolors = {0: "#f4f6f9", 1: "#b03a2e", 2: "#7b3fa0", 3: "#e3b23c"}
    rows = [("FC-101 high", (1, 0, 0, 1, 0, 2, 0, 0)),
            ("TI-204 dev.", (0, 2, 0, 0, 1, 0, 3, 0)),
            ("PC-117", (0, 0, 3, 0, 0, 0, 0, 1)),
            ("LIC-32", (1, 0, 0, 0, 2, 0, 0, 0)),
            ("Pump P-4", (0, 3, 1, 0, 0, 2, 0, 0))]
    for r, (lab, vals) in enumerate(rows):
        yy = 154 + r * 20
        o.append(_txt(190, yy + 8, esc(lab), 5.8, anchor="start", color=INK))
        for c, v in enumerate(vals):
            o.append(_rect(248 + c * 27, yy, 24, 14, fill=mcolors[v],
                           sw=0.5, stroke=GREY))

    # trend strip
    o.append(_rect(176, 280, 296, 90, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_txt(324, 296, esc("Trend strip"), 8.0, color=INK, weight="600"))
    tx, ty, tw, th = 184, 302, 280, 58
    for gy in (ty + 12, ty + 26, ty + 40, ty + 54):
        o.append(_line(tx, gy, tx + tw, gy, sw=0.5, color="#d8d8d8"))
    for gx in (tx + 56, tx + 112, tx + 168, tx + 224):
        o.append(_line(gx, ty, gx, ty + th, sw=0.5, color="#d8d8d8"))
    t1 = [(0.00, 0.22), (0.10, 0.28), (0.20, 0.24), (0.30, 0.40),
          (0.40, 0.36), (0.50, 0.56), (0.60, 0.50), (0.70, 0.62),
          (0.80, 0.48), (0.90, 0.42), (1.00, 0.34)]
    t2 = [(0.00, 0.12), (0.12, 0.14), (0.24, 0.20), (0.36, 0.18),
          (0.48, 0.30), (0.60, 0.26), (0.72, 0.38), (0.84, 0.30),
          (1.00, 0.24)]
    for pts, col, sw in ((t1, RED, 1.6), (t2, BLUE, 1.2)):
        o.append(_poly([(tx + 4 + a * (tw - 8), ty + th - 6 - b * (th - 12))
                        for a, b in pts], fill="none", sw=sw, color=col))

    # analysis tools
    o.append(_rect(482, 112, 158, 258, fill="#f7fbff", sw=1.0, stroke=BLUE))
    o.append(_txt(561, 128, esc("Analysis tools"), 8.0,
                  color=INK, weight="600"))
    o.append(_line(490, 134, 632, 134, sw=0.6, color=GREY))
    tools = ["Top 10 most frequent alarms", "Key performance indicators",
             "Sequence of events", "EEUMA guidelines", "Alarm historian",
             "Incident review"]
    for k, t in enumerate(tools):
        yy = 152 + k * 34
        o.append(_circle(496, yy - 3, 3, fill=BLUE, sw=0))
        o.append(_txt(506, yy, esc(t), 6.4, anchor="start", color=INK))

    o.append(_txt(340, 388,
                  esc("Red, purple and amber: alarm cells   |   coloured lines: trend traces"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified ProcessGuard alarm and event dashboard with a "
                "navigation tree, an alarm and event matrix using coloured "
                "cells, a trend strip with two traces and an analysis tools "
                "panel listing top 10 alarms, KPIs and sequence of events"))
    return _fig(
        s,
        "Hình 16.2 · Bảng điều khiển ProcessGuard dùng để thu thập và phân tích báo động, sự kiện được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in: thanh tiêu đề và dải menu ở trên, cây Navigation bên trái, ma trận báo động và sự kiện ở giữa với các ô màu biểu thị mức cảnh báo, dải Trend bên dưới và bảng Analysis tools bên phải gồm Top 10 alarms, KPIs và Sequence of events. Các nhãn nhỏ bị chồng lấp trong ảnh in được gộp thành nhãn panel dễ đọc.",
        "Figure 16.2 · Simplified vector redrawing of the ProcessGuard alarm and event collection dashboard from the printed screenshot: a title bar and menu strip sit above a Navigation tree on the left, an alarm and event matrix with coloured alarm cells in the centre, a Trend strip below it and an Analysis tools panel on the right listing Top 10 alarms, KPIs and Sequence of events. Tiny overlapping screenshot labels are consolidated into legible panel titles here.",
        "Bảng điều khiển ProcessGuard gồm cây Navigation, ma trận báo động và sự kiện có ô màu, dải Trend và bảng Analysis tools.",
        "ProcessGuard dashboard with a navigation tree, a coloured alarm and event matrix, a trend strip and an analysis tools panel")


# ------------------------------------------------------------------ 16.3
@_reg
def fig_f163():
    """Figure 16.3 - DATREC data reconciliation (p. 147)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 442, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "DATREC - REAL-TIME DATA RECONCILIATION",
           "Raw measurements from four instrument blocks are reconciled "
           "around 10-E-01 and 10-D-01 into balanced plant data")

    o.append(_value_block(36, 66, 196, 74,
                          ["FC 17   Saturation steam",
                           "H_Steam  Enthalpy/mass unit",
                           "TI 18", "PC 21"]))
    o.append(_value_block(448, 66, 196, 74,
                          ["FC 2", "TI 12",
                           "X 2A / X 2B   Component fractions",
                           "H_VAP_FL   Enthalpy/mass unit"]))
    o.append(_value_block(36, 360, 196, 74,
                          ["FC 1", "TI 10",
                           "X 1A / X 1B   Component fractions"]))
    o.append(_value_block(448, 360, 196, 74,
                          ["FI 3", "TI 13",
                           "X 3A / X 3B   Component fractions",
                           "H_LIQ_FL   Enthalpy/mass unit"]))

    # heat exchanger 10-E-01
    o.append(_circle(250, 180, 16, fill="#ffffff", sw=1.2, color=INK))
    o.append(_line(238, 168, 262, 192, sw=1.0, color=INK))
    o.append(_line(238, 192, 262, 168, sw=1.0, color=INK))
    o.append(_txt(250, 210, esc("10-E-01"), 6.8, color=INK, weight="600"))
    o.append(_blk(288, 168, 38, 16, "TC 11", size=6.0))
    o.append(_txt(250, 154, esc("H_water"), 6.4, color=GREY))
    o.append(_arrow(250, 196, 250, 164, sw=1.0, color=GREY))

    # vessel 10-D-01
    o.append(_rect(398, 125, 36, 110, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_ellipse(416, 125, 18, 5, fill="#ffffff", sw=1.0, color=INK))
    o.append(_ellipse(416, 235, 18, 5, fill="#ffffff", sw=1.0, color=INK))
    o.append(_txt(416, 116, esc("10-D-01"), 6.8, color=INK, weight="600"))

    # reconciliation relations
    o.append(_rect(240, 248, 200, 104, fill="#dbe9f6", sw=1.1, stroke=BLUE))
    o.append(_txt(340, 262, esc("Reconciliation relations"), 7.2,
                  color=INK, weight="600"))
    left = ["Around 10-D01", "Mass balance (x1)",
            "Component balance (x2)", "Sum of component",
            "fractions=100% (x2)", "Liquid/vapor equil. (x2)",
            "Outlet temp. equal (x1)", "Heat balance (x1)"]
    right = ["Around 10-E-01", "Heat balance (x1)",
             "Saturated steam P/T", "relationship (x1)"]
    for i, ln in enumerate(left):
        o.append(_txt(246, 274 + i * 9, esc(ln), 5.4,
                      anchor="start", color=INK))
    for i, ln in enumerate(right):
        o.append(_txt(350, 274 + i * 9, esc(ln), 5.4,
                      anchor="start", color=INK))

    # measurement and result flows
    o.append(_arrow(134, 140, 244, 172, sw=1.1, color=BLUE))
    o.append(_arrow(266, 180, 398, 180, sw=1.1, color=BLUE))
    o.append(_arrow(546, 140, 434, 125, sw=1.1, color=BLUE))
    o.append(_arrow(134, 360, 244, 196, sw=1.1, color=GREY))
    o.append(_arrow(546, 360, 434, 230, sw=1.1, color=GREY))
    o.append(_line(434, 210, 565, 210, sw=1.0, color=BLUE))
    o.append(_arrow(565, 210, 565, 300, sw=1.0, color=BLUE))
    o.append(_blk(500, 300, 130, 40, "Balanced\nplant data",
                  dark=True, size=7.0))

    o.append(_txt(340, 448,
                  esc("Blue: validated data flow   |   grey: raw instrument inputs"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified DATREC reconciliation diagram with four raw "
                "measurement blocks, exchanger 10-E-01, vessel 10-D-01, "
                "the printed Around 10-D01 and Around 10-E-01 balance "
                "relations and a balanced plant data output"))
    return _fig(
        s,
        "Hình 16.3 · Quy trình hiệu chỉnh dữ liệu thời gian thực DATREC được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: bốn khối số liệu FC 17/H_Steam/TI 18/PC 21, FC 2/TI 12/X 2A/X 2B/H_VAP_FL, FC 1/TI 10/X 1A/X 1B và FI 3/TI 13/X 3A/X 3B/H_LIQ_FL cấp các phép đo thô cho trao đổi nhiệt 10-E-01 và bình 10-D-01; các quan hệ Around 10-D01 và Around 10-E-01 hiệu chỉnh giá trị thành dữ liệu nhà máy đã cân bằng. Các nhãn bị gãy dòng trong ảnh in được viết gọn trên một dòng.",
        "Figure 16.3 · Simplified vector redrawing of the DATREC real-time data reconciliation diagram from the printed artwork: four instrument blocks, FC 17/H_Steam/TI 18/PC 21, FC 2/TI 12/X 2A/X 2B/H_VAP_FL, FC 1/TI 10/X 1A/X 1B and FI 3/TI 13/X 3A/X 3B/H_LIQ_FL, feed raw measurements to exchanger 10-E-01 and vessel 10-D-01, where the printed Around 10-D01 and Around 10-E-01 balance relations reconcile them into balanced plant data. Labels broken across lines in the printed figure are written on single lines here.",
        "Sơ đồ DATREC có bốn khối phép đo thô, trao đổi nhiệt 10-E-01, bình 10-D-01, bảng quan hệ cân bằng và đầu ra dữ liệu đã hiệu chỉnh.",
        "DATREC reconciliation diagram with four raw measurement blocks, exchanger 10-E-01, vessel 10-D-01, balance relations and a balanced plant data output")


# ------------------------------------------------------------------ 16.4
@_reg
def fig_f164():
    """Figure 16.4 - WEB*VMI inbound chemical management (p. 148)."""
    w, h = 680, 390
    o = [_defs()]
    o.append(_rect(14, 12, 652, 362, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "WEB*VMI - INBOUND CHEMICAL MANAGEMENT",
           "Vendor-managed inventory cycle linking chemical suppliers, "
           "onsite tanks, a secure link and replenishment reports")

    # suppliers
    o.append(_rect(36, 76, 210, 106, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(141, 94, esc("Authorized chemical and"), 7.6,
                  color=INK, weight="600"))
    o.append(_txt(141, 106, esc("additive suppliers"), 7.6,
                  color=INK, weight="600"))
    o.append(_circle(90, 148, 9, fill="#dbeafe", sw=0.9, color=INK))
    o.append(_rect(78, 160, 24, 16, fill="#eef3fb", sw=0.9, stroke=INK))
    for dx, dy in ((160, 132), (168, 128), (176, 124)):
        o.append(_rect(dx, dy, 40, 34, fill="#ffffff", sw=0.8, stroke=INK))
    o.append(_txt(141, 176, esc("Secure web access"), 6.4, color=GREY))

    # onsite data sources
    o.append(_rect(36, 200, 210, 130, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(141, 218, esc("Onsite data sources:"), 7.6,
                  color=INK, weight="600"))
    o.append(_txt(141, 230, esc("DCS, PLC, lab, database, etc."), 6.8,
                  color=INK))
    for tx in (82, 112, 142, 172):
        o.append(_rect(tx, 252, 22, 48, fill="#eef3fb", sw=0.9, stroke=INK))
        o.append(_ellipse(tx + 11, 252, 11, 3, fill="#ffffff",
                          sw=0.8, color=INK))
        o.append(_ellipse(tx + 11, 300, 11, 3, fill="#dbeafe",
                          sw=0.8, color=INK))
    o.append(_txt(141, 316, esc("Refinery or chemical plant"), 6.8,
                  color=INK, weight="600"))

    # data center
    o.append(_rect(440, 140, 204, 170, fill="#f7fbff", sw=1.1,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(542, 158, esc("Industrial Evolution data center"), 7.4,
                  color=INK, weight="600"))
    for sx in (510, 542, 574):
        o.append(_rect(sx - 13, 178, 26, 56, fill="#ffffff",
                       sw=1.0, stroke=INK))
        o.append(_ellipse(sx, 178, 13, 4, fill="#dbeafe", sw=0.9, color=INK))
        o.append(_ellipse(sx, 234, 13, 4, fill="#ffffff", sw=0.9, color=INK))
    o.append(_txt(542, 258, esc("Real-time database,"), 7.0, color=INK))
    o.append(_txt(542, 270, esc("WEB*VMI applications"), 7.0, color=INK))
    o.append(_txt(542, 100, esc("WEB* VMI inbound chemical management"),
                  8.4, color=INK, weight="600"))

    # vendor web access and replenishment
    o.append(_line(246, 130, 542, 130, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(542, 130, 542, 140, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(394, 123, esc("vendor access to inventory"), 6.2,
                  color=GREY))
    o.append(_line(440, 196, 200, 196, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(200, 196, 200, 182, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(320, 190, esc("replenishment / orders"), 6.2, color=GREY))

    # plant data collection through the secure link
    o.append(_arrow(246, 250, 300, 250, sw=1.3, color=BLUE))
    o.append(_blk(300, 236, 28, 28, "VPN", size=6.0, hi=True))
    o.append(_arrow(328, 250, 394, 250, sw=1.3, color=BLUE))
    o.append(_blk(394, 236, 28, 28, "Web", size=6.0, hi=True))
    o.append(_arrow(422, 250, 440, 250, sw=1.3, color=BLUE))
    o.append(_txt(347, 218, esc("Secure VPN connection or"), 6.2, color=INK))
    o.append(_txt(347, 228, esc("telephone, satellite, etc."), 6.0,
                  color=INK))

    o.append(_txt(340, 352,
                  esc("Blue: plant data collection   |   grey dashed: vendor access and replenishment"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified WEB*VMI inbound chemical management schematic "
                "with authorized chemical and additive suppliers, onsite "
                "data sources at the refinery or chemical plant, a secure "
                "VPN and web link, and the Industrial Evolution data center "
                "hosting the real-time database and WEB*VMI applications"))
    return _fig(
        s,
        "Hình 16.4 · Mô hình quản lý hóa chất đầu vào WEB*VMI được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: các nhà cung cấp hóa chất và phụ gia được ủy quyền truy cập trang web tồn kho, trong khi Onsite data sources gồm DCS, PLC, lab và database tại nhà máy lọc dầu hoặc hóa chất gửi số liệu qua Secure VPN connection hoặc telephone, satellite tới Industrial Evolution data center; trung tâm này chứa Real-time database và ứng dụng WEB*VMI, rồi trả thông tin bổ sung hàng và báo cáo tồn kho cho nhà cung cấp.",
        "Figure 16.4 · Simplified vector redrawing of the WEB*VMI inbound chemical management diagram from the printed artwork: authorized chemical and additive suppliers access inventory web pages while onsite data sources such as DCS, PLC, lab and database at the refinery or chemical plant send data through a Secure VPN connection or telephone and satellite link to the Industrial Evolution data center; the center hosts the real-time database and WEB*VMI applications and returns replenishment and inventory reports to the vendors.",
        "Sơ đồ WEB*VMI có nhà cung cấp hóa chất, nguồn dữ liệu tại nhà máy, kết nối VPN và trung tâm dữ liệu Industrial Evolution với đường bổ sung hàng.",
        "WEB*VMI inbound chemical management schematic with suppliers, onsite data sources, a secure VPN link and the Industrial Evolution data center")


# ------------------------------------------------------------------ 16.5
@_reg
def fig_f165():
    """Figure 16.5 - KPI management chart (p. 150)."""
    w, h = 680, 350
    o = [_defs()]
    o.append(_rect(14, 12, 652, 322, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "KPI MANAGEMENT - KEY PERFORMANCE INDICATORS",
           "Simplified vector redrawing of the printed three-dimensional "
           "indicator chart and dollar-sign artwork")

    # three-dimensional chart panel
    o.append(_rect(40, 62, 350, 230, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_poly([(72, 262), (322, 262), (358, 236), (108, 236)],
                   fill="#eef3fb", sw=0.9, color=GREY, close=True))
    o.append(_poly([(72, 262), (108, 236), (108, 110), (72, 136)],
                   fill="#f7fbff", sw=0.9, color=GREY, close=True))
    for i in range(4):
        yy = 250 - i * 30
        o.append(_line(74, yy, 106, yy - 26, sw=0.6, color="#cfd8e3"))
    base = 250
    plants = [40, 56, 50, 72, 64, 86]
    targets = [50, 60, 62, 74, 78, 90]
    for i in range(6):
        x = 100 + i * 38
        _col3d(o, x, base, 13, plants[i], "#8ec5e8", "#1b4e73",
               BLUE, dep=8)
        _col3d(o, x + 15, base, 13, targets[i], "#efb6b1", "#8b2b22",
               RED, dep=8)
    for i in range(6):
        o.append(_txt(112 + i * 38, 276, esc("K%d" % (i + 1)), 6.2,
                      color=GREY))
    o.append(_txt(64, 156, esc("%"), 6.6, color=GREY))

    # dollar-sign panel
    o.append(_rect(408, 62, 232, 230, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_circle(524, 170, 84, fill="#f4fbf6", sw=0.8, color="#cfe6d6"))
    o.append(_txt(524, 226, esc("$"), 128, color=GREEN, weight="700"))

    o.append(_txt(340, 310, esc("Key performance indicators"), 9.0,
                  color=INK, weight="600"))
    o.append(_txt(340, 326,
                  esc("Blue: plant actual   |   red: target value"),
                  6.6, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified three-dimensional KPI chart with six indicator "
                "groups, blue plant actual and red target value columns, "
                "rising series and a large green dollar sign, labelled Key "
                "performance indicators"))
    return _fig(
        s,
        "Hình 16.5 · Biểu đồ quản lý KPI được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: bảng ba chiều ở bên trái gồm sáu nhóm chỉ tiêu với hai dãy cột Plant actual màu xanh và Target value màu đỏ cùng các đường xu hướng tăng, bên phải là ký hiệu đô la màu xanh lá cây; mỗi KPI được gắn với mục tiêu kinh doanh và có thể drill down khi vượt giới hạn. Nhãn in Key performance indicators được giữ bên dưới biểu đồ.",
        "Figure 16.5 · Simplified vector redrawing of the KPI management chart from the printed artwork: a three-dimensional panel on the left shows six indicator groups with blue Plant actual and red Target value columns and rising series, while a green dollar sign fills the right panel; each KPI is linked to a business goal and can be drilled into when it violates a limit. The printed label Key performance indicators is kept beneath the chart.",
        "Biểu đồ KPI ba chiều gồm sáu nhóm chỉ tiêu với cột Plant actual và Target value cùng ký hiệu đô la màu xanh lá.",
        "Three-dimensional KPI chart with six indicator groups, blue plant and red target columns and a green dollar sign")


# ------------------------------------------------------------------ 16.6
@_reg
def fig_f166():
    """Figure 16.6 - GERA mass balance flowsheet (p. 151)."""
    w, h = 680, 410
    o = [_defs()]
    o.append(_rect(14, 12, 652, 380, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "GERA - MASS BALANCE RECONCILIATION",
           "Schematic GERA flowsheet window showing reconciled stream "
           "values and status markers")
    _win(o, 36, 62, 608, 316, "GERA 4.0 - mass balance excerpt")

    # background grid
    for gx in range(56, 633, 24):
        o.append(_line(gx, 100, gx, 340, sw=0.4, color="#e4e8ee"))
    for gy in range(100, 341, 24):
        o.append(_line(48, gy, 632, gy, sw=0.4, color="#e4e8ee"))

    # network nodes
    def node(x, y, lab):
        return (_rect(x, y, 36, 22, fill="#2e7d4f", sw=0.9, stroke="#1e5a37")
                + _txt(x + 18, y + 15, esc(lab), 5.8,
                       color="#ffffff", weight="600"))
    for nx, ny, lab in ((80, 130, "Feed"), (150, 110, "Unit 1"),
                        (220, 130, "Tank A"), (470, 120, "Blender"),
                        (540, 140, "Tank B"), (80, 240, "Unit 2"),
                        (150, 280, "Tank C"), (540, 250, "Header"),
                        (470, 280, "Shipment")):
        o.append(node(nx, ny, lab))

    # streams
    for x1, y1, x2, y2, col in ((114, 141, 150, 121, GREEN),
                                (186, 121, 220, 141, GREEN),
                                (256, 141, 300, 141, RED),
                                (300, 141, 470, 131, GREEN),
                                (506, 131, 540, 151, BLUE),
                                (540, 162, 540, 250, GREEN),
                                (540, 272, 506, 291, GREEN),
                                (470, 291, 186, 291, GREEN),
                                (150, 280, 114, 251, RED),
                                (80, 240, 80, 152, BLUE)):
        o.append(_arrow(x1, y1, x2, y2, sw=1.0, color=col))

    # reconciliation results table overlaid on the flowsheet
    o.append(_rect(250, 160, 220, 120, fill="#ffffff", sw=1.1,
                   stroke=INK))
    o.append(_rect(250, 160, 220, 18, fill="#2f6f9e", sw=0))
    o.append(_txt(360, 173, esc("Reconciliation results"), 7.2,
                  color="#ffffff", weight="600"))
    o.append(_txt(268, 190, esc("Stream"), 5.8, anchor="start", color=GREY))
    o.append(_txt(370, 190, esc("Value"), 5.8, anchor="start", color=GREY))
    o.append(_txt(440, 190, esc("Status"), 5.8, anchor="start", color=GREY))
    results = [("F-101", "1842.6", GREEN), ("T-204", "612.4", GREEN),
               ("BL-3", "2450.1", RED), ("SH-1", "2398.7", GREEN)]
    for i, (name, val, col) in enumerate(results):
        yy = 206 + i * 15
        o.append(_txt(268, yy, esc(name), 5.8, anchor="start", color=INK))
        o.append(_txt(370, yy, esc(val), 5.8, anchor="start", color=INK))
        o.append(_circle(444, yy - 2, 3.5, fill=col, sw=0.6, color=INK))
    o.append(_txt(360, 270, esc("Balance closed"), 6.2,
                  color=GREEN, weight="600"))

    # bottom tab strip
    tabs = ("Diagram", "Material", "Movement", "Tank farm",
            "Inventory", "Report")
    for i, lab in enumerate(tabs):
        o.append(_blk(52 + i * 94, 344, 90, 18, lab, size=6.0,
                      hi=(i == 0)))

    o.append(_txt(340, 386,
                  esc("Green: reconciled   |   red: out of balance   |   blue: measured feed"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified GERA mass balance window with a gridded network "
                "of process units, tanks, a blender and shipment nodes, "
                "coloured streams, a reconciliation results table with green "
                "and red status markers and a bottom tab strip"))
    return _fig(
        s,
        "Hình 16.6 · Sơ đồ cân bằng khối lượng GERA được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in: cửa sổ GERA có lưới nền với các nút Feed, Unit 1, Tank A, Blender, Tank B, Unit 2, Tank C, Header và Shipment nối bằng dòng xanh, xanh lá và đỏ; bảng Reconciliation results chồng giữa cho thấy giá trị dòng đã hiệu chỉnh cùng trạng thái xanh hoặc đỏ, còn dải tab dưới gồm Diagram, Material, Movement, Tank farm, Inventory và Report. Văn bản nhỏ trong ảnh in được thay bằng nhãn nút dễ đọc.",
        "Figure 16.6 · Simplified vector redrawing of the GERA mass balance flowsheet from the printed screenshot: a gridded GERA window shows nodes such as Feed, Unit 1, Tank A, Blender, Tank B, Unit 2, Tank C, Header and Shipment joined by blue, green and red streams, with a Reconciliation results table overlaid in the centre giving reconciled values and green or red status markers; the bottom tab strip reads Diagram, Material, Movement, Tank farm, Inventory and Report. Tiny screenshot text is replaced by legible node labels.",
        "Cửa sổ GERA có mạng lưới các nút và dòng chảy, bảng kết quả hiệu chỉnh với trạng thái xanh đỏ và thanh tab dưới cùng.",
        "GERA mass balance window with a network of nodes and streams, a reconciliation results table with green and red status markers and a bottom tab strip")


# ------------------------------------------------------------------ 16.7
@_reg
def fig_f167():
    """Figure 16.7 - Offsite data management tanks (p. 152)."""
    w, h = 680, 340
    o = [_defs()]
    o.append(_rect(14, 12, 652, 306, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "OFFSITE DATA MANAGEMENT - STORAGE TANK GROUP",
           "Grouped storage tanks with inventory, composition and "
           "movement callouts")

    for tx in (140, 200, 260, 320, 380):
        o.append(_tank(tx, 170))
    for tx in (170, 230, 290, 350):
        o.append(_tank(tx, 250))

    calls = [(40, 96, 150, 34, "Tank group A - inventory", 190, 113, 140, 140),
             (490, 96, 150, 34, "Composition", 490, 113, 380, 140),
             (40, 270, 150, 34, "Planned vs actual stocks", 190, 287, 170, 250),
             (490, 270, 150, 34, "Material movements", 490, 287, 350, 250)]
    for bx, by, bw, bh, lab, lx, ly, tx, ty in calls:
        o.append(_blk(bx, by, bw, bh, lab, size=6.8))
        o.append(_line(lx, ly, tx, ty, sw=0.8, color=GREY, dash="3 2"))

    o.append(_txt(340, 320, esc("Offsite data management"), 8.6,
                  color=INK, weight="600"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified offsite data management artwork with seven "
                "cylindrical storage tanks in two staggered rows and "
                "callouts for inventory, composition, planned versus actual "
                "stocks and material movements"))
    return _fig(
        s,
        "Hình 16.7 · Nhóm bồn chứa trong quản lý dữ liệu ngoại vi được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: bảy bồn hình trụ được xếp thành hai hàng so le, với các ô chú thích Tank group A - inventory, Composition, Planned vs actual stocks và Material movements nối tới nhóm bồn; các ô này tóm tắt các công cụ Line-up Editor, Movement Editor và Item-Commodity Editor được mô tả trong bài. Nhãn in Offsite data management được giữ bên dưới nhóm bồn.",
        "Figure 16.7 · Simplified vector redrawing of the grouped storage tanks in offsite data management from the printed artwork: seven cylindrical tanks are set in two staggered rows, with callouts for Tank group A - inventory, Composition, Planned vs actual stocks and Material movements linked to the group; the callouts summarise the Line-up Editor, Movement Editor and Item-Commodity Editor tools described in the article. The printed label Offsite data management is kept beneath the tanks.",
        "Nhóm bảy bồn chứa hình trụ với các ô chú thích về tồn kho, thành phần, tồn kho kế hoạch so với thực tế và dịch chuyển vật liệu.",
        "Seven cylindrical storage tanks with callouts for inventory, composition, planned versus actual stocks and material movements")


# ------------------------------------------------------------------ 16.8
@_reg
def fig_f168():
    """Figure 16.8 - ProcessMORe downtime report (p. 153)."""
    w, h = 680, 410
    o = [_defs()]
    o.append(_rect(14, 12, 652, 380, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PROCESSMORE - AUTOMATED MISSED OPPORTUNITY REPORTING",
           "Yearly KPI report window with a mechanical availability trend "
           "and a downtime breakdown table")
    _win(o, 36, 62, 608, 316, "Browser - Yearly KPI Report 2002")
    o.append(_txt(340, 112, esc("YEARLY KPI Report 2002"), 9.0,
                  color=INK, weight="600"))

    # mechanical availability chart
    o.append(_rect(64, 124, 552, 132, fill="#ffffff", sw=0.9, stroke=INK))
    o.append(_txt(340, 140, esc("Mechanical Availability"), 7.6,
                  color=RED, weight="600"))
    cx0, cy0, cw, ch = 112, 152, 484, 80
    for i in range(5):
        gy = cy0 + i * 20
        o.append(_line(cx0, gy, cx0 + cw, gy, sw=0.6, color="#d8d8d8"))
    for i in range(13):
        gx = cx0 + i * cw / 12.0
        o.append(_line(gx, cy0, gx, cy0 + ch, sw=0.5, color="#e2e2e2"))
    o.append(_txt(84, 196, esc("%"), 6.6, color=GREY))
    months = ("J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D")
    for i, m in enumerate(months):
        o.append(_txt(cx0 + (i + 0.5) * cw / 12.0, 248, esc(m), 5.8,
                      color=GREY))
    vals = (0.22, 0.30, 0.26, 0.38, 0.34, 0.46, 0.52, 0.44, 0.40,
            0.56, 0.62, 0.58)
    o.append(_poly([(cx0 + (i + 0.5) * cw / 12.0,
                     cy0 + ch - 6 - v * (ch - 16))
                    for i, v in enumerate(vals)],
                   fill="none", sw=1.6, color=RED))
    o.append(_line(cx0, cy0 + 24, cx0 + cw, cy0 + 24,
                   sw=1.0, color=GREY, dash="4 3"))

    # downtime breakdown table
    o.append(_rect(120, 268, 440, 88, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_rect(120, 268, 440, 16, fill="#2f6f9e", sw=0))
    o.append(_txt(340, 280, esc("Downtime Breakdown"), 7.2,
                  color="#ffffff", weight="600"))
    o.append(_txt(140, 295, esc("Category"), 5.8, anchor="start", color=GREY))
    o.append(_txt(540, 295, esc("Share"), 5.8, anchor="end", color=GREY))
    cats = (("Mechanical", 32), ("Electrical", 24), ("Instrument", 18),
            ("Process", 15), ("Other", 11))
    for i, (name, pct) in enumerate(cats):
        yy = 306 + i * 9
        o.append(_txt(140, yy, esc(name), 5.6, anchor="start", color=INK))
        o.append(_rect(230, yy - 5, 240, 6, fill="#eef3fb", sw=0.5,
                       stroke=GREY))
        o.append(_rect(230, yy - 5, 240 * pct / 32.0, 6,
                       fill=BLUE, sw=0))
        o.append(_txt(540, yy, esc("%d%%" % pct), 5.6,
                      anchor="end", color=INK))

    o.append(_txt(340, 386,
                  esc("Red: availability trace   |   grey dashed: target   |   blue bars: downtime categories"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified ProcessMORe report window headed Yearly KPI "
                "Report 2002 with a Mechanical Availability chart on a "
                "monthly grid, a red trace against a dashed target line and "
                "a Downtime Breakdown table with category summary bars"))
    return _fig(
        s,
        "Hình 16.8 · Báo cáo tự động về thời gian dừng máy và cơ hội bị bỏ lỡ ProcessMORe được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in: cửa sổ trình duyệt có tiêu đề YEARLY KPI Report 2002, biểu đồ Mechanical Availability với lưới theo tháng và đường xu hướng màu đỏ so với đường mục tiêu, cùng bảng Downtime Breakdown liệt kê Mechanical, Electrical, Instrument, Process và Other kèm thanh tóm tắt. Các giá trị phần trăm trong bảng là minh họa vì nhãn số trong ảnh in không đọc được rõ.",
        "Figure 16.8 · Simplified vector redrawing of the ProcessMORe automated missed-opportunity report from the printed screenshot: a browser window carries the heading YEARLY KPI Report 2002, a Mechanical Availability chart with a monthly grid and a red trace against a target line, and a Downtime Breakdown table listing Mechanical, Electrical, Instrument, Process and Other with summary bars. The table percentages are illustrative because the numeric labels in the printed screenshot are not legible.",
        "Cửa sổ báo cáo ProcessMORe có biểu đồ Mechanical Availability theo tháng và bảng Downtime Breakdown với các thanh tóm tắt.",
        "ProcessMORe report window with a monthly Mechanical Availability chart and a Downtime Breakdown table with summary bars")
