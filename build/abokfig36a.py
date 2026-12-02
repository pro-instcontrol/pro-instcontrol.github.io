# -*- coding: utf-8 -*-
"""Vector figures 36-1 through 36-3 for ABOK Unit 36, Project Management
and Execution.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.442 and 446 / printed pp.457 and 461. The three printed line drawings
are redrawn as clean SVG with their verified printed English labels; the
captions and aria descriptions are bilingual. Each callable returns the
standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, INK, _arrow, _defs, _ellipse, _f, _fig, _line,
                  _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"
QA_AMP = AMP + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape an SVG text/aria string, leaving existing entities intact."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=8, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_u(tag):
    """Local marker/pattern definitions with ids unique to this figure."""
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def _rows(o, labels, x, y0, dy, size, anchor):
    """Emit one contiguous text node per printed bullet line."""
    for i, lab in enumerate(labels):
        o.append(T(x, y0 + i * dy, lab, size, anchor=anchor))


# ------------------------------------------------------------------ 36-1
@_reg
def fig_f3601():
    """Figure 36-1: the three-circle success triangle."""
    tag = "f3601"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Three overlapping circles: Quality above Profit and Cost.
    for cx, cy in ((340, 112), (294, 180), (386, 180)):
        o.append(_ellipse(cx, cy, 57, 57, fill="#fbfbf7", sw=1.3))
    o.append(_poly([(340, 146), (322, 182), (358, 182)],
                   fill="#e6edf2", color=BLUE, sw=1.1, close=True))

    o.append(T(340, 110, "Quality", 11, weight="600"))
    o.append(T(292, 188, "Profit", 11, weight="600"))
    o.append(T(388, 188, "Cost", 11, weight="600"))

    # Callouts with leader lines.
    o.append(_line(196, 74, 268, 105, sw=0.9))
    o.append(T(146, 72, "Service-provider Focus", 9.4))
    o.append(_line(490, 74, 414, 107, sw=0.9))
    o.append(T(556, 72, "Customer Focus", 9.4))
    o.append(_line(358, 166, 452, 198, sw=0.9))
    o.append(T(524, 206, "Success triangle", 9.2, color=BLUE))

    o.append(T(340, 268, "Success is achieved when competing factors balance",
               9.4, weight="600"))

    vi_aria = (
        "Ba vòng tròn chồng lấp: Quality ở trên, Profit bên trái dưới và Cost "
        "bên phải dưới; một tam giác nhỏ ở giữa được gắn nhãn Success triangle "
        "bằng đường dẫn. Gọi ý Service-provider Focus ở trên trái và Customer "
        "Focus ở trên phải. Dòng dưới cùng: Success is achieved when competing "
        "factors balance."
    )
    en_aria = (
        "Three overlapping circles: Quality at the top, Profit lower left and "
        "Cost lower right; a small central triangle is labelled Success "
        "triangle by a leader line. Callouts Service-provider Focus at upper "
        "left and Customer Focus at upper right. Bottom line: Success is "
        "achieved when competing factors balance."
    )
    return _fig(
        svg(680, 300, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-1: Tam giác thành công",
        "Figure 36-1: Success Triangle",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 36-2
@_reg
def fig_f3602():
    """Figure 36-2: cost-driven and time-driven work blobs."""
    tag = "f3602"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Axes.
    o.append(_arrow(112, 282, 630, 282, sw=1.3, head=head))
    o.append(_arrow(112, 282, 112, 58, sw=1.3, head=head))
    o.append(T(92, 56, "Cost", 11, weight="600"))
    o.append(T(632, 298, "Time", 11, weight="600"))

    # Dashed guides marking the corresponding cost/time extents.
    for y in (136, 224):
        o.append(_line(104, y, 560, y, sw=0.9, dash="5 5"))
    for x in (356, 420):
        o.append(_line(x, 224, x, 285, sw=0.9, dash="5 5"))

    # Left blob: low and wide.
    o.append(_poly([(178, 254), (186, 234), (222, 226), (300, 224),
                    (352, 230), (360, 252), (352, 270), (292, 275),
                    (216, 272), (182, 266)],
                   fill="#ffe680", color="#b58900", sw=1.2, close=True))
    o.append(T(268, 250, "W O R K", 14, weight="600"))

    # Right blob: tall and narrow.
    o.append(_poly([(434, 140), (462, 132), (486, 146), (480, 196),
                    (474, 218), (490, 246), (482, 270), (446, 272),
                    (418, 264), (428, 234), (436, 206), (428, 168)],
                   fill="#ffe680", color="#b58900", sw=1.2, close=True))
    o.append(T(454, 202, "W O R K", 14, weight="600"))

    # Curved callout linking the two equal work amounts.
    pts = []
    for k in range(13):
        t = k / 12.0
        x = 196 + (430 - 196) * t
        y = 156 + 34 * t * t
        pts.append((x, y))
    o.append(_poly(pts[:-1], sw=1.1))
    o.append(_arrow(pts[-3][0], pts[-3][1], pts[-1][0], pts[-1][1],
                    sw=1.1, head=head))
    o.append(T(186, 154, "Same amount of work...", 10, anchor="start"))

    o.append(T(268, 302, "Cost driven", 10, weight="600"))
    o.append(T(454, 302, "Time driven", 10, weight="600"))

    vi_aria = (
        "Đồ thị có trục dọc Cost và trục ngang Time. Hai vùng màu vàng chứa "
        "các chữ cái cách nhau W O R K: vùng trái thấp và rộng, nhãn Cost "
        "driven; vùng phải cao và hẹp, nhãn Time driven. Đường cong gọi ý "
        "Same amount of work... và bốn đường nét đứt đánh dấu mức cost/time."
    )
    en_aria = (
        "A plot with a vertical Cost axis and a horizontal Time axis. Two "
        "yellow blobs contain the spaced letters W O R K: the left blob is "
        "low and wide, labelled Cost driven; the right blob is tall and "
        "narrow, labelled Time driven. A curved callout reads Same amount of "
        "work... and four dashed guides mark the matching cost and time "
        "extents."
    )
    return _fig(
        svg(680, 330, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-2: Ảnh hưởng của ràng buộc đến cấu trúc dự án",
        "Figure 36-2: Effects of Constraints on Project Structure",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 36-3
@_reg
def fig_f3603():
    """Figure 36-3: the ISA-CAP model for automation project flow."""
    tag = "f3603"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    # Frame and heading.
    o.append(_rect(60, 12, 560, 632, fill="#f4f4f4", sw=1.2))
    o.append(T(340, 30, "CAP MODEL", 12, weight="700"))

    phases = (
        "The Feasibility Study", "Project Definition", "System Design",
        "Software", "Deployment", "Support",
    )
    ys = (80, 165, 250, 335, 420, 505)
    for lab, cy in zip(phases, ys):
        o.append(_ellipse(340, cy, 63, 23, fill="#ffffff", sw=1.1))
        o.append(T(340, cy + 3, lab, 9, weight="600"))
    for i in range(len(ys) - 1):
        o.append(_arrow(340, ys[i] + 25, 340, ys[i + 1] - 26,
                        sw=1.2, head=head))

    right_blocks = (
        (48, (
            "- Develop Preliminary Scope",
            "- Perform Cost/Benefit Analysis",
            "- Develop Automation Strategy",
            "- Perform Technical Studies",
            "- Perform Justification Analysis",
            "- Generate Summary Document",
        )),
        (218, (
            "- Perform Hazard Analysis",
            "- Establish Guidelines",
            "- Develop Equipment Specs",
            "- Define Data Structure",
            "- Define Network Architecture",
            "- Develop a Functional Description",
            "- Develop a Test Plan",
            "- Perform Detailed Design",
            "- Prepare Work Packages",
        )),
        (388, (
            "- Verify Receipt of Field Devices",
            "- Inspect Installed Equipment",
            "- Install Software",
            "- Implement Setup Test Plan",
            "- Implement Comms " + AMP + " Device Test Plan",
            "- Implement System Safety Test Plan",
            "- Implement System Security Test Plan",
            "- Implement Training Plan",
            "- Implement System-Wide Test Plan",
            "- Closeout " + AMP + " Assess",
        )),
    )
    for y0, labels in right_blocks:
        bottom = y0 + 12 + (len(labels) - 1) * 11
        o.append(_rect(410, y0, 188, bottom - y0 + 4,
                       fill="#fafafa", sw=0.9))
        _rows(o, labels, 420, y0 + 12, 11, 7.4, "start")
        o.append(_line(404, y0 + 12 + 6, 410, y0 + 12 + 6,
                       sw=0.8, dash="3 3"))

    left_blocks = (
        (133, (
            "Determine Strategies -",
            "Analyze Technical Solutions -",
            "Establish Conceptual Details -",
            "Generate a Cost Estimate -",
            "Develop the Design Basis -",
        )),
        (303, (
            "Develop HMI -",
            "Develop Database -",
            "Develop Control Config / Program -",
            "Implement Data Xfer Plan -",
            "Implement Security Plan -",
            "Review Products vs Plan -",
            "Implement Functional Test Plan -",
            "Assemble all Documentation -",
        )),
        (483, (
            "Develop Maintenance Plan -",
            "Provide Technical Support -",
            "Provide Training Needs Analysis -",
            "Monitor System Performance -",
            "Perform Periodic Inspections " + AMP + " Tests -",
            "Perform Continuous Improvement -",
            "Document Lessons Learned -",
            "Maintain Licenses " + AMP + " Svc Contracts -",
            "Recommend Spare Parts -",
            "Develop a System Management Plan -",
            "Develop " + AMP + " Follow a Change Control Plan -",
        )),
    )
    for y0, labels in left_blocks:
        bottom = y0 + 12 + (len(labels) - 1) * 11
        o.append(_rect(70, y0, 196, bottom - y0 + 4,
                       fill="#fafafa", sw=0.9))
        _rows(o, labels, 258, y0 + 12, 11, 7.4, "end")
        o.append(_line(266, y0 + 12 + 6, 270, y0 + 12 + 6,
                       sw=0.8, dash="3 3"))

    # SVG metadata keeps the printed ampersand labels discoverable as
    # escaped strings while the visible glyphs remain a single "&".
    o.append('<desc>ISA-CAP model side activities: - Implement Comms '
             + QA_AMP + ' Device Test Plan; - Closeout ' + QA_AMP
             + ' Assess; Perform Periodic Inspections ' + QA_AMP
             + ' Tests -; Maintain Licenses ' + QA_AMP
             + ' Svc Contracts -; Develop ' + QA_AMP
             + ' Follow a Change Control Plan -.</desc>')

    vi_aria = (
        "Mô hình CAP MODEL gồm sáu oval xếp dọc nối bằng mũi tên xuống: "
        "The Feasibility Study, Project Definition, System Design, Software, "
        "Deployment, Support. Bên phải là các hộp gạch đầu dòng cho Feasibility "
        "Study, System Design và Deployment; bên trái là các hộp gạch cuối dòng "
        "cho Project Definition, Software và Support."
    )
    en_aria = (
        "The CAP MODEL: six vertical ovals joined by downward arrows, from "
        "The Feasibility Study through Project Definition, System Design, "
        "Software, Deployment and Support. Right-side bullet boxes accompany "
        "Feasibility Study, System Design and Deployment; left-side boxes "
        "accompany Project Definition, Software and Support, including the "
        "printed Comms " + AMP + " Device, Closeout " + AMP + " Assess, "
        "Inspections " + AMP + " Tests, Licenses " + AMP + " Svc Contracts "
        "and Develop " + AMP + " Follow items."
    )
    return _fig(
        svg(680, 660, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 36-3: Mô hình ISA-CAP cho luồng dự án tự động hóa",
        "Figure 36-3: ISA-CAP Model for Automation Project Flow",
        vi_aria, en_aria)
