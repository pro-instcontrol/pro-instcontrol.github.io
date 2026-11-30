# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 3 (PDF pp. 21-30).

Six simplified vector redrawings of process and control diagrams.  Each
public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import math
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


def _blk(x, y, w, h, label, fill="#eef3fb", hi=False, size=7.4, color=None,
         weight=""):
    """Light-filled block with one to three short label lines."""
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                      color=color or INK, weight="600" if hi else weight))
    return "".join(o)


def _col(x, y, w, h, label, fill="#fdfcf9", size=7.2, r=7, stroke=INK):
    """Rounded tall vessel / column with a centred one- or two-line label."""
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
        fill=fill, sw=1.1, color=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    if lines:
        cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
        for i, ln in enumerate(lines):
            o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                          color=INK, weight="600"))
    return "".join(o)


def _tank(x, y, w, h, label, size=7.2, fill="#fdfcf9"):
    """Small component / product tank with a shallow domed top."""
    o = [_path("M%s,%s Q%s,%s %s,%s L%s,%s L%s,%s Z"
               % (_f(x), _f(y + 9), _f(x + w / 2.0), _f(y - 3),
                  _f(x + w), _f(y + 9), _f(x + w), _f(y + h),
                  _f(x), _f(y + h)),
               fill=fill, sw=1.1, color=INK)]
    o.append(_txt(x + w / 2.0, y + h - 8, esc(label), size, color=INK,
                  weight="600"))
    return "".join(o)


def _tag(cx, cy, s, color=BLUE, r=8.5, size=7.2):
    """Instrument / control-point bubble."""
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1, color=color)
            + _txt(cx, cy + size * 0.36, esc(s), size, color=color,
                   weight="600"))


def _valve(cx, cy, color=INK):
    """Bow-tie control valve."""
    return (_poly([(cx - 8, cy - 6), (cx - 8, cy + 6), (cx, cy)],
                  fill="#b8bfc6", sw=1.0, color=color, close=True)
            + _poly([(cx + 8, cy - 6), (cx + 8, cy + 6), (cx, cy)],
                    fill="#b8bfc6", sw=1.0, color=color, close=True))


def _sig(x1, y1, x2, y2, color=BLUE):
    return _arrow(x1, y1, x2, y2, sw=1.1, color=color, dash="4 3")


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 3.1
@_reg
def fig_f031():
    """Figure 3.1 - batch reactor temperature response, PID against PCR."""
    w, h = 680, 430
    o = [_defs()]
    _title(o, "BATCH REACTOR PRODUCTION - TEMPERATURE PROFILE",
           "Simplified response chart comparing PID and PCR control with limits")

    L, R, T, B = 82, 622, 68, 322
    PW, PH = R - L, B - T

    def px(sec):
        return L + (sec - 2000.0) / 11000.0 * PW

    def py(pct):
        return B - pct / 100.0 * PH

    o.append(_rect(L, T, PW, PH, fill="#fdfcf9", sw=1.2))
    for pct in (0, 20, 40, 60, 80, 100):
        yy = py(pct)
        o.append(_line(L, yy, R, yy, sw=0.8, color="#dedede", dash="3 3"))
        o.append(_txt(L - 7, yy + 2.4, esc(str(pct)), 6.8,
                      color=GREY, anchor="end"))
    for sec in (2000, 4000, 6000, 8000, 10000, 12000):
        xx = px(sec)
        o.append(_line(xx, T, xx, B, sw=0.8, color="#dedede", dash="3 3"))
        o.append(_txt(xx, B + 13, esc(str(sec)), 6.6, color=GREY))
    o.append(_arrow(L, B, R + 14, B, sw=1.1))
    o.append(_arrow(L, B, L, T - 14, sw=1.1))
    o.append(_txt(R, T - 20, esc("Batch time, sec"), 7.4,
                  color=GREY, anchor="end"))
    o.append(_txt(L + 6, T - 16, esc("Reactor temperature, %"), 7.4,
                  color=GREY))

    # control limits and the setpoint band
    for pct, lab in ((40, "lower limit 40%"), (60, "upper limit 60%")):
        o.append(_line(L, py(pct), R, py(pct), sw=1.2, color=RED,
                       dash="6 4"))
        o.append(_txt(R - 4, py(pct) - 4, esc(lab), 6.8,
                      color=RED, anchor="end"))
    o.append(_line(L, py(50), R, py(50), sw=1.0, color=GREEN, dash="7 5"))
    o.append(_txt(L + 6, py(50) - 4, esc("setpoint 50%"), 6.8, color=GREEN))

    def clamp(v):
        return max(4.0, min(98.0, v))

    def pid(t):
        u = (t - 2000.0) / 11000.0
        return clamp(50 + 33 * math.sin(u * 16 * math.pi) * (1 - 0.18 * u)
                     + 6 * math.sin(u * 70 * math.pi))

    def pcr(t):
        u = (t - 2000.0) / 11000.0
        return clamp(50 + 3.0 * math.sin(u * 60 * math.pi)
                     + 1.6 * math.sin(u * 150 * math.pi))

    def ramp(t):
        return 50.0 if t < 10500.0 else 50.0 + 8.0 * (t - 10500.0) / 2500.0

    times = [2000.0 + 11000.0 * i / 440.0 for i in range(441)]
    o.append(_poly([(px(t), py(pid(t))) for t in times],
                   fill="none", sw=1.5, color=BLUE))
    o.append(_poly([(px(t), py(pcr(t))) for t in times],
                   fill="none", sw=1.7, color=RED))
    o.append(_poly([(px(t), py(ramp(t))) for t in times],
                   fill="none", sw=1.2, color="#b45309", dash="5 3"))

    o.append(_txt(px(5100), py(86), esc("PID control"), 7.6,
                  color=BLUE, weight="600"))
    o.append(_arrow(px(5350), py(84), px(5480), py(74),
                    sw=1.0, color=BLUE))
    o.append(_txt(px(7900), py(64), esc("PCR control"), 7.6,
                  color=RED, weight="600"))
    o.append(_arrow(px(8250), py(62), px(8400), py(54),
                    sw=1.0, color=RED))
    o.append(_txt(px(10900), py(66), esc("setpoint ramp"), 6.8,
                  color="#b45309", anchor="end"))
    o.append(_arrow(R - 16, py(44), R - 16, py(60), sw=2.0, color=RED))
    o.append(_txt(R - 24, py(66), esc("toward high limit"), 6.8,
                  color=RED, anchor="end"))

    _foot(o, h, "Solid: temperature profiles   Dashed: limits and setpoint")
    s = svg(w, h, "".join(o),
            esc("Batch reactor temperature chart comparing PID and PCR "
                "control with lower and upper limits"))
    return _fig(
        s,
        "Hình 3.1 · Biểu đồ đơn giản hóa về nhiệt độ lò phản ứng mẻ theo thời gian: trục hoành là thời gian mẻ tính bằng giây, trục tung là nhiệt độ phần trăm; đường cong màu xanh dao động lớn theo điều khiển PID, đường cong màu đỏ dao động hẹp quanh giá trị đặt theo điều khiển PCR, còn đường cong màu nâu là quỹ đạo nâng giá trị đặt. Các đường gạch đứt thể hiện giới hạn dưới, giới hạn trên và giá trị đặt, với mũi tên chỉ xu hướng tiến gần giới hạn trên. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.1 · Simplified batch-reactor temperature chart: the horizontal axis is batch time in seconds and the vertical axis is temperature in percent; the blue curve oscillates widely under PID control, the red curve stays in a narrow band around the setpoint under PCR control, and the brown trace is the setpoint ramp. Dashed lines mark the lower limit, upper limit and setpoint, with an arrow indicating movement toward the high-limit constraint. This is a simplified vector redrawing.",
        "Biểu đồ nhiệt độ lò phản ứng mẻ so sánh dao động PID và PCR, có giá trị đặt, giới hạn trên và giới hạn dưới.",
        "Batch reactor temperature chart comparing wide PID and tight PCR oscillations, setpoint and upper and lower control limits")


# ------------------------------------------------------------------ 3.2
@_reg
def fig_f032():
    """Figure 3.2 - bisphenol A process with MVC control."""
    w, h = 680, 470
    o = [_defs()]
    _title(o, "BISPENOL A PROCESS - SIMPLIFIED FLOWSHEET",
           "Reactor section, acid-gas removal, phenol recovery, prilling and MVC")

    o.append(_arrow(18, 82, 148, 82, sw=1.5))
    o.append(_txt(80, 74, esc("Reactant"), 8.0, color=INK, weight="600"))
    o.append(_tag(104, 82, "FC"))
    o.append(_valve(140, 82))
    o.append(_line(150, 82, 430, 82, sw=1.4))

    for x in (195, 290, 385):
        o.append(_line(x, 82, x, 110, sw=1.3))
        o.append(_valve(x, 97))
        o.append(_col(x - 22, 110, 44, 86, "Reactor", fill=FILL, size=7.2))
        o.append(_valve(x, 206))
        o.append(_line(x, 206, x, 226, sw=1.3))

    o.append(_line(290, 226, 290, 240, sw=1.3))
    o.append(_blk(230, 240, 120, 36, "Weight", fill="#eef3fb", size=8.2))
    o.append(_line(290, 276, 290, 292, sw=1.3, color=BLUE))
    o.append(_col(268, 292, 44, 108, "Acid gas\nremoval", size=7.0))
    o.append(_tag(330, 302, "PC"))
    o.append(_tag(250, 366, "PCT"))

    o.append(_line(290, 400, 290, 418, sw=1.3, color=BLUE))
    o.append(_arrow(290, 418, 360, 418, sw=1.3, color=BLUE))
    o.append(_blk(360, 400, 120, 38, "Phenol\nrecovery",
                  fill="#fdfcf9", size=7.2))
    o.append(_tag(352, 430, "LG"))

    o.append(_col(510, 330, 38, 110, "Prilling", size=7.0, fill="#fdfcf9"))
    o.append(_arrow(480, 423, 510, 423, sw=1.4, color=BLUE))
    o.append(_tag(566, 386, "LC"))
    o.append(_line(529, 330, 529, 300, sw=1.4))
    o.append(_arrow(529, 300, 586, 300, sw=1.4))
    o.append(_blk(586, 280, 80, 40, "Prilling\nproduct", fill=FILL, size=7.2))
    o.append(_line(529, 440, 529, 452, sw=1.3))
    o.append(_arrow(529, 452, 656, 452, sw=1.3))
    o.append(_txt(600, 444, esc("Tar"), 7.6, color=INK))

    o.append(_blk(566, 150, 104, 46, "Selective cryst.\n/ centrifuge",
                  fill="#eef3fb", size=7.0))
    o.append(_tag(580, 174, "LC"))
    o.append(_line(618, 196, 618, 280, sw=1.3, color=BLUE))

    o.append(_blk(30, 300, 100, 46, "MVC\ncontroller", hi=True, size=7.6))
    o.append(_sig(130, 312, 268, 312))
    o.append(_sig(130, 336, 268, 372))
    o.append(_line(80, 300, 80, 82, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(80, 82, 95, 82, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_txt(30, 362, esc("Dashed: MVC signals"), 6.8, color=BLUE))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Bisphenol A process flowsheet with reactors, acid gas "
                "removal, phenol recovery, prilling and MVC control"))
    return _fig(
        s,
        "Hình 3.2 · Sơ đồ dòng trình đơn giản hóa của quy trình sản xuất bisphenol A: liệu phản ứng được đo lưu lượng và đưa vào ba dàn reactor mẻ hoặc liên tục, sau đó qua cân định lượng và tháp loại axit có các điểm đo áp suất và nhiệt độ; phenol được thu hồi, khí axit được tách và sản phẩm được tạo hạt, với dòng tar ở đáy và thiết bị kết tinh chọn lọc ly tâm. Khối điều khiển đa biến MVC điều phối lưu lượng liệu và các tháp. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.2 · Simplified bisphenol A flowsheet: metered reactant feeds three batch or continuous reactor trains, then a weight station and an acid-gas removal column with pressure and temperature points; phenol is recovered, product is prilled with a tar bottom stream, and a selective crystallizer and centrifuge are shown. An MVC multivariable controller coordinates reactant flow and the columns. This is a simplified vector redrawing.",
        "Quy trình bisphenol A với reactor, tháp loại axit, thu hồi phenol, tạo hạt, dòng tar và bộ điều khiển MVC.",
        "Bisphenol A flowsheet with reactors, acid-gas removal, phenol recovery, prilling, tar and an MVC controller")


# ------------------------------------------------------------------ 3.3
@_reg
def fig_f033():
    """Figure 3.3 - blend management business/control hierarchy."""
    w, h = 680, 450
    o = [_defs()]
    _title(o, "BLEND MANAGEMENT - SIMPLIFIED SCHEMATIC",
           "Planning, analysis, scheduling, tracking and movement automation")

    o.append(_blk(250, 60, 130, 38, "KPI manager",
                  fill="#fdfcf9", size=8.0))
    o.append(_blk(470, 60, 170, 38, "Plant planning",
                  fill="#fdfcf9", size=8.0))
    o.append(_blk(30, 125, 165, 48, "LIMS: quality and\nproduct data",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(245, 125, 165, 48, "Blend management\nanalysis",
                  hi=True, fill="#dbeafe", size=7.2))
    o.append(_blk(465, 125, 185, 48, "RI FND: blending",
                  hi=True, fill="#dbeafe", size=7.6))
    o.append(_blk(465, 195, 185, 48, "Production scheduling",
                  hi=True, fill="#dbeafe", size=7.4))
    o.append(_blk(465, 265, 185, 48, "Production tracker:\nmovement tracking",
                  hi=True, fill="#dbeafe", size=7.2))
    o.append(_blk(245, 265, 185, 48, "Blend control and\noptimization",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(465, 335, 185, 48, "Movement control\nand automation",
                  fill="#fdfcf9", size=7.2))

    o.append(_arrow(195, 140, 250, 95, color=BLUE))
    o.append(_arrow(380, 79, 470, 79, color=BLUE))
    o.append(_arrow(555, 98, 555, 125, color=BLUE))
    o.append(_arrow(195, 155, 245, 155, color=BLUE))
    o.append(_arrow(410, 150, 465, 150, color=BLUE))
    o.append(_arrow(557, 173, 557, 195, color=BLUE))
    o.append(_arrow(557, 243, 557, 265, color=BLUE))
    o.append(_arrow(327, 173, 327, 265, color=BLUE))
    o.append(_arrow(430, 292, 465, 360, color=BLUE))
    o.append(_sig(465, 282, 430, 282))
    o.append(_arrow(600, 313, 600, 335, color=BLUE))
    o.append(_txt(30, 408, esc("Blue blocks: business applications; white: data and execution"),
                  7.0, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Blend management hierarchy with KPI, planning, LIMS, "
                "blend analysis, scheduling, tracking and movement control"))
    return _fig(
        s,
        "Hình 3.3 · Sơ đồ quản lý pha chế được đơn giản hóa: dữ liệu chất lượng và sản phẩm từ LIMS cùng chỉ số KPI và kế hoạch nhà máy đi vào phân tích quản lý pha chế và khối lập kế hoạch pha chế; từ đó lịch sản xuất, theo dõi di chuyển và điều khiển tối ưu pha chế được phối hợp, rồi chuyển xuống điều khiển và tự động hóa di chuyển. Các khối ứng dụng nghiệp vụ được làm nổi bật. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.3 · Simplified blend-management schematic: quality and product data from LIMS, together with KPIs and plant planning, feed blend-management analysis and blending planning; production scheduling, movement tracking and blend control and optimization are coordinated and passed down to movement control and automation. Business application blocks are highlighted. This is a simplified vector redrawing.",
        "Sơ đồ quản lý pha chế với LIMS, KPI, lập kế hoạch, phân tích, lịch sản xuất, theo dõi di chuyển và tự động hóa.",
        "Blend management schematic with LIMS, KPIs, planning, analysis, scheduling, movement tracking and automation")


# ------------------------------------------------------------------ 3.4
@_reg
def fig_f034():
    """Figure 3.4 - blending control architecture and optimizer layers."""
    w, h = 680, 500
    o = [_defs()]
    _title(o, "BLENDING CONTROL ARCHITECTURE - SIMPLIFIED",
           "Order management, optimizers, ratio/quality control and meter logic")

    o.append(_blk(40, 58, 180, 60, "Online optimization\nBlend models\nOnline optimizer",
                  fill="#eef3fb", size=7.2))
    o.append(_blk(250, 58, 180, 60, "Order management\nBlend orders and items\nBlend quantities",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(500, 58, 150, 50, "Blend planner\nBlend ingredient amounts",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(480, 140, 170, 52, "Blend reporting\nBlend book and reports",
                  fill="#fdfcf9", size=7.2))

    o.append(_blk(40, 150, 180, 74, "Blend optimizer\nRatio targets / analyzer data\nQuality integration",
                  hi=True, fill="#dbeafe", size=7.0))
    o.append(_blk(250, 150, 180, 80, "Blend order control\nRecipe / start-stop / sequencing\nAnalyzing / shutdown",
                  hi=True, fill="#dbeafe", size=7.0))
    o.append(_blk(40, 250, 180, 74, "Blend quality control\nRatio control / analyzer data\nQuality and ratio integration",
                  hi=True, fill="#dbeafe", size=7.0))
    o.append(_blk(460, 250, 190, 80, "Meter control logic\nShutdown / pump init\nMVC logic / ratio / ramping",
                  hi=True, fill="#dbeafe", size=7.0))
    o.append(_blk(510, 350, 140, 42, "Meter directory",
                  fill="#fdfcf9", size=7.4))

    o.append(_line(220, 92, 220, 50, sw=1.1, color=BLUE))
    o.append(_line(220, 50, 575, 50, sw=1.1, color=BLUE))
    o.append(_arrow(575, 50, 575, 58, sw=1.1, color=BLUE))
    o.append(_txt(400, 46, esc("model update"), 6.8, color=BLUE))
    o.append(_arrow(500, 83, 430, 83, color=BLUE))
    o.append(_txt(465, 76, esc("ingredients"), 6.6, color=BLUE))
    o.append(_arrow(430, 120, 500, 148, color=BLUE))
    o.append(_arrow(340, 118, 340, 150, color=BLUE))
    o.append(_txt(350, 138, esc("order selection"), 6.6, color=BLUE))
    o.append(_arrow(130, 118, 130, 150, color=BLUE))
    o.append(_arrow(220, 185, 250, 185, color=BLUE))
    o.append(_arrow(220, 262, 250, 212, color=BLUE))
    o.append(_arrow(430, 200, 460, 270, color=BLUE))
    o.append(_txt(470, 238, esc("component flow setpoints"), 6.4,
                  color=BLUE, anchor="start"))
    o.append(_arrow(580, 330, 580, 350, color=BLUE))
    o.append(_sig(460, 302, 430, 224))
    o.append(_txt(452, 340, esc("MVC position"), 6.6, color=BLUE,
                  anchor="start"))
    o.append(_txt(40, 420, esc("Blue blocks: optimizer and control functions"),
                  7.0, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Blending control architecture with planners, order "
                "management, optimizers, ratio and quality control and meter logic"))
    return _fig(
        s,
        "Hình 3.4 · Kiến trúc điều khiển pha chế được đơn giản hóa với bốn lớp: lập kế hoạch và quản lý đơn hàng nhận công thức từ trình lập kế hoạch; các bộ tối ưu trực tuyến và tối ưu pha chế dùng mô hình, chỉ tiêu tỷ lệ và dữ liệu phân tích; điều khiển lệnh pha chế và điều khiển chất lượng phối hợp để đặt lưu lượng thành phần; cuối cùng là logic điều khiển đồng hồ định lượng kèm tín hiệu phản hồi vị trí van và danh mục đồng hồ. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.4 · Simplified blending control architecture in four layers: planning and order management receive recipes from the blend planner; online and blend optimizers use models, ratio targets and analyzer data; blend order control and blend quality control cooperate to set component flow rates; meter control logic and its feedback position signal close the loop to the meter directory. This is a simplified vector redrawing.",
        "Kiến trúc điều khiển pha chế gồm lập kế hoạch, quản lý đơn hàng, bộ tối ưu, điều khiển chất lượng và logic đồng hồ định lượng.",
        "Blending control architecture with planning, order management, optimizers, quality control and meter control logic")


# ------------------------------------------------------------------ 3.5
@_reg
def fig_f035():
    """Figure 3.5 - blend optimizer and control block hierarchy."""
    w, h = 680, 440
    o = [_defs()]
    _title(o, "BLEND OPTIMIZER AND CONTROL BLOCKS - SIMPLIFIED",
           "ERP and LIMS data feed the planning, scheduling and control hierarchy")

    o.append(_blk(30, 58, 180, 44, "Business Highway:\nERP integration",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(260, 58, 160, 44, "Plant planning",
                  fill="#fdfcf9", size=8.0))
    o.append(_blk(30, 125, 180, 50, "LIMS: quality and\nproduction data",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(250, 125, 150, 50, "Blend data\nanalysis",
                  hi=True, fill="#dbeafe", size=7.4))
    o.append(_blk(460, 125, 190, 50, "Blend planning",
                  hi=True, fill="#dbeafe", size=7.6))
    o.append(_blk(460, 195, 190, 50, "Blend scheduling",
                  hi=True, fill="#dbeafe", size=7.4))
    o.append(_blk(460, 265, 190, 50, "Inventory and\nmovement tracking",
                  fill="#fdfcf9", size=7.2))
    o.append(_blk(250, 265, 185, 50, "Blend control and\noptimization",
                  hi=True, fill="#dbeafe", size=7.2))
    o.append(_blk(250, 335, 185, 50, "Movement control\nand automation",
                  fill="#fdfcf9", size=7.2))

    o.append(_arrow(210, 80, 260, 80, color=BLUE))
    o.append(_arrow(120, 102, 120, 125, color=BLUE))
    o.append(_arrow(210, 155, 250, 155, color=BLUE))
    o.append(_arrow(340, 102, 480, 125, color=BLUE))
    o.append(_arrow(400, 150, 460, 150, color=BLUE))
    o.append(_arrow(555, 175, 555, 195, color=BLUE))
    o.append(_arrow(555, 245, 555, 265, color=BLUE))
    o.append(_arrow(325, 175, 325, 265, color=BLUE))
    o.append(_arrow(342, 315, 342, 335, color=BLUE))
    o.append(_arrow(460, 290, 435, 350, color=BLUE))
    o.append(_txt(30, 408, esc("Blue blocks: blend optimizer and control suite"),
                  7.0, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Blend optimizer and control blocks from ERP and LIMS data "
                "through blend planning, scheduling and movement automation"))
    return _fig(
        s,
        "Hình 3.5 · Sơ đồ các khối tối ưu và điều khiển pha chế được đơn giản hóa: dữ liệu từ ERP và LIMS đi vào phân tích dữ liệu pha chế, sau đó đến lập kế hoạch và lập lịch pha chế; theo dõi tồn kho và di chuyển được liên kết ngược với điều khiển tối ưu pha chế và tự động hóa di chuyển. Các khối thuộc bộ tối ưu điều khiển pha chế được làm nổi bật. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.5 · Simplified blend optimizer and control block diagram: ERP and LIMS data enter blend data analysis, then blend planning and blend scheduling; inventory and movement tracking is linked back to blend control and optimization and movement automation. The blend optimizer and control suite blocks are highlighted. This is a simplified vector redrawing.",
        "Sơ đồ khối tối ưu pha chế với ERP, LIMS, lập kế hoạch, lập lịch, theo dõi di chuyển và điều khiển tối ưu.",
        "Blend optimizer blocks with ERP, LIMS, planning, scheduling, movement tracking and optimization control")


# ------------------------------------------------------------------ 3.6
@_reg
def fig_f036():
    """Figure 3.6 - advanced blending control with ANAMEL and TOPNIR."""
    w, h = 680, 510
    o = [_defs()]
    _title(o, "BLENDING ADVANCED CONTROL - SIMPLIFIED",
           "Forward scheduling, ANAMEL optimization, TOPNIR and ratio control")

    o.append(_blk(230, 56, 220, 46, "FORWARD: plant optimization\nand scheduling",
                  hi=True, fill="#dbeafe", size=7.4))
    o.append(_blk(30, 130, 170, 44, "Offsite automation",
                  hi=True, fill="#dbeafe", size=7.6))
    o.append(_blk(230, 130, 160, 46, "Orders\nmanagement",
                  fill="#fdfcf9", size=7.6))
    o.append(_blk(470, 180, 170, 48, "Online TOPNIR\nsystem",
                  hi=True, fill="#dbeafe", size=7.6))
    o.append(_blk(230, 205, 220, 60, "ANAMEL: blend optimization\nand multivariable control",
                  hi=True, fill="#dbeafe", size=7.4))
    o.append(_blk(230, 292, 220, 42, "Blend ratio control",
                  hi=True, fill="#dbeafe", size=7.6))

    for yy, lab in ((352, "Component 1"), (398, "Component 2"),
                    (444, "Component n")):
        o.append(_tank(30, yy, 62, 38, lab, size=6.6))
        o.append(_line(92, yy + 19, 111, yy + 19, sw=1.3))
        o.append(_tag(120, yy + 19, "FT", r=9, size=6.4))
        o.append(_line(129, yy + 19, 162, yy + 19, sw=1.3))
        o.append(_valve(170, yy + 19))
        o.append(_line(178, yy + 19, 330, yy + 19, sw=1.3))

    o.append(_line(330, 371, 330, 463, sw=1.4))
    o.append(_arrow(330, 439, 470, 439, sw=1.4))
    o.append(_tank(470, 410, 90, 58, "Finished product", size=7.0, fill=FILL))
    o.append(_blk(585, 425, 75, 42, "Online\ncertification",
                  fill="#eef3fb", size=7.0))
    o.append(_arrow(560, 439, 585, 439, sw=1.3))

    o.append(_arrow(340, 102, 310, 130, color=BLUE))
    o.append(_txt(352, 116, esc("Blending orders"), 6.6, color=BLUE))
    o.append(_arrow(230, 160, 200, 160, color=BLUE))
    o.append(_arrow(310, 176, 310, 205, color=BLUE))
    o.append(_arrow(450, 235, 470, 218, color=BLUE))
    o.append(_arrow(470, 228, 450, 248, color=BLUE))
    o.append(_line(640, 180, 662, 180, sw=1.1, color=BLUE))
    o.append(_line(662, 180, 662, 56, sw=1.1, color=BLUE))
    o.append(_arrow(662, 56, 450, 56, sw=1.1, color=BLUE))
    o.append(_txt(560, 48, esc("Blending indices"), 6.6, color=BLUE))
    o.append(_line(660, 425, 674, 425, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_line(674, 425, 674, 110, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(674, 110, 450, 110, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(340, 265, 340, 292, color=BLUE))
    o.append(_arrow(230, 313, 95, 313, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_line(95, 313, 95, 463, sw=1.0, color=BLUE, dash="4 3"))
    for yy in (352, 398, 444):
        o.append(_arrow(95, yy + 19, 111, yy + 19, sw=1.0,
                        color=BLUE, dash="4 3"))
    o.append(_txt(30, 482, esc("Dashed blue: ratio and certification signals"),
                  6.8, color=BLUE, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Advanced blending control with forward scheduling, "
                "orders management, ANAMEL, TOPNIR and ratio control"))
    return _fig(
        s,
        "Hình 3.6 · Sơ đồ điều khiển tiên tiến pha chế được đơn giản hóa: lập kế hoạch và lập lịch FORWARD gửi lệnh pha chế tới quản lý đơn hàng, đơn hàng được chuyển tới bộ tối ưu đa biến ANAMEL; hệ thống TOPNIR trực tuyến trao đổi chỉ số pha chế và nhận dữ liệu từ sản phẩm đã chứng nhận. ANAMEL đặt tỷ lệ cho ba thành phần, mỗi dòng có đồng hồ lưu lượng FT và van điều khiển, hợp lại thành sản phẩm hoàn chỉnh rồi đưa đi chứng nhận trực tuyến. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 3.6 · Simplified advanced blending control diagram: FORWARD planning and scheduling sends blending orders to order management, which passes them to the ANAMEL multivariable optimizer; the online TOPNIR system exchanges blending indices and receives data from certified product. ANAMEL sets ratios for three components, each with an FT flowmeter and a control valve, merging into finished product for online certification. This is a simplified vector redrawing.",
        "Sơ đồ điều khiển pha chế tiên tiến gồm FORWARD, ANAMEL, TOPNIR, tỷ lệ ba thành phần và chứng nhận trực tuyến.",
        "Advanced blending control schematic with FORWARD, ANAMEL, TOPNIR, three component ratio loops and online certification")
