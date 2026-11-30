# -*- coding: utf-8 -*-
"""Vector figure for Hydrocarbon Processing Handbook, Unit 13 (PDF p. 104).

One simplified vector redrawing of the printed NGL plant process diagram.
The public function returns the standard 5-tuple
``(svg, caption_vi, caption_en, aria_vi, aria_en)``.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, _arrow, _circle, _defs, _f, _fig,
                  _line, _path, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


# ---------------------------------------------------------------- helpers
def _box(x, y, w, h, label, fill="#ffffff", size=7.8, stroke=INK):
    o = [_rect(x, y, w, h, fill=fill, sw=1.2, stroke=stroke)]
    lines = [ln for ln in label.split("\n") if ln]
    cy = y + h / 2.0 - (len(lines) - 1) * (size + 1.4) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, cy + i * (size + 1.4), esc(ln), size,
                      color=INK, weight="600"))
    return "".join(o)


def _col(x, y, h, label, fill="#ffffff", size=7.4, w=25):
    """A tall vessel with its label placed alongside."""
    return _rect(x, y, w, h, fill=fill, sw=1.2, stroke=INK)


def _drum(x, y, w, h, fill="#ffffff"):
    r = h / 2.0
    d = ("M%s,%s L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s "
         "L%s,%s A%s,%s 0 0 1 %s,%s L%s,%s A%s,%s 0 0 1 %s,%s Z"
         % (_f(x + r), _f(y), _f(x + w - r), _f(y),
            _f(r), _f(r), _f(x + w), _f(y + r),
            _f(x + w), _f(y + h - r),
            _f(r), _f(r), _f(x + w - r), _f(y + h),
            _f(x + r), _f(y + h),
            _f(r), _f(r), _f(x), _f(y + h - r),
            _f(x), _f(y + r),
            _f(r), _f(r), _f(x + r), _f(y)))
    return _path(d, fill=fill, sw=1.2, color=INK)


def _prod(cx, cy):
    """The printed circled-cross product marker."""
    return (_circle(cx, cy, 8, fill="#ffffff", sw=1.2, color=INK)
            + _line(cx - 5, cy - 5, cx + 5, cy + 5, sw=1.1, color=INK)
            + _line(cx - 5, cy + 5, cx + 5, cy - 5, sw=1.1, color=INK))


def _an(cx, cy, lab, kind="A"):
    """An analyzer point: A = online analysis, I = inferential calculation."""
    col = BLUE if kind == "A" else GREEN
    o = [_circle(cx, cy, 8.5, fill="#ffffff", sw=1.1, color=col),
         _txt(cx, cy + 2.8, kind, 7.6, color=col, weight="600")]
    if lab:
        o.append(_txt(cx + 12, cy + 2.8, esc(lab), 7.4, color=INK,
                      anchor="start"))
    return "".join(o)


def _mvc(x, y, label="MVC"):
    return _box(x, y, 50, 22, label, fill="#bcdcec", size=9.2, stroke=BLUE)


def _signal(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.0, color=BLUE, dash="4 3", head="a7")


def _steam(x1, y1, x2, y2):
    return _arrow(x1, y1, x2, y2, sw=1.0, color=BLUE, dash="4 3", head="a7")


def _foot(o, h, extra=""):
    txt = "Simplified vector redrawing - Hydrocarbon Processing, APCS 2005"
    if extra:
        txt = extra + "   " + txt
    o.append(_txt(340, h - 10, esc(txt), 6.8, color=GREY))


# ------------------------------------------------------------------ 13.1
@_reg
def fig_f131():
    """Figure 13.1 - simplified NGL plant process and MVC control diagram."""
    w, h = 680, 470
    o = [_defs()]
    o.append(_rect(8, 8, 664, 454, fill="#eaf5fa", sw=1.1, stroke="#9fc4d6"))
    o.append(_txt(340, 27, esc("NGL PLANT — TYPICAL PROCESS AND CONTROL DIAGRAM"),
                  11.0, color=INK, weight="600"))
    o.append(_txt(340, 43,
                  esc("MVC optimization with feed preparation, two demethanizer "
                      "trains, condensate stabilization and NGL product"),
                  7.2, color=GREY))
    o.append(_txt(576, 64, esc("A  Analyzer"), 7.4, color=BLUE, anchor="start",
                  weight="600"))
    o.append(_txt(576, 76, esc("I  Inferential"), 7.4, color=GREEN,
                  anchor="start", weight="600"))

    # ---- feed and front end
    o.append(_txt(30, 105, esc("Feed gas"), 7.6, color=INK, anchor="start",
                  weight="600"))
    o.append(_arrow(26, 114, 72, 114, sw=1.5))
    o.append(_prod(50, 114))
    o.append(_drum(72, 102, 50, 25))
    o.append(_txt(97, 97, esc("Field gas separator"), 7.2, color=INK))
    o.append(_arrow(122, 114, 146, 114, sw=1.4))
    o.append(_box(146, 92, 86, 44, "Gas\ntreating", fill="#fdfcf9", size=8.4))
    o.append(_txt(214, 88, esc("Sweet gas"), 7.4, color=INK, anchor="start"))
    o.append(_arrow(214, 80, 214, 114, sw=1.3))
    o.append(_arrow(189, 136, 189, 163, sw=1.3))
    o.append(_txt(199, 158, esc("Sulfur"), 7.4, color=INK, anchor="start"))
    o.append(_col(146, 182, 94, "Cond. stabilizer"))
    o.append(_txt(177, 218, esc("Cond."), 7.4, color=INK, anchor="start",
                  weight="600"))
    o.append(_txt(177, 229, esc("stabilizer"), 7.4, color=INK, anchor="start",
                  weight="600"))
    o.append(_line(97, 127, 97, 173, sw=1.3))
    o.append(_arrow(97, 173, 158, 173, sw=1.3))

    # ---- glycol units and demethanizer trains
    o.append(_box(256, 94, 92, 30, "Glycol unit", fill="#fdfcf9", size=8.0))
    o.append(_arrow(232, 108, 256, 108, sw=1.4))
    o.append(_arrow(302, 124, 302, 148, sw=1.2))
    o.append(_txt(312, 143, esc("Water"), 7.2, color=INK, anchor="start"))
    o.append(_arrow(348, 109, 430, 109, sw=1.4))
    o.append(_col(430, 86, 98, "Demethanizer train 1"))
    o.append(_txt(466, 106, esc("Demethanizer"), 7.6, color=INK, anchor="start",
                  weight="600"))
    o.append(_txt(466, 117, esc("train 1"), 7.6, color=INK, anchor="start",
                  weight="600"))
    o.append(_line(442, 86, 442, 76, sw=1.3))
    o.append(_arrow(442, 76, 506, 76, sw=1.3))
    o.append(_prod(510, 76))
    o.append(_txt(524, 72, esc("Fuel gas"), 7.4, color=INK, anchor="start"))

    o.append(_box(256, 214, 92, 30, "Glycol unit", fill="#fdfcf9", size=8.0))
    o.append(_line(189, 276, 189, 229, sw=1.3))
    o.append(_arrow(189, 229, 256, 229, sw=1.3))
    o.append(_arrow(302, 244, 302, 267, sw=1.2))
    o.append(_txt(312, 262, esc("Water"), 7.2, color=INK, anchor="start"))
    o.append(_arrow(348, 229, 430, 256, sw=1.4))
    o.append(_col(430, 256, 92, "Demethanizer train 2"))
    o.append(_txt(466, 276, esc("Demethanizer"), 7.6, color=INK, anchor="start",
                  weight="600"))
    o.append(_txt(466, 287, esc("train 2"), 7.6, color=INK, anchor="start",
                  weight="600"))
    o.append(_line(442, 256, 442, 240, sw=1.3))
    o.append(_arrow(442, 240, 498, 240, sw=1.3))
    o.append(_prod(502, 240))
    o.append(_txt(516, 236, esc("Fuel gas"), 7.4, color=INK, anchor="start"))

    # ---- condensate and product finishing
    o.append(_drum(176, 352, 76, 25))
    o.append(_txt(176, 344, esc("Condensate drum"), 7.4, color=INK,
                  anchor="start", weight="600"))
    o.append(_line(158, 276, 158, 364, sw=1.3))
    o.append(_arrow(158, 364, 176, 364, sw=1.3))
    o.append(_col(500, 304, 90, "Debutanizer"))
    o.append(_txt(536, 344, esc("Debutanizer"), 7.4, color=INK, anchor="start",
                  weight="600"))
    o.append(_line(442, 348, 442, 352, sw=1.3))
    o.append(_arrow(442, 352, 500, 352, sw=1.3))
    o.append(_line(252, 377, 252, 364, sw=1.3))
    o.append(_arrow(252, 364, 322, 364, sw=1.3))
    o.append(_line(512, 304, 512, 292, sw=1.3))
    o.append(_arrow(512, 292, 556, 292, sw=1.3))
    o.append(_prod(560, 292))
    o.append(_txt(574, 288, esc("NGL product"), 7.4, color=INK,
                  anchor="start", weight="600"))
    o.append(_line(512, 394, 512, 420, sw=1.3))
    o.append(_arrow(512, 420, 556, 420, sw=1.3))
    o.append(_prod(560, 420))
    o.append(_txt(548, 440, esc("Stabilized condensate product"), 7.2,
                  color=INK, anchor="middle", weight="600"))

    # ---- steam utilities
    o.append(_steam(34, 300, 34, 214))
    o.append(_arrow(34, 214, 146, 214, sw=1.0, color=BLUE, dash="4 3",
                    head="a7"))
    o.append(_txt(38, 262, esc("Steam"), 7.0, color=BLUE, anchor="start"))
    o.append(_steam(340, 198, 340, 172))
    o.append(_txt(344, 192, esc("Steam"), 7.0, color=BLUE, anchor="start"))
    o.append(_steam(420, 432, 420, 408))
    o.append(_txt(424, 428, esc("Steam"), 7.0, color=BLUE, anchor="start"))

    # ---- three MVC controllers and their signal links
    o.append(_mvc(88, 62))
    o.append(_signal(138, 84, 186, 92))
    o.append(_signal(138, 90, 152, 128))
    o.append(_mvc(520, 168))
    o.append(_signal(520, 190, 474, 200))
    o.append(_signal(545, 190, 534, 246))
    o.append(_mvc(286, 378))
    o.append(_signal(336, 388, 466, 330))
    o.append(_signal(286, 388, 214, 380))

    # ---- analyzer / inferential points
    o.append(_an(470, 182, "C2", "A"))
    o.append(_an(470, 318, "C2", "A"))
    o.append(_an(534, 262, "C5+", "A"))
    o.append(_an(534, 280, "C2", "A"))
    o.append(_an(286, 330, "", "A"))
    o.append(_an(204, 300, "Rvp", "I"))
    o.append(_an(450, 372, "Rvp", "I"))

    _foot(o, h, "Solid: process streams   Dashed blue: steam and MVC signals")
    s = svg(w, h, "".join(o),
            esc("Simplified NGL plant flowsheet with field gas separator, gas "
                "treating, glycol units, condensate stabilizer, two demethanizer "
                "trains, condensate drum, debutanizer, three MVC controllers and "
                "A and I analyzer points"))
    return _fig(
        s,
        "Hình 13.1 · Sơ đồ quy trình nhà máy NGL điển hình được vẽ lại dạng vector, đã đơn giản hóa: khí cấp đi qua bình tách khí ngoài mỏ, cụm xử lý khí và hai cụm glycol, tháp ổn định condensate, hai dây chuyền demethanizer song song, bình chứa condensate và tháp debutanizer, với các dòng khí nhiên liệu, nước, lưu huỳnh, condensate ổn định và sản phẩm NGL. Ba khối MVC và các điểm phân tích A (trực tuyến) hay I (suy đoán) cho C2, C5+ và Rvp được nối bằng đường nét đứt. Đây là bản vẽ lại dạng vector, đã đơn giản hóa.",
        "Figure 13.1 · Simplified vector redrawing of the typical NGL plant process diagram: feed gas passes through a field gas separator, gas treating and two glycol units into the condensate stabilizer and two parallel demethanizer trains, then the condensate drum and debutanizer, with fuel gas, water, sulfur, stabilized condensate and NGL product streams. Three MVC controller blocks and analyzer points marked A (online) or I (inferential) for C2, C5+ and Rvp are linked by dashed signal lines. This is a simplified vector redrawing.",
        "Sơ đồ nhà máy NGL với bình tách khí ngoài mỏ, xử lý khí, hai cụm glycol, tháp ổn định condensate, hai dây chuyền demethanizer, bình chứa condensate và tháp debutanizer, ba khối MVC cùng các điểm phân tích A và I.",
        "NGL plant diagram with field gas separator, gas treating, two glycol units, condensate stabilizer, two demethanizer trains, condensate drum, debutanizer, three MVC blocks and A and I analyzer points")
