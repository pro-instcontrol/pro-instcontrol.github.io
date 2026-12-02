# -*- coding: utf-8 -*-
"""Vector figures 35-1 through 35-4 for ABOK Unit 35, Automation Benefits
and Project Justifications.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.429, 430, 432 and 433 / printed pp.443, 444, 446 and 447. The four
printed line drawings are redrawn as clean SVG with their verified printed
English labels; the captions and aria descriptions are bilingual. Each
callable returns the standard five-tuple through ``vfig._fig()``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (BLUE, INK, _arrow, _defs, _f, _fig, _line, _poly, _rect,
                  _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one SVG text/aria string without writing a bare ampersand."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=5.4, anchor="middle", color=INK, weight=""):
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def _defs_u(tag):
    """Local marker/pattern definitions with unique ids."""
    d = _defs()
    for a, b in (("a6", tag + "_a6"), ("a7", tag + "_a7"),
                 ("h6", tag + "_h6"), ("h7", tag + "_h7")):
        d = d.replace('"%s"' % a, '"%s"' % b)
    return d


def _price_stack(cx, top, size=8.5, gap=12):
    """One contiguous 'Price' text element with its letters stacked upright.

    The per-glyph ``dy`` list offsets each successive letter by ``gap`` while
    keeping the printed word as a single SVG text node.
    """
    dy = " ".join(["0"] + [str(gap)] * 4)
    return ('<text x="%s" y="%s" dy="%s" text-anchor="middle" '
            'style="font:%spx Inter,Helvetica,sans-serif;fill:#111">Price</text>'
            % (_f(cx), _f(top), dy, size))


def _chart(o, benefit=False, ret=False):
    """Shared cost-bar family for Figures 35-2, 35-3 and 35-4."""
    base = 400
    o.append(_line(130, 108, 130, base, sw=1.6))
    o.append(_line(130, base, 645, base, sw=1.6))
    o.append(T(105, 250, "$", 12))
    o.append(T(385, 440, "Time", 13))

    # First tall bar: grey price segment below a black cap.
    o.append(_rect(150, 330, 30, 70, fill="#e8e8e8", sw=0.9))
    o.append(_rect(150, 145, 30, 185, fill="#111111", sw=0.8))
    o.append(_price_stack(165, 346))

    # Eight lifecycle-cost bars, falling then rising.
    for x, top in zip((204, 258, 312, 366, 420, 474, 528, 582),
                      (285, 320, 316, 318, 320, 310, 302, 288)):
        o.append(_rect(x, top, 30, base - top, fill="#111111", sw=0.8))

    o.append(T(290, 300, "Lifecycle Cost", 11))

    if benefit:
        o.append(_poly([(205, 190), (600, 170)], color=BLUE, sw=2.4,
                       dash="9 6"))
        o.append(T(400, 150, "Lifecycle Benefit", 12, color=BLUE,
                   weight="600"))
    if ret:
        o.append(_poly([(400, 184), (466, 216), (466, 344), (400, 386),
                        (334, 344), (334, 216)],
                       fill="#fff2a8", color="#c9a227", sw=1.4, close=True))
        o.append(T(400, 232, "Return", 12))
        o.append(T(400, 262, "On", 12))
        o.append(T(400, 292, "Investment", 12))


def _step(o, i, x, y, lines, head):
    """One labelled box of the downward-right staircase."""
    w, h, fs = 96, 36, 7.6
    fill = "#dceff0" if i < 4 else "#f3f3f3"
    o.append(_rect(x, y, w, h, fill, 0.9))
    if len(lines) == 1:
        o.append(T(x + w / 2.0, y + h / 2.0 + fs * 0.35, lines[0], fs))
    else:
        for k, ln in enumerate(lines):
            o.append(T(x + w / 2.0, y + 14 + k * 12, ln, fs))
    o.append(T(x - 10, y + h / 2.0 + 3, "Step %d" % (i + 1), 8,
               anchor="end"))


def _curve_arrow(o, x1, y1, x2, y2, head):
    """A gently curved connector ending in an arrowhead."""
    cx, cy = x1 + 24, y1 + 6
    pts = []
    for k in range(9):
        t = k / 8.0
        pts.append(((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2,
                    (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2))
    o.append(_poly(pts[:-1], sw=1.0))
    o.append(_arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1],
                    sw=1.0, head=head))


# ------------------------------------------------------------------ 35-1
@_reg
def fig_f3501():
    """Figure 35-1: the eleven-step typical capital process project."""
    tag = "f3501"
    head = tag + "_a6"
    o = [_defs_u(tag)]

    steps = (
        ("Long Range", "Planning"),
        ("Feasibility", "Study"),
        ("Define", "Projects"),
        ("Select", "Project Team"),
        ("Bid Package", "Solicit Bids"),
        ("Proposal", "Evaluation"),
        ("Negotiate/", "Order"),
        ("Project Mgt.", "Execution"),
        ("Commission", "Start-up"),
        ("Operation", AMP + " Support"),
        ("Continuous", "Improvement"),
    )
    xs, ys = [], []
    for i, lines in enumerate(steps):
        x, y = 84 + i * 46, 44 + i * 29
        xs.append(x)
        ys.append(y)
        _step(o, i, x, y, lines, head)
    for i in range(len(steps) - 1):
        _curve_arrow(o, xs[i] + 96, ys[i] + 11,
                     xs[i + 1] + 8, ys[i + 1] + 9, head)

    vi_aria = (
        "Bậc thang mười một bước đi xuống sang phải, mỗi bước có số Step từ "
        "1 đến 11 và nhãn tiếng Anh in trên hình: Long Range Planning, "
        "Feasibility Study, Define Projects, Select Project Team, Bid "
        "Package / Solicit Bids, Proposal / Evaluation, Negotiate/ Order, "
        "Project Mgt. Execution, Commission Start-up, Operation " + AMP +
        " Support, Continuous Improvement. Các mũi tên cong nối từng bước "
        "với bước tiếp theo."
    )
    en_aria = (
        "An eleven-step staircase descending to the right, each step carrying "
        "a printed Step number from 1 to 11 and its English label: Long Range "
        "Planning, Feasibility Study, Define Projects, Select Project Team, "
        "Bid Package / Solicit Bids, Proposal / Evaluation, Negotiate/ Order, "
        "Project Mgt. Execution, Commission Start-up, Operation " + AMP +
        " Support, Continuous Improvement. Curved arrows join each step to "
        "the next."
    )
    return _fig(
        svg(680, 420, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-1: Dự án quy trình vốn điển hình",
        "Figure 35-1: Typical Capital Process Project",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-2
@_reg
def fig_f3502():
    """Figure 35-2: the lifecycle capital economic profile."""
    o = []
    _chart(o, benefit=True, ret=False)

    vi_aria = (
        "Biểu đồ kinh tế vốn vòng đời có trục dọc mang nhãn $ và trục ngang "
        "mang nhãn Time. Thanh đầu tiên rất cao gồm đoạn dưới màu xám chứa "
        "các chữ cái xếp dọc P, r, i, c, e và phần trên màu đen. Tám thanh "
        "màu đen mang nhãn Lifecycle Cost giảm rồi tăng dần. Đường gạch đứt "
        "màu xanh dương phía trên các thanh mang nhãn Lifecycle Benefit."
    )
    en_aria = (
        "Lifecycle capital economic profile with a vertical axis labelled $ "
        "and a horizontal axis labelled Time. The first tall bar has a grey "
        "lower segment with the vertically stacked letters P, r, i, c, e and "
        "a black cap. Eight black bars labelled Lifecycle Cost fall and then "
        "rise. A blue dashed line above the bars is labelled Lifecycle "
        "Benefit."
    )
    return _fig(
        svg(680, 470, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-2: Hồ sơ kinh tế vốn vòng đời",
        "Figure 35-2: Lifecycle Capital Economic Profile",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-3
@_reg
def fig_f3503():
    """Figure 35-3: the lifecycle capital economic profile with return."""
    o = []
    _chart(o, benefit=True, ret=True)

    vi_aria = (
        "Biểu đồ kinh tế vốn vòng đời giống Figure 35-2, có trục dọc mang "
        "nhãn $ và trục ngang mang nhãn Time. Thanh đầu tiên rất cao gồm "
        "đoạn dưới màu xám chứa các chữ cái xếp dọc P, r, i, c, e và phần "
        "trên màu đen. Tám thanh màu đen mang nhãn Lifecycle Cost giảm rồi "
        "tăng dần. Đường gạch đứt màu xanh dương phía trên các thanh mang "
        "nhãn Lifecycle Benefit. Mũi tên hai đầu màu vàng nhạt giữa các "
        "thanh mang nhãn Return, On, Investment, hướng từ vùng Lifecycle "
        "Cost tới đường Lifecycle Benefit."
    )
    en_aria = (
        "Lifecycle capital economic profile repeating Figure 35-2, with a "
        "vertical axis labelled $ and a horizontal axis labelled Time. The "
        "first tall bar has a grey lower segment with the vertically stacked "
        "letters P, r, i, c, e and a black cap. Eight black bars labelled "
        "Lifecycle Cost fall and then rise. A blue dashed line above the bars "
        "is labelled Lifecycle Benefit. A pale-yellow double-headed arrow "
        "over the middle bars is labelled Return, On, Investment and points "
        "from the Lifecycle Cost region toward the Lifecycle Benefit line."
    )
    return _fig(
        svg(680, 470, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-3: Hồ sơ kinh tế vốn vòng đời",
        "Figure 35-3: Lifecycle Capital Economic Profile",
        vi_aria, en_aria)


# ------------------------------------------------------------------ 35-4
@_reg
def fig_f3504():
    """Figure 35-4: the lifecycle capital cost profile."""
    o = []
    _chart(o, benefit=False, ret=False)

    vi_aria = (
        "Biểu đồ chi phí vốn vòng đời có trục dọc mang nhãn $ và trục ngang "
        "mang nhãn Time. Thanh đầu tiên rất cao gồm đoạn dưới màu xám chứa "
        "các chữ cái xếp dọc P, r, i, c, e và phần trên màu đen. Tám thanh "
        "màu đen mang nhãn Lifecycle Cost giảm rồi tăng dần. Hình này không "
        "có đường Lifecycle Benefit cũng như mũi tên Return On Investment."
    )
    en_aria = (
        "Lifecycle capital cost profile with a vertical axis labelled $ and "
        "a horizontal axis labelled Time. The first tall bar has a grey lower "
        "segment with the vertically stacked letters P, r, i, c, e and a "
        "black cap. Eight black bars labelled Lifecycle Cost fall and then "
        "rise. There is no Lifecycle Benefit line and no Return On Investment "
        "arrow in this figure."
    )
    return _fig(
        svg(680, 470, "".join(o), esc(vi_aria + " — " + en_aria)),
        "Hình 35-4: Hồ sơ chi phí vốn vòng đời",
        "Figure 35-4: Lifecycle Capital Cost Profile",
        vi_aria, en_aria)
