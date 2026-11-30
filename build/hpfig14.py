# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 14 (PDF pp. 106-127).

Six simplified vector redrawings of printed diagrams: the OMM/MAS offsite
product suite (p. 106), the Yokogawa EXA-OMS oil-movement and blending
architecture (p. 108), the Honeywell movement-planning flow (p. 109), the
Emerson olefins Real-Time Optimizer hierarchy (p. 111), the Yokogawa ethylene
utilities schematic (p. 115) and the Yokogawa VISA application architecture
(p. 123).  Each public function returns the standard 5-tuple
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
    o.append(_txt(340, 28, esc(en), 10.6, color=INK, weight="600"))
    o.append(_txt(340, 45, esc(sub), 7.2, color=GREY))


def _foot(o, h):
    o.append(_txt(340, h - 12,
                  esc("Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"),
                  6.8, color=GREY))


def _blk(x, y, w, h, label, hi=False, fill=None, size=7.6, dark=False):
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


def _panel(x, y, w, h, title, items, dark=True, size=7.4):
    """A module with a bold heading and a short bullet list."""
    fill = "#2f6f9e" if dark else "#eef3fb"
    col = "#ffffff" if dark else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.2, stroke=BLUE)]
    o.append(_txt(x + w / 2.0, y + 16, esc(title), 8.6, color=col,
                  weight="600"))
    o.append(_line(x + 10, y + 22, x + w - 10, y + 22, sw=0.7, color=col))
    yy = y + 34
    for it in items:
        o.append(_txt(x + 12, yy, esc("• " + it), size, anchor="start",
                      color=col))
        yy += size + 4.4
    return "".join(o)


def _turb(cx, cy, lab):
    """A simple turbine symbol: a circle with an outlet wedge."""
    return (_circle(cx, cy, 12, fill="#ffffff", sw=1.2, color=INK)
            + _txt(cx, cy + 2.8, esc(lab), 7.2, color=INK, weight="600")
            + _poly([(cx + 12, cy - 8), (cx + 22, cy), (cx + 12, cy + 8)],
                    fill="#dbeafe", sw=1.0, color=INK, close=True))


# ------------------------------------------------------------------ 14.1
@_reg
def fig_f141():
    """Figure 14.1 - OMM/MAS offsite product suite (p. 106)."""
    w, h = 680, 450
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eef4f8", sw=1.2, stroke="#b9c8d2"))
    _title(o, "OFFSITE PRODUCT SUITE - OMM / MAS",
           "Order data management, movement automation and the supporting offsite modules")

    tops = [(32, "Yield\naccounting"), (160, "Blend\nplanning"),
            (288, "Planning and\nscheduling"), (416, "LIMS"),
            (544, "Plant\nhistorian")]
    for x, lab in tops:
        o.append(_blk(x, 70, 108, 36, lab, size=7.2))
    o.append(_line(86, 116, 598, 116, sw=1.0, color=BLUE))
    for x, _ in tops:
        o.append(_arrow(x + 54, 116, x + 54, 107, sw=1.0, color=BLUE))

    # central blue stack
    o.append(_rect(268, 132, 144, 244, fill="#2f6f9e", sw=1.3, stroke=BLUE))
    o.append(_arrow(340, 132, 340, 117, sw=1.1, color=BLUE))
    o.append(_txt(340, 150, esc("OMM"), 8.4, color="#ffffff", weight="600"))
    o.append(_blk(278, 156, 124, 38, "Order data\nmanagement",
                  dark=True, fill="#5a9bc4", size=7.4))
    o.append(_arrow(340, 194, 340, 208, sw=1.1, color="#ffffff"))
    o.append(_blk(278, 210, 124, 38, "Movement\nautomation",
                  dark=True, fill="#5a9bc4", size=7.4))
    o.append(_txt(340, 262, esc("MAS"), 8.4, color="#ffffff", weight="600"))
    o.append(_arrow(340, 266, 340, 274, sw=1.1, color="#ffffff"))
    o.append(_blk(278, 276, 124, 38, "Pump and\nvalve control",
                  dark=True, fill="#5a9bc4", size=7.4))
    o.append(_txt(340, 340, esc("Movement management"), 7.4,
                  color="#ffffff", weight="600"))

    # left-hand blending chain
    o.append(_txt(110, 148, esc("BOSS"), 7.0, color=GREY, weight="600"))
    o.append(_blk(36, 154, 152, 40, "Blend optimization", hi=True, size=7.8))
    o.append(_txt(110, 214, esc("DBS"), 7.0, color=GREY, weight="600"))
    o.append(_blk(36, 220, 152, 40, "Inline blend control", hi=True, size=7.8))
    o.append(_blk(36, 300, 152, 34, "Analyzer", size=7.8))
    o.append(_txt(196, 321, esc("NMR"), 6.8, color=GREY, anchor="start"))
    o.append(_blk(36, 352, 152, 40, "Pump and valve control", size=7.4))
    o.append(_arrow(268, 174, 188, 174, sw=1.1, color=BLUE))
    o.append(_arrow(268, 240, 188, 240, sw=1.1, color=BLUE))
    o.append(_arrow(86, 300, 86, 260, sw=1.1, color=BLUE))
    o.append(_arrow(162, 260, 162, 352, sw=1.1, color=BLUE))
    o.append(_arrow(112, 220, 112, 194, sw=1.0, color=BLUE))

    # right-hand tank chain
    o.append(_txt(568, 148, esc("TIS"), 7.0, color=GREY, weight="600"))
    o.append(_blk(492, 154, 152, 40, "Tank gauging and\nmonitoring",
                  hi=True, size=7.4))
    o.append(_blk(492, 300, 152, 40, "Tank instrumentation", size=7.4))
    o.append(_arrow(412, 174, 492, 174, sw=1.1, color=BLUE))
    o.append(_arrow(568, 300, 568, 194, sw=1.1, color=BLUE))

    o.append(_txt(340, 404,
                  esc("Blue links: orders, movements and signals   ·   "
                      "white on blue: the OMM and MAS core stack"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified offsite product suite diagram for oil movement "
                "management with the OMM order data and MAS movement stack, "
                "five product-management boxes above and blending and tank "
                "gauging modules on either side"))
    return _fig(
        s,
        "Hình 14.1 · Bộ sản phẩm ngoại vi cho quản lý vận chuyển dầu được bản vẽ lại dạng vector và đã đơn giản hóa: hàng trên gồm Yield accounting, Blend planning, Planning and scheduling, LIMS và Plant historian; cột xanh giữa là chuỗi OMM Order data management, Movement automation và Pump and valve control mang nhãn MAS và Movement management; bên trái là BOSS Blend optimization, DBS Inline blend control, Analyzer (NMR) và Pump and valve control, bên phải là TIS Tank gauging and monitoring cùng Tank instrumentation. Nhãn được giữ theo bản in nhưng rút gọn để dễ đọc.",
        "Figure 14.1 · Simplified vector redrawing of the offsite product suite for oil movement management: the top row holds Yield accounting, Blend planning, Planning and scheduling, LIMS and Plant historian; the central blue stack runs from OMM Order data management through Movement automation to Pump and valve control, labelled MAS and Movement management; the left column carries BOSS Blend optimization, DBS Inline blend control, Analyzer (NMR) and Pump and valve control, while the right column carries TIS Tank gauging and monitoring with Tank instrumentation. Printed labels are retained but shortened for legibility.",
        "Sơ đồ bộ sản phẩm ngoại vi OMM và MAS gồm năm ô quản lý sản phẩm ở trên, chuỗi dữ liệu lệnh đến bơm van ở giữa và các mô-đun pha trộn, đo bồn ở hai bên.",
        "Offsite product suite diagram with five product-management boxes, a central OMM and MAS control stack, and blending and tank-gauging modules on both sides")


# ------------------------------------------------------------------ 14.2
@_reg
def fig_f142():
    """Figure 14.2 - Yokogawa EXA-OMS movement and blending (p. 108)."""
    w, h = 680, 440
    o = [_defs()]
    o.append(_rect(14, 12, 652, 396, fill="#eef4f8", sw=1.2, stroke="#b9c8d2"))
    _title(o, "YOKOGAWA EXA-OMS - OIL MOVEMENT AND BLENDING",
           "Path list generation, job supervisory control and four modular control packages")

    o.append(_blk(32, 66, 140, 58, "Exapath\nOil movement\npath list generation",
                  dark=True, fill="#5a9bc4", size=7.2))
    o.append(_arrow(102, 124, 102, 148, sw=1.1, color=BLUE))

    ext = [(246, "Movement and tank inventory data\nto integrated plant information system", "up"),
           (396, "Movement and blending orders\nfrom plant scheduling system", "down"),
           (548, "Tank quality data from\nlaboratory information system", "down")]
    for cx, lab, direction in ext:
        for i, ln in enumerate(lab.split("\n")):
            o.append(_txt(cx, 74 + i * 11, esc(ln), 6.8, color=INK))
        if direction == "up":
            o.append(_arrow(cx, 148, cx, 100, sw=1.1, color=BLUE))
        else:
            o.append(_arrow(cx, 100, cx, 148, sw=1.1, color=BLUE))

    o.append(_blk(32, 148, 616, 44, "Exaomc / OMS\nJob supervisory control",
                  dark=True, size=8.6))

    mods = [(36, "Exatrans\nOil transfer control", "MOVs and\nHOVs"),
            (196, "Exabpc\nBlend property control", "Online blending\nanalyzers"),
            (356, "Exablend\nInline blend control", "MOVs and\nCVs"),
            (516, "Exatim\nTank inventory management", "Tank gauging\nsystem")]
    for x, lab, io in mods:
        cx = x + 70
        o.append(_blk(x, 222, 140, 62, lab,
                      dark=True, fill="#5a9bc4", size=7.4))
        o.append(_arrow(cx, 192, cx, 222, sw=1.1, color=BLUE))
        o.append(_arrow(cx + 12, 222, cx + 12, 192, sw=1.0, color=GREY))
        for i, ln in enumerate(io.split("\n")):
            o.append(_txt(cx, 316 + i * 12, esc(ln), 7.0, color=INK))
        o.append(_arrow(cx, 306, cx, 284, sw=1.1, color=BLUE))

    o.append(_txt(340, 380,
                  esc("Blue: job and field I/O links   ·   grey: feedback to the supervisory controller"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Yokogawa EXA-OMS architecture with Exapath path "
                "list generation, Exaomc job supervisory control and the "
                "Exatrans, Exabpc, Exablend and Exatim modules with their "
                "plant information and field interfaces"))
    return _fig(
        s,
        "Hình 14.2 · Kiến trúc EXA-OMS của Yokogawa cho vận chuyển dầu và pha trộn được bản vẽ lại dạng vector: Exapath tạo danh sách đường vận chuyển dầu, Exaomc OMS giám sát công việc, còn bốn mô-đun Exatrans điều khiển chuyển dầu, Exabpc điều khiển tính chất pha trộn, Exablend pha trộn trực tuyến và Exatim quản lý tồn kho bồn; các liên kết ngoại vi gồm hệ thống thông tin nhà máy, lệnh từ lập lịch, chất lượng dầu từ phòng thí nghiệm, MOVs và HOVs, máy phân tích pha trộn trực tuyến, MOVs và CVs cùng hệ thống đo bồn. Nhãn mô-đun được giữ theo bản in.",
        "Figure 14.2 · Simplified vector redrawing of the Yokogawa EXA-OMS architecture for oil movements and blending: Exapath generates the oil movement path list, Exaomc OMS supervises jobs, and four modules handle oil transfer control (Exatrans), blend property control (Exabpc), inline blend control (Exablend) and tank inventory management (Exatim). External links cover the plant information system, scheduling orders, laboratory tank quality, MOVs and HOVs, online blending analyzers, MOVs and CVs, and the tank gauging system. Module labels follow the printed artwork.",
        "Sơ đồ bốn mô-đun điều khiển EXA-OMS dưới bộ giám sát công việc Exaomc, có Exapath ở trên và các tín hiệu trường ở dưới.",
        "EXA-OMS diagram with four control modules under Exaomc supervision, Exapath above and field interfaces below")


# ------------------------------------------------------------------ 14.3
@_reg
def fig_f143():
    """Figure 14.3 - Honeywell movement planning and control (p. 109)."""
    w, h = 680, 490
    o = [_defs()]
    o.append(_rect(14, 12, 652, 446, fill="#eaf5fa", sw=1.2, stroke="#9fc4d6"))
    _title(o, "HONEYWELL MOVEMENT PLANNING AND CONTROL FLOW",
           "ERP integration, blend planning and scheduling, control and movement tracking")

    o.append(_blk(36, 70, 140, 44, "Business Highway:\nERP integration", size=7.4))
    o.append(_blk(250, 70, 140, 44, "Plant planning", hi=True, size=7.8))
    o.append(_arrow(176, 92, 250, 92, sw=1.2, color=BLUE))
    o.append(_arrow(320, 114, 320, 154, sw=1.2, color=BLUE))

    o.append(_blk(250, 154, 140, 44, "Blend planning", hi=True, size=7.8))
    o.append(_blk(36, 154, 140, 52, "LIMS:\nQuality and\nproduct data", size=7.2))
    o.append(_arrow(176, 180, 250, 180, sw=1.2, color=BLUE))
    o.append(_line(106, 206, 106, 254, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(106, 254, 250, 254, sw=1.0, color=BLUE, dash="4 3"))

    o.append(_blk(250, 232, 140, 44, "Blend data analysis", size=7.6))
    o.append(_blk(250, 310, 140, 44, "Blend scheduling", hi=True, size=7.8))
    o.append(_arrow(320, 198, 320, 232, sw=1.2, color=BLUE))
    o.append(_arrow(390, 322, 390, 254, sw=1.0, color=GREY))
    o.append(_arrow(320, 254, 320, 310, sw=1.2, color=BLUE))

    o.append(_blk(250, 388, 140, 44, "Blend control and\noptimization", size=7.4))
    o.append(_arrow(320, 354, 320, 388, sw=1.2, color=BLUE))
    o.append(_line(250, 410, 222, 410, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(222, 410, 222, 254, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(222, 254, 250, 254, sw=1.0, color=GREY, dash="4 3"))

    o.append(_blk(470, 232, 160, 52, "Inventory and\nmovement tracking",
                  dark=True, fill="#3b7fae", size=7.8))
    o.append(_blk(470, 388, 160, 52, "Movement control\nand automation",
                  dark=True, fill="#3b7fae", size=7.8))
    o.append(_arrow(390, 316, 470, 258, sw=1.2, color=BLUE))
    o.append(_arrow(390, 410, 470, 414, sw=1.2, color=BLUE))
    o.append(_arrow(550, 388, 550, 284, sw=1.2, color=BLUE))

    o.append(_txt(340, 452,
                  esc("Solid blue: planning and control flow   ·   dashed: data and feedback links"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Honeywell oil movement planning flow from the "
                "Business Highway ERP integration through plant and blend "
                "planning, LIMS data analysis, blend scheduling and control "
                "to inventory tracking and movement automation"))
    return _fig(
        s,
        "Hình 14.3 · Lưu trình lập kế hoạch và điều khiển vận chuyển dầu của Honeywell được bản vẽ lại dạng vector và đã đơn giản hóa: Business Highway tích hợp ERP dẫn tới Plant planning rồi Blend planning; dữ liệu chất lượng và sản phẩm từ LIMS đi qua Blend data analysis tới Blend scheduling; Blend control and optimization nối với Inventory and movement tracking và Movement control and automation. Đường nét đứt biểu thị luồng dữ liệu và phản hồi giữa các khối, nhãn được giữ theo bản in.",
        "Figure 14.3 · Simplified vector redrawing of the Honeywell oil movement planning and control flow: Business Highway ERP integration leads to Plant planning and then Blend planning; LIMS quality and product data feed Blend data analysis and Blend scheduling; Blend control and optimization connects to Inventory and movement tracking and to Movement control and automation. Dashed lines show data and feedback paths, and the printed box labels are retained.",
        "Lưu trình từ tích hợp ERP qua lập kế hoạch pha trộn, lập lịch, điều khiển đến theo dõi tồn kho và tự động hóa vận chuyển.",
        "Flow from ERP integration through blend planning, scheduling and control to inventory tracking and movement automation")


# ------------------------------------------------------------------ 14.4
@_reg
def fig_f144():
    """Figure 14.4 - Emerson olefins control hierarchy (p. 111)."""
    w, h = 680, 440
    o = [_defs()]
    o.append(_rect(14, 12, 652, 396, fill="#eaf5fa", sw=1.2, stroke="#9fc4d6"))
    _title(o, "EMERSON OLEFINS - REAL-TIME OPTIMIZER HIERARCHY",
           "MINLP optimisation above RTE and the DeltaV OPC interface to three APC packages")

    o.append(_panel(210, 66, 260, 76, "Real-Time Optimizer",
                    ["MINLP", "Rigorous models", "Data validation"], size=7.8))
    o.append(_arrow(340, 142, 340, 154, sw=1.2, color=BLUE))
    o.append(_ellipse(340, 172, 42, 18, fill="#dbeafe", sw=1.2, color=BLUE))
    o.append(_txt(340, 175, esc("RTE"), 8.4, color=INK, weight="600"))
    o.append(_arrow(340, 190, 340, 222, sw=1.2, color=BLUE))

    o.append(_rect(36, 222, 608, 172, fill="#ffffff", sw=1.2, stroke=INK))
    o.append(_txt(50, 236, esc("DeltaV"), 7.4, color=BLUE, anchor="start",
                  weight="600"))
    o.append(_blk(210, 240, 260, 38, "OPC interface", dark=True, size=8.6))

    apcs = [(52, "Heater APC", ["Severity", "Compression", "Constraints"]),
            (256, "Compressor APC", ["Suction pressure", "Constraints"]),
            (460, "Column APC", ["Separation", "Quality", "Constraints"])]
    for x, title, items in apcs:
        o.append(_panel(x, 306, 168, 78, title, items, size=7.4))
        cx = x + 84
        o.append(_arrow(cx, 278, cx, 306, sw=1.1, color=BLUE))
        o.append(_arrow(cx + 12, 306, cx + 12, 278, sw=1.0, color=GREY))

    o.append(_txt(340, 400,
                  esc("Blue: setpoints downward   ·   grey: measurements and constraint status upward"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Emerson olefins control hierarchy with the "
                "Real-Time Optimizer using MINLP and rigorous models, RTE, "
                "the DeltaV OPC interface and Heater, Compressor and Column "
                "advanced process controllers"))
    return _fig(
        s,
        "Hình 14.4 · Hệ thống điều khiển olefin của Emerson được bản vẽ lại dạng vector và đã đơn giản hóa: Real-Time Optimizer dùng MINLP, mô hình nghiêm ngặt và kiểm chứng dữ liệu, nối qua RTE tới giao diện OPC bên trong DeltaV; ba gói điều khiển tiên tiến gồm Heater APC với độ nghiêm trọng, nén và ràng buộc, Compressor APC với áp suất hút và ràng buộc, cùng Column APC với độ tách, chất lượng và ràng buộc. Mũi tên xanh truyền điểm đặt, mũi tên xám truyền đo lường và trạng thái ràng buộc.",
        "Figure 14.4 · Simplified vector redrawing of the Emerson olefins control hierarchy: the Real-Time Optimizer uses MINLP, rigorous models and data validation, then passes through RTE to the OPC interface inside DeltaV. Three advanced-control packages sit below: Heater APC with severity, compression and constraints, Compressor APC with suction pressure and constraints, and Column APC with separation, quality and constraints. Blue arrows carry setpoints down and grey arrows return measurements and constraint status.",
        "Sơ đồ phân cấp điều khiển olefin với Real-Time Optimizer, RTE, giao diện OPC trong DeltaV và ba bộ APC.",
        "Olefins control hierarchy with a Real-Time Optimizer, RTE, a DeltaV OPC interface and three APC packages")


# ------------------------------------------------------------------ 14.5
@_reg
def fig_f145():
    """Figure 14.5 - Yokogawa ethylene utilities schematic (p. 115)."""
    w, h = 680, 460
    o = [_defs()]
    o.append(_rect(14, 12, 652, 416, fill="#eaf5fa", sw=1.2, stroke="#9fc4d6"))
    _title(o, "YOKOGAWA ETHYLENE - UTILITIES SCHEMATIC",
           "Fuel and boiler house feeding steam headers, turbines, process users and water treatment")

    # fuel, boiler and the DS / SPH steam header
    o.append(_txt(30, 96, esc("Fuel"), 7.4, color=INK, anchor="start",
                  weight="600"))
    o.append(_arrow(30, 104, 70, 104, sw=1.4, color=INK))
    o.append(_blk(72, 86, 104, 38, "Boiler house", size=8.0))
    o.append(_poly([(206, 92), (220, 105), (206, 118), (192, 105)],
                   fill="#ffffff", sw=1.2, color=INK, close=True))
    o.append(_txt(206, 88, esc("DS"), 7.0, color=INK))
    o.append(_arrow(176, 105, 192, 105, sw=1.3, color=INK))
    o.append(_arrow(220, 105, 252, 105, sw=1.3, color=INK))
    o.append(_arrow(252, 105, 252, 72, sw=1.3, color=INK))
    o.append(_line(252, 70, 630, 70, sw=1.4, color=BLUE))
    o.append(_txt(256, 62, esc("SPH"), 7.2, color=BLUE, anchor="start",
                  weight="600"))

    # SPH users: turbine T1 and two process blocks
    o.append(_arrow(320, 70, 320, 103, sw=1.2, color=BLUE))
    o.append(_turb(320, 116, "T1"))
    o.append(_arrow(470, 70, 470, 120, sw=1.2, color=BLUE))
    o.append(_arrow(586, 70, 586, 120, sw=1.2, color=BLUE))
    o.append(_blk(430, 120, 80, 34, "Process", size=7.4))
    o.append(_blk(546, 120, 80, 34, "Process", size=7.4))

    # MPS header and its process user
    o.append(_line(124, 124, 124, 196, sw=1.2, color=BLUE))
    o.append(_arrow(124, 196, 252, 196, sw=1.2, color=BLUE))
    o.append(_arrow(320, 128, 320, 196, sw=1.2, color=BLUE))
    o.append(_line(252, 196, 630, 196, sw=1.4, color=BLUE))
    o.append(_txt(256, 188, esc("MPS"), 7.2, color=BLUE, anchor="start",
                  weight="600"))
    o.append(_arrow(386, 196, 386, 232, sw=1.2, color=BLUE))
    o.append(_blk(346, 232, 80, 34, "Process", size=7.4))

    # LD valve, turbine T2 and its air feed
    o.append(_arrow(452, 196, 452, 204, sw=1.2, color=BLUE))
    o.append(_poly([(452, 204), (460, 214), (452, 224), (444, 214)],
                   fill="#ffffff", sw=1.1, color=INK, close=True))
    o.append(_txt(466, 218, esc("LD"), 7.0, color=INK, anchor="start"))
    o.append(_arrow(452, 224, 452, 237, sw=1.2, color=BLUE))
    o.append(_turb(452, 250, "T2"))
    o.append(_txt(604, 242, esc("Air"), 7.2, color=INK, anchor="start"))
    o.append(_arrow(630, 250, 478, 250, sw=1.2, color=INK))

    # LPS header, water treatment and the lower user
    o.append(_arrow(452, 262, 452, 300, sw=1.2, color=BLUE))
    o.append(_line(252, 300, 630, 300, sw=1.4, color=BLUE))
    o.append(_txt(256, 292, esc("LPS"), 7.2, color=BLUE, anchor="start",
                  weight="600"))
    o.append(_arrow(378, 300, 378, 352, sw=1.2, color=BLUE))
    o.append(_arrow(540, 300, 540, 352, sw=1.2, color=BLUE))
    o.append(_blk(320, 352, 116, 38, "Water\ntreatment", size=7.6))
    o.append(_blk(500, 352, 80, 38, "Process", size=7.4))
    o.append(_arrow(436, 371, 500, 371, sw=1.2, color=BLUE))

    # gas turbines, waste-heat boilers and the stack
    o.append(_txt(30, 210, esc("Air"), 7.2, color=INK, anchor="start"))
    o.append(_arrow(30, 220, 83, 220, sw=1.3, color=INK))
    o.append(_circle(96, 220, 13, fill="#ffffff", sw=1.2, color=INK))
    o.append(_txt(96, 223, esc("GT1"), 7.0, color=INK, weight="600"))
    o.append(_arrow(30, 300, 83, 300, sw=1.3, color=INK))
    o.append(_circle(96, 300, 13, fill="#ffffff", sw=1.2, color=INK))
    o.append(_txt(96, 303, esc("GT2"), 7.0, color=INK, weight="600"))
    o.append(_arrow(109, 220, 142, 220, sw=1.2, color=INK))
    o.append(_arrow(109, 300, 142, 300, sw=1.2, color=INK))
    o.append(_ellipse(170, 220, 28, 12, fill="#ffffff", sw=1.2, color=INK))
    o.append(_txt(170, 223, esc("WHP"), 7.0, color=INK, weight="600"))
    o.append(_ellipse(170, 300, 28, 12, fill="#ffffff", sw=1.2, color=INK))
    o.append(_txt(170, 303, esc("WHP"), 7.0, color=INK, weight="600"))
    o.append(_line(198, 300, 224, 300, sw=1.2, color=INK))
    o.append(_arrow(224, 300, 224, 220, sw=1.2, color=INK))
    o.append(_arrow(224, 220, 224, 150, sw=1.2, color=INK))
    o.append(_txt(224, 142, esc("Stack"), 7.2, color=INK, weight="600"))

    # electrical import and export
    o.append(_line(96, 313, 96, 396, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(30, 388, esc("Export elec."), 7.0, color=GREY,
                  anchor="start"))
    o.append(_arrow(30, 396, 150, 396, sw=1.1, color=GREY, dash="4 3"))
    o.append(_txt(30, 406, esc("Import elec."), 7.0, color=GREY,
                  anchor="start"))
    o.append(_arrow(150, 416, 30, 416, sw=1.1, color=GREY, dash="4 3"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Yokogawa ethylene utilities schematic showing "
                "fuel to the boiler house, DS and SPH, MPS and LPS steam "
                "headers, T1 and T2 turbines, GT1 and GT2 gas turbines with "
                "WHP and stack, several process users, water treatment and "
                "electricity import and export"))
    return _fig(
        s,
        "Hình 14.5 · Sơ đồ tiện ích ethylene của Yokogawa được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Fuel cấp cho Boiler house, qua DS lên đường hơi SPH tới T1 và hai khối Process; các đường hơi MPS và LPS cấp cho Process khác, có van LD trước T2 và Air từ bên phải; GT1 và GT2 có WHP riêng dẫn lên Stack; Water treatment nối với Process cuối cùng, còn Export elec. và Import elec. nằm ở góc dưới bên trái. Đây là sơ đồ tiện ích, không phải thứ bậc điều khiển bốn cấp trong văn bản.",
        "Figure 14.5 · Simplified vector redrawing of the Yokogawa ethylene utilities schematic from the printed artwork: Fuel feeds the Boiler house and then DS into the SPH header serving T1 and two Process blocks; MPS and LPS headers feed further Process blocks, with an LD valve ahead of T2 and Air entering from the right; GT1 and GT2 each have a WHP leading to the Stack; Water treatment connects to the final Process block, and Export elec. and Import elec. appear at the lower left. This follows the utilities drawing rather than the four-level control hierarchy in the prose.",
        "Sơ đồ tiện ích ethylene gồm lò hơi, các đường hơi SPH, MPS và LPS, tua-bin T1, T2, GT1, GT2, WHP, Stack, Water treatment và đường điện xuất nhập.",
        "Ethylene utilities schematic with boiler house, SPH, MPS and LPS steam headers, T1, T2, GT1 and GT2 turbines, WHP, stack, water treatment and electricity import and export")


# ------------------------------------------------------------------ 14.6
@_reg
def fig_f146():
    """Figure 14.6 - Yokogawa VISA application architecture (p. 123)."""
    w, h = 680, 450
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eef4f8", sw=1.2, stroke="#b9c8d2"))
    _title(o, "YOKOGAWA VISA - VALUE-ADDED INFORMATION SOURCED APPLICATIONS",
           "A mosaic of information applications above the process control system")

    o.append(_blk(150, 200, 380, 30,
                  "Value-added information sourced applications",
                  hi=True, size=8.2))

    tops = [(40, "Finance"), (152, "Data\nreconciliation"),
            (264, "Mass\nbalancing"), (376, "Production\naccounting"),
            (488, "Maintenance\nmanagement")]
    for x, lab in tops:
        o.append(_blk(x, 112, 106, 52, lab, size=7.4))
        o.append(_line(x + 53, 164, x + 53, 200, sw=0.9, color=GREY))
    o.append(_txt(72, 104, esc("POP / SOP"), 6.4, color=GREY))
    o.append(_txt(500, 104, esc("EDMS"), 6.4, color=GREY))
    o.append(_txt(544, 104, esc("W'house mgt"), 6.4, color=GREY,
                  anchor="start"))

    o.append(_blk(36, 200, 108, 52, "Performance\nmonitoring", size=7.2))
    o.append(_blk(542, 200, 102, 52, "Environment\nmonitoring", size=7.2))
    o.append(_line(144, 226, 150, 226, sw=0.9, color=GREY))
    o.append(_line(530, 226, 542, 226, sw=0.9, color=GREY))

    bottom = [(40, 148, "Laboratory\nmanagement"),
              (196, 200, "Plant information\nmanagement system"),
              (404, 148, "Operations activity\nmanagement")]
    for x, bw, lab in bottom:
        o.append(_blk(x, 262, bw, 56, lab, size=7.4))
        o.append(_line(x + bw / 2.0, 230, x + bw / 2.0, 262,
                       sw=0.9, color=GREY))
    o.append(_blk(252, 326, 88, 28, "PCS interface", size=7.0))
    o.append(_blk(252, 356, 88, 30, "OLE for\nprocess control", size=6.8))
    o.append(_blk(252, 388, 88, 30, "PCS", hi=True, size=8.0))
    o.append(_line(296, 318, 296, 326, sw=0.9, color=GREY))

    o.append(_txt(340, 420,
                  esc("Small tabs: POP / SOP, EDMS and W'house mgt from the printed artwork"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Yokogawa VISA architecture with a central band "
                "of value-added information sourced applications, Finance, "
                "Data reconciliation, Mass balancing, Production accounting, "
                "Maintenance management, monitoring applications, laboratory "
                "and plant information management, and the PCS interface and "
                "OLE for process control above PCS"))
    return _fig(
        s,
        "Hình 14.6 · Kiến trúc VISA của Yokogawa được bản vẽ lại dạng vector và đã đơn giản hóa: dải giữa Value-added information sourced applications nối các ô Finance, Data reconciliation, Mass balancing, Production accounting và Maintenance management ở trên, Performance monitoring và Environment monitoring ở hai bên, cùng Laboratory management, Plant information management system và Operations activity management ở dưới; chuỗi PCS interface, OLE for process control và PCS dẫn xuống hệ điều khiển. Các nhãn nhỏ POP / SOP, EDMS và W'house mgt được giữ theo ảnh in.",
        "Figure 14.6 · Simplified vector redrawing of the Yokogawa VISA architecture: the central band of Value-added information sourced applications links Finance, Data reconciliation, Mass balancing, Production accounting and Maintenance management above, Performance monitoring and Environment monitoring at the sides, and Laboratory management, Plant information management system and Operations activity management below, with PCS interface, OLE for process control and PCS leading down to the control system. The small POP / SOP, EDMS and W'house mgt tags follow the printed artwork.",
        "Sơ đồ kiến trúc VISA gồm dải ứng dụng thông tin giá trị gia tăng ở giữa, các ô tài chính, cân bằng, kế toán, bảo trì, giám sát, quản lý phòng thí nghiệm và PIMS, dẫn xuống PCS.",
        "VISA architecture with a central value-added applications band, finance, balancing, accounting, maintenance, monitoring and PIMS modules leading down to PCS")
