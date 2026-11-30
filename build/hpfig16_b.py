# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 16, supplier B.

Eight simplified vector redrawings of the printed diagrams and dashboard
screenshots in the plant-information entries on PDF pp. 155-173:

  9. p. 155  C:Suite Process Modeller operating-envelope plot
 10. p. 157  WEB*VMI outbound inventory management
 11. p. 159  AMS Performance Monitor architecture
 12. p. 161  C:Suite Visual Explorer multivariable plot
 13. p. 165  RESOLUTION target setting and nonconformance
 14. p. 166  ProcessNet Web-based decision support dashboard
 15. p. 167  RESOLUTION yield accounting flowsheet
 16. p. 173  Exaquantum PIMS architecture

The p. 169 artwork is a product photograph and is deliberately not redrawn.
These are legible schematic redrawings, not raster embeds or exact facsimiles.
Each public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import math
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


def _pc(x, y, s=1.0):
    """A small monitor and stand with its upper-left corner at x, y."""
    ww, hh = 34 * s, 24 * s
    o = [_rect(x, y, ww, hh, fill="#ffffff", sw=0.9, stroke=INK)]
    o.append(_rect(x + 2 * s, y + 2 * s, ww - 4 * s, hh - 6 * s,
                   fill="#dbeafe", sw=0.5, stroke=GREY))
    o.append(_line(x + ww / 2.0, y + hh, x + ww / 2.0, y + hh + 5 * s,
                   sw=0.9, color=INK))
    o.append(_line(x + ww / 2.0 - 9 * s, y + hh + 5 * s,
                   x + ww / 2.0 + 9 * s, y + hh + 5 * s, sw=0.9, color=INK))
    return "".join(o)


def _tower(x, y, s=1.0):
    """A server or network tower with its upper-left corner at x, y."""
    ww, hh = 26 * s, 58 * s
    o = [_rect(x, y, ww, hh, fill="#e6e9ee", sw=1.0, stroke=INK)]
    for k in range(4):
        yy = y + (8 + k * 12) * s
        o.append(_line(x + 4 * s, yy, x + ww - 4 * s, yy,
                       sw=0.6, color=GREY))
    o.append(_rect(x + ww - 8 * s, y + 5 * s, 4 * s, 4 * s,
                   fill=GREEN, sw=0))
    return "".join(o)


def _tank(x, y, w=52, h=22, label="Tank"):
    """A small green storage-tank symbol."""
    o = [_rect(x, y, w, h, fill="#d6f0d8", sw=1.0, stroke=GREEN)]
    o.append(_ellipse(x + w / 2.0, y, w / 2.0, 3,
                      fill="#eef9ef", sw=0.8, color=GREEN))
    o.append(_txt(x + w / 2.0, y + h / 2.0 + 2.4, esc(label), 6.2,
                  color=INK, weight="600"))
    return "".join(o)


def _db(cx, cy, r=30, hh=24, label=""):
    """A small database cylinder centred on cx, cy."""
    o = [_rect(cx - r, cy - hh / 2.0, 2 * r, hh, fill="#eef3fb",
               sw=0.9, stroke=INK)]
    o.append(_ellipse(cx, cy - hh / 2.0, r, 6,
                      fill="#ffffff", sw=0.9, color=INK))
    o.append(_poly([(cx - r, cy + hh / 2.0), (cx - r, cy + hh / 2.0 + 4),
                    (cx + r, cy + hh / 2.0 + 4), (cx + r, cy + hh / 2.0)],
                   fill="#eef3fb", sw=0.9, color=INK, close=True))
    o.append(_txt(cx, cy + 2.3, esc(label), 6.0, color=INK, weight="600"))
    return "".join(o)


def _factory(x, y, s=1.0):
    """A compact plant silhouette with two stacks."""
    o = [_rect(x, y + 10 * s, 46 * s, 14 * s, fill="#d9dee6",
               sw=0.8, stroke=INK)]
    o.append(_rect(x + 6 * s, y, 6 * s, 14 * s, fill="#c8cfd9",
                   sw=0.8, stroke=INK))
    o.append(_rect(x + 30 * s, y + 3 * s, 6 * s, 11 * s, fill="#c8cfd9",
                   sw=0.8, stroke=INK))
    o.append(_rect(x + 16 * s, y + 4 * s, 8 * s, 10 * s, fill="#e6e9ee",
                   sw=0.7, stroke=GREY))
    return "".join(o)


# ------------------------------------------------------------------ 16.9
@_reg
def fig_f169():
    """Figure 16.9 - C:Suite operating-envelope model (p. 155)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "C:SUITE PROCESS MODELLER - OPERATING ENVELOPE",
           "Geometric Process Control: outer envelope, inner green envelope, "
           "black current-value dots and alarm bands")

    _win(o, 36, 66, 608, 320,
         "C:Suite Process Modeller - operating envelope")
    tabs = ("General", "Audit", "Trend", "Event", "Advisory", "Review")
    for i, t in enumerate(tabs):
        tx = 48 + i * 98
        o.append(_rect(tx, 94, 94, 14,
                       fill="#dbeafe" if i == 2 else "#f2f5f9",
                       sw=0.6, stroke=GREY))
        o.append(_txt(tx + 47, 104, esc(t), 6.4,
                      color=INK if i == 2 else GREY,
                      weight="600" if i == 2 else ""))

    px0, py0, pw, ph = 52, 116, 576, 194
    o.append(_rect(px0, py0, pw, ph, fill="#ffffff", sw=0.9, stroke=GREY))
    for i in range(13):
        gx = px0 + i * pw / 12.0
        o.append(_line(gx, py0, gx, py0 + ph, sw=0.5, color="#e6e6e6"))
    for j in range(1, 6):
        gy = py0 + j * ph / 6.0
        o.append(_line(px0, gy, px0 + pw, gy, sw=0.5, color="#e6e6e6"))

    n = 25
    xs = [px0 + i * pw / (n - 1.0) for i in range(n)]
    upper = [(x, py0 + 24 + 16 * math.sin(i * 0.70)
              + 6 * math.sin(i * 1.9)) for i, x in enumerate(xs)]
    lower = [(x, py0 + ph - 26 - 14 * math.sin(i * 0.55 + 0.4)
              - 5 * math.sin(i * 1.6)) for i, x in enumerate(xs)]
    inner_up = [(x, y + 18) for x, y in upper]
    inner_dn = [(x, y - 18) for x, y in lower]
    o.append(_poly(inner_up + list(reversed(inner_dn)), fill="#d6f0d8",
                   sw=0.8, color=GREEN, close=True))
    o.append(_poly(upper, fill="none", sw=1.4, color=BLUE))
    o.append(_poly(lower, fill="none", sw=1.4, color=BLUE))

    ax = xs[13]
    o.append(_rect(ax - 11, py0 + 3, 22, ph - 6, fill="#fde8e6",
                   sw=0.8, stroke=RED, dash="3 2"))
    o.append(_txt(ax, py0 + 12, esc("alarm"), 5.8, color=RED, weight="600"))

    trace = [(x, py0 + ph / 2.0 + 42 * math.sin(i * 0.45 + 1.1))
             for i, x in enumerate(xs)]
    o.append(_poly(trace, fill="none", sw=1.5, color="#7b2cbf"))
    for i in (3, 8, 18, 22):
        o.append(_circle(trace[i][0], trace[i][1], 2.6, fill=INK, sw=0))
    o.append(_circle(trace[13][0], trace[13][1], 3.6, fill=RED, sw=0))

    tags = ("FIC", "TIC", "PIC", "AIC", "LIC", "KPI1",
            "KPI2", "Q", "SP", "MV")
    colors = (GREEN, GREEN, GREEN, "#c99700", GREEN,
              GREEN, RED, GREEN, GREEN, GREEN)
    for i, (tg, col) in enumerate(zip(tags, colors)):
        x = 50 + i * 58
        o.append(_rect(x, 318, 52, 40, fill="#ffffff", sw=0.7, stroke=GREY))
        o.append(_txt(x + 26, 331, esc(tg), 5.8, color=INK, weight="600"))
        o.append(_rect(x + 5, 336, 42, 5, fill=col, sw=0))
        o.append(_line(x + 6, 350, x + 46, 350 + (i % 3 - 1) * 3,
                       sw=0.9, color=BLUE))
    o.append(_txt(340, 374,
                  esc("Blue: envelope   |   green: inner envelope   |   "
                      "black dot: current value   |   red: alarm band"),
                  6.0, color=GREY))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified C:Suite Process Modeller operating-envelope "
                "window with General, Audit, Trend, Event, Advisory and "
                "Review tabs, a multivariable plot showing a blue outer "
                "envelope, a green inner envelope, black current-value "
                "dots and a red alarm band, and a row of small variable "
                "status tiles"))
    return _fig(
        s,
        "Hình 16.9 · Mô hình operating envelope của C:Suite Process Modeller trong Geometric Process Control được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in: thanh công cụ có các tab General, Audit, Trend, Event, Advisory và Review; biểu đồ nhiều biến cho thấy đường bao ngoài màu xanh, dải envelope bên trong màu xanh lá, dấu chấm đen là giá trị hiện tại và dải báo động màu đỏ; hàng ô biến ở dưới dùng nhãn viết gọn vì nhãn gốc trong ảnh không đọc được rõ. Thông điệp của hình là giữ tiến trình trong envelope xanh để đạt mục tiêu vận hành.",
        "Figure 16.9 · Simplified vector redrawing of the C:Suite Process Modeller operating envelope from the printed screenshot: a toolbar carries the General, Audit, Trend, Event, Advisory and Review tabs, and the multivariable plot shows a blue outer envelope, a green inner envelope, black dots for current values and a red alarm band, with a row of compact variable status tiles below. The original screenshot labels on the tiles are not legible and are represented here by shortened tag names; the point of the figure is to keep the process inside the green envelope.",
        "Biểu đồ operating envelope C:Suite có đường bao xanh, dải xanh lá, chấm đen giá trị hiện tại và dải báo động đỏ, kèm hàng ô trạng thái biến.",
        "C:Suite operating-envelope plot with a blue outer envelope, green inner band, black current-value dots, a red alarm band and variable status tiles")


# ----------------------------------------------------------------- 16.10
@_reg
def fig_f1610():
    """Figure 16.10 - WEB*VMI outbound inventory management (p. 157)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "WEB*VMI - OUTBOUND INVENTORY MANAGEMENT",
           "Refinery shipments, optional VPN link, customer-site tanks and "
           "the Industrial Evolution data center")

    o.append(_rect(36, 66, 608, 320, fill="#dceff6", sw=1.1,
                   stroke="#9fc4d6"))
    o.append(_txt(340, 86, esc("WEB* VMI outbound chemical management"),
                  8.6, color=INK, weight="600"))

    # refinery or chemical plant
    o.append(_rect(52, 104, 180, 190, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(142, 120, esc("Refinery or chemical plant"), 7.0,
                  color=INK, weight="600"))
    o.append(_pc(98, 132, 0.9))
    o.append(_blk(64, 178, 156, 34, "Onsite control and\ninformation systems",
                  size=6.2))
    o.append(_factory(116, 232, 0.9))
    o.append(_txt(142, 280, esc("Secure internet access"), 6.4, color=GREY))

    # hosted data center
    o.append(_rect(250, 104, 170, 82, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_tower(260, 120, 0.85))
    o.append(_txt(345, 120, esc("Industrial Evolution"), 6.8,
                  color=INK, weight="600"))
    o.append(_txt(345, 131, esc("data center"), 6.8, color=INK,
                  weight="600"))
    o.append(_txt(345, 148, esc("Real-time database,"), 6.0, color=GREY))
    o.append(_txt(345, 159, esc("WEB*VMI applications"), 6.0, color=GREY))

    # optional VPN ladder
    o.append(_txt(335, 204, esc("Optional VPN connection"), 6.6,
                  color=INK, weight="600"))
    for xx in (326, 344):
        o.append(_line(xx, 212, xx, 260, sw=1.0, color=BLUE, dash="4 3"))
    for yy in (220, 232, 244, 256):
        o.append(_line(326, yy, 344, yy, sw=0.8, color=BLUE, dash="4 3"))

    # product deliveries to the customer sites
    o.append(_arrow(232, 302, 450, 302, sw=2.0, color=BLUE))
    o.append(_txt(341, 294, esc("Product deliveries"), 6.8,
                  color=BLUE, weight="600"))

    # customer sites, terminals, etc.
    o.append(_rect(452, 104, 172, 200, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(538, 120, esc("Customer sites, terminals, etc."), 6.6,
                  color=INK, weight="600"))
    for yy in (146, 202, 258):
        o.append(_tank(468, yy, 40, 20, "Tank"))
        o.append(_factory(522, yy - 4, 0.7))
    o.append(_txt(538, 290, esc("Inventory levels by site"), 6.0,
                  color=GREY))

    o.append(_line(250, 140, 232, 140, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(420, 158, 452, 178, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(340, 362,
                  esc("Password-protected Web pages give secure "
                      "anywhere / anytime inventory access"),
                  6.2, color=GREY))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified WEB*VMI outbound inventory schematic with a "
                "Refinery or chemical plant box, Onsite control and "
                "information systems, a secure internet link and optional "
                "VPN connection to the Industrial Evolution data center "
                "holding the real-time database and WEB*VMI applications, "
                "Product deliveries flowing to Customer sites, terminals "
                "with tanks and consumption monitors"))
    return _fig(
        s,
        "Hình 16.10 · Sơ đồ WEB*VMI quản lý tồn kho đầu ra được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Refinery or chemical plant gồm Onsite control and information systems và truy cập Internet an toàn, đường Optional VPN connection nối tới Industrial Evolution data center chứa Real-time database và WEB*VMI applications, trong khi mũi tên Product deliveries dẫn tới Customer sites, terminals, etc. có các bồn chứa và biểu đồ tiêu thụ. Các biểu tượng nhà máy và bồn trong ảnh gốc được thay bằng ký hiệu vector rõ ràng.",
        "Figure 16.10 · Simplified vector redrawing of WEB*VMI outbound inventory management: the Refinery or chemical plant with Onsite control and information systems reaches the Industrial Evolution data center holding the Real-time database and WEB*VMI applications through secure internet access and an Optional VPN connection, while Product deliveries flow to Customer sites, terminals with tanks and consumption monitors. The tiny plant and tank artwork in the source image is replaced by clear vector symbols.",
        "Sơ đồ WEB*VMI: nhà máy và hệ thống tại chỗ qua VPN tới trung tâm dữ liệu Industrial Evolution, sản phẩm giao tới kho khách hàng có bồn chứa.",
        "WEB*VMI outbound inventory diagram linking a refinery, a secure VPN link, a hosted data center and customer-site tanks")


# ----------------------------------------------------------------- 16.11
@_reg
def fig_f1611():
    """Figure 16.11 - AMS performance monitoring architecture (p. 159)."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(14, 12, 652, 446, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "AMS PERFORMANCE MONITOR - PROCESS AND EQUIPMENT HEALTH",
           "Customer-site historian and design data, Internet delivery, "
           "mathematical model, calculation engine and key performance indicators")

    o.append(_rect(36, 66, 608, 356, fill="#dceff6", sw=1.1,
                   stroke="#9fc4d6"))

    # hosted monitor with model and calculation engine
    o.append(_rect(150, 80, 380, 86, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(340, 96, esc("AMS performance monitor"), 8.2,
                  color=INK, weight="600"))
    o.append(_blk(190, 104, 130, 26, "Mathematical model", size=6.4))
    o.append(_blk(360, 104, 130, 26, "Calculation engine", size=6.4))
    o.append(_blk(200, 138, 280, 18, "Firewall", dark=True, size=6.6))
    o.append(_arrow(255, 138, 255, 130, sw=1.0, color=BLUE))
    o.append(_arrow(425, 138, 425, 130, sw=1.0, color=BLUE))

    # Internet hop
    o.append(_txt(340, 170, esc("www.AMSPerformanceMonitor.com"), 6.2,
                  color=GREY))
    o.append(_ellipse(340, 192, 78, 17, fill="#ffffff", sw=1.0, color=BLUE))
    o.append(_txt(340, 195, esc("Internet"), 7.0, color=INK, weight="600"))
    o.append(_blk(280, 220, 120, 24, "Data retrieval", hi=True, size=6.6))
    o.append(_blk(210, 256, 260, 18, "Firewall", dark=True, size=6.6))

    # customer site
    o.append(_rect(50, 286, 370, 86, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(64, 302, esc("Customer site"), 7.2, color=INK,
                  anchor="start", weight="600"))
    o.append(_blk(220, 312, 130, 24, "Data extraction", size=6.4))
    o.append(_blk(65, 348, 100, 22, "Design data", size=6.2))
    o.append(_blk(185, 348, 120, 22, "Data historian", size=6.2))
    o.append(_blk(325, 348, 80, 22, "User access", size=6.2))

    # offsite remote users
    o.append(_rect(448, 286, 172, 86, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(462, 302, esc("Offsite"), 7.2, color=INK,
                  anchor="start", weight="600"))
    o.append(_blk(470, 312, 128, 24, "Remote user access", size=6.2))
    o.append(_pc(502, 346, 0.7))

    # vertical data flow
    o.append(_arrow(285, 312, 285, 274, sw=1.2, color=BLUE))
    o.append(_arrow(285, 256, 340, 244, sw=1.2, color=BLUE))
    o.append(_arrow(340, 220, 340, 209, sw=1.2, color=BLUE))
    o.append(_arrow(400, 175, 400, 166, sw=1.2, color=GREY, dash="4 3"))
    o.append(_line(534, 312, 534, 292, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(534, 292, 418, 292, sw=1.0, color=GREY, dash="4 3"))

    # equipment health strip
    o.append(_rect(50, 384, 570, 30, fill="#ffffff", sw=0.9, stroke=GREY))
    o.append(_txt(62, 403, esc("Monitored equipment:"), 6.4, color=INK,
                  anchor="start", weight="600"))
    o.append(_txt(168, 403,
                  esc("Compressors   |   Gas and steam turbines   |   "
                      "Boilers   |   Pumps   |   Heat exchangers"),
                  6.2, color=GREY, anchor="start"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified AMS Performance Monitor architecture with a "
                "Customer site box holding Design data, Data historian, "
                "Data extraction and User access, two firewalls, Data "
                "retrieval, the Internet site www.AMSPerformanceMonitor.com, "
                "an AMS performance monitor box with Mathematical model and "
                "Calculation engine, Offsite remote user access and a "
                "monitored-equipment strip"))
    return _fig(
        s,
        "Hình 16.11 · Kiến trúc AMS Performance Monitor được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Customer site gồm Design data, Data historian, Data extraction và User access, dữ liệu đi qua Firewall, Data retrieval và Internet tới www.AMSPerformanceMonitor.com, rồi qua Firewall thứ hai vào AMS performance monitor với Mathematical model và Calculation engine; Offsite remote user access nối từ ngoài vào, còn dải dưới liệt kê compressors, gas and steam turbines, boilers, pumps và heat exchangers.",
        "Figure 16.11 · Simplified vector redrawing of the AMS Performance Monitor architecture: the Customer site holds Design data, Data historian, Data extraction and User access, and data pass through a Firewall, Data retrieval and the Internet site www.AMSPerformanceMonitor.com to a second Firewall and the AMS performance monitor with its Mathematical model and Calculation engine. Offsite remote user access is shown at the right and the bottom strip lists the monitored compressors, gas and steam turbines, boilers, pumps and heat exchangers.",
        "Kiến trúc AMS Performance Monitor: dữ liệu từ customer site qua firewall và Internet tới mathematical model, calculation engine, có remote user access.",
        "AMS Performance Monitor architecture with customer-site historian, firewalls, Internet link, model and calculation engine")


# ----------------------------------------------------------------- 16.12
@_reg
def fig_f1612():
    """Figure 16.12 - C:Suite Visual Explorer plot (p. 161)."""
    w, h = 680, 420
    o = [_defs()]
    o.append(_rect(14, 12, 652, 396, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "C:SUITE VISUAL EXPLORER - PROCESS OPERATIONS IMPROVEMENT",
           "Up to 1,000 variables in one graph: operating regions, "
           "constraints and improvement opportunities")

    _win(o, 36, 66, 608, 324,
         "C:Suite Visual Explorer - multivariable operating regions")
    px0, py0, pw, ph = 52, 102, 576, 196
    o.append(_rect(px0, py0, pw, ph, fill="#f4f4f4", sw=0.9, stroke=GREY))
    for i in range(17):
        gx = px0 + i * pw / 16.0
        o.append(_line(gx, py0, gx, py0 + ph, sw=0.5, color="#dedede"))
    for j in range(1, 7):
        gy = py0 + j * ph / 7.0
        o.append(_line(px0, gy, px0 + pw, gy, sw=0.5, color="#dedede"))

    # pale grey background tag traces
    for k in range(5):
        pts = [(px0 + i * pw / 24.0,
                py0 + 40 + k * 22 + 9 * math.sin(i * 0.5 + k))
               for i in range(25)]
        o.append(_poly(pts, fill="none", sw=0.7, color="#b9b9b9"))

    # highlighted operating regions
    o.append(_poly([(px0 + 30, 250), (px0 + 90, 150), (px0 + 150, 244),
                    (px0 + 150, 270), (px0 + 30, 270)],
                   fill="#c8f0f2", sw=0.9, color=GREEN, close=True))
    o.append(_poly([(px0 + 250, 268), (px0 + 300, 200), (px0 + 360, 254),
                    (px0 + 360, 272), (px0 + 250, 272)],
                   fill="#fff2b8", sw=0.9, color="#c99700", close=True))
    o.append(_poly([(px0 + 430, 150), (px0 + 470, 120), (px0 + 540, 162),
                    (px0 + 540, 190), (px0 + 430, 190)],
                   fill="#bdf0c8", sw=0.9, color=GREEN, close=True))

    # magenta envelope curves and a query line
    for phase in (0.0, 0.9, 2.0):
        pts = [(px0 + i * pw / 36.0,
                py0 + 100 + 58 * math.sin(i * 0.52 + phase)
                + 14 * math.sin(i * 1.5 + phase))
               for i in range(37)]
        o.append(_poly(pts, fill="none", sw=1.8, color="#c2189b"))
    qx = px0 + 368
    o.append(_line(qx, py0 + 6, qx, py0 + ph - 6, sw=1.0,
                   color=BLUE, dash="4 3"))
    o.append(_circle(qx, py0 + 112, 4, fill=BLUE, sw=0))
    o.append(_txt(qx + 6, py0 + 108, esc("selected point"), 5.8,
                  color=BLUE, anchor="start"))

    # legible variable table replacing the tiny printed tag list
    o.append(_rect(52, 308, 576, 14, fill="#2f6f9e", sw=0))
    o.append(_txt(60, 318, esc("Selected variables"), 6.2,
                  color="#ffffff", anchor="start", weight="600"))
    o.append(_txt(150, 318, esc("Description"), 6.2,
                  color="#ffffff", anchor="start", weight="600"))
    o.append(_txt(440, 318, esc("Operating region"), 6.2,
                  color="#ffffff", anchor="start", weight="600"))
    rows = (("FIC1001", "Feed flow", "Normal"),
            ("TIC2003", "Coil outlet temperature", "Upper limit"),
            ("AIC2045", "Product quality", "Target"),
            ("KPI-7", "Yield", "Improvement"),
            ("LIC3012", "Tower level", "Constrained"))
    for i, (tg, desc, reg) in enumerate(rows):
        yy = 330 + i * 8
        o.append(_txt(60, yy, esc(tg), 5.8, color=INK, anchor="start"))
        o.append(_txt(150, yy, esc(desc), 5.8, color=INK, anchor="start"))
        o.append(_txt(440, yy, esc(reg), 5.8, color=GREY, anchor="start"))
    o.append(_txt(340, 382,
                  esc("Magenta: envelope boundaries   |   shaded areas: "
                      "operating regions and opportunities"),
                  6.0, color=GREY))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified C:Suite Visual Explorer multivariable graph "
                "with pale grey tag traces, three magenta envelope curves, "
                "shaded cyan, yellow and green operating regions, a dashed "
                "blue query line and a legible table of selected variables"))
    return _fig(
        s,
        "Hình 16.12 · Biểu đồ đa biến C:Suite Visual Explorer được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in, trong đó các đường màu hồng phủ lên nhiều xu hướng màu xám và các vùng được tô xanh, vàng, lục để chỉ chế độ vận hành, giới hạn và cơ hội cải tiến; một đường truy vấn màu xanh chọn một điểm trên biểu đồ. Bảng biến ở dưới là bản viết lại dễ đọc của danh sách nhãn rất nhỏ trong ảnh gốc, với các ví dụ FIC1001, TIC2003, AIC2045, KPI-7 và LIC3012.",
        "Figure 16.12 · Simplified vector redrawing of the C:Suite Visual Explorer multivariable graph from the printed screenshot: magenta envelope curves overlay many pale grey tag traces, shaded cyan, yellow and green areas mark operating regions, limits and improvement opportunities, and a dashed blue query line selects one point. The lower table is a legible rewrite of the very small printed tag list, using illustrative entries such as FIC1001, TIC2003, AIC2045, KPI-7 and LIC3012.",
        "Biểu đồ C:Suite Visual Explorer với nhiều đường màu hồng, vùng vận hành tô màu và bảng biến được viết lại cho dễ đọc.",
        "C:Suite Visual Explorer multivariable graph with magenta envelope curves, shaded operating regions and a variable table")


# ----------------------------------------------------------------- 16.13
@_reg
def fig_f1613():
    """Figure 16.13 - RESOLUTION target setting (p. 165)."""
    w, h = 680, 420
    o = [_defs()]
    o.append(_rect(14, 12, 652, 396, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "RESOLUTION - TARGET SETTING AND NONCONFORMANCE",
           "Unit plans, target limits, KPI deviations and acknowledged "
           "nonconformance messages")

    o.append(_rect(36, 66, 608, 330, fill="#dceff6", sw=1.1,
                   stroke="#9fc4d6"))

    # grey target-plane with rising target lines
    o.append(_poly([(70, 148), (100, 126), (280, 166), (250, 188)],
                   fill="#e7e9ed", sw=0.9, color=INK, close=True))
    o.append(_poly([(70, 148), (250, 188), (250, 300), (70, 260)],
                   fill="#f4f5f7", sw=0.9, color=INK, close=True))
    o.append(_poly([(250, 188), (280, 166), (280, 278), (250, 300)],
                   fill="#d9dde4", sw=0.9, color=INK, close=True))
    for col, top in ((RED, 196), (GREEN, 218), (BLUE, 240)):
        pts = []
        for k in range(9):
            t = k / 8.0
            pts.append((88 + 148 * t,
                        262 - 52 * t + 5 * math.sin(t * 7 + top)))
        o.append(_poly(pts, fill="none", sw=1.6, color=col))
    o.append(_txt(160, 290, esc("Unit targets and plan"), 6.6,
                  color=GREY, weight="600"))

    # orange plant block with a cut-out notch
    o.append(_poly([(350, 152), (378, 152), (378, 122), (408, 122),
                    (408, 142), (448, 142), (448, 112), (478, 112),
                    (478, 136), (518, 136), (518, 126), (548, 126),
                    (548, 152), (570, 152), (570, 280), (350, 280)],
                   fill="#e8a33d", sw=1.1, color="#9a6a20", close=True))
    for xx, yy, ww, hh in ((388, 130, 8, 22), (458, 120, 8, 22),
                           (528, 134, 8, 18)):
        o.append(_rect(xx, yy, ww, hh, fill="#b7791f", sw=0.7,
                       stroke="#9a6a20"))
    o.append(_poly([(430, 280), (440, 222), (458, 202), (476, 222),
                    (488, 280)], fill="#ffffff", sw=0.8,
                   color="#9a6a20", close=True))
    o.append(_txt(460, 160, esc("Plant / unit model"), 6.8,
                  color="#5c3a0a", weight="600"))

    # numbered callouts
    o.append(_blk(56, 306, 160, 30, "1. Enter unit operating targets",
                  hi=True, size=6.4))
    o.append(_blk(238, 306, 174, 30, "2. Review and download plan",
                  hi=True, size=6.4))
    o.append(_blk(432, 306, 188, 30, "3. KPI out of specification",
                  fill="#fde8e6", size=6.4))
    o.append(_blk(432, 342, 188, 30, "4. Acknowledge and give reason",
                  size=6.4))
    o.append(_arrow(160, 300, 160, 306, sw=1.0, color=BLUE))
    o.append(_arrow(310, 290, 310, 306, sw=1.0, color=BLUE))
    o.append(_arrow(500, 280, 500, 306, sw=1.0, color=RED))
    o.append(_arrow(526, 336, 526, 342, sw=1.0, color=GREY))
    o.append(_txt(340, 386, esc("Target setting and nonconformance"),
                  6.8, color=GREY, weight="600"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified RESOLUTION target setting and nonconformance "
                "drawing with a grey target plane carrying red, green and "
                "blue target lines, an orange plant and unit block with a "
                "notch, and numbered callouts for entering targets, "
                "reviewing and downloading the plan, detecting a KPI out "
                "of specification and acknowledging the reason"))
    return _fig(
        s,
        "Hình 16.13 · RESOLUTION target setting and nonconformance được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: mặt phẳng màu xám bên trái mang các đường mục tiêu đỏ, xanh lá và xanh dương tăng dần, khối nhà máy màu cam bên phải có vết cắt giữa, và bốn bước được gọi ra gồm nhập mục tiêu đơn vị, xem lại và tải kế hoạch xuống hệ thống điều khiển, phát hiện KPI vượt đặc tả cùng thông báo, rồi xác nhận và nêu lý do. Khối nhà máy trong ảnh gốc là ảnh chụp thiết bị thực tế nên được thay bằng hình khối vector đơn giản.",
        "Figure 16.13 · Simplified vector redrawing of RESOLUTION target setting and nonconformance: a grey target plane at the left carries rising red, green and blue target lines, the orange plant and unit block at the right has a central notch, and four callouts cover entering unit targets, reviewing and downloading the plan, detecting a KPI out of specification with a message, and acknowledging it with a reason. The photographic plant artwork of the printed figure is replaced by a simple vector block.",
        "Hình RESOLUTION target setting với mặt phẳng đường mục tiêu, khối nhà máy màu cam và bốn bước xử lý nonconformance.",
        "RESOLUTION target setting drawing with target lines, an orange plant block and four nonconformance callouts")


# ----------------------------------------------------------------- 16.14
@_reg
def fig_f1614():
    """Figure 16.14 - ProcessNet Web dashboard (p. 166)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "PROCESSNET - WEB-BASED DECISION SUPPORT",
           "Thin-client browser view: configurable tree, process graphics, "
           "active values, trends and session information")

    _win(o, 36, 66, 608, 340,
         "ProcessNet browser - plant operations overview")
    o.append(_rect(52, 96, 576, 14, fill="#e9eef5", sw=0.6, stroke=GREY))
    o.append(_txt(60, 106, esc("ProcessNet"), 6.0, color=INK,
                  anchor="start", weight="600"))
    o.append(_txt(150, 106, esc("Process Overview"), 6.0, color=GREY,
                  anchor="start"))
    o.append(_txt(272, 106, esc("Active Trends"), 6.0, color=GREY,
                  anchor="start"))
    o.append(_txt(380, 106, esc("Session information"), 6.0, color=GREY,
                  anchor="start"))
    o.append(_txt(596, 106, esc("Logout"), 6.0, color=GREY, anchor="end"))
    o.append(_txt(340, 122,
                  esc("Tagline updated information - e.g., Altura outstanding"),
                  5.8, color=RED, anchor="start"))

    # fully configurable tree view
    o.append(_rect(48, 130, 140, 206, fill="#1f3b63", sw=0.9, stroke=INK))
    o.append(_txt(118, 144, esc("Fully configurable"), 6.2,
                  color="#ffffff", weight="600"))
    o.append(_txt(118, 153, esc("tree view"), 6.2, color="#ffffff",
                  weight="600"))
    tree = ("Plant", "  Area 1", "    Unit 101", "    Unit 102",
            "  Area 2", "    Unit 201", "    Utilities", "Offsites",
            "KPI folders", "Alarm groups")
    for i, item in enumerate(tree):
        yy = 168 + i * 16
        o.append(_rect(56, yy - 5, 5, 5, fill="#f0c04a", sw=0))
        o.append(_txt(66, yy, esc(item), 5.8, color="#e8eef7",
                      anchor="start"))

    # process graphic with active values
    o.append(_rect(196, 130, 200, 206, fill="#f5f3ee", sw=0.9, stroke=GREY))
    o.append(_txt(296, 144, esc("Graphics / active values"), 6.4,
                  color=INK, weight="600"))
    o.append(_rect(270, 158, 34, 112, fill="#d9dee6", sw=1.0, stroke=INK))
    o.append(_ellipse(287, 158, 17, 5, fill="#eef1f5", sw=0.9, color=INK))
    o.append(_line(287, 200, 232, 200, sw=1.1, color=BLUE))
    o.append(_line(232, 200, 232, 246, sw=1.1, color=BLUE))
    o.append(_line(304, 220, 370, 220, sw=1.1, color=BLUE))
    o.append(_circle(287, 184, 5, fill="#f0c04a", sw=0.8, color=INK))
    o.append(_txt(220, 194, esc("TIC 204"), 5.6, color=INK,
                  anchor="end"))
    o.append(_txt(220, 201, esc("186 C"), 5.6, color=RED, anchor="end"))
    o.append(_txt(342, 214, esc("FIC 112"), 5.6, color=INK,
                  anchor="start"))
    o.append(_txt(342, 221, esc("42 t/h"), 5.6, color=GREEN,
                  anchor="start"))
    o.append(_txt(296, 326, esc("Process vessel graphic"), 6.0,
                  color=GREY))

    # conversions and active trends
    for by, label in ((130, "Graphics Conversions"),
                      (238, "Active Trends")):
        o.append(_rect(404, by, 228, 98, fill="#ffffff", sw=0.9,
                       stroke=GREY))
        o.append(_rect(404, by, 228, 14, fill="#2f6f9e", sw=0))
        o.append(_txt(518, by + 10, esc(label), 6.2, color="#ffffff",
                      weight="600"))
    for base, cols in ((158, (BLUE, GREEN)), (266, (RED, BLUE))):
        for i in range(6):
            gy = base + i * 10
            o.append(_line(414, gy, 622, gy, sw=0.5, color="#e8e8e8"))
        for col, off in zip(cols, (0, 24)):
            pts = [(418 + i * 33,
                    base + 46 - 22 * math.sin(i * 0.8 + off / 6.0))
                   for i in range(7)]
            o.append(_poly(pts, fill="none", sw=1.3, color=col))

    # session information table
    o.append(_rect(48, 344, 584, 42, fill="#ffffff", sw=0.9, stroke=GREY))
    o.append(_rect(48, 344, 584, 13, fill="#dbeafe", sw=0))
    o.append(_txt(58, 354, esc("Time"), 5.6, color=INK, anchor="start"))
    o.append(_txt(130, 354, esc("Tag"), 5.6, color=INK, anchor="start"))
    o.append(_txt(230, 354, esc("Event"), 5.6, color=INK, anchor="start"))
    o.append(_txt(560, 354, esc("Value"), 5.6, color=INK, anchor="end"))
    events = (("08:12", "TIC 204", "High alarm acknowledged", "186 C"),
              ("08:31", "FIC 112", "Rate returned to target", "42 t/h"))
    for i, (tm, tg, ev, val) in enumerate(events):
        yy = 367 + i * 11
        o.append(_txt(58, yy, esc(tm), 5.4, color=GREY, anchor="start"))
        o.append(_txt(130, yy, esc(tg), 5.4, color=INK, anchor="start"))
        o.append(_txt(230, yy, esc(ev), 5.4, color=INK, anchor="start"))
        o.append(_txt(560, yy, esc(val), 5.4, color=GREY, anchor="end"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified ProcessNet Web browser dashboard with a "
                "Fully configurable tree view, a Graphics and active values "
                "process vessel panel, Graphics Conversions and Active "
                "Trends charts, and a Session information event table"))
    return _fig(
        s,
        "Hình 16.14 · Bảng điều khiển Web ProcessNet được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh chụp màn hình in: cửa sổ trình duyệt có Fully configurable tree view bên trái, bản vẽ thiết kèm Graphics / active values ở giữa, hai biểu đồ Graphics Conversions và Active Trends bên phải, cùng bảng Session information ở dưới; dòng tagline cập nhật thông tin cũng được giữ lại. Các nhãn nhỏ trong ảnh gốc được gộp thành vài mục tiêu biểu cho dễ đọc.",
        "Figure 16.14 · Simplified vector redrawing of the ProcessNet Web decision-support dashboard from the printed screenshot: the browser window has a Fully configurable tree view at the left, a process graphic with Graphics / active values in the centre, Graphics Conversions and Active Trends charts at the right and a Session information event table below, with the updated-information tagline retained. The very small source labels are consolidated into a few legible representative entries.",
        "Bảng điều khiển ProcessNet gồm cây phân cấp, bản vẽ kèm giá trị hoạt động, hai biểu đồ xu hướng và bảng sự kiện.",
        "ProcessNet browser dashboard with a configurable tree, process graphic, trend charts and an event table")


# ----------------------------------------------------------------- 16.15
@_reg
def fig_f1615():
    """Figure 16.15 - RESOLUTION yield accounting (p. 167)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 406, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "RESOLUTION - YIELD ACCOUNTING",
           "Unit material balances reconciled with tank gauges, "
           "expected yields and offsite reports")

    o.append(_rect(36, 66, 608, 330, fill="#dceff6", sw=1.1,
                   stroke="#9fc4d6"))
    o.append(_rect(52, 80, 576, 250, fill="#f7fbff", sw=1.0,
                   stroke=RED, dash="4 3"))
    o.append(_txt(64, 94, esc("Plant"), 7.0, color=RED, anchor="start",
                  weight="600"))

    for ty in (110, 186, 262):
        o.append(_tank(72, ty, 50, 22, "Tank"))
    for ty in (110, 262):
        o.append(_tank(520, ty, 50, 22, "Tank"))

    o.append(_blk(220, 104, 84, 30, "Unit 1", hi=True, size=7.0))
    o.append(_blk(350, 168, 84, 30, "Unit 2", hi=True, size=7.0))
    o.append(_blk(220, 240, 84, 30, "Unit 3", hi=True, size=7.0))
    o.append(_blk(440, 196, 110, 32, "Expected\nyields", size=6.4))

    # accounting and material flows
    o.append(_arrow(122, 121, 220, 119, sw=1.4, color=RED))
    o.append(_arrow(122, 197, 350, 183, sw=1.4, color=RED))
    o.append(_arrow(122, 273, 220, 255, sw=1.1, color=GREY))
    o.append(_arrow(122, 203, 220, 249, sw=1.0, color=GREY, dash="4 3"))
    o.append(_arrow(304, 119, 520, 121, sw=1.4, color=RED))
    o.append(_arrow(434, 183, 440, 212, sw=1.1, color=GREY))
    o.append(_arrow(550, 212, 520, 273, sw=1.1, color=GREY, dash="4 3"))
    o.append(_arrow(304, 255, 520, 273, sw=1.1, color=GREY))
    o.append(_txt(340, 318,
                  esc("Unit reports versus tank-based yield reports"),
                  6.6, color=GREY, weight="600"))

    # legend
    o.append(_line(70, 350, 112, 350, sw=1.6, color=RED))
    o.append(_txt(120, 353,
                  esc("Oil / Unit / Yield Accounting Group"), 6.0,
                  color=INK, anchor="start"))
    o.append(_line(390, 350, 432, 350, sw=1.1, color=GREY, dash="4 3"))
    o.append(_txt(440, 353,
                  esc("Accounting information and reports"), 6.0,
                  color=INK, anchor="start"))
    o.append(_txt(340, 382, esc("Yield accounting"), 7.0, color=GREY,
                  weight="600"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified RESOLUTION yield accounting flowsheet inside a "
                "Plant boundary: green Tank symbols on both sides feed Unit "
                "1, Unit 2 and Unit 3, red arrows show the Oil, Unit and "
                "Yield Accounting Group material flows, dashed grey arrows "
                "show accounting information, an Expected yields block "
                "sits beside the units and a legend explains both line "
                "styles"))
    return _fig(
        s,
        "Hình 16.15 · Sơ đồ RESOLUTION Yield Accounting được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: trong ranh giới Plant, các bồn Tank màu xanh lá nối với Unit 1, Unit 2 và Unit 3, mũi tên đỏ là luồng material của Oil, Unit và Yield Accounting Group, mũi tên xám đứt nét là thông tin đối chiếu, và khối Expected yields đứng cạnh các unit để so sánh hai phiên bản dữ liệu; chú thích ở dưới giải thích hai kiểu mũi tên. Các đường nối trong ảnh gốc chồng chéo nên được tách rời cho dễ đọc.",
        "Figure 16.15 · Simplified vector redrawing of the RESOLUTION Yield Accounting flowsheet: inside the Plant boundary, green Tank symbols connect to Unit 1, Unit 2 and Unit 3, red arrows carry the Oil, Unit and Yield Accounting Group material flows, dashed grey arrows carry reconciliation information, and an Expected yields block sits beside the units to compare the two versions of the data. A legend explains the two line styles; the overlapping connectors of the source image are separated for legibility.",
        "Sơ đồ yield accounting: các bồn Tank nối Unit 1, Unit 2, Unit 3, mũi tên đỏ là dòng material, mũi tên xám là thông tin đối chiếu.",
        "RESOLUTION yield accounting flowsheet with tanks, units, expected yields and red and grey flow arrows")


# ----------------------------------------------------------------- 16.16
@_reg
def fig_f1616():
    """Figure 16.16 - Exaquantum PIMS architecture (p. 173)."""
    w, h = 680, 510
    o = [_defs()]
    o.append(_rect(14, 12, 652, 486, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "EXAQUANTUM PIMS - PLANT INFORMATION ARCHITECTURE",
           "OPC data sources, Exaquantum/PIMS servers, role-based views "
           "and Web or Explorer clients")

    o.append(_rect(36, 66, 608, 414, fill="#dceff6", sw=1.1,
                   stroke="#9fc4d6"))

    # clients
    o.append(_rect(48, 76, 280, 20, fill="#2f6f9e", sw=0))
    o.append(_txt(188, 90, esc("Exaquantum/web clients"), 7.0,
                  color="#ffffff", weight="600"))
    o.append(_rect(352, 76, 280, 20, fill="#2f6f9e", sw=0))
    o.append(_txt(492, 90, esc("Exaquantum/explorer clients"), 7.0,
                  color="#ffffff", weight="600"))
    for xx in (72, 190):
        o.append(_pc(xx, 100, 0.75))
    for xx in (376, 494):
        o.append(_pc(xx, 100, 0.75))

    o.append(_txt(250, 112, esc("Intranet"), 6.2, color=GREY))
    o.append(_txt(566, 112, esc("Local area network"), 6.2, color=GREY))
    o.append(_tower(318, 122, 0.7))
    o.append(_txt(360, 146, esc("network server"), 6.0, color=GREY,
                  anchor="start"))

    # server application panel
    o.append(_rect(48, 166, 440, 180, fill="#ffffff", sw=1.0, stroke=INK))
    o.append(_txt(268, 178, esc("Tag folders, history and role-based access"),
                  6.2, color=GREY, weight="600"))
    o.append(_blk(70, 184, 120, 32, "Role-based\nview", size=6.2))
    o.append(_blk(70, 232, 120, 32, "Administration\ntools", size=6.2))
    o.append(_blk(70, 280, 120, 32, "PCS\ninterface", size=6.2))
    o.append(_db(310, 200, 30, 24, "Long-term\narchive"))
    o.append(_db(310, 248, 30, 24, "Historian"))
    o.append(_db(310, 296, 30, 24, "Real-time\ndatabase"))
    for yy in (200, 248, 296):
        o.append(_arrow(190, yy, 278, yy, sw=1.1, color=BLUE))

    # batch branch
    o.append(_rect(500, 214, 130, 58, fill="#f7fbff", sw=1.0,
                   stroke=BLUE, dash="4 3"))
    o.append(_txt(565, 234, esc("Exaquantum/Batch"), 6.6,
                  color=INK, weight="600"))
    o.append(_txt(565, 248, esc("S88 batch PIMS"), 6.0, color=GREY))
    o.append(_txt(565, 262, esc("batch reports"), 6.0, color=GREY))
    o.append(_line(488, 300, 500, 272, sw=1.0, color=GREY, dash="4 3"))

    # three stacked servers
    for sy in (354, 376, 398):
        o.append(_rect(48, sy, 580, 18, fill="#2f6f9e", sw=0))
        o.append(_txt(338, sy + 12, esc("Exaquantum/PIMS server"), 6.8,
                      color="#ffffff", weight="600"))

    # source systems
    o.append(_tower(58, 424, 0.7))
    o.append(_txt(71, 472, esc("System overview"), 5.8, color=GREY))
    o.append(_txt(120, 440, esc("External data:"), 6.0, color=INK,
                  anchor="start", weight="600"))
    o.append(_txt(120, 451, esc("ERP, LIMS, etc."), 6.0, color=GREY,
                  anchor="start"))
    o.append(_blk(430, 424, 190, 22, "OPC servers", dark=True, size=6.4))
    o.append(_blk(430, 452, 190, 22, "DCS's, PLC's, etc.", dark=True,
                  size=6.4))
    o.append(_arrow(627, 435, 627, 416, sw=1.1, color=BLUE))
    o.append(_arrow(627, 463, 627, 416, sw=1.1, color=BLUE))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified Exaquantum PIMS architecture with web and "
                "explorer client groups on an intranet, a server panel "
                "holding Role-based view, Administration tools, PCS "
                "interface, Long-term archive, Historian and Real-time "
                "database, an Exaquantum/Batch branch, three stacked "
                "Exaquantum/PIMS servers and OPC servers fed by DCS and PLC "
                "systems with external ERP and LIMS data"))
    return _fig(
        s,
        "Hình 16.16 · Kiến trúc Exaquantum PIMS của Yokogawa được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: nhóm Exaquantum/web clients và Exaquantum/explorer clients nằm trên Intranet hoặc local area network, đi xuống khối server gồm Role-based view, Administration tools, PCS interface cùng Long-term archive, Historian và Real-time database, có nhánh Exaquantum/Batch, rồi tới ba lớp Exaquantum/PIMS server; dưới cùng là OPC servers nhận dữ liệu từ DCS's, PLC's, etc. và dữ liệu ngoài ERP, LIMS, etc. Biểu tượng máy tính và máy chủ trong ảnh được thay bằng ký hiệu vector rõ ràng.",
        "Figure 16.16 · Simplified vector redrawing of the Yokogawa Exaquantum PIMS architecture: Exaquantum/web clients and Exaquantum/explorer clients sit on an Intranet or local area network and feed a server panel with Role-based view, Administration tools, PCS interface, Long-term archive, Historian and Real-time database, with an Exaquantum/Batch branch, down to three stacked Exaquantum/PIMS servers and OPC servers taking data from DCS's, PLC's and external ERP and LIMS systems. The source artwork's detailed computer and server illustrations are replaced by clear vector symbols.",
        "Kiến trúc Exaquantum PIMS: web và explorer clients, khối server có role-based view và historian, ba PIMS server, OPC servers từ DCS và PLC.",
        "Exaquantum PIMS architecture with web and explorer clients, a role-based server panel, three PIMS servers and OPC data sources")
