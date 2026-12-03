# -*- coding: utf-8 -*-
"""Vector figures 10.10-10.17 for FII Unit 10 (Piezoelectric Sensors).

All artwork is a simplified, legible redraw of the printed page figures.
Shared primitives are imported from ``fiifig09_common``; this module only
composes figures and returns the shared vfig 5-tuple through ``_caption``.
"""
from fiifig09_common import (make_registry, T, _txt, _defs_for, A, _caption,
                             _res, _cap_across, _cap_series, _rect, _line,
                             _circle, _ellipse, _poly, _path,
                             INK, BLUE, GREEN, GREY)

FIGS, _reg = make_registry("b")


# ------------------------------------------------------------------ helpers
def _gnd(x, y):
    return (_line(x, y, x, y + 5, sw=1.2)
            + _line(x - 14, y + 5, x + 14, y + 5, sw=1.3)
            + _line(x - 9, y + 10, x + 9, y + 10, sw=1.1)
            + _line(x - 4, y + 15, x + 4, y + 15, sw=1.0))


def _dot(x, y, r=3.0):
    return _circle(x, y, r, fill=INK, sw=0)


def _opamp(cx, cy):
    """Triangle op-amp with apex pointing right."""
    return (_poly([(cx - 55, cy - 40), (cx - 55, cy + 40), (cx + 50, cy)],
                  fill="#eef3fb", sw=1.3, close=True)
            + T(cx - 26, cy - 16, "−", 12)
            + T(cx - 26, cy + 24, "+", 11))


# ------------------------------------------------------------------ 10.10
@_reg
def fig_f1010():
    tag = "f1010"
    o = [_defs_for(tag)]
    # charge source and the input R-C parallel combination
    o.append(_circle(110, 160, 20, fill="#ffffff", sw=1.3))
    o.append(A(tag, 110, 172, 110, 148, sw=1.2))
    o.append(T(72, 152, "q", 11, anchor="end"))
    o.append(A(tag, 78, 172, 78, 140, sw=1.1))
    o.append(_line(110, 140, 110, 115, sw=1.25))
    o.append(_line(110, 180, 110, 205, sw=1.25))
    o.append(_line(110, 115, 350, 115, sw=1.25))
    o.append(_line(110, 205, 260, 205, sw=1.25))
    o.append(_res(190, 160, 90, length=44))
    o.append(T(206, 164, "R", 10, anchor="start"))
    o.append(_cap_across(260, 115, 205, tag, "C"))
    o.append(_dot(250, 205))
    o.append(_gnd(250, 205))
    # op-amp: plus input grounded
    o.append(_opamp(400, 140))
    o.append(_line(350, 165, 300, 165, sw=1.25))
    o.append(_line(300, 165, 300, 215, sw=1.25))
    o.append(_gnd(300, 215))
    # feedback: Rf in parallel with Cf
    o.append(_line(340, 115, 340, 45, sw=1.25))
    o.append(_line(340, 115, 340, 78, sw=1.25))
    o.append(_res(405, 45, 0, length=54))
    o.append(T(405, 34, "Rf", 9))
    o.append(_cap_series(340, 78, 470, tag, "Cf"))
    o.append(_line(470, 78, 470, 140, sw=1.25))
    o.append(_line(470, 45, 470, 140, sw=1.25))
    o.append(_line(450, 140, 520, 140, sw=1.25))
    o.append(T(526, 144, "eₒ", 11, anchor="start", color=BLUE))
    return _caption("".join(o), 260,
                    "Hình 10.10 · Đo bằng bộ khuếch đại điện tích.",
                    "Figure 10.10 · Measurement using charge amplifier.",
                    "Nguồn điện tích q được mắc song song với R và C ở đầu vào của bộ "
                    "khuếch đại; Rf và Cf hồi tiếp từ đầu ra eₒ về đầu vào đảo, đầu vào "
                    "không đảo nối đất.",
                    "A charge source q feeds an input parallel R and C into the amplifier; "
                    "Rf and Cf provide feedback from the output eo to the inverting input "
                    "while the non-inverting input is grounded")


# ------------------------------------------------------------------ 10.11
@_reg
def fig_f1011():
    tag = "f1011"
    o = [_defs_for(tag)]
    # accelerometer housing in cross-section
    o.append(_rect(135, 250, 410, 22, fill="#e9edf2", sw=1.2))
    o.append(_rect(150, 40, 380, 210, fill="url(#%s_h6)" % tag, sw=1.2))
    o.append(_rect(172, 62, 336, 188, fill="#ffffff", sw=1.1))
    # post, proof mass and sensor stack
    o.append(_rect(310, 62, 50, 90, fill="url(#%s_h7)" % tag, sw=1.1))
    o.append(_rect(245, 105, 65, 42, fill="#eef3fb", sw=1.2))
    o.append(A(tag, 258, 126, 294, 126, sw=1.1))
    o.append(_rect(270, 152, 40, 98, fill="url(#%s_h7)" % tag, sw=1.1))
    o.append(_rect(360, 152, 40, 98, fill="url(#%s_h7)" % tag, sw=1.1))
    # printed leader labels
    o.append(T(75, 92, "Post", 10, anchor="end"))
    o.append(_line(80, 95, 308, 92, sw=0.9))
    o.append(T(75, 137, "Proof mass", 10, anchor="end"))
    o.append(_line(80, 140, 243, 137, sw=0.9))
    o.append(_line(532, 117, 545, 117, sw=0.9))
    o.append(T(550, 113, "Accelerometer", 10, anchor="start"))
    o.append(T(550, 127, "housing", 10, anchor="start"))
    o.append(_line(402, 196, 545, 196, sw=0.9))
    o.append(T(550, 192, "Piezoelectric", 10, anchor="start"))
    o.append(T(550, 206, "sensor", 10, anchor="start"))
    return _caption("".join(o), 300,
                    "Hình 10.11 · Cấu hình cơ bản của đầu thu địa chấn.",
                    "Figure 10.11 · The basic configuration of a seismic pickup.",
                    "Mặt cắt đầu thu địa chấn với vỏ bằng thép không gỉ, cột chống, "
                    "khối lượng kiểm chứng và cảm biến áp điện kẹp giữa cột và đế.",
                    "Cross-section of a seismic pickup showing the accelerometer housing, "
                    "post, proof mass and piezoelectric sensor clamped between the post "
                    "and the base")


# ------------------------------------------------------------------ 10.12
@_reg
def fig_f1012():
    tag = "f1012"
    o = [_defs_for(tag)]
    o.append(A(tag, 40, 80, 88, 80))
    o.append(T(64, 70, "aᵢ", 11, color=BLUE))
    o.append(_rect(90, 54, 160, 52, fill="#eef3fb", sw=1.2))
    o.append(T(170, 85, "Seismic Transducer", 9))
    o.append(A(tag, 252, 80, 308, 80))
    o.append(T(280, 70, "xₒ", 11, color=BLUE))
    o.append(_rect(310, 54, 60, 52, fill="#eef3fb", sw=1.2))
    o.append(T(340, 85, "K", 11))
    o.append(A(tag, 372, 80, 438, 80))
    o.append(T(405, 70, "fᵢ", 11, color=BLUE))
    o.append(_rect(440, 54, 180, 52, fill="#eef3fb", sw=1.2))
    o.append(T(530, 85, "Piezoelectric Transducer", 9))
    o.append(A(tag, 622, 80, 665, 80))
    o.append(T(644, 70, "eₒ", 11, color=BLUE))
    o.append(T(375, 142, "K → Stiffness of the crystal", 9))
    return _caption("".join(o), 175,
                    "Hình 10.12 · Sơ đồ khối.",
                    "Figure 10.12 · The block diagram.",
                    "Sơ đồ khối: aᵢ đi qua đầu thu địa chấn cho xₒ, qua độ cứng K của "
                    "tinh thể cho fᵢ, rồi qua bộ chuyển đổi áp điện cho eₒ.",
                    "Block diagram: ai passes through the seismic transducer to xo, "
                    "through the crystal stiffness K to fi, and through the piezoelectric "
                    "transducer to eo")


# ------------------------------------------------------------------ 10.13
@_reg
def fig_f1013():
    tag = "f1013"
    o = [_defs_for(tag)]
    # axes
    o.append(_line(130, 230, 620, 230, sw=1.2))
    o.append(A(tag, 605, 230, 640, 230, sw=1.0))
    o.append(_line(130, 230, 130, 55, sw=1.2))
    o.append(A(tag, 130, 70, 130, 45, sw=1.0))
    # response: rise to (d/c), flat band, resonant peak at the natural frequency
    o.append(_path("M 130 230 C 155 230 172 125 245 125 L 470 125 "
                   "C 500 125 505 75 540 75 C 575 75 585 230 615 230",
                   sw=1.8))
    o.append(_line(130, 125, 245, 125, sw=1.0, dash="4 4", color=GREY))
    o.append(_line(245, 125, 245, 230, sw=1.0, dash="4 4", color=GREY))
    o.append(_line(540, 75, 540, 230, sw=1.0, dash="4 4", color=GREY))
    o.append(T(122, 122, "(d/c)", 11, anchor="end"))
    o.append(T(245, 248, "1/τ", 10))
    o.append(T(540, 248, "ωₙ", 10))
    o.append(T(648, 234, "ω", 11, anchor="start"))
    o.append(_txt(568, 88, "ξ", 13, color=BLUE))
    o.append(_txt(588, 92, "damping ratio", 8, color=BLUE))
    # ordinate magnitude, set as a stacked fraction
    o.append(_line(55, 153, 125, 153, sw=1.0))
    o.append(_txt(90, 148, "e<sub>o</sub>", 12))
    o.append(_txt(90, 170, "f<sub>input</sub>", 12))
    o.append(_txt(90, 190, "(jω)", 10))
    o.append(_line(52, 136, 52, 200, sw=1.2))
    o.append(_line(128, 136, 128, 200, sw=1.2))
    return _caption("".join(o), 280,
                    "Hình 10.13 · Đường đặc trưng đáp ứng.",
                    "Figure 10.13 · The response curve.",
                    "Đồ thị độ lớn eₒ/f_input(jω) theo tần số ω: tăng tới mức (d/c) tại "
                    "1/τ, nằm phẳng, có đỉnh cộng hưởng tại tần số tự nhiên ωₙ rồi giảm; "
                    "ξ là tỉ số cản.",
                    "Magnitude of eo over finput at jω versus frequency omega: it rises "
                    "to the level d/c at 1/tau, stays flat, peaks at the natural frequency "
                    "omega-n and then falls; xi denotes the damping ratio")


# ------------------------------------------------------------------ 10.14
@_reg
def fig_f1014():
    tag = "f1014"
    o = [_defs_for(tag)]
    o.append(_rect(280, 95, 32, 115, fill="#eef3fb", sw=1.2))
    o.append(_rect(312, 65, 32, 145, fill="#f4efe4", sw=1.2))
    o.append(A(tag, 145, 120, 278, 120, sw=0.9))
    o.append(T(140, 112, "Lead zirconate", 10, anchor="end"))
    o.append(T(140, 126, "titanate", 10, anchor="end"))
    o.append(_line(346, 100, 420, 100, sw=0.9))
    o.append(T(425, 103, "Substrate", 10, anchor="start"))
    return _caption("".join(o), 250,
                    "Hình 10.14 · Unimorph.",
                    "Figure 10.14 · Unimorph.",
                    "Tấm đơn áp điện gồm một lớp chì zirconat titanat mỏng dán lên một "
                    "đế thụ động; hai lớp có chiều cao khác nhau.",
                    "A unimorph made by bonding a thin lead zirconate titanate layer to a "
                    "taller inactive substrate")


# ------------------------------------------------------------------ 10.15
@_reg
def fig_f1015():
    tag = "f1015"
    o = [_defs_for(tag)]
    o.append(_poly([(150, 170), (300, 130), (540, 170), (390, 210)],
                   fill="#f4efe4", sw=1.2, close=True))
    o.append(_poly([(150, 150), (300, 110), (540, 150), (390, 190)],
                   fill="#eef3fb", sw=1.2, close=True))
    for x1, y1, x2, y2 in ((150, 150, 150, 170), (300, 110, 300, 130),
                           (540, 150, 540, 170), (390, 190, 390, 210)):
        o.append(_line(x1, y1, x2, y2, sw=1.1))
    o.append(A(tag, 390, 75, 390, 105, sw=1.2))
    o.append(A(tag, 390, 105, 390, 75, sw=1.2))
    o.append(T(405, 88, "Driving force of", 10, anchor="start"))
    o.append(T(405, 103, "generated motion", 10, anchor="start"))
    return _caption("".join(o), 250,
                    "Hình 10.15 · Bimorph.",
                    "Figure 10.15 · Bimorph.",
                    "Tấm kép áp điện gồm hai lớp gắn chặt; lực sinh ra làm hai lớp giãn "
                    "theo chiều ngược nhau và tạo chuyển động uốn.",
                    "A bimorph of two bonded piezoelectric layers; the generated force "
                    "makes the layers deform in opposite directions and bend")


# ------------------------------------------------------------------ 10.16
@_reg
def fig_f1016():
    tag = "f1016"
    o = [_defs_for(tag)]
    o.append(_ellipse(340, 75, 110, 26, fill="#ffffff", sw=1.2))
    o.append(_line(230, 75, 230, 195, sw=1.2))
    o.append(_line(450, 75, 450, 195, sw=1.2))
    for y in (105, 135, 165):
        o.append(_ellipse(340, y, 110, 26, fill="none", sw=1.1))
    o.append(_ellipse(340, 195, 110, 26, fill="#ffffff", sw=1.2))
    o.append(_path("M 230 195 A 110 26 0 0 0 450 195", sw=1.2))
    o.append(A(tag, 205, 195, 205, 75, sw=1.1, color=GREEN))
    return _caption("".join(o), 250,
                    "Hình 10.16 · Cụm chồng phần tử truyền động.",
                    "Figure 10.16 · Actuator stack.",
                    "Cụm gồm nhiều phần tử áp điện xếp chồng theo chiều cơ học nối tiếp "
                    "và điện song song, tạo tổng dịch chuyển lớn.",
                    "A stack of piezoelectric elements connected mechanically in series "
                    "and electrically in parallel so their displacements add")


# ------------------------------------------------------------------ 10.17
@_reg
def fig_f1017():
    tag = "f1017"
    o = [_defs_for(tag)]
    # aluminium horn and the sandwich disc stack
    o.append(_poly([(250, 175), (430, 175), (520, 300), (160, 300)],
                   fill="#e9edf2", sw=1.2, close=True))
    o.append(_ellipse(340, 175, 92, 18, fill="#dfe6ee", sw=1.2))
    o.append(_ellipse(340, 153, 92, 18, fill="#eef3fb", sw=1.2))
    o.append(_ellipse(340, 131, 92, 18, fill="#dfe6ee", sw=1.2))
    o.append(_line(248, 131, 248, 175, sw=1.1))
    o.append(_line(432, 131, 432, 175, sw=1.1))
    o.append(_rect(322, 72, 36, 10, fill="#ffffff", sw=1.2))
    o.append(_rect(330, 82, 20, 52, fill="#ffffff", sw=1.2))
    o.append(_line(340, 92, 340, 250, sw=1.0, dash="4 3", color=GREY))
    # printed component labels
    o.append(A(tag, 350, 82, 545, 95, sw=0.9))
    o.append(T(550, 98, "Bolt", 10, anchor="start"))
    o.append(_line(432, 133, 545, 140, sw=0.9))
    o.append(T(550, 143, "Steel", 10, anchor="start"))
    o.append(_line(432, 155, 545, 180, sw=0.9))
    o.append(T(550, 183, "Piezoceramic", 10, anchor="start"))
    o.append(_line(470, 235, 545, 258, sw=0.9))
    o.append(T(550, 261, "Aluminium", 10, anchor="start"))
    return _caption("".join(o), 330,
                    "Hình 10.17 · Sơ đồ bộ chuyển đổi áp điện dạng kẹp.",
                    "Figure 10.17 · Schematic of sandwich piezoelectric transducer.",
                    "Bộ chuyển đổi dạng kẹp gồm các vòng piezoceramic ép giữa các lớp "
                    "thép, được siết bằng bu lông và gắn vào thân nhôm hình nón.",
                    "A sandwich transducer with piezoceramic discs held between steel "
                    "layers, tightened by a bolt and mounted on an aluminium horn")
