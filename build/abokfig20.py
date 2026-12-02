# -*- coding: utf-8 -*-
"""Vector figures 20-1 to 20-3 for ABOK Topic 20, Process Safety and
Safety Instrumented Systems (Paul Gruhn).

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp. 250-252.  The three printed figures are redrawn as clean SVG vector
art with bilingual VI/EN labels; no raster images are used.  Every callable
returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _ellipse, _fig, _f,
                  _line, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f()
    return f


# The ampersand entity is assembled from its code point so this source keeps
# zero raw ampersands while the generated SVG stays XML-valid.
AMP = chr(38) + "amp;"


def esc(s):
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP)
    return s.replace(chr(1), AMP)


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One escaped text element."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _conn(points, arrow=True, sw=1.0, color=INK, dash=""):
    d = "M" + " L".join("%s %s" % (_f(x), _f(y)) for x, y in points)
    da = (' stroke-dasharray="%s"' % dash) if dash else ""
    mk = ' marker-end="url(#a6)"' if arrow else ""
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s%s/>'
            % (d, color, sw, da, mk))


def _lbox(x, y, w, h, lines, fill="#eef3fb", fs=6.4, sw=1.0, stroke=INK):
    """A labelled flowchart box; each line is already VI or EN text."""
    o = [_rect(x, y, w, h, fill=fill, sw=sw, stroke=stroke)]
    n = len(lines)
    step = fs + 1.7
    top = y + h / 2.0 - (n - 1) * step / 2.0 + fs * 0.34
    for i, ln in enumerate(lines):
        col = GREY if (n == 2 and i == 1) else INK
        o.append(T(x + w / 2.0, top + i * step, ln, fs, color=col))
    return "".join(o)


def _finish(h, body, cap_vi, cap_en, aria_vi, aria_en):
    return _fig(svg(680, h, "".join(body), esc(aria_vi + " — " + aria_en)),
                cap_vi, cap_en, aria_vi, aria_en)


# ------------------------------------------------------------------ 20-1
@_reg
def fig_f201():
    """Figure 20-1 · SIS Design Life Cycle."""
    o = [_defs()]
    o.append(T(340, 20, "Vòng đời thiết kế SIS / SIS Design Life Cycle",
               9.6, weight="600"))

    # Legend samples: unshaded means no detailed requirements, shaded means
    # detailed requirements are called out in the printed standard.
    o.append(_lbox(16, 44, 124, 30,
                   ["Không nêu yêu cầu chi tiết", "No detailed requirements given"],
                   fill="#ffffff", fs=6.1))
    o.append(_lbox(16, 82, 124, 30,
                   ["Có yêu cầu chi tiết", "Detailed requirements given"],
                   fill="#e9e3d6", fs=6.1))

    # Main detailed chain.
    o.append(_lbox(194, 48, 124, 44,
                   ["Phân tích mối nguy và rủi ro (8)",
                    "Hazard %s Risk Analysis (8)" % AMP], fill="#ffffff"))
    o.append(_arrow(256, 92, 256, 110, sw=1.0))
    o.append(_lbox(194, 110, 124, 44,
                   ["Phân bổ các lớp an toàn (9)",
                    "Allocation of Safety Layers (9)"], fill="#ffffff"))
    o.append(_arrow(256, 154, 256, 172, sw=1.0))
    o.append(_lbox(194, 172, 124, 44,
                   ["Soạn thảo đặc tả an toàn (10 %s 12)" % AMP,
                    "Develop Safety Req’s Spec (10 %s 12)" % AMP],
                   fill="#e9e3d6", fs=6.1))
    o.append(_arrow(256, 216, 256, 234, sw=1.0))
    o.append(_lbox(194, 234, 124, 44,
                   ["Thiết kế và kỹ thuật (11 %s 12)" % AMP,
                    "Design %s Engineering (11 %s 12)" % (AMP, AMP)],
                   fill="#e9e3d6", fs=6.1))
    o.append(_arrow(256, 278, 256, 294, sw=1.0))

    # Side branch off the allocation step, rejoining the lower junction.
    o.append(_lbox(38, 190, 140, 48,
                   ["Biện pháp giảm rủi ro khác (9)",
                    "Other Means of Risk Reduction (9)"], fill="#ffffff", fs=6.2))
    o.append(_conn([(194, 132), (108, 132), (108, 190)]))
    o.append(_conn([(108, 238), (108, 294), (256, 294)], arrow=False))

    # Connector up into the installation column.
    o.append(_conn([(256, 294), (368, 294), (368, 112), (386, 112)]))

    # Second column: installation through decommissioning.
    o.append(_lbox(386, 92, 120, 56,
                   ["Lắp đặt, chạy thử, xác nhận (14 %s 15)" % AMP,
                    "Installation, Commissioning",
                    "%s Validation (14 %s 15)" % (AMP, AMP)],
                   fill="#e9e3d6", fs=6.1))
    o.append(_arrow(446, 148, 446, 164, sw=1.0))
    o.append(_lbox(386, 164, 120, 44,
                   ["Vận hành và bảo trì (16)",
                    "Operations %s Maintenance (16)" % AMP], fill="#e9e3d6"))
    o.append(_arrow(446, 208, 446, 222, sw=1.0))
    o.append(_lbox(386, 222, 120, 40,
                   ["Sửa đổi (17)", "Modification (17)"], fill="#e9e3d6"))
    o.append(_arrow(446, 262, 446, 276, sw=1.0))
    o.append(_lbox(386, 276, 120, 40,
                   ["Ngừng hoạt động (18)", "Decommission (18)"], fill="#e9e3d6"))

    # Return loop from decommission back to the top of this column.
    o.append(_conn([(506, 296), (522, 296), (522, 72), (446, 72), (446, 92)]))

    # Right-hand boxed column of steps performed throughout.
    o.append(_rect(536, 44, 132, 288, fill="#ffffff", sw=1.1))
    o.append(T(602, 58, "Các bước thực hiện", 7.6, weight="600"))
    o.append(T(602, 70, "xuyên suốt", 7.6, weight="600"))
    o.append(T(602, 82, "Steps performed throughout", 6.4, color=GREY))
    o.append(_lbox(544, 94, 116, 80,
                   ["Quản lý, đánh giá,", "kiểm toán (5)",
                    "Management,", "Assessment, Auditing (5)"],
                   fill="#e9e3d6", fs=6.2))
    o.append(_lbox(544, 206, 116, 56,
                   ["Xác minh (7)", "Verification (7)"], fill="#e9e3d6"))

    return _finish(
        348, o,
        "Hình 20-1 · Vòng đời thiết kế hệ thống an toàn [với số điều khoản từ "
        "ANSI/ISA-84.00.01-2004 Parts 1-3 (IEC 61511 Parts 1 through 3 Mod) - "
        "Functional Safety: Safety Instrumented Systems for the Process Industry Sector]",
        "Figure 20-1 · SIS Design Life Cycle [with Clause Numbers from "
        "ANSI/ISA-84.00.01-2004 Parts 1-3 (IEC 61511 Parts 1 through 3 Mod) - "
        "Functional Safety: Safety Instrumented Systems for the Process Industry Sector]",
        "Sơ đồ vòng đời thiết kế SIS gồm phân tích mối nguy, phân bổ lớp an toàn, "
        "soạn đặc tả, thiết kế, lắp đặt, vận hành, sửa đổi và ngừng hoạt động, "
        "cùng các bước quản lý, đánh giá, kiểm toán và xác minh xuyên suốt",
        "Flowchart of the SIS design life cycle from hazard analysis through layer "
        "allocation, specification, engineering, installation, operation, modification "
        "and decommissioning, with management, assessment, auditing and verification "
        "performed throughout")


# ------------------------------------------------------------------ 20-2
@_reg
def fig_f202():
    """Figure 20-2 · Multiple Independent Protection Layers."""
    o = [_defs()]
    o.append(T(340, 18,
               "Nhiều lớp bảo vệ độc lập / Multiple Independent Protection Layers",
               9.4, weight="600"))

    # Seven nested protection rings around the central process, all sharing
    # a common lower tangent exactly as on the printed page.
    layers = [
        (258, 124, "Ứng phó khẩn cấp cộng đồng", "Community Emergency Response"),
        (232, 112, "Ứng phó khẩn cấp nhà máy", "Plant Emergency Response"),
        (204, 100, "Bảo vệ vật lý (đê bao)", "Physical Protection (Dikes)"),
        (176, 88, "Bảo vệ vật lý (thiết bị xả áp)",
         "Physical Protection (Relief Devices)"),
        (148, 76, "Hệ thống an toàn bằng thiết bị đo", "Safety Instrumented System"),
        (120, 64, "Báo động, can thiệp của người vận hành",
         "Alarms, Operator Intervention"),
        (92, 52, "Điều khiển quá trình cơ bản", "Basic Process Control"),
        (68, 40, "Quá trình", "Process"),
    ]
    for i, (rx, ry, vi, en) in enumerate(layers):
        fill = "#eef3fb" if i == len(layers) - 1 else (
            "#f5f4f0" if i % 2 == 0 else "#ffffff")
        o.append(_ellipse(340, 296 - ry, rx, ry, fill=fill, sw=1.05))
    for rx, ry, vi, en in layers:
        y = 296 - 1.78 * ry
        o.append(T(340, y, vi, 6.0))
        o.append(T(340, y + 8, en, 6.8, weight="600"))

    # Small vessel and instrument loop at the centre.
    o += [_ellipse(316, 254, 11, 3, fill="#e9e3d6"),
          _rect(305, 254, 22, 32, fill="#e9e3d6"),
          _ellipse(316, 286, 11, 3, fill="#e9e3d6"),
          _line(316, 254, 316, 244, sw=0.9),
          _line(316, 244, 348, 244, sw=0.9),
          _circle(332, 244, 4, fill="#ffffff"),
          _circle(348, 244, 4, fill="#ffffff"),
          _line(348, 244, 376, 244, sw=0.9),
          _line(376, 244, 376, 256, sw=0.9),
          _rect(368, 256, 16, 14, fill="#ffffff", sw=0.9),
          _arrow(368, 263, 342, 263, sw=0.9),
          _poly([(328, 259), (336, 263), (328, 267)],
                fill="#ffffff", sw=0.9, close=True)]

    # The printed risk-reduction product as a five-cell equation strip.
    values = ["1 / year", "* 1 / 10", "* 1 / 10", "* 1 / 100", "= 1 / 10,000"]
    vi_labs = ["Tần suất sự kiện khởi phát", "Giảm rủi ro của BPCS",
               "Giảm rủi ro của người vận hành", "Giảm rủi ro của van xả",
               "Giảm rủi ro tổng thể"]
    en_labs = ["Initiating event frequency", "BPCS risk reduction",
               "Operator risk reduction", "Relief valve risk reduction",
               "Overall risk reduction"]
    for i in range(5):
        x = 40 + i * 120
        o.append(_rect(x, 316, 120, 24, fill="#eef3fb", sw=1.0))
        o.append(T(x + 60, 332, values[i], 9, weight="600"))
        o.append(_rect(x, 340, 120, 34, fill="#ffffff", sw=1.0))
        o.append(T(x + 60, 353, vi_labs[i], 6.0))
        o.append(T(x + 60, 364, en_labs[i], 6.2, color=GREY))

    return _finish(
        392, o,
        "Hình 20-2 · Nhiều lớp bảo vệ độc lập",
        "Figure 20-2 · Multiple Independent Protection Layers",
        "Bảy vòng tròn đồng tâm bao quanh quá trình, từ điều khiển cơ bản, báo động, "
        "hệ thống an toàn, thiết bị xả, đê bao đến ứng phó khẩn cấp của nhà máy và "
        "cộng đồng, kèm dãy năm ô biểu diễn tích giảm rủi ro",
        "Seven concentric rings around the process, from basic control, alarms and "
        "the safety instrumented system through relief devices, dikes and emergency "
        "response, with a five-cell strip showing the risk reduction product")


# ------------------------------------------------------------------ 20-3
@_reg
def fig_f203():
    """Figure 20-3 · Risk Reduction Provided by Each Protection Layer."""
    o = [_defs()]
    o.append(T(340, 18,
               "Giảm rủi ro theo từng lớp bảo vệ / "
               "Risk Reduction Provided by Each Protection Layer",
               9.2, weight="600"))

    # The two vertical references.
    o.append(_line(150, 96, 150, 268, sw=1.1))
    o.append(_line(600, 96, 600, 268, sw=1.1))
    o.append(T(150, 62, "Mức rủi ro chấp nhận được", 7.2, color=GREY))
    o.append(T(150, 73, "Tolerable Risk Level", 7.6, weight="600"))
    o.append(T(600, 62, "Rủi ro vốn có trong quá trình", 7.2, color=GREY))
    o.append(T(600, 73, "Risk inherent in the process", 7.6, weight="600"))

    # Five left-pointing banner arrows; English order right to left is
    # BPCS, Alarms, SIS, Mech, Other.
    arrows = [
        (192, "Khác", "Other", "#ffffff"),
        (278, "Cơ khí", "Mech", "#f1f0ec"),
        (364, "Hệ thống an toàn", "SIS", "#ffffff"),
        (450, "Báo động", "Alarms", "#f1f0ec"),
        (536, "Điều khiển quá trình", "BPCS", "#ffffff"),
    ]
    cy = 150
    for cx, vi, en, fill in arrows:
        pts = [(cx - 40, cy), (cx - 10, cy - 17), (cx + 8, cy - 17),
               (cx + 8, cy - 8), (cx + 40, cy - 8), (cx + 40, cy + 8),
               (cx + 8, cy + 8), (cx + 8, cy + 17), (cx - 10, cy + 17)]
        o.append(_poly(pts, fill=fill, sw=1.3, color=INK, close=True))
        o.append(T(cx, cy - 2, vi, 6.0))
        o.append(T(cx, cy + 8, en, 8, weight="600"))

    # Tapering process wedge with its heavy lower edge.
    wedge = [(150, 206), (310, 206), (310, 200), (600, 246),
             (600, 254), (310, 224), (310, 230), (150, 230)]
    o.append(_poly(wedge, fill="#eceae4", sw=1.1, color=INK, close=True))
    o.append(_poly([(150, 230), (310, 230), (310, 224), (600, 254)],
                   fill="none", sw=3.0, color=INK))
    o.append(T(330, 217, "Quá trình", 7.2))
    o.append(T(330, 227, "Process", 8.4, weight="600"))

    # Risk axis.
    o.append(_arrow(60, 268, 652, 268, sw=1.3))
    o.append(T(648, 262, "Risk →", 9, anchor="end", weight="600"))
    o.append(T(64, 262, "Rủi ro", 7.4, anchor="start", color=GREY))

    return _finish(
        312, o,
        "Hình 20-3 · Giảm rủi ro do mỗi lớp bảo vệ cung cấp",
        "Figure 20-3 · Risk Reduction Provided by Each Protection Layer",
        "Trục ngang Risk chỉ mức rủi ro, hai đường đứng đánh dấu mức rủi ro chấp nhận "
        "được và rủi ro vốn có của quá trình, năm mũi tên hướng trái BPCS, Alarms, "
        "SIS, Mech và Other nằm trên hình nêm quá trình thu hẹp dần",
        "Horizontal Risk axis with vertical markers for tolerable and inherent "
        "process risk, and five left-pointing arrows labelled BPCS, Alarms, SIS, "
        "Mech and Other above a tapering process wedge")
