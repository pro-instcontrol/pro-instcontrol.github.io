# -*- coding: utf-8 -*-
"""Vector figures for Hydrocarbon Processing Handbook, Unit 18 (PDF pp. 206-211).

Four simplified vector redrawings of the printed process-index diagrams:
syngas generation plant MVC train (p. 206), terephthalic acid APC block flow
(p. 208), terephthalic acid azeotropic dehydrator fuzzy logic control (p. 209)
and utilities cogeneration topology (p. 211).
Each public function returns the standard 5-tuple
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
    o.append(_txt(340, 28, esc(en), 10.0, color=INK, weight="600"))
    o.append(_txt(340, 45, esc(sub), 6.7, color=GREY))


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


def _tag(x, y, lab, w=26):
    return (_rect(x, y, w, 16, fill="#eef3fb", sw=0.9, stroke=BLUE)
            + _txt(x + w / 2.0, y + 11.5, esc(lab), 6.8,
                   color=INK, weight="600"))


def _oval(cx, cy, rx, ry, label, dark=False, size=7.0):
    fill = "#2f6f9e" if dark else "#ffffff"
    col = "#ffffff" if dark else INK
    o = [_ellipse(cx, cy, rx, ry, fill=fill, sw=1.1,
                  color=BLUE if dark else INK)]
    lines = [ln for ln in label.split("\n") if ln]
    cy0 = cy - (len(lines) - 1) * (size + 1.2) / 2.0 + size * 0.36
    for i, ln in enumerate(lines):
        o.append(_txt(cx, cy0 + i * (size + 1.2), esc(ln), size, color=col))
    return "".join(o)


def _valve(cx, cy, color=INK):
    return _poly([(cx - 6, cy - 5), (cx + 6, cy), (cx - 6, cy + 5)],
                 fill="#ffffff", sw=1.0, color=color, close=True)


# ------------------------------------------------------------------ 18.1
@_reg
def fig_f181():
    """Figure 18.1 - Syngas generation plant MVC train (p. 206)."""
    w, h = 680, 740
    o = [_defs()]
    o.append(_rect(14, 12, 652, 716, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "SYNGAS GENERATION PLANT - MVC CONTROL TRAIN",
           "Natural gas and recycle gas through feed preheater, hydrotreater and "
           "steam/methane reformer; CO2 removal, coldbox, H2S strip tower, "
           "CO-CH4 tower and CO concept")

    # ---- feed gas, compressor and front-end train
    o.append(_txt(46, 76, esc("Natural gas feed"), 6.8, anchor="start", color=INK))
    o.append(_poly([(118, 66), (118, 86), (140, 76)],
                   fill="#ffffff", sw=1.1, color=INK, close=True))
    o.append(_arrow(46, 80, 118, 80, sw=1.1, color=INK))
    o.append(_txt(46, 108, esc("Recycle gas"), 6.8, anchor="start", color=INK))
    o.append(_arrow(46, 112, 118, 112, sw=1.0, color=GREY))
    o.append(_line(118, 112, 140, 78, sw=1.0, color=GREY))
    o.append(_arrow(140, 78, 170, 84, sw=1.2, color=BLUE))
    o.append(_blk(170, 62, 120, 44, "Feed preheater", size=7.2))
    o.append(_arrow(290, 84, 320, 84, sw=1.2, color=BLUE))
    o.append(_blk(320, 62, 150, 44, "Hydrotreater/\ndesulfurizer", size=7.0))
    o.append(_oval(530, 76, 15, 10, "FIC", size=6.4))
    o.append(_valve(566, 76))
    o.append(_txt(600, 80, esc("Steam"), 6.8, anchor="start", color=INK))
    o.append(_arrow(470, 84, 552, 84, sw=1.0, color=GREY))
    o.append(_oval(530, 116, 15, 10, "MVC", size=6.4))

    # ---- KO drum, fuel gas, regenerator heater and steam generator
    o.append(_blk(170, 126, 42, 58, "KO\ndrum", size=6.6))
    o.append(_txt(44, 158, esc("Natural gas fuel"), 6.6, anchor="start", color=INK))
    o.append(_line(212, 155, 60, 155, sw=1.0, color=GREY))
    o.append(_arrow(60, 155, 44, 155, sw=1.0, color=GREY))
    o.append(_blk(228, 130, 140, 42, "Regenerator\ngas heater", size=7.0))
    o.append(_blk(398, 130, 128, 42, "Steam\ngenerator", size=7.0))
    o.append(_txt(548, 140, esc("Steam"), 6.6, anchor="start", color=INK))
    o.append(_txt(548, 162, esc("BFW"), 6.6, anchor="start", color=INK))
    o.append(_txt(548, 184, esc("BFW"), 6.6, anchor="start", color=INK))
    o.append(_arrow(526, 144, 548, 144, sw=1.0, color=GREY))
    o.append(_arrow(526, 166, 548, 166, sw=1.0, color=GREY))
    o.append(_arrow(526, 188, 548, 188, sw=1.0, color=GREY))

    # ---- heat exchanger bank and steam/methane reformer
    o.append(_blk(228, 202, 140, 42, "Bank of heat\nexchangers", size=7.0))
    o.append(_blk(398, 198, 128, 54, "Steam/methane\nreformer", size=7.0, hi=True))
    o.append(_oval(310, 268, 16, 10, "FIC", size=6.4))
    o.append(_oval(352, 268, 16, 10, "MVC", size=6.4))
    o.append(_line(368, 268, 398, 268, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(398, 268, 398, 252, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(298, 244, 298, 268, sw=1.0, color=BLUE))
    o.append(_arrow(298, 268, 298, 278, sw=1.1, color=BLUE))

    # ---- CO2 absorption, stripping and compression
    o.append(_blk(64, 282, 44, 68, "KO\ndrum", size=6.4))
    o.append(_blk(142, 282, 48, 68, "CO2\nabsorber", size=6.2))
    o.append(_blk(214, 282, 48, 68, "CO2\nstripper", size=6.2))
    o.append(_oval(276, 300, 15, 10, "TI", size=6.4))
    o.append(_blk(310, 296, 112, 40, "CO2\ncompress", size=7.0))
    o.append(_oval(454, 300, 15, 10, "MVC", size=6.4))
    o.append(_circle(276, 372, 9, fill="#ffffff", sw=1.0, color=INK))
    o.append(_txt(294, 376, esc("Reboiler"), 6.6, anchor="start", color=INK))
    o.append(_oval(530, 360, 15, 10, "FIC", size=6.4))
    o.append(_valve(566, 360))
    o.append(_txt(596, 364, esc("Steam"), 6.6, anchor="start", color=INK))
    o.append(_arrow(590, 368, 572, 368, sw=1.0, color=GREY))
    o.append(_arrow(108, 316, 142, 316, sw=1.0, color=BLUE))
    o.append(_arrow(190, 316, 214, 316, sw=1.0, color=BLUE))
    o.append(_arrow(262, 316, 310, 316, sw=1.0, color=BLUE))
    o.append(_line(422, 316, 470, 316, sw=1.0, color=GREY))

    # ---- coldbox, separators and drums
    o.append(_blk(64, 372, 44, 62, "KO\ndrum", size=6.4))
    o.append(_blk(142, 372, 50, 62, "Separators", size=6.4))
    o.append(_txt(202, 408, esc("Amine SO In."), 6.4, anchor="start", color=INK))
    o.append(_txt(262, 388, esc("CH2 to fuel"), 6.4, anchor="start", color=INK))
    o.append(_blk(64, 452, 142, 42, "Coldbox heat\nexchanger", size=7.0))
    o.append(_blk(64, 512, 142, 36, "Expander", size=7.0))
    o.append(_arrow(86, 434, 86, 452, sw=1.1, color=BLUE))
    o.append(_arrow(135, 494, 135, 512, sw=1.1, color=BLUE))
    o.append(_arrow(206, 398, 206, 452, sw=1.0, color=GREY))

    # ---- H2S strip tower, CO-CH4 tower and the CO concept
    o.append(_blk(232, 452, 48, 96, "H2\nstrip\ntower", size=6.2))
    o.append(_blk(302, 452, 54, 96, "CO-CH4\ntower", size=6.2))
    o.append(_oval(224, 438, 15, 10, "TIC", size=6.2))
    o.append(_oval(386, 466, 15, 10, "AI", size=6.4))
    o.append(_oval(424, 502, 15, 10, "PIC", size=6.2))
    o.append(_oval(470, 466, 16, 10, "MVC", size=6.2))
    o.append(_oval(520, 502, 15, 10, "FIC", size=6.2))
    o.append(_oval(576, 502, 14, 10, "SC", size=6.2))
    o.append(_oval(400, 540, 16, 10, "Calc", size=6.2))
    o.append(_rect(392, 574, 216, 66, fill="none", sw=0.9,
                   stroke=BLUE, dash="4 3"))
    o.append(_oval(492, 594, 16, 10, "MVC", size=6.2))
    o.append(_circle(646, 596, 9, fill="#ffffff", sw=1.0, color=INK))
    o.append(_txt(622, 632, esc("CO concept"), 6.6, anchor="start", color=INK))
    o.append(_txt(558, 662, esc("CO product"), 6.8, anchor="start", color=INK))
    o.append(_txt(516, 684, esc("CH4"), 6.6, anchor="start", color=GREY))
    o.append(_arrow(620, 600, 646, 600, sw=1.1, color=INK))
    o.append(_arrow(646, 605, 646, 634, sw=1.1, color=INK))
    o.append(_line(356, 490, 392, 490, sw=1.0, color=GREY))
    o.append(_line(392, 490, 392, 574, sw=0.9, color=GREY, dash="4 3"))
    o.append(_txt(46, 632, esc("MVC: multivariable control   ·   "
                              "FIC / TIC / PIC / AI / TI / SC: instruments   ·   "
                              "blue dashed: control links"), 6.2,
                  anchor="start", color=GREY))
    o.append(_txt(340, 710,
                  esc("Blue: process flow   ·   grey: steam, BFW, fuel and "
                      "recycle headers   ·   dashed: MVC signal links"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ nhà máy khí tổng hợp với Natural gas feed và Recycle gas qua Feed preheater, Hydrotreater/desulfurizer, Regenerator gas heater, Steam generator, Bank of heat exchangers, CO2 absorber, CO2 stripper, CO2 compress, Coldbox heat exchanger, Expander, H2 strip tower, CO-CH4 tower và CO product; các vòng điều khiển MVC, FIC, TIC, PI, AI cùng đầu cuối Steam và BFW — Syngas generation plant scheme with natural gas and recycle gas feeds, feed preheater, hydrotreater/desulfurizer, regenerator gas heater, steam generator, exchanger bank, KO drums, CO2 absorber, stripper and compressor, coldbox heat exchanger, expander, H2S strip tower, CO-CH4 tower, CO concept and CO product, with MVC, FIC, TIC, PI and AI control bubbles plus steam and BFW headers"))
    return _fig(
        s,
        "Hình 18.1 · Sơ đồ được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Natural gas feed và Recycle gas gộp nhau qua Feed preheater, Hydrotreater/desulfurizer và Steam/methane reformer; Steam generator, Bank of heat exchangers, Regenerator gas heater và các KO drum dẫn tới CO2 absorber, CO2 stripper, CO2 compress, Coldbox heat exchanger và Expander, rồi qua H2 strip tower và CO-CH4 tower tới CO product ở CO concept, với các bóng điều khiển MVC, FIC, TIC, PIC, AI, TI và SC cùng đầu cuối Steam và BFW.",
        "Figure 18.1 · Simplified vector redrawing of the printed artwork: Natural gas feed and Recycle gas join through the Feed preheater, Hydrotreater/desulfurizer and Steam/methane reformer; the Steam generator, Bank of heat exchangers, Regenerator gas heater and KO drums lead to the CO2 absorber, CO2 stripper, CO2 compress, Coldbox heat exchanger and Expander, then through the H2 strip tower and CO-CH4 tower to CO product at the CO concept, with MVC, FIC, TIC, PIC, AI, TI and SC control bubbles and Steam and BFW headers.",
        "Sơ đồ nhà máy khí tổng hợp: khí tự nhiên và khí hồi lưu qua sấy nóng, hydrotreater, lò reformer, hấp thụ và tách CO2, coldbox, expander, tháp H2S, tháp CO-CH4 tới CO product, có các bóng MVC, FIC, TIC, PI, AI và đầu Steam, BFW.",
        "Syngas plant scheme with natural gas and recycle gas, preheater, hydrotreater, reformer, CO2 absorber and stripper, coldbox, expander, H2S and CO-CH4 towers, CO product, MVC/FIC/TIC/PI/AI bubbles and steam and BFW headers")


# ------------------------------------------------------------------ 18.2
@_reg
def fig_f182():
    """Figure 18.2 - Terephthalic acid APC block flow (p. 208)."""
    w, h = 680, 450
    o = [_defs()]
    o.append(_rect(14, 12, 652, 426, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "TEREPHTHALIC ACID - APC BLOCK FLOW",
           "Reactants, Solvent and Catalysts through crude TA and PTA sections; "
           "solvent and catalysts recovery, crude TA recycle, water feed and "
           "PTA product storage")

    # ---- feeds and upper crude-TA train
    for lab, yy in (("Reactants", 92), ("Solvent", 134), ("Catalysts", 176)):
        o.append(_txt(28, yy, esc(lab), 6.8, anchor="start", color=INK))
        o.append(_arrow(28, yy + 4, 110, yy + 4, sw=1.0, color=INK))
    o.append(_blk(110, 66, 112, 62, "Crude\nreaction", size=7.4))
    o.append(_arrow(222, 97, 248, 97, sw=1.2, color=BLUE))
    o.append(_blk(248, 66, 150, 62, "Crystallization\nsection", size=7.2))
    o.append(_arrow(398, 97, 424, 97, sw=1.2, color=BLUE))
    o.append(_blk(424, 66, 156, 62, "Product\nseparation\nsection", size=7.0))

    # ---- recovery branches
    o.append(_arrow(502, 128, 502, 148, sw=1.0, color=GREY))
    o.append(_blk(500, 148, 152, 62, "TA solvent\nrecovery\nsection", size=6.8))
    o.append(_arrow(576, 210, 576, 230, sw=1.0, color=GREY))
    o.append(_blk(500, 230, 152, 62, "TA catalysts\nrecovery\nsection", size=6.8))
    o.append(_line(470, 128, 470, 196, sw=1.0, color=GREY))
    o.append(_arrow(470, 196, 430, 196, sw=1.0, color=GREY))
    o.append(_blk(280, 162, 150, 70, "Crude TA\nrecovery\nsection", size=6.8))

    # ---- crude TA recycle into the feed mix
    o.append(_line(280, 196, 224, 196, sw=1.1, color=GREY))
    o.append(_line(224, 196, 224, 320, sw=1.1, color=GREY))
    o.append(_arrow(224, 320, 224, 324, sw=1.1, color=GREY))

    # ---- water and the PTA finishing train
    o.append(_txt(28, 330, esc("Water"), 6.8, anchor="start", color=INK))
    o.append(_arrow(28, 334, 88, 334, sw=1.0, color=INK))
    o.append(_blk(88, 302, 106, 64, "PTA feed mix\nsection", size=6.6))
    o.append(_arrow(194, 334, 204, 334, sw=1.2, color=BLUE))
    o.append(_blk(204, 302, 100, 64, "PTA preheat\nsection", size=6.6))
    o.append(_arrow(304, 334, 316, 334, sw=1.2, color=BLUE))
    o.append(_blk(316, 292, 130, 84, "PTA purification\nreaction section", size=6.4))
    o.append(_arrow(446, 334, 458, 334, sw=1.2, color=BLUE))
    o.append(_blk(458, 302, 100, 64, "PTA recovery\nsection", size=6.6))
    o.append(_arrow(558, 334, 568, 334, sw=1.2, color=BLUE))
    o.append(_blk(568, 302, 104, 64, "PTA product\nstorage", size=6.6))

    o.append(_txt(340, 402,
                  esc("Blue: process sequence   ·   grey: recovery and "
                      "recycle branches"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ dòng khối axit terephthalic: Reactants, Solvent và Catalysts vào Crude reaction, Crystallization section, Product separation section, TA solvent recovery section và TA catalysts recovery section; Crude TA recovery section hồi lưu về PTA feed mix section, rồi Water qua PTA preheat section, PTA purification reaction section, PTA recovery section tới PTA product storage — Terephthalic acid APC block flow with reactants, solvent and catalysts feeding crude reaction, crystallization, product separation, TA solvent and catalysts recovery, a crude TA recycle loop, and a water-fed PTA feed mix, preheat, purification reaction, recovery and product storage train"))
    return _fig(
        s,
        "Hình 18.2 · Sơ đồ dòng khối được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Reactants, Solvent và Catalysts đi vào Crude reaction rồi lần lượt qua Crystallization section và Product separation section, tách sang TA solvent recovery section và TA catalysts recovery section; Crude TA recovery section hồi lưu về PTA feed mix section, nơi Water được cấp vào trước PTA preheat section, PTA purification reaction section, PTA recovery section và PTA product storage.",
        "Figure 18.2 · Simplified vector redrawing of the printed block flow: Reactants, Solvent and Catalysts enter Crude reaction and pass through Crystallization section and Product separation section, which branch to TA solvent recovery section and TA catalysts recovery section; Crude TA recovery section loops back to PTA feed mix section, where Water enters ahead of PTA preheat section, PTA purification reaction section, PTA recovery section and PTA product storage.",
        "Sơ đồ dòng khối PTA gồm Crude reaction, Crystallization, Product separation, hai section thu hồi TA và vòng hồi lưu Crude TA về PTA feed mix trước dây chuyền tinh chế.",
        "Terephthalic acid block flow with crude reaction, crystallization, product separation, TA solvent and catalysts recovery, crude TA recycle, and the PTA feed mix, preheat, purification, recovery and storage train")


# ------------------------------------------------------------------ 18.3
@_reg
def fig_f183():
    """Figure 18.3 - Terephthalic acid dehydrator fuzzy control (p. 209)."""
    w, h = 680, 540
    o = [_defs()]
    o.append(_rect(14, 12, 652, 516, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "TEREPHTHALIC ACID DEHYDRATOR - FUZZY LOGIC CONTROL",
           "Overhead PC/LC loop to Vent and NBA decanter; reflux, sprays, "
           "reactor water draw, FC steam valve, TC/LC/PI/AI loops and H2O "
           "percent valve to absorber and HAc tank")

    # ---- dehydrator column and overhead drum
    o.append(_poly([(256, 136), (348, 136), (348, 400), (256, 400)],
                   fill="#ffffff", sw=1.3, color=INK, close=True))
    o.append(_ellipse(286, 96, 30, 22, fill="#ffffff", sw=1.1, color=INK))
    o.append(_txt(302, 120, esc("Reflux drum"), 6.4, anchor="start", color=GREY))
    o.append(_line(302, 118, 302, 136, sw=1.0, color=INK))

    # ---- PC / LC overhead loop to Vent and NBA decanter
    o.append(_oval(214, 70, 16, 11, "PC", size=6.8))
    o.append(_line(230, 66, 286, 66, sw=0.9, color=GREY, dash="4 3"))
    o.append(_oval(214, 124, 16, 11, "LC", size=6.8))
    o.append(_line(230, 124, 262, 124, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(256, 92, 256, 66, sw=1.0, color=INK))
    o.append(_circle(420, 74, 9, fill="#ffffff", sw=1.0, color=INK))
    o.append(_valve(476, 74))
    o.append(_arrow(348, 74, 408, 74, sw=1.0, color=INK))
    o.append(_arrow(488, 74, 654, 74, sw=1.1, color=INK))
    o.append(_txt(614, 66, esc("Vent"), 6.8, anchor="start", color=INK))
    o.append(_line(420, 84, 420, 116, sw=1.0, color=INK))
    o.append(_arrow(420, 116, 654, 116, sw=1.1, color=INK))
    o.append(_txt(548, 108, esc("To NBA decanter"), 6.8, anchor="start", color=INK))
    o.append(_valve(378, 162))
    o.append(_oval(340, 184, 16, 11, "LC", size=6.8))
    o.append(_line(356, 184, 372, 184, sw=0.9, color=GREY, dash="4 3"))
    o.append(_txt(474, 158, esc("Reflux from MA and NBA/PX strippers"),
                  6.4, anchor="start", color=INK))
    o.append(_arrow(654, 162, 384, 162, sw=1.1, color=INK))
    o.append(_arrow(348, 162, 348, 136, sw=1.0, color=INK))

    # ---- side sprays, caustic and reactor water draw
    o.append(_txt(378, 204, esc("Spray from atm. abs."), 6.4,
                  anchor="start", color=INK))
    o.append(_arrow(654, 212, 384, 212, sw=1.0, color=INK))
    o.append(_valve(378, 212))
    o.append(_txt(378, 240, esc("Spray from HP abs."), 6.4,
                  anchor="start", color=INK))
    o.append(_arrow(654, 248, 384, 248, sw=1.0, color=INK))
    o.append(_valve(378, 248))
    o.append(_txt(378, 276, esc("Water draw from reactors"), 6.4,
                  anchor="start", color=INK))
    o.append(_arrow(654, 284, 348, 284, sw=1.0, color=INK))
    o.append(_txt(30, 240, esc("Caustic"), 6.8, anchor="start", color=INK))
    o.append(_valve(160, 244))
    o.append(_arrow(30, 244, 154, 244, sw=1.0, color=INK))
    o.append(_arrow(166, 244, 256, 244, sw=1.1, color=INK))

    # ---- steam reboiler loop with FC valve
    o.append(_circle(400, 320, 13, fill="#ffffff", sw=1.1, color=INK))
    o.append(_poly([(392, 314), (400, 320), (392, 326)],
                   fill="#ffffff", sw=0.9, color=INK, close=True))
    o.append(_oval(400, 288, 16, 11, "FC", size=6.8))
    o.append(_line(416, 284, 476, 284, sw=0.9, color=GREY, dash="4 3"))
    o.append(_valve(476, 320))
    o.append(_arrow(654, 320, 488, 320, sw=1.1, color=INK))
    o.append(_txt(540, 306, esc("5 Kg steam"), 6.8, anchor="start", color=INK))
    o.append(_line(348, 320, 388, 320, sw=1.0, color=INK))
    o.append(_line(348, 400, 348, 436, sw=1.0, color=INK))
    o.append(_line(348, 436, 412, 436, sw=1.0, color=INK))
    o.append(_line(412, 436, 412, 334, sw=1.0, color=INK))
    o.append(_arrow(412, 334, 412, 333, sw=1.0, color=INK))

    # ---- TC / LC / PI / AI loops and product draw-offs
    o.append(_oval(216, 372, 16, 11, "TC", size=6.8))
    o.append(_line(232, 372, 256, 372, sw=0.9, color=GREY, dash="4 3"))
    o.append(_oval(68, 396, 16, 11, "LC", size=6.8))
    o.append(_line(84, 396, 244, 396, sw=0.9, color=GREY, dash="4 3"))
    o.append(_oval(68, 436, 16, 11, "PI", size=6.8))
    o.append(_oval(150, 436, 16, 11, "AI", size=6.8))
    o.append(_line(166, 440, 256, 440, sw=0.9, color=GREY, dash="4 3"))
    o.append(_txt(494, 398, esc("To high pr. abs"), 6.8, anchor="start", color=INK))
    o.append(_arrow(654, 402, 466, 402, sw=1.1, color=INK))
    o.append(_txt(494, 430, esc("To HAc tank"), 6.8, anchor="start", color=INK))
    o.append(_arrow(654, 434, 466, 434, sw=1.1, color=INK))
    o.append(_valve(466, 458))
    o.append(_txt(486, 472, esc("H2O, %"), 6.8, anchor="start", color=INK))
    o.append(_line(340, 432, 340, 458, sw=1.0, color=INK))
    o.append(_arrow(340, 458, 460, 458, sw=1.0, color=INK))
    o.append(_line(466, 448, 466, 458, sw=1.0, color=INK))
    o.append(_line(84, 447, 84, 468, sw=0.9, color=GREY, dash="4 3"))
    o.append(_line(84, 468, 460, 468, sw=0.9, color=GREY, dash="4 3"))

    o.append(_txt(340, 506,
                  esc("Blue-grey dashed: fuzzy logic control links   ·   "
                      "black: process streams"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ cột dehydrate axit terephthalic điều khiển mờ: PC và LC vòng đỉnh tháp tới Vent và To NBA decanter; Reflux from MA and NBA/PX strippers, Spray from atm. abs., Spray from HP abs., Water draw from reactors và Caustic vào tháp; FC van hơi 5 Kg steam cùng TC, LC, PI, AI và H2O, % dẫn To high pr. abs và To HAc tank — Terephthalic acid dehydrator fuzzy logic scheme with a column, overhead PC and LC loop to Vent and NBA decanter, reflux from MA and NBA/PX strippers, caustic, atmospheric and HP absorber sprays, reactor water draw, TC/LC/PI/AI loops, an FC steam valve marked 5 Kg steam and an H2O percent valve to the high-pressure absorber and HAc tank"))
    return _fig(
        s,
        "Hình 18.3 · Sơ đồ cột dehydrate được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: vòng PC và LC ở đỉnh tháp dẫn tới Vent và To NBA decanter, trong khi Reflux from MA and NBA/PX strippers, Spray from atm. abs., Spray from HP abs., Water draw from reactors và Caustic cấp vào tháp; FC điều khiển van hơi 5 Kg steam, còn TC, LC, PI, AI và van H2O, % dẫn ra To high pr. abs và To HAc tank.",
        "Figure 18.3 · Simplified vector redrawing of the dehydrator scheme from the printed artwork: PC and LC loops at the column top lead to Vent and To NBA decanter, while Reflux from MA and NBA/PX strippers, Spray from atm. abs., Spray from HP abs., Water draw from reactors and Caustic enter the column; FC controls the 5 Kg steam valve, and TC, LC, PI, AI and the H2O, % valve lead to To high pr. abs and To HAc tank.",
        "Sơ đồ cột dehydrate có vòng PC/LC đỉnh tháp, reflux, spray, nước từ reactor, hơi 5 Kg qua FC, các vòng TC/LC/PI/AI và van H2O, % tới high pr. abs cùng HAc tank.",
        "Dehydrator column with PC/LC overhead loop, reflux and sprays, reactor water draw, FC 5 Kg steam valve, TC/LC/PI/AI loops and an H2O percent valve to the high-pressure absorber and HAc tank")


# ------------------------------------------------------------------ 18.4
@_reg
def fig_f184():
    """Figure 18.4 - Utilities and cogeneration topology (p. 211)."""
    w, h = 680, 520
    o = [_defs()]
    o.append(_rect(14, 12, 652, 496, fill="#eaf5fa",
                   sw=1.2, stroke="#9fc4d6"))
    _title(o, "UTILITIES - COGENERATION TOPOLOGY",
           "Fuel to boiler house and DS, HPS/MPS/LPS headers to process blocks, "
           "GT1/GT2 gas turbines with WHB and stack, electricity export/import, "
           "LD valve, T2, Air branch and water treatment")

    # ---- boiler house, DS and the three steam headers
    o.append(_txt(38, 114, esc("Fuel"), 6.8, anchor="start", color=INK))
    o.append(_arrow(38, 118, 124, 118, sw=1.1, color=INK))
    o.append(_blk(124, 94, 130, 50, "Boiler house", size=7.4))
    o.append(_poly([(304, 108), (322, 96), (340, 108), (322, 120)],
                   fill="#ffffff", sw=1.1, color=INK, close=True))
    o.append(_txt(322, 90, esc("DS"), 6.8, color=INK))
    o.append(_arrow(254, 119, 304, 119, sw=1.1, color=INK))
    o.append(_arrow(340, 119, 458, 84, sw=1.1, color=INK))
    o.append(_line(458, 84, 458, 78, sw=1.0, color=INK))
    o.append(_line(452, 78, 646, 78, sw=1.2, color=INK))
    o.append(_line(452, 74, 452, 84, sw=1.0, color=INK))
    o.append(_line(646, 74, 646, 84, sw=1.0, color=INK))
    o.append(_txt(464, 72, esc("HPS"), 6.8, anchor="start", color=INK))
    o.append(_circle(440, 112, 10, fill="#ffffff", sw=1.0, color=INK))
    o.append(_poly([(462, 96), (462, 126), (486, 111)],
                   fill="#dbeafe", sw=1.1, color=BLUE, close=True))
    o.append(_txt(474, 94, esc("T1"), 6.8, color=INK))
    o.append(_arrow(468, 78, 468, 96, sw=1.0, color=BLUE))
    o.append(_arrow(486, 111, 510, 111, sw=1.0, color=BLUE))
    o.append(_blk(510, 92, 78, 40, "Process", size=7.0))
    o.append(_blk(598, 92, 62, 40, "Process", size=7.0))
    o.append(_arrow(556, 78, 556, 92, sw=1.0, color=BLUE))
    o.append(_arrow(628, 78, 628, 92, sw=1.0, color=BLUE))

    # ---- GT1 / GT2 gas turbines, air and waste-heat boilers
    o.append(_txt(38, 182, esc("Air"), 6.8, anchor="start", color=INK))
    o.append(_arrow(38, 186, 160, 186, sw=1.0, color=INK))
    o.append(_circle(118, 186, 10, fill="#ffffff", sw=1.0, color=INK))
    o.append(_poly([(152, 174), (152, 198), (176, 186)],
                   fill="#dbeafe", sw=1.1, color=BLUE, close=True))
    o.append(_blk(190, 176, 56, 18, "GT1", size=6.8, hi=True))
    o.append(_poly([(246, 181), (246, 189), (268, 185)],
                   fill="#ffffff", sw=1.0, color=INK, close=True))
    o.append(_arrow(268, 185, 296, 202, sw=1.0, color=INK))
    o.append(_blk(296, 194, 78, 36, "WHB", size=7.2))
    o.append(_arrow(374, 196, 396, 176, sw=1.0, color=GREY))
    o.append(_txt(402, 174, esc("Stack"), 6.8, anchor="start", color=INK))
    o.append(_arrow(402, 172, 402, 154, sw=1.1, color=GREY))

    o.append(_txt(38, 282, esc("Air"), 6.8, anchor="start", color=INK))
    o.append(_arrow(38, 286, 160, 286, sw=1.0, color=INK))
    o.append(_circle(118, 286, 10, fill="#ffffff", sw=1.0, color=INK))
    o.append(_poly([(152, 274), (152, 298), (176, 286)],
                   fill="#dbeafe", sw=1.1, color=BLUE, close=True))
    o.append(_blk(190, 276, 56, 18, "GT2", size=6.8, hi=True))
    o.append(_poly([(246, 281), (246, 289), (268, 285)],
                   fill="#ffffff", sw=1.0, color=INK, close=True))
    o.append(_arrow(268, 285, 296, 302, sw=1.0, color=INK))
    o.append(_blk(296, 294, 78, 36, "WHB", size=7.2))
    o.append(_arrow(374, 296, 396, 276, sw=1.0, color=GREY))
    o.append(_arrow(396, 276, 396, 232, sw=1.0, color=GREY))

    # ---- MPS / LPS headers, process blocks and LD / T2 branch
    o.append(_line(452, 232, 646, 232, sw=1.2, color=INK))
    o.append(_line(452, 228, 452, 238, sw=1.0, color=INK))
    o.append(_line(646, 228, 646, 238, sw=1.0, color=INK))
    o.append(_txt(464, 226, esc("MPS"), 6.8, anchor="start", color=INK))
    o.append(_arrow(468, 232, 468, 258, sw=1.0, color=BLUE))
    o.append(_arrow(556, 232, 556, 258, sw=1.0, color=BLUE))
    o.append(_blk(428, 258, 82, 42, "Process", size=7.0))
    o.append(_txt(540, 226, esc("LD"), 6.8, color=INK))
    o.append(_valve(540, 246))
    o.append(_arrow(540, 250, 540, 290, sw=1.0, color=BLUE))
    o.append(_poly([(574, 280), (574, 304), (598, 292)],
                   fill="#dbeafe", sw=1.1, color=BLUE, close=True))
    o.append(_txt(578, 276, esc("T2"), 6.8, color=INK))
    o.append(_arrow(598, 292, 628, 292, sw=1.0, color=BLUE))
    o.append(_txt(642, 284, esc("Air"), 6.8, anchor="end", color=INK))
    o.append(_line(452, 388, 646, 388, sw=1.2, color=INK))
    o.append(_line(452, 384, 452, 394, sw=1.0, color=INK))
    o.append(_line(646, 384, 646, 394, sw=1.0, color=INK))
    o.append(_txt(464, 382, esc("LPS"), 6.8, anchor="start", color=INK))
    o.append(_arrow(468, 388, 468, 418, sw=1.0, color=BLUE))
    o.append(_arrow(540, 388, 540, 418, sw=1.0, color=BLUE))
    o.append(_arrow(576, 388, 576, 418, sw=1.0, color=BLUE))
    o.append(_arrow(628, 388, 628, 418, sw=1.0, color=BLUE))

    # ---- water treatment, bottom process and electricity interchange
    o.append(_blk(458, 418, 120, 46, "Water\ntreatment", size=7.0))
    o.append(_blk(590, 418, 62, 46, "Process", size=7.0))
    o.append(_txt(46, 376, esc("Export elec."), 6.8, anchor="start", color=INK))
    o.append(_arrow(46, 380, 110, 380, sw=1.0, color=GREY, dash="4 3"))
    o.append(_txt(46, 404, esc("Import elec."), 6.8, anchor="start", color=INK))
    o.append(_arrow(110, 408, 46, 408, sw=1.0, color=GREY, dash="4 3"))
    o.append(_line(562, 441, 578, 441, sw=1.0, color=GREY))
    o.append(_arrow(578, 441, 590, 441, sw=1.0, color=GREY))
    o.append(_txt(340, 490,
                  esc("Black: steam and fuel   ·   blue: turbine, steam and "
                      "process flow   ·   grey dashed: electricity and DS links"),
                  6.4, color=GREY))
    _foot(o, h)
    s = svg(w, h, "".join(o),
            esc("Sơ đồ tiện ích và đồng phát: Fuel vào Boiler house qua DS tới đầu cuối HPS, MPS và LPS cấp cho các khối Process; GT1 và GT2 có Air, lọc khí, WHB và Stack, kết nối Export elec. và Import elec.; LD, T2 và nhánh Air nối MPS với LPS, Water treatment nằm dưới cùng — Utilities cogeneration topology with fuel to boiler house and DS, HPS/MPS/LPS steam headers feeding process blocks, GT1 and GT2 turbines with air intake, WHB waste-heat boilers and stack, electricity export and import, an LD valve, T2 and Air branch, and water treatment"))
    return _fig(
        s,
        "Hình 18.4 · Sơ đồ được bản vẽ lại dạng vector và đã đơn giản hóa theo ảnh in: Fuel vào Boiler house rồi qua DS lên đầu cuối HPS, tiếp tục qua T1 và các đầu cuối MPS, LPS tới bốn khối Process; GT1 và GT2 nhận Air, đẩy khí qua WHB tới Stack và nối Export elec., Import elec., trong khi LD, T2 và nhánh Air nối MPS với LPS và Water treatment nhận nước từ các khối Process.",
        "Figure 18.4 · Simplified vector redrawing of the utilities cogeneration topology from the printed artwork: Fuel enters the Boiler house and passes through DS to the HPS header, then through T1 and the MPS and LPS headers to four Process blocks; GT1 and GT2 take Air, send gas through WHB to the Stack and connect to Export elec. and Import elec., while the LD valve, T2 and Air branch link the MPS and LPS levels and Water treatment receives water from the process blocks.",
        "Sơ đồ tiện ích: Boiler house, DS, các đầu cuối HPS/MPS/LPS, GT1/GT2 với WHB và Stack, xuất nhập điện, van LD, T2, nhánh Air và Water treatment.",
        "Utilities scheme with boiler house, DS, HPS/MPS/LPS headers, GT1/GT2 turbines with WHB and stack, electricity export/import, LD valve, T2, Air branch and water treatment")
