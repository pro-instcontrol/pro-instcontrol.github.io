# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 10 (PDF pp. 84-93).

Three simplified vector redrawings: the printed near-infrared absorbance chart
(p. 84), the hydrotreating advanced-control diagram (p. 91) and the hydrotreating
catalyst-monitoring data-flow diagram (p. 92).  Each public function returns the
standard 5-tuple ``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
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
    o.append(_txt(340, 22, esc(en), 11.2, color=INK, weight="600"))
    o.append(_txt(340, 38, esc(sub), 7.4, color=GREY))


def _foot(o, h):
    o.append(_txt(340, h - 10,
                  esc("Simplified vector redrawing — Hydrocarbon Processing, APCS 2005"),
                  6.8, color=GREY))


def _bubble(cx, cy, s, color=BLUE, r=9.5, size=7.2):
    return (_circle(cx, cy, r, fill="#ffffff", sw=1.1, color=color)
            + _txt(cx, cy + size * 0.36, esc(s), size, color=color, weight="600"))


def _valve(cx, cy, color=INK):
    return (_poly([(cx - 8, cy - 6), (cx - 8, cy + 6), (cx, cy)],
                  fill="#b8bfc6", sw=0.9, color=color, close=True)
            + _poly([(cx + 8, cy - 6), (cx + 8, cy + 6), (cx, cy)],
                    fill="#b8bfc6", sw=0.9, color=color, close=True))


def _block(x, y, w, h, lines, fill="#dbeafe", stroke=BLUE, size=7.4, hi=True):
    """Labelled controller/data block; `lines` may be a string or a list."""
    lines = lines if isinstance(lines, (list, tuple)) else [lines]
    o = [_rect(x, y, w, h, fill=fill, sw=1.1, stroke=stroke)]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.3) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.3), esc(ln), size,
                      color=INK, weight="600" if hi else ""))
    return "".join(o)


# ------------------------------------------------------------------ 10.1
@_reg
def fig_f101():
    """Figure 10.1 - simplified NIR absorbance / wave-number spectra chart."""
    w, h = 680, 396
    L, R, T, B = 92.0, 636.0, 96.0, 320.0
    o = [_defs()]
    o.append(_rect(8, 8, 664, h - 16, fill="#fbfaf7", sw=1.1, stroke="#b9c8d2"))
    _title(o, "NIR SPECTRA - ABSORBANCE / WAVE NUMBER",
           "Simplified redrawing of the printed chart on PDF p. 84")

    o.append(_rect(L, T, R - L, B - T, fill="#ffffff", sw=1.0, stroke=INK))
    for wn in (8000, 7000, 6000, 5000, 4000):
        px = L + (8000 - wn) / 4000.0 * (R - L)
        o.append(_line(px, T, px, B, sw=0.6, color="#c9d2da", dash="3 3"))
        o.append(_line(px, B, px, B + 4, sw=0.8))
        o.append(_txt(px, B + 15, esc(str(wn)), 6.8, color=GREY))
    for v in (0.0, 0.5, 1.0):
        py = B - v * (B - T)
        o.append(_line(L, py, R, py, sw=0.6, color="#c9d2da", dash="3 3"))
        o.append(_line(L - 4, py, L, py, sw=0.8))
        o.append(_txt(L - 8, py + 2.4, esc("%.1f" % v), 6.8,
                      color=GREY, anchor="end"))
    o.append(_txt((L + R) / 2, B + 33,
                  esc("Absorbance/wave number (cm-1)"), 7.6,
                  color=INK, weight="600"))
    o.append(_txt(28, (T + B) / 2, esc("Absorbance"), 7.4, color=GREY,
                  weight="600"))

    # Deterministic spectral curves: a sloping baseline plus two broad bands.
    def _spectrum(base, peak, color):
        pts = []
        for i in range(181):
            t = i / 180.0
            v = (base + 0.42 * (1.0 - t)
                 + peak * math.exp(-((t - 0.52) / 0.040) ** 2)
                 + 0.72 * math.exp(-((t - 0.925) / 0.020) ** 2)
                 + 0.012 * math.sin(38.0 * t))
            v = min(v, 1.16)
            pts.append((L + t * (R - L), B - v * (B - T)))
        return _poly(pts, color=color, sw=1.5)

    o.append(_spectrum(0.63, 0.16, GREEN))
    o.append(_spectrum(0.55, 0.13, "#2f9e9e"))
    o.append(_spectrum(0.43, 0.22, RED))
    o.append(_spectrum(0.18, 0.31, BLUE))
    o.append(_spectrum(0.07, 0.26, INK))

    for x, y, lab, color, anchor in (
            (R - 8, T + 12, "1st CH combination bands", GREY, "end"),
            (L + 152, T + 58, "High vacuum flashed residue", GREEN, "start"),
            (L + 112, T + 108, "Bitumen", RED, "start"),
            (L + 96, B - 44, "Crude", BLUE, "start"),
            (L + 34, B - 17, "HV gas oil", INK, "start")):
        o.append(_txt(x, y, esc(lab), 7.2, color=color,
                      anchor=anchor, weight="600"))

    for i, (lab, yy) in enumerate((("NIR", T + 66), ("Visible", T + 108))):
        o.append(_rect(20, yy - 13, 60, 24, fill="#dbeafe", sw=1.0, stroke=BLUE))
        o.append(_txt(50, yy + 3, esc(lab), 7.6, color=BLUE, weight="600"))
        o.append(_arrow(82, yy, L + 12, yy, sw=1.2, color=BLUE))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("NIR absorbance versus wave-number chart for bitumen, crude, "
                "HV gas oil and high vacuum flashed residue"))
    return _fig(
        s,
        "Hình 10.1 · Đồ thị phổ hấp thụ theo số sóng (cm−1) được vẽ lại từ trang 84: các đường cong "
        "cho bitum, dầu thô, dầu khí HV và phần cặn chớp chân không cao, với các vùng phổ được gắn "
        "nhãn ‘1st CH combination bands’, ‘NIR’ và ‘Visible’. Đây là bản vẽ lại dạng vector, đã "
        "đơn giản hóa; số đường cong và nhãn được rút gọn để dễ đọc.",
        "Figure 10.1 · Simplified redrawing of the p. 84 absorbance versus wave-number (cm−1) "
        "chart: curves for bitumen, crude, HV gas oil and high vacuum flashed residue, with the "
        "printed labels ‘1st CH combination bands’, ‘NIR’ and ‘Visible’. This is a simplified "
        "vector redrawing; the number of curves and labels is reduced for legibility.",
        "Đồ thị phổ NIR với các đường cong bitum, dầu thô, dầu khí HV và cặn chớp chân không, trục "
        "số sóng từ 8.000 đến 4.000 cm−1.",
        "NIR spectra chart with bitumen, crude, HV gas oil and vacuum-flashed residue curves, "
        "wave-number axis from 8,000 to 4,000 cm−1")


# ------------------------------------------------------------------ 10.2
@_reg
def fig_f102():
    """Figure 10.2 - simplified hydrotreating advanced-control diagram."""
    w, h = 680, 478
    o = [_defs()]
    o.append(_rect(8, 8, 664, h - 16, fill="#fbfaf7", sw=1.1, stroke="#b9c8d2"))
    _title(o, "HYDROTREATING - ADVANCED CONTROL",
           "Simplified redrawing of the printed control diagram on PDF p. 91")

    # Feed, flow meter, valve, furnace and recycle hydrogen.
    o.append(_arrow(34, 214, 276, 214, sw=1.5))
    o.append(_txt(52, 205, esc("Feed"), 7.8, color=INK, weight="600"))
    o.append(_bubble(104, 214, "FT"))
    o.append(_valve(176, 214))
    o.append(_rect(212, 118, 66, 34, fill="#ffffff", sw=1.1, stroke=INK))
    o.append(_txt(245, 126, esc("Furnace"), 7.0, color=INK, weight="600"))
    o.append(_path("M245,152 L245,214", color=INK, sw=1.2))
    o.append(_path("M245,214 L280,214 L280,174", color=INK, sw=1.2))
    o.append(_arrow(200, 186, 212, 152, sw=1.2))
    o.append(_txt(166, 182, esc("Fuel"), 7.2, color=GREY))
    o.append(_bubble(236, 180, "TC"))
    o.append(_arrow(650, 100, 574, 100, sw=1.4))
    o.append(_txt(612, 91, esc("Recycle H2"), 7.6, color=INK, weight="600"))
    o.append(_bubble(556, 100, "AX"))
    o.append(_arrow(540, 100, 488, 100, sw=1.4))
    o.append(_bubble(470, 100, "FC"))
    o.append(_path("M470,100 L370,100 L370,142 L322,142 L322,170",
                   color=INK, sw=1.2))
    o.append(_txt(486, 88, esc("SP"), 6.8, color=GREY))

    # Three-bed reactor.
    o.append(_rect(280, 170, 58, 190, fill="#ffffff", sw=1.3, stroke=INK))
    for a, b in ((202, 236), (254, 288), (306, 340)):
        o.append(_line(284, a, 334, b, sw=1.2))
        o.append(_line(284, b, 334, a, sw=1.2))
    o.append(_arrow(309, 360, 309, 392, sw=1.5))
    o.append(_txt(309, 404, esc("Hydrotreated product"), 7.4,
                  color=INK, weight="600"))

    # Quench valves and temperature transmitters/controllers.
    for qy in (244, 296):
        o.append(_valve(354, qy))
        o.append(_arrow(338, qy, 346, qy, sw=1.0))
    for ty in (219, 271, 323):
        o.append(_bubble(378, ty, "TT"))
        o.append(_arrow(338, ty + 5, 368, ty, sw=1.0, color=BLUE, dash="3 2"))

    # Controller blocks.
    o.append(_block(28, 286, 104, 34, "Feed\nmaximization control"))
    o.append(_block(426, 78, 116, 28, "H2 to oil ratio control"))
    o.append(_block(426, 126, 116, 28, "Hydrogen-to-oil control"))
    o.append(_block(566, 194, 92, 28, "Bed outlet\ntemp. control"))
    o.append(_block(426, 190, 116, 28, "Bed 1 outlet\ntemp. control"))
    o.append(_block(426, 234, 116, 28, "Bed 2 outlet\ntemp. control"))
    o.append(_block(426, 278, 116, 28, "Bed 3 outlet\ntemp. control"))
    o.append(_block(426, 326, 116, 28, "Reactor severity control"))
    o.append(_block(426, 364, 116, 28, "Reactor constraint control"))
    o.append(_block(552, 364, 106, 28, "Bed temp. profile control"))
    o.append(_block(426, 408, 232, 36, "Multivariable model-based controller"))

    # Inputs and signal links (dashed blue lines).
    o.append(_block(16, 344, 108, 24, "Severity SP", fill="#f1f5f9",
                    stroke="#9aa9b8", size=7.0, hi=False))
    o.append(_block(16, 376, 108, 26, "Desired bed temp. profile",
                    fill="#f1f5f9", stroke="#9aa9b8", size=6.8, hi=False))
    o.append(_block(16, 410, 290, 46,
                    ["Constraints", "Quench valve positions, bed temperatures,",
                     "furnace firing, etc."],
                    fill="#f1f5f9", stroke="#9aa9b8", size=6.8, hi=False))
    for x1, y1, x2, y2 in (
            (132, 302, 280, 214), (132, 356, 426, 340),
            (132, 388, 426, 378), (306, 433, 426, 426),
            (484, 118, 484, 190), (484, 154, 484, 190),
            (484, 304, 484, 326), (484, 342, 484, 364),
            (484, 392, 542, 408), (658, 208, 542, 216)):
        o.append(_arrow(x1, y1, x2, y2, sw=1.0, color=BLUE, dash="4 3"))

    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Hydrotreating reactor with three beds, advanced-control blocks "
                "and the multivariable model-based controller"))
    return _fig(
        s,
        "Hình 10.2 · Sơ đồ điều khiển tiên tiến cho lò hydrotreating được vẽ lại từ trang 91: liệu "
        "đi qua đồng hồ lưu lượng và van vào lò gia nhiệt rồi đến tháp phản ứng ba giường, với các "
        "khối điều khiển H2/oil ratio, hydrogen-to-oil, nhiệt độ đầu ra từng giường, độ nghiêm "
        "ngặt, ràng buộc và bộ điều khiển đa biến dựa trên mô hình. Đây là bản vẽ lại dạng vector, "
        "đã đơn giản hóa; đường tín hiệu và nhãn được rút gọn.",
        "Figure 10.2 · Simplified redrawing of the p. 91 hydrotreating advanced-control diagram: "
        "feed passes a flow meter and valve into a furnace and a three-bed reactor, with blocks "
        "for H2-to-oil ratio, hydrogen-to-oil, individual bed outlet temperatures, severity, "
        "constraints and the multivariable model-based controller. This is a simplified vector "
        "redrawing; signal lines and labels are reduced.",
        "Sơ đồ lò hydrotreating ba giường với các khối điều khiển tiên tiến và bộ điều khiển đa biến.",
        "Three-bed hydrotreating reactor with advanced-control blocks and a multivariable "
        "model-based controller")


# ------------------------------------------------------------------ 10.3
@_reg
def fig_f103():
    """Figure 10.3 - simplified hydrotreating catalyst-monitoring data flow."""
    w, h = 680, 356
    o = [_defs()]
    o.append(_rect(8, 8, 664, h - 16, fill="#fbfaf7", sw=1.1, stroke="#b9c8d2"))
    _title(o, "HYDROTREATING CATALYST MONITORING - DATA FLOW",
           "Simplified redrawing of the printed diagram on PDF p. 92")

    def _site(x, y, bw, bh, title, detail, fill="#f1f5f9", stroke="#9aa9b8"):
        z = [_rect(x, y, bw, bh, fill=fill, sw=1.2, stroke=stroke,
                   dash="5 3")]
        lines = [title] + detail
        cy = y + bh / 2.0 - (len(lines) - 1) * 9.0 / 2.0 + 2.6
        for i, ln in enumerate(lines):
            z.append(_txt(x + bw / 2.0, cy + i * 9.0, esc(ln), 7.8 if i == 0 else 7.0,
                          color=INK, weight="600" if i == 0 else ""))
        return "".join(z)

    o.append(_site(24, 158, 158, 104, "Oil refinery",
                   ["Onsite data sources:", "DCS, PLC, lab,", "database, etc."]))
    o.append(_site(228, 176, 112, 62, "Secure VPN", ["connection"]))
    o.append(_site(388, 158, 196, 104, "Industrial Evolution",
                   ["data center", "Real-time database,",
                    "catalyst vendor application(s)"]))
    o.append(_site(418, 54, 190, 68, "Authorized catalyst vendor(s)",
                   ["remote analysis and support"]))
    o.append(_site(32, 54, 226, 68, "AnyWhere/AnyTime",
                   ["hydrotreating catalyst monitor"]))
    for cx, cy in ((266, 207), (392, 207)):
        o.append(_rect(cx - 11, cy - 16, 22, 32, fill="#ffffff", sw=1.0,
                       stroke=BLUE))
        o.append(_path("M%s,%s L%s,%s L%s,%s Z"
                       % (_f(cx - 6), _f(cy - 3), _f(cx), _f(cy + 6),
                          _f(cx + 6), _f(cy - 3)),
                       fill="#dbeafe", sw=0.8, color=BLUE))
    o.append(_arrow(182, 210, 226, 210, sw=1.4))
    o.append(_arrow(340, 210, 386, 210, sw=1.4))
    o.append(_arrow(486, 158, 486, 124, sw=1.4, color=GREY, dash="5 3"))
    o.append(_arrow(504, 124, 504, 158, sw=1.4, color=GREY, dash="5 3"))
    o.append(_path("M470,54 C470,26 250,26 210,54", color=GREY, sw=1.3,
                   dash="5 3"))
    o.append('<path d="M210,54 L218,48 L218,60 Z" fill="%s" stroke="none"/>'
             % GREY)
    o.append(_txt(340, 296,
                  esc("Secure hosting and proprietary performance calculations - "
                      "browser-based, with no onsite software"),
                  7.2, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Secure hydrotreating catalyst-monitoring data flow from the refinery "
                "through a VPN to the Industrial Evolution data center and catalyst vendors"))
    return _fig(
        s,
        "Hình 10.3 · Sơ đồ dòng dữ liệu giám sát xúc tác hydrotreating được vẽ lại từ trang 92: "
        "nhà máy lọc dầu gửi dữ liệu qua kết nối VPN bảo mật đến trung tâm dữ liệu Industrial "
        "Evolution, nơi các đơn vị cấp phép xúc tác được ủy quyền truy cập qua trình duyệt với "
        "công cụ ‘AnyWhere/AnyTime’. Đây là bản vẽ lại dạng vector, đã đơn giản hóa; các biểu "
        "tượng và nhãn được rút gọn.",
        "Figure 10.3 · Simplified redrawing of the p. 92 catalyst-monitoring data-flow diagram: "
        "the oil refinery sends data over a secure VPN connection to the Industrial Evolution "
        "data center, where authorized catalyst vendors use a browser-based "
        "‘AnyWhere/AnyTime’ monitor. This is a simplified vector redrawing; icons and labels are "
        "reduced.",
        "Dòng dữ liệu giám sát xúc tác từ nhà máy lọc dầu qua VPN đến trung tâm dữ liệu và các "
        "đơn vị cấp phép xúc tác.",
        "Catalyst-monitoring data flow from an oil refinery through a VPN to a data center and "
        "authorized catalyst vendors")
