# -*- coding: utf-8 -*-
"""Vector figures 14.1-14.10 for FII Unit 14 (pH and Viscosity Measurement).

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua,
Wiley India, 2011. Printed labels and values follow the rendered pages.
All drawings are vector-only; every label is emitted through T().
"""
import math

from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line, _circle, _poly, _path, _res, BLUE, GREY, INK,
)

FIGS, _reg = make_registry("14")


def _lead(tag, x1, y1, x2, y2, color=GREY):
    return _line(x1, y1, x2, y2, sw=0.9, color=color)


def _hatch(x1, y1, x2, y2, step=9, color=GREY):
    o = []
    n = max(1, int((y2 - y1) / step))
    for i in range(n + 1):
        y = y1 + (y2 - y1) * i / float(n)
        o.append(_line(x1, y, x2, y, sw=0.7, color=color))
    return "".join(o)


def _ground(x, y):
    return (_line(x, y - 8, x, y, sw=1.1)
            + _line(x - 12, y, x + 12, y, sw=1.2)
            + _line(x - 8, y + 4, x + 8, y + 4, sw=1.0)
            + _line(x - 4, y + 8, x + 4, y + 8, sw=0.9))


# ----------------------------------------------------------------- 14.1
@_reg
def fig_f1401():
    tag = "f1401"
    o = [_defs_for(tag)]
    x0, step, base = 130, 31, 235
    o.append(_line(x0 - 10, base, x0 + 14 * step + 14, base, sw=1.3))
    for i in range(15):
        x = x0 + i * step
        o.append(_line(x, base, x, base - (11 if i % 7 == 0 else 7), sw=1.0))
        o.append(T(x, base + 17, str(i), 8.5))
    o.append(T(x0 + 14 * step + 58, base + 17, "pH scale", 9, anchor="start"))
    marks = [
        (0, "10⁻¹⁴", "1"),
        (3, "10⁻¹¹", "10⁻³"),
        (7, "10⁻⁷", "10⁻⁷"),
        (11, "10⁻³", "10⁻¹¹"),
        (14, "1", "10⁻¹⁴"),
    ]
    for i, top, bottom in marks:
        x = x0 + i * step
        o.append(A(tag, x, base - 14, x, base - 36, sw=1.2))
        o.append(T(x, base - 41, bottom, 8.2))
        o.append(A(tag, x, base - 50, x, base - 72, sw=1.2))
        o.append(T(x, base - 77, top, 8.2))
    o.append(T(175, 88, "Strong acid", 9.5))
    o.append(T(x0 + 7 * step, 88, "Neutral", 9.5))
    o.append(T(x0 + 13 * step + 20, 88, "Strong base", 9.5))
    o.append(T(605, 152, "Hydroxyl ions", 8.6, anchor="start"))
    o.append(T(605, 197, "Hydrogen ions", 8.6, anchor="start"))
    return _caption("".join(o), 280,
                    "Hình 14.1 · Thang pH.",
                    "Figure 14.1 · pH scale.",
                    "Thang pH từ 0 đến 14 với các mũi tên tại 0, 3, 7, 11 và 14; nhãn Strong acid, "
                    "Neutral, Strong base, Hydroxyl ions và Hydrogen ions cùng các giá trị 10 mũ −14 "
                    "đến 1 được giữ như bản in.",
                    "pH scale from 0 to 14 with arrows at 0, 3, 7, 11 and 14; labels Strong acid, "
                    "Neutral, Strong base, Hydroxyl ions and Hydrogen ions with printed values "
                    "from 10 to the power −14 to 1.")


# ----------------------------------------------------------------- 14.2
@_reg
def fig_f1402():
    tag = "f1402"
    o = [_defs_for(tag)]
    o.append(_line(270, 55, 270, 82, sw=1.4))
    o.append(_rect(258, 82, 24, 30, fill="#ffffff"))
    o.append(_path("M 246,112 L 246,205 Q 246,236 270,244 Q 294,236 294,205 L 294,112 Z",
                   fill="#ffffff", sw=1.3))
    o.append(_path("M 254,112 L 254,203 Q 254,228 270,236 Q 286,228 286,203 L 286,112",
                   sw=1.0))
    o.append(_path("M 252,238 Q 270,268 288,238 Q 294,268 270,286 Q 246,268 252,238 Z",
                   fill="#eef3fb", sw=1.3))
    for y in range(244, 279, 7):
        o.append(_line(253, y, 287, y, sw=0.6, dash="3 3", color=GREY))
    o.append(_line(270, 205, 270, 265, sw=1.2))
    for y in (245, 257, 269):
        o.append(_circle(270, y, 3.2, fill="#ffffff"))
    o.append(_lead(tag, 284, 68, 390, 68))
    o.append(T(397, 72, "Electrode lead", 9.2, anchor="start"))
    o.append(_lead(tag, 294, 135, 390, 135))
    o.append(T(397, 139, "Glass container", 9.2, anchor="start"))
    o.append(_lead(tag, 274, 252, 390, 232))
    o.append(T(397, 236, "Platinum wire", 9.2, anchor="start"))
    o.append(_lead(tag, 282, 274, 390, 276))
    o.append(T(397, 280, "Buffer solution", 9.2, anchor="start"))
    return _caption("".join(o), 330,
                    "Hình 14.2 · Điện cực thủy tinh đo pH.",
                    "Figure 14.2 · Measuring glass electrode for pH measurement.",
                    "Điện cực thủy tinh có dây dẫn, vỏ thủy tinh, dây bạch kim và dung dịch đệm; "
                    "các nhãn được giữ như bản in.",
                    "Glass pH electrode with electrode lead, glass container, platinum wire and "
                    "buffer solution; printed labels retained.")


# ----------------------------------------------------------------- 14.3
@_reg
def fig_f1403():
    tag = "f1403"
    o = [_defs_for(tag)]
    o.append(_line(300, 45, 300, 70, sw=1.4))
    o.append(_path("M 258,70 L 342,70 L 342,300 Q 342,330 300,340 Q 258,330 258,300 Z",
                   fill="#ffffff", sw=1.3))
    o.append(_rect(280, 92, 40, 218, fill="#ffffff", sw=1.0))
    o.append(_hatch(282, 105, 318, 215))
    o.append(T(300, 100, "KCl solution", 7.5))
    o.append(_hatch(282, 222, 318, 298, step=7))
    o.append(T(300, 257, "Hg + HgCl", 7.2))
    o.append(T(300, 270, "solution", 7.2))
    o.append(_poly([(258, 300), (342, 300), (354, 335), (246, 335)],
                   fill="#e8e8e8", sw=1.2, close=True))
    o.append(T(300, 321, "ground-glass joint", 7.0))
    o.append(_lead(tag, 303, 58, 410, 58))
    o.append(T(417, 62, "Electrode lead", 9.0, anchor="start"))
    o.append(_lead(tag, 342, 118, 410, 105))
    o.append(T(417, 109, "Glass container", 9.0, anchor="start"))
    o.append(_lead(tag, 320, 160, 410, 155))
    o.append(T(417, 159, "KCl solution", 9.0, anchor="start"))
    o.append(_lead(tag, 320, 252, 410, 210))
    o.append(T(417, 214, "Hg + HgCl solution", 9.0, anchor="start"))
    o.append(_lead(tag, 350, 322, 410, 270))
    o.append(T(417, 274, "Ground-glass joint", 8.2, anchor="start"))
    o.append(T(417, 292, "for liquid junction", 8.2, anchor="start"))
    return _caption("".join(o), 370,
                    "Hình 14.3 · Điện cực tham chiếu calomel.",
                    "Figure 14.3 · Calomel reference electrode.",
                    "Điện cực calomel gồm dây dẫn, vỏ thủy tinh, dung dịch KCl, dung dịch Hg + HgCl "
                    "và mối nối thủy tinh mờ ở đáy.",
                    "Calomel reference electrode with electrode lead, glass container, KCl solution, "
                    "Hg + HgCl solution and a ground-glass liquid junction at the base.")


# ----------------------------------------------------------------- 14.4
@_reg
def fig_f1404():
    tag = "f1404"
    o = [_defs_for(tag)]
    o.append(_line(330, 40, 330, 62, sw=1.3))
    o.append(T(400, 45, "Connecting cable", 9.0, anchor="start"))
    o.append(_rect(292, 62, 76, 45, fill="#ffffff"))
    o.append(_rect(298, 112, 64, 42, fill="#eef3fb"))
    for i in range(5):
        x = 300 + i * 14
        o.append(_line(x, 114, x + 56, 152, sw=0.7, color=GREY))
        o.append(_line(x, 152, x + 56, 114, sw=0.7, color=GREY))
    o.append(_line(310, 154, 310, 270))
    o.append(_line(350, 154, 350, 270))
    o.append(_path("M 310,270 Q 310,300 330,310 Q 350,300 350,270 Z",
                   fill="#ffffff", sw=1.3))
    o.append(_line(342, 154, 342, 292, sw=1.2, color=BLUE))
    for y in range(170, 285, 12):
        o.append(_line(314, y, 338, y, sw=0.6, dash="3 3", color=GREY))
    o.append(_circle(330, 298, 12, fill="#eef3fb", sw=1.0))
    for dx in (-6, 0, 6):
        for dy in (-4, 2, 7):
            o.append(_circle(330 + dx, 298 + dy, 1.2, fill=INK, sw=0.3))
    o.append(_lead(tag, 298, 133, 250, 133))
    o.append(T(244, 137, "Screening", 9.0, anchor="end"))
    o.append(_lead(tag, 310, 195, 250, 185))
    o.append(T(244, 189, "Non-responsive", 8.5, anchor="end"))
    o.append(T(244, 200, "glass body", 8.5, anchor="end"))
    o.append(_lead(tag, 342, 220, 410, 220))
    o.append(T(417, 224, "Reference electrode", 9.0, anchor="start"))
    o.append(_lead(tag, 335, 250, 410, 258))
    o.append(T(417, 262, "Reference solution", 9.0, anchor="start"))
    o.append(_lead(tag, 318, 302, 250, 290))
    o.append(T(244, 294, "pH-responsive", 8.5, anchor="end"))
    o.append(T(244, 305, "glass membrane", 8.5, anchor="end"))
    return _caption("".join(o), 350,
                    "Hình 14.4 · Đầu dò pH kết hợp.",
                    "Figure 14.4 · Combined pH probe.",
                    "Đầu dò pH kết hợp có cáp nối, lớp che, thân thủy tinh không nhạy, điện cực tham "
                    "chiếu, dung dịch tham chiếu và màng thủy tinh nhạy pH.",
                    "Combined pH probe with connecting cable, screening, non-responsive glass body, "
                    "reference electrode, reference solution and pH-responsive glass membrane.")


# ----------------------------------------------------------------- 14.5
@_reg
def fig_f1405():
    tag = "f1405"
    o = [_defs_for(tag)]
    o.append(A(tag, 130, 285, 130, 95, sw=1.3, color=INK))
    o.append(A(tag, 130, 285, 320, 285, sw=1.3, color=INK))
    o.append(T(119, 100, "y", 10, anchor="end"))
    o.append(T(325, 289, "v", 10, anchor="start"))
    o.append(_path("M 178,278 C 178,224 192,170 245,138", sw=1.6))
    for y, xend in ((258, 181), (228, 185), (198, 196), (168, 215)):
        o.append(A(tag, 150, y, xend, y, sw=1.1, color=BLUE))
    o.append(_line(245, 138, 245, 150, sw=1.0))
    o.append(T(258, 205, "τ = μ dv/dy", 10.5, anchor="start"))
    return _caption("".join(o), 320,
                    "Hình 14.5 · Quan hệ giữa gradient độ nhớt và ứng suất cắt.",
                    "Figure 14.5 · Relation between viscosity gradient and fluid shear.",
                    "Đồ thị v theo y có đường cong phân bố vận tốc và các mũi tên cắt; nhãn "
                    "τ = μ dv/dy được giữ như bản in.",
                    "Plot of v against y with a velocity profile and shear arrows; the label "
                    "tau = mu dv/dy is retained as printed.")


# ----------------------------------------------------------------- 14.6
@_reg
def fig_f1406():
    tag = "f1406"
    o = [_defs_for(tag)]
    o.append(_rect(200, 250, 280, 10, fill="#ffffff"))
    o.append(_rect(200, 120, 280, 10, fill="#ffffff"))
    o.append(A(tag, 490, 125, 568, 125, sw=1.3))
    o.append(T(575, 129, "V", 10, anchor="start"))
    o.append(_line(228, 250, 452, 125, sw=1.5))
    for y, xe in ((232, 254), (207, 292), (180, 337), (150, 395)):
        o.append(A(tag, 240, y, xe, y, sw=1.1, color=BLUE))
    o.append(A(tag, 520, 250, 520, 130, sw=1.0))
    o.append(A(tag, 520, 130, 520, 250, sw=1.0))
    o.append(T(532, 193, "b", 10, anchor="start"))
    o.append(A(tag, 135, 255, 135, 165, sw=1.2))
    o.append(A(tag, 135, 255, 205, 255, sw=1.2))
    o.append(T(126, 160, "y", 10, anchor="end"))
    o.append(T(210, 272, "v", 10, anchor="start"))
    return _caption("".join(o), 300,
                    "Hình 14.6 · Phân bố vận tốc giữa hai bản song song lớn.",
                    "Figure 14.6 · Velocity distribution between large parallel plates.",
                    "Hai bản song song, bản trên chuyển động với vận tốc V, bản dưới đứng yên; "
                    "phân bố vận tốc thẳng và khoảng cách b được ghi rõ.",
                    "Two parallel plates, the upper moving at velocity V and the lower stationary; "
                    "the straight velocity profile and gap b are labelled.")


# ----------------------------------------------------------------- 14.7
@_reg
def fig_f1407():
    tag = "f1407"
    o = [_defs_for(tag)]
    o.append(_line(250, 100, 250, 320, sw=1.4))
    o.append(_line(420, 100, 420, 320, sw=1.4))
    o.append(_line(440, 100, 440, 320, sw=1.4))
    o.append(_line(250, 100, 440, 100, sw=1.4))
    o.append(_path("M 285,115 L 385,115 L 385,305 L 285,305 Z", fill="#ffffff", sw=1.4))
    o.append(_line(235, 330, 435, 330, sw=1.6))
    o.append(A(tag, 335, 78, 335, 110, sw=1.3))
    o.append(T(335, 70, "Torque measurement, T", 8.8))
    o.append(_line(335, 78, 335, 115, sw=0.8, color=GREY))
    o.append(_circle(335, 365, 20, fill="none", sw=1.2))
    o.append(A(tag, 355, 365, 320, 380, sw=1.3, color=BLUE))
    o.append(T(365, 370, "ω", 10, anchor="start"))
    o.append(A(tag, 335, 170, 385, 170, sw=1.0))
    o.append(T(360, 164, "R₁", 8.8))
    o.append(A(tag, 335, 140, 440, 140, sw=1.0))
    o.append(T(400, 134, "R₂", 8.8))
    o.append(A(tag, 385, 200, 420, 200, sw=1.0))
    o.append(A(tag, 420, 200, 385, 200, sw=1.0))
    o.append(T(403, 194, "b", 8.8))
    o.append(A(tag, 268, 115, 268, 305, sw=1.0))
    o.append(A(tag, 268, 305, 268, 115, sw=1.0))
    o.append(T(258, 215, "L", 9.0, anchor="end"))
    o.append(A(tag, 282, 305, 282, 330, sw=1.0))
    o.append(A(tag, 282, 330, 282, 305, sw=1.0))
    o.append(T(274, 322, "a", 9.0, anchor="end"))
    return _caption("".join(o), 400,
                    "Hình 14.7 · Hệ thống hai trục đồng tâm đo độ nhớt.",
                    "Figure 14.7 · Rotating concentric-cylinder system for measurement of the viscosity.",
                    "Hệ gồm trục trong đứng yên nối với bộ đo mô-men, trục ngoài quay với vận tốc "
                    "góc ω; các kích thước R₁, R₂, b, a và L được ghi như bản in.",
                    "Rotating concentric-cylinder system with a stationary inner cylinder coupled "
                    "to torque measurement, an outer cylinder driven at angular velocity omega, "
                    "and dimensions R1, R2, b, a and L.")


# ----------------------------------------------------------------- 14.8
@_reg
def fig_f1408():
    tag = "f1408"
    o = [_defs_for(tag)]
    o.append(_rect(160, 105, 360, 8, fill="#e8e8e8"))
    o.append(_rect(160, 225, 360, 8, fill="#e8e8e8"))
    for x in range(164, 520, 12):
        o.append(_line(x, 105, x + 6, 113, sw=0.5, color=GREY))
        o.append(_line(x, 225, x + 6, 233, sw=0.5, color=GREY))
    o.append(A(tag, 170, 88, 510, 88, sw=1.0))
    o.append(A(tag, 510, 88, 170, 88, sw=1.0))
    o.append(T(340, 80, "L", 9.5))
    o.append(A(tag, 545, 113, 545, 225, sw=1.0))
    o.append(A(tag, 545, 225, 545, 113, sw=1.0))
    o.append(T(557, 173, "d", 9.5, anchor="start"))
    for y, xe in ((135, 410), (155, 440), (175, 452), (195, 440), (215, 410)):
        o.append(A(tag, 245, y, xe, y, sw=1.1, color=BLUE))
    return _caption("".join(o), 280,
                    "Hình 14.8 · Dòng chảy tầng của chất lỏng trong ống mao dẫn.",
                    "Figure 14.8 · Laminar flow of liquid in a capillary tube.",
                    "Ống mao dẫn dài L, đường kính d, có phân bố vận tốc dạng parabol và các mũi "
                    "tên dòng chảy tầng.",
                    "Capillary tube of length L and diameter d with a parabolic velocity profile "
                    "and laminar-flow arrows.")


# ----------------------------------------------------------------- 14.9
@_reg
def fig_f1409():
    tag = "f1409"
    o = [_defs_for(tag)]
    o.append(_path("M 275,75 L 405,75 L 405,225 Q 405,255 380,285 L 352,320 L 352,340 "
                   "L 328,340 L 328,320 L 300,285 Q 275,255 275,225 Z",
                   fill="#ffffff", sw=1.4))
    for y in range(95, 225, 16):
        o.append(_line(285, y, 395, y, sw=0.7, color=GREY))
    o.append(_poly([(328, 320), (340, 306), (352, 320)], fill="#eef3fb", sw=1.0, close=True))
    o.append(A(tag, 340, 335, 340, 372, sw=1.3, color=BLUE))
    o.append(T(340, 387, "Flow", 9.5))
    o.append(A(tag, 245, 78, 245, 245, sw=1.0))
    o.append(A(tag, 245, 245, 245, 78, sw=1.0))
    o.append(T(238, 165, "8.65 cm", 8.6, anchor="end"))
    o.append(T(238, 178, "for 60 ml", 8.6, anchor="end"))
    o.append(A(tag, 305, 190, 375, 190, sw=1.0))
    o.append(A(tag, 375, 190, 305, 190, sw=1.0))
    o.append(T(340, 184, "2.975", 8.6))
    o.append(A(tag, 430, 78, 430, 240, sw=1.0))
    o.append(A(tag, 430, 240, 430, 78, sw=1.0))
    o.append(T(440, 165, "8.8 cm", 8.6, anchor="start"))
    o.append(A(tag, 260, 250, 260, 282, sw=1.0))
    o.append(A(tag, 260, 282, 260, 250, sw=1.0))
    o.append(T(252, 270, "0.9 cm", 8.2, anchor="end"))
    o.append(A(tag, 430, 252, 430, 305, sw=1.0))
    o.append(A(tag, 430, 305, 430, 252, sw=1.0))
    o.append(T(440, 280, "2.46 cm", 8.2, anchor="start"))
    return _caption("".join(o), 410,
                    "Hình 14.9 · Sơ đồ viscosimeter Saybolt.",
                    "Figure 14.9 · Schematic of the Saybolt viscosimeter.",
                    "Bình chứa có vạch mức, ống mao dẫn ở đáy và mũi tên Flow; các kích thước "
                    "8.65 cm for 60 ml, 2.975, 8.8 cm, 0.9 cm và 2.46 cm được giữ nguyên.",
                    "Saybolt viscosimeter with a liquid-level vessel, bottom capillary and a Flow "
                    "arrow; printed dimensions 8.65 cm for 60 ml, 2.975, 8.8 cm, 0.9 cm and "
                    "2.46 cm are retained.")


# ----------------------------------------------------------------- 14.10
@_reg
def fig_f1410():
    tag = "f1410"
    o = [_defs_for(tag)]
    o.append(_circle(150, 250, 30, fill="#ffffff"))
    o.append(_line(150, 220, 150, 188, sw=1.3))
    o.append(_line(150, 188, 180, 188, sw=1.2))
    o.append(_ground(180, 188))
    o.append(T(150, 292, "pH electrode", 8.8))
    o.append(_line(180, 158, 430, 158, sw=1.3))
    o.append(_line(180, 170, 430, 170, sw=1.3))
    o.append(_path("M 258,158 C 258,145 352,145 352,158", sw=1.0))
    o.append(_path("M 258,170 C 258,183 352,183 352,170", sw=1.0))
    o.append(_line(390, 170, 390, 188, sw=1.0))
    o.append(_ground(390, 188))
    o.append(T(305, 138, "Shielded cable", 8.8))
    o.append(_poly([(430, 125), (430, 235), (520, 180)], fill="#eef3fb", sw=1.4, close=True))
    o.append(T(446, 152, "+", 12))
    o.append(T(446, 207, "−", 12))
    o.append(_line(520, 180, 590, 180, sw=1.3))
    o.append(T(596, 176, "V₀", 9.5, anchor="start"))
    o.append(_line(550, 180, 550, 232, sw=1.2))
    o.append(_res(550, 210, 90, length=24))
    o.append(T(568, 212, "R_F", 9.0, anchor="start"))
    o.append(_line(550, 232, 550, 252, sw=1.2))
    o.append(_res(550, 275, 90, length=30))
    o.append(T(568, 277, "R₁", 9.0, anchor="start"))
    o.append(_line(550, 295, 550, 305, sw=1.2))
    o.append(_ground(550, 305))
    o.append(_line(550, 242, 430, 207, sw=1.2))
    return _caption("".join(o), 330,
                    "Hình 14.10 · Bài toán 1.",
                    "Figure 14.10 · Problem 1.",
                    "Mạch gồm điện cực pH nối qua cáp che chắn vào đầu vào không đảo của bộ khuếch "
                    "đại, với R_F và R₁ ở nhánh phản hồi; nhãn V₀, + và − được giữ như bản in.",
                    "Circuit with a pH electrode connected through a shielded cable to the "
                    "non-inverting input of an amplifier, with R_F and R_1 in the feedback "
                    "branch; printed labels V_0, plus and minus are retained.")
