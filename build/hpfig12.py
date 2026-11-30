# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 12 (PDF pp. 100-103).

Three simplified vector redrawings: the printed 'Proposed MVC modules' diagram
for a methanol plant (p. 100), the TOPNIR near-infrared diagnostics chart for
middle distillate pool management (p. 102) and the MTBE reactor/fractionator
control diagram (p. 103).  Each public function returns the standard 5-tuple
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
    o.append(_txt(340, 28, esc(en), 10.8, color=INK, weight="600"))
    o.append(_txt(340, 45, esc(sub), 7.4, color=GREY))


def _foot(o, h):
    o.append(_txt(340, h - 12,
                  esc("Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"),
                  6.8, color=GREY))


def _blk(x, y, w, h, label, hi=False, fill=None, size=7.6):
    """A small control block; `label` may contain newlines."""
    fill = fill or ("#dbeafe" if hi else "#eef3fb")
    stroke = BLUE if hi else INK
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    lines = label.split("\n")
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.5) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.5), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


def _menu(x, y, w, h, title, items, size=7.2):
    """A module box with a dark header and a bulleted variable list."""
    o = [_rect(x, y, w, h, fill="#fdfcf9", sw=1.2, stroke=INK)]
    o.append(_rect(x, y, w, 20, fill="#dbeafe", sw=1.0, stroke=INK))
    o.append(_txt(x + w / 2.0, y + 14, esc(title), 8.2, color=INK,
                  weight="600"))
    yy = y + 32
    for it in items:
        o.append(_txt(x + 9, yy, esc("• " + it), size, anchor="start",
                      color=INK))
        yy += size + 4.4
    return "".join(o)


def _rng(seed):
    """Small deterministic generator so the scatter is stable across runs."""
    st = [seed]

    def nxt():
        st[0] = (1103515245 * st[0] + 12345) & 0x7fffffff
        return st[0] / float(0x7fffffff)

    return nxt


def _cloud(o, L, R, T, B, x0, x1, n, seed, color, jitter=26):
    """A thinned diagonal band of NIR sample dots in plot coordinates."""
    rnd = _rng(seed)
    for _ in range(n):
        t = x0 + (x1 - x0) * rnd()
        px = L + 16 + t * (R - L - 44) + (rnd() - 0.5) * jitter
        py = B - 18 - t * (B - T - 42) + (rnd() - 0.5) * jitter
        o.append(_circle(px, py, 1.9, fill=color, sw=0, color=color))


# ------------------------------------------------------------------ 12.1
@_reg
def fig_f121():
    """Figure 12.1 - proposed MVC modules for the methanol plant (p. 100)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 386, fill="#eef4f8", sw=1.2, stroke="#b9c8d2"))
    _title(o, "PROPOSED MVC MODULES - METHANOL PLANT",
           "Simplified control hierarchy: economic optimizer, integrated control and reactor/converter modules")

    # economic optimizer and its objective line
    o.append(_rect(150, 64, 380, 28, fill="#dbeafe", sw=1.3, stroke=BLUE))
    o.append(_txt(340, 83, esc("Economic optimizer"), 9.4, color=INK,
                  weight="600"))
    o.append(_rect(150, 92, 380, 26, fill="#eef3fb", sw=1.1, stroke=INK))
    o.append(_txt(340, 109,
                  esc("Maximum profit=MeOH production revenue – fuel cost – others"),
                  7.6, color=INK))

    # two-way signal links from the optimizer down to each module
    for cx in (122, 317, 535):
        o.append(_arrow(cx, 118, cx, 152, sw=1.1, color=BLUE))
        o.append(_arrow(cx + 9, 152, cx + 9, 118, sw=1.0, color=GREY))
    o.append(_line(530, 118, 640, 118, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(640, 118, 640, 328, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(640, 328, 492, 328, sw=1.0, color=BLUE, dash="4 3"))

    o.append(_menu(32, 152, 180, 132, "Integrated control module",
                   ["Gas to primary reformer", "Syngas suct. press.",
                    "Inlet gas pressure", "Recirculator speed",
                    "Purge to feed gas", "Synloop pressure"]))
    o.append(_menu(232, 152, 170, 108, "Primary reformer",
                   ["Fuel pressure", "Fuel to north side",
                    "Fuel to south side", "Purge to fuelgas"]))
    o.append(_menu(422, 152, 226, 108, "MeOH converter",
                   ["Steam pressure in steam drum",
                    "Steam to primary reformer",
                    "300# steam press.", "85# steam press."]))
    o.append(_menu(300, 290, 190, 84, "Secondary reformer",
                   ["Inlet gas to 2nd reformer", "Oxygen flow",
                    "Steam injection"]))
    o.append(_arrow(317, 260, 360, 290, sw=1.0, color=GREY, dash="4 3"))

    o.append(_txt(340, 388,
                  esc("Solid blue: optimizer-to-module links   ·   "
                      "dashed: secondary-reformer link"),
                  6.9, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified proposed MVC modules diagram for a methanol plant "
                "with economic optimizer, integrated control module, primary "
                "reformer, methanol converter and secondary reformer"))
    return _fig(
        s,
        "Hình 12.1 · Sơ đồ các mô-đun MVC đề xuất cho nhà máy methanol, bản vẽ lại dạng vector và đã đơn giản hóa: trình tối ưu hóa kinh tế với mục tiêu ‘Maximum profit=MeOH production revenue – fuel cost – others’ nối với mô-đun điều khiển tích hợp, mô-đun cải tạo chính, mô-đun chuyển hóa MeOH và mô-đun cải tạo thứ cấp. Danh sách biến trong mỗi mô-đun được rút gọn để dễ đọc.",
        "Figure 12.1 · Simplified vector redrawing of the proposed MVC modules for a methanol plant: the economic optimizer with its ‘Maximum profit=MeOH production revenue – fuel cost – others’ objective linked to the integrated control module, primary reformer, MeOH converter and secondary reformer. The variable lists inside each module are shortened for legibility.",
        "Sơ đồ các mô-đun MVC đề xuất cho nhà máy methanol với trình tối ưu hóa kinh tế và bốn mô-đun điều khiển.",
        "Proposed MVC module map for a methanol plant with an economic optimizer and four control modules")


# ------------------------------------------------------------------ 12.2
@_reg
def fig_f122():
    """Figure 12.2 - printed TOPNIR NIR diagnostics chart (p. 102)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 386, fill="#fbfaf7", sw=1.2, stroke="#b9c8d2"))
    _title(o, "MIDDLE DISTILLATE POOL MANAGEMENT - NIR DIAGNOSTICS",
           "Simplified vector redrawing of the printed TOPNIR score plot")

    # screenshot-style window and title bar
    o.append(_rect(46, 60, 588, 288, fill="#e5eef5", sw=1.2, stroke="#9aa9b8"))
    o.append(_rect(46, 60, 588, 18, fill="#2f3b78", sw=0, stroke="#2f3b78"))
    o.append(_txt(54, 73,
                  esc("TOPNIR - DIAGNOSTICS (Gas oil and Light cycle Blends)"),
                  7.4, anchor="start", color="#ffffff"))
    o.append(_txt(624, 73, esc("KET+    54.79"), 7.2, anchor="end",
                  color="#ffffff"))

    L, R, T, B = 96.0, 556.0, 100.0, 300.0
    XT = ["760", "773", "785", "797", "809", "821"]
    YT = ["0.83170", "0.86048", "0.88717", "0.91386", "0.94054", "0.96725"]
    for i in range(6):
        x = L + i * (R - L) / 5.0
        y = B - i * (B - T) / 5.0
        o.append(_line(x, T, x, B, sw=0.6, color="#c9d2da", dash="2 3"))
        o.append(_line(L, y, R, y, sw=0.6, color="#c9d2da", dash="2 3"))
        o.append(_txt(x, B + 14, esc(XT[i]), 6.6, color=GREY))
        o.append(_txt(L - 7, y + 2.4, esc(YT[i]), 6.6, color=GREY,
                      anchor="end"))
    o.append(_rect(L, T, R - L, B - T, fill="#ffffff", sw=1.0, stroke=INK))

    # diagonal cloud: green (low) through yellow/orange to red (high)
    _cloud(o, L, R, T, B, 0.00, 0.42, 64, 11, GREEN)
    _cloud(o, L, R, T, B, 0.32, 0.68, 48, 23, "#d9a52b")
    _cloud(o, L, R, T, B, 0.60, 0.88, 26, 37, "#d98b2b")
    _cloud(o, L, R, T, B, 0.80, 1.00, 12, 53, RED)
    rnd = _rng(71)
    for _ in range(8):
        t = 0.25 + 0.55 * rnd()
        o.append(_circle(L + 16 + t * (R - L - 44) + (rnd() - 0.5) * 30,
                         B - 18 - t * (B - T - 42) + (rnd() - 0.5) * 26,
                         1.7, fill="#111111", sw=0, color="#111111"))
    # confidence contour around the main cluster
    o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" '
             'stroke="%s" stroke-width="0.9" stroke-dasharray="4 3" '
             'transform="rotate(-38 %s %s)"/>'
             % (_f(L + 168), _f(B - 104), _f(112), _f(38), "#7f8fa6",
                _f(L + 168), _f(B - 104)))
    o.append(_txt((L + R) / 2.0, B + 34, esc("Axiale"), 7.8, color=INK,
                  weight="600"))

    # colour bar as printed at the right of the screenshot
    o.append('<defs><linearGradient id="ket12" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#3aa655"/>'
             '<stop offset="0.42" stop-color="#e8c22a"/>'
             '<stop offset="0.72" stop-color="#e2892b"/>'
             '<stop offset="1" stop-color="#c0392b"/>'
             '</linearGradient></defs>')
    o.append('<rect x="%s" y="%s" width="14" height="%s" fill="url(#ket12)" '
             'stroke="%s" stroke-width="0.8"/>'
             % (_f(566), _f(T), _f(B - T), "#9aa9b8"))
    o.append(_txt(573, T - 8, esc("KET+"), 7.4, color=INK, weight="600"))
    o.append(_txt(586, T + 4, esc("54.79"), 6.8, color=GREY, anchor="start"))
    o.append(_txt(586, B + 2, esc("46.93"), 6.8, color=GREY, anchor="start"))

    o.append(_txt(340, 370,
                  esc("Dots: NIR sample spectra   ·   colour: KET+ quality "
                      "estimate   ·   dashed ellipse: calibration region"),
                  6.9, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified TOPNIR NIR diagnostics score plot for the middle "
                "distillate pool with diagonal sample scatter, confidence "
                "contour and KET+ colour scale"))
    return _fig(
        s,
        "Hình 12.2 · Biểu đồ chẩn đoán NIR của kho chất trung gian, bản vẽ lại dạng vector và đã đơn giản hóa từ ảnh chụp TOPNIR trong bản in: các chấm mẫu phổ NIR nằm dọc theo đường chéo từ xanh lá ở góc dưới bên trái đến đỏ ở góc trên bên phải, kèm đường bao tin cậy dạng elip và thang màu KET+ từ 54,79 đến 46,93. Các giá trị số trên hai trục được giữ theo ảnh in; số chấm được rút gọn để dễ đọc.",
        "Figure 12.2 · Simplified vector redrawing of the printed TOPNIR NIR diagnostics screenshot for the middle distillate pool: sample spectra form a diagonal green-to-red scatter with an elliptical confidence contour and a KET+ colour scale from 54.79 to 46.93. The printed numeric axis values are retained and the number of dots is thinned for legibility.",
        "Biểu đồ phân tán NIR của kho chất trung gian với thang màu KET+ từ 54,79 đến 46,93.",
        "Middle distillate NIR scatter chart with a KET+ colour scale from 54.79 to 46.93")


# ------------------------------------------------------------------ 12.3
@_reg
def fig_f123():
    """Figure 12.3 - MTBE reactor and fractionator control (p. 103)."""
    w, h = 680, 430
    o = [_defs()]
    o.append(_rect(14, 12, 652, 386, fill="#eef4f8", sw=1.2, stroke="#b9c8d2"))
    _title(o, "MTBE - REACTOR AND FRACTIONATOR CONTROL",
           "Simplified advanced-control schematic for the reactor and fractionation train")

    # three printed feeds into the reactor
    for yy, lab in ((134, "Methanol feed"), (164, "Mixed butenes feed"),
                    (194, "Methanol recycle")):
        o.append(_txt(36, yy - 6, esc(lab), 7.4, anchor="start", color=INK))
        o.append(_arrow(38, yy, 188, yy, sw=1.4, color=INK))

    # reactor vessel
    o.append(_rect(190, 116, 130, 112, fill="#fdfcf9", sw=1.5, stroke=INK))
    o.append(_txt(255, 164, esc("MTBE"), 10.6, color=INK, weight="600"))
    o.append(_txt(255, 182, esc("reactor(s)"), 9.2, color=INK, weight="600"))

    # reactor-side control blocks and their signal links
    o.append(_blk(190, 70, 124, 38, "Reactor temperature\ncontrol", hi=True,
                  size=7.2))
    o.append(_blk(326, 70, 124, 38, "Residence time\ncontrol", hi=True,
                  size=7.2))
    o.append(_arrow(252, 108, 252, 116, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(388, 108, 388, 116, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_blk(170, 250, 158, 46,
                  "Methanol-to-isobutylene\nratio control", hi=True, size=7.2))
    o.append(_blk(170, 304, 158, 46, "Feedrate maximization\ncontrol",
                  hi=True, size=7.2))
    o.append(_arrow(232, 250, 232, 228, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(262, 304, 262, 228, sw=1.0, color=BLUE, dash="4 3"))

    # reactor outlet, exchanger and conversion-rate control
    o.append(_arrow(320, 172, 344, 172, sw=1.4, color=INK))
    o.append(_circle(356, 172, 11, fill="#ffffff", sw=1.1, color=INK))
    o.append(_line(350, 166, 362, 178, sw=0.9, color=INK))
    o.append(_line(350, 178, 362, 166, sw=0.9, color=INK))
    o.append(_arrow(367, 172, 438, 172, sw=1.4, color=INK))
    o.append(_blk(344, 250, 90, 46, "Conversion\nrate control", hi=True,
                  size=7.2))
    o.append(_arrow(389, 250, 389, 190, sw=1.0, color=BLUE, dash="4 3"))

    # fractionator column and its three control blocks
    o.append(_rect(440, 104, 100, 190, fill="#fdfcf9", sw=1.4, stroke=INK))
    o.append(_txt(490, 196, esc("Fractionator"), 8.6, color=INK,
                  weight="600"))
    o.append(_blk(444, 70, 110, 32, "Extractor water\ncontrol", size=7.0))
    o.append(_blk(566, 112, 92, 44, "MTBE composition\ncontrol", size=7.0))
    o.append(_blk(566, 224, 92, 50, "Methanol\nfractionator\ncontrol",
                  size=7.0))
    o.append(_arrow(499, 102, 499, 104, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(540, 140, 566, 140, sw=1.0, color=BLUE, dash="4 3"))
    o.append(_arrow(540, 250, 566, 250, sw=1.0, color=BLUE, dash="4 3"))

    # products and recycle line
    o.append(_arrow(540, 276, 562, 276, sw=1.2, color=INK))
    o.append(_txt(566, 279, esc("MTBE product"), 7.0, anchor="start",
                  color=INK))
    o.append(_arrow(540, 296, 562, 296, sw=1.2, color=INK))
    o.append(_txt(566, 299, esc("Butenes"), 7.0, anchor="start", color=INK))
    o.append(_arrow(446, 360, 168, 360, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(340, 374, esc("Recycle methanol"), 7.0, color=GREY))

    o.append(_txt(340, 388,
                  esc("Solid: process flow   ·   dashed blue: control signals"),
                  6.8, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Simplified MTBE reactor and fractionator control diagram "
                "with feed streams, exchanger, fractionator, product lines "
                "and advanced-control blocks"))
    return _fig(
        s,
        "Hình 12.3 · Sơ đồ điều khiển tiên tiến cho thiết bị MTBE, bản vẽ lại dạng vector và đã đơn giản hóa: ba dòng cấp liệu methanol, buten hỗn hợp và methanol tuần hoàn vào lò phản ứng MTBE, sau đó qua bộ trao đổi nhiệt tới tháp phân đoạn; các khối điều khiển gồm nhiệt độ lò phản ứng, thời gian lưu, tỷ lệ methanol trên isobutylene, tối đa hóa nạp liệu, độ chuyển hóa, nước chiết, thành phần sản phẩm MTBE và tháp methanol. Nhãn thiết bị được rút gọn để dễ đọc.",
        "Figure 12.3 · Simplified vector redrawing of the advanced-control schematic for an MTBE unit: methanol, mixed butenes and recycle methanol feeds enter the MTBE reactor(s), pass through an exchanger to the fractionator, with control blocks for reactor temperature, residence time, methanol-to-isobutylene ratio, feedrate maximization, conversion rate, extractor water, MTBE composition and the methanol fractionator. Equipment labels are shortened for legibility.",
        "Sơ đồ điều khiển lò phản ứng và tháp phân đoạn MTBE với các khối điều khiển tiên tiến.",
        "MTBE reactor and fractionator control schematic with advanced-control blocks")
