# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 11 (PDF pp. 94-99).

Three simplified vector redrawings: the printed laboratory-information photo
(p. 94), the LPG plant process/control diagram (p. 97) and the lube oil plant
control/information diagram (p. 99).  Each public function returns the
standard 5-tuple ``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, FILL, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _f, _fig, _line, _path, _poly, _rect, _txt, svg)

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
    o.append(_txt(340, 20, esc(en), 11.0, color=INK, weight="600"))
    o.append(_txt(340, 36, esc(sub), 7.4, color=GREY))


def _blk(x, y, w, h, label, hi=False, fill=None, size=7.8):
    """A small labelled block; `label` may contain a newline."""
    fill = fill or ("#dbeafe" if hi else "#eef3fb")
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.2, stroke=stroke)]
    lines = label.split("\n")
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _tag(cx, cy, s, color=BLUE, r=8.5, size=7.4):
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.2, color=color)
            + _txt(cx, cy + size * 0.36, esc(s), size, color=color,
                   weight="600"))


def _sig(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.2, color=BLUE, dash="5 3")


def _column(x, y, w, h, label, size=7.8, r=11, fill="#fdfcf9"):
    """Rounded vessel/column with an optional two-line label."""
    o = [_path(
        "M%s,%s L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s "
        "L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s Z"
        % (_f(x + r), _f(y), _f(x + w - r), _f(y),
           _f(r), _f(r), _f(x + w), _f(y + r),
           _f(x + w), _f(y + h - r),
           _f(r), _f(r), _f(x + w - r), _f(y + h),
           _f(x + r), _f(y + h),
           _f(r), _f(r), _f(x), _f(y + h - r),
           _f(x), _f(y + r),
           _f(r), _f(r), _f(x + r), _f(y)),
        fill=fill, sw=1.2, color=INK)]
    lines = [ln for ln in label.split("\n") if ln]
    if lines:
        cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.6) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(x + w / 2.0, cy + i * (size + 1.6), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _valve(cx, cy, color=INK):
    return (_poly([(cx - 8, cy - 5), (cx - 8, cy + 5), (cx, cy)],
                  fill="#b8bfc6", sw=1.0, color=color, close=True)
            + _poly([(cx + 8, cy - 5), (cx + 8, cy + 5), (cx, cy)],
                    fill="#b8bfc6", sw=1.0, color=color, close=True))


def _exch(cx, cy, color=INK):
    return (_circle(cx, cy, 9, fill="#ffffff", sw=1.1, color=color)
            + _line(cx - 6, cy - 6, cx + 6, cy + 6, sw=0.9, color=color)
            + _line(cx - 6, cy + 6, cx + 6, cy - 6, sw=0.9, color=color))


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 11.1
@_reg
def fig_f111():
    """Figure 11.1 - laboratory data entry, analyzer and results path."""
    w, h = 680, 430
    o = [_defs()]
    _title(o, "LABORATORY DATA ENTRY AND MANAGEMENT",
           "Sample workflow and analyzer data path - simplified schematic")

    for yy, lab, ty in ((104, "Sample plans", 132),
                        (174, "Sample work queue", 175),
                        (244, "Collect / receipt", 218)):
        o.append(_blk(26, yy, 140, 50, lab))
        o.append(_arrow(166, yy + 25, 218, ty, sw=1.4, color=BLUE))

    o.append(_rect(218, 100, 232, 150, fill="#fdfcf9", sw=1.4, stroke=BLUE))
    o.append(_txt(334, 120, esc("Analyzer / results capture"), 8.6,
                  color=INK, weight="600"))
    o.append(_poly([(258, 148), (258, 176), (246, 204), (292, 204),
                    (280, 176), (280, 148)],
                   fill="#eef3fb", sw=1.1, color=INK, close=True))
    o.append(_line(252, 148, 286, 148, sw=1.1))
    o.append(_circle(269, 190, 4, fill="#dbeafe", sw=0.8, color=BLUE))
    o.append(_txt(334, 164, esc("Sample in"), 7.8, color=GREY))
    o.append(_txt(334, 196, esc("Results out"), 7.8, color=GREY))
    o.append(_tag(334, 231, "AI"))

    o.append(_arrow(334, 250, 334, 280, sw=1.4, color=BLUE))
    o.append(_blk(218, 280, 232, 50, "Laboratory data entry"))
    o.append(_arrow(334, 330, 334, 348, sw=1.4, color=BLUE))
    o.append(_blk(218, 348, 232, 44, "Results viewing"))

    o.append(_arrow(450, 138, 494, 126, sw=1.5, color=BLUE))
    o.append(_blk(494, 100, 162, 52, "Validate results"))
    o.append(_arrow(575, 152, 575, 172, sw=1.4, color=BLUE))
    o.append(_blk(494, 172, 162, 52, "Product release"))
    o.append(_arrow(575, 224, 575, 244, sw=1.4, color=BLUE))
    o.append(_blk(494, 244, 162, 52, "Real-time historian"))
    o.append(_arrow(575, 296, 575, 316, sw=1.4, color=BLUE))
    o.append(_blk(494, 316, 162, 52, "DCS"))

    o.append(_line(494, 270, 470, 270, sw=1.2, color=BLUE, dash="5 3"))
    o.append(_line(470, 270, 470, 305, sw=1.2, color=BLUE, dash="5 3"))
    o.append(_arrow(470, 305, 450, 305, sw=1.2, color=BLUE, dash="5 3"))
    o.append(_txt(26, 414, esc("Dashed blue: results feedback to data entry"),
                  7.0, color=BLUE, anchor="start"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified laboratory data-entry schematic: sample plans, work "
                "queue, analyzer results capture, data entry, validation, "
                "product release, historian and DCS"))
    return _fig(
        s,
        "Hình 11.1 · Sơ đồ đơn giản hóa về nhập và quản lý dữ liệu phòng thí nghiệm: kế hoạch mẫu và hàng đợi công việc đưa mẫu vào máy phân tích để ghi nhận kết quả; kết quả được nhập, xác nhận, phát hành sản phẩm rồi đưa trực tiếp đến lịch sử dữ liệu thời gian thực và DCS, với đường phản hồi trở lại dữ liệu nhập. Đây là bản vẽ lại dạng vector, đã đơn giản hóa, của ảnh thiết bị phòng thí nghiệm trên trang 94.",
        "Figure 11.1 · Simplified schematic of laboratory data entry and management: sample plans and the work queue feed samples to the analyzer for results capture; results are entered, validated, released and delivered directly to the real-time historian and DCS, with feedback back to data entry. This is a simplified vector redrawing of the laboratory-equipment photo on p. 94.",
        "Sơ đồ dòng mẫu từ kế hoạch và hàng đợi qua máy phân tích đến nhập liệu, xác nhận, phát hành, lịch sử dữ liệu và DCS.",
        "Sample flow from plans and work queue through the analyzer to data entry, validation, release, historian and DCS")


# ------------------------------------------------------------------ 11.2
@_reg
def fig_f112():
    """Figure 11.2 - LPG plant GMAXC process and control diagram."""
    w, h = 680, 520
    o = [_defs()]
    _title(o, "LPG PLANT - GMAXC CONTROL (SIMPLIFIED)",
           "Expander train, reflux drum, DC2, DC4 and product storage")

    o.append(_arrow(18, 124, 70, 124, sw=1.5))
    o.append(_txt(44, 116, esc("Inlet gas"), 7.8, color=INK, weight="600"))

    o.append(_column(70, 96, 70, 96, "Expander\nsep.", size=7.6))
    o.append(_arrow(140, 124, 143, 124, sw=1.4, color=BLUE))
    o.append(_circle(158, 124, 15, fill="#eef3fb", sw=1.2, color=INK))
    o.append(_txt(158, 127, esc("EC"), 7.2, color=INK, weight="600"))
    o.append(_txt(158, 102, esc("Expander comp."), 7.0, color=GREY))
    o.append(_arrow(173, 124, 178, 124, sw=1.4, color=BLUE))

    o.append(_column(178, 96, 66, 96, "Cold sep.", size=7.6))
    o.append(_line(211, 96, 211, 70, sw=1.4))
    o.append(_line(211, 70, 330, 70, sw=1.4))
    o.append(_arrow(330, 70, 330, 104, sw=1.4))
    o.append(_tag(211, 70, "AI"))
    o.append(_txt(160, 62, esc("To / from regen. gas heater"), 7.0,
                  color=GREY, anchor="start"))

    o.append(_column(284, 104, 92, 56, "Reflux\ndrum", size=7.6, r=12))
    o.append(_line(376, 132, 432, 132, sw=1.5))
    o.append(_valve(404, 132))
    o.append(_tag(402, 108, "FIC"))

    o.append(_column(432, 80, 46, 190, "DC2", size=8.2))
    o.append(_column(552, 80, 46, 190, "DC4", size=8.2))
    o.append(_line(455, 80, 455, 56, sw=1.4))
    o.append(_line(455, 56, 330, 56, sw=1.4))
    o.append(_tag(455, 56, "PC"))
    o.append(_line(478, 252, 552, 252, sw=1.5))
    o.append(_valve(515, 252))
    o.append(_txt(515, 244, esc("DC2 bottoms"), 7.0, color=GREY))

    o.append(_line(575, 80, 575, 56, sw=1.5))
    o.append(_arrow(575, 56, 656, 56, sw=1.5))
    o.append(_txt(615, 48, esc("LPG product"), 7.6, color=INK, weight="600"))
    o.append(_tag(600, 56, "AI"))
    o.append(_line(575, 270, 575, 302, sw=1.5))
    o.append(_line(575, 302, 470, 302, sw=1.5))
    o.append(_arrow(470, 302, 445, 302, sw=1.5))
    o.append(_txt(520, 294, esc("Gasoline product"), 7.2, color=GREY))

    o.append(_blk(40, 330, 132, 44, "Fuel gas heater"))
    o.append(_line(172, 352, 330, 352, sw=1.4, color=GREY))
    o.append(_line(330, 352, 330, 374, sw=1.4, color=GREY))
    o.append(_txt(40, 392, esc("To heater fuel gas"), 7.0, color=GREY,
                  anchor="start"))
    o.append(_blk(300, 330, 100, 44, "LPG storage"))
    o.append(_blk(440, 330, 120, 44, "Gasoline storage"))
    o.append(_exch(470, 302))
    o.append(_txt(470, 324, esc("HE"), 7.0, color=GREY))
    o.append(_line(656, 352, 560, 352, sw=1.2, color=GREEN))
    o.append(_arrow(560, 352, 560, 374, sw=1.2, color=GREEN))
    o.append(_txt(610, 344, esc("Hot oil"), 7.2, color=GREEN))
    o.append(_txt(600, 390, esc("Hot oil return to heater"), 7.0,
                  color=GREEN, anchor="end"))

    o.append(_blk(26, 412, 214, 64, "GMAXC multivariable\npredictive controller",
                  hi=True, size=8.0))
    o.append(_blk(260, 412, 180, 64, "Feed-forward\nC4% and C5+%", size=7.8))
    o.append(_sig(130, 412, 158, 145))
    o.append(_sig(240, 430, 404, 146))
    o.append(_sig(440, 430, 515, 258))
    o.append(_txt(474, 492, esc("Dashed blue: GMAXC control and feed-forward signals"),
                  7.0, color=BLUE, anchor="start"))
    o.append(_txt(40, 492, esc("Feed and residue gases"), 7.0, color=GREY,
                  anchor="start"))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified LPG plant process and control diagram with expander "
                "separator, cold separator, reflux drum, DC2 and DC4 columns, "
                "product storage and a GMAXC multivariable controller"))
    return _fig(
        s,
        "Hình 11.2 · Sơ đồ quy trình và điều khiển nhà máy LPG được đơn giản hóa: khí đầu vào qua expander và bình tách lạnh, bình chứa hồi lưu, các tháp DC2 và DC4, sản phẩm LPG và xăng cùng các dầu nóng và khí nhiên liệu; IntellOpt dùng bộ điều khiển dự báo đa biến GMAXC, với biến đưa trước là C4% và C5+%. Đây là bản vẽ lại dạng vector, đã đơn giản hóa; nhãn thiết bị và ký hiệu thiết bị đo được rút gọn.",
        "Figure 11.2 · Simplified LPG plant process and control diagram: inlet gas through the expander and cold separator, reflux drum, DC2 and DC4 columns, LPG and gasoline products, hot oil and fuel gas; IntellOpt uses the GMAXC multivariable predictive controller, with C4% and C5+% as feed-forward variables. This is a simplified vector redrawing; equipment and instrument labels are shortened.",
        "Sơ đồ nhà máy LPG với expander, bình tách lạnh, bình hồi lưu, tháp DC2 và DC4, sản phẩm LPG và xăng, cùng bộ điều khiển GMAXC.",
        "LPG plant diagram with expander, cold separator, reflux drum, DC2 and DC4 columns, LPG and gasoline products and a GMAXC controller")


# ------------------------------------------------------------------ 11.3
@_reg
def fig_f113():
    """Figure 11.3 - lube oil plant integrated control and information map."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "LUBE OIL PLANT - INTEGRATED CONTROL AND INFORMATION (SIMPLIFIED)",
           "Field devices, control network and information network")

    for x, y, ww, lab in (
            (24, 68, 112, "Yield accounting\nsystem"),
            (148, 68, 100, "Production\nplanning"),
            (260, 68, 84, "Database"),
            (356, 68, 150, "Process information\nsystem"),
            (518, 68, 138, "Oil movements\nsystem")):
        o.append(_blk(x, y, ww, 44, lab, size=7.4))

    o.append(_line(24, 134, 656, 134, sw=1.4, color=BLUE))
    o.append(_txt(340, 130, esc("Information network"), 7.2, color=BLUE))
    for cx in (80, 198, 302, 431, 587):
        o.append(_arrow(cx, 134, cx, 150, sw=1.1, color=BLUE))

    for x, ww, lab in ((24, 130, "Advanced control\nmodule"),
                       (166, 130, "Operator console"),
                       (308, 150, "Process data\nLab data\nTank data"),
                       (470, 186, "Tank gauging\nsystem")):
        o.append(_blk(x, 150, ww, 56, lab, size=7.4))

    o.append(_line(24, 224, 656, 224, sw=1.4, color=BLUE))
    o.append(_txt(340, 220, esc("Control network"), 7.2, color=BLUE))
    for cx in (72, 172, 284, 404, 512, 614):
        o.append(_arrow(cx, 224, cx, 240, sw=1.1, color=BLUE))

    for x, ww, lab in ((24, 96, "DCS PID\ncontrol"),
                       (132, 80, "PLC"),
                       (224, 120, "Special control\nmodule"),
                       (356, 96, "Vibration\nmodule"),
                       (464, 96, "Filter wash\nESD"),
                       (572, 84, "Anti-surge")):
        o.append(_blk(x, 240, ww, 52, lab, size=7.2))

    for x, ww, lab in ((24, 110, "Process units"),
                       (146, 110, "Compressors"),
                       (268, 100, "Tank farm"),
                       (380, 90, "Lab system"),
                       (482, 174, "Analyses / Specifications")):
        o.append(_blk(x, 320, ww, 42, lab, size=7.2, fill="#fdfcf9"))

    for cx in (72, 201, 318, 425, 569):
        o.append(_arrow(cx, 292, cx, 320, sw=1.2, color=GREY))
    o.append(_txt(72, 378, esc("Lubes production"), 7.0, color=GREY,
                  anchor="start"))
    o.append(_txt(201, 378, esc("L, T"), 7.0, color=GREY, anchor="start"))
    o.append(_txt(340, 404,
                  esc("Solid: control and data paths   Dashed blue: network links"),
                  7.0, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified lube oil plant control and information hierarchy "
                "with information network, control network, operator console, "
                "DCS, PLC, special control modules, lab and tank systems"))
    return _fig(
        s,
        "Hình 11.3 · Sơ đồ điều khiển và thông tin tích hợp của nhà máy dầu bôi trơn được đơn giản hóa: mạng thông tin nối kế toán năng suất, lập kế hoạch sản xuất, cơ sở dữ liệu, hệ thống thông tin quy trình và quản lý vận động dầu; mạng điều khiển nối bảng điều khiển người vận hành với DCS, PLC, mô-đun điều khiển đặc biệt, mô-đun rung, khóa liên động lọc và chống dao động máy nén, xuống các đơn vị quy trình, máy nén, kho chứa và hệ thống phòng thí nghiệm. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 11.3 · Simplified integrated control and information map of a lube oil plant: the information network links yield accounting, production planning, the database, the process information system and oil movements; the control network links the operator console to DCS, PLC, special control and vibration modules, filter-wash interlocks and anti-surge control, down to process units, compressors, tank farm and laboratory system. This is a simplified vector redrawing.",
        "Sơ đồ nhà máy dầu bôi trơn với mạng thông tin, mạng điều khiển, bảng điều khiển, DCS, PLC, mô-đun đặc biệt, kho chứa và phòng thí nghiệm.",
        "Lube oil plant map with information and control networks, operator console, DCS, PLC, special modules, tank farm and laboratory system")
