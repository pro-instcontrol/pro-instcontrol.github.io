# -*- coding: utf-8 -*-
"""Vector figures 18.1-18.4 for FII Unit 18 (Smart Sensors).

Source: Fundamentals of Industrial Instrumentation, Dr. Alok Barua,
Wiley India, 2011. Printed pages 241-246 (PDF pp.261-266). All labels are
vector text emitted through T(); no raster artwork is used.
"""
from fiifig09_common import (
    make_registry, T, _defs_for, A, _caption,
    _rect, _line,
)

FIGS, _reg = make_registry("18")


def _block(x, y, w, h, lines, size=9, fill="#eef3fb"):
    o = [_rect(x, y, w, h, fill=fill, sw=1.15)]
    if isinstance(lines, str):
        lines = [lines]
    cy = y + h / 2.0 + (0 if len(lines) == 1 else -size * 0.52)
    for i, ln in enumerate(lines):
        o.append(T(x + w / 2.0, cy + i * (size + 1.8), ln, size))
    return "".join(o)


# ----------------------------------------------------------------- 18.1
@_reg
def fig_f1801():
    tag = "f1801"
    o = [_defs_for(tag)]

    o.append(T(35, 53, "Non-electrical input", 9, anchor="start"))
    o.append(A(tag, 35, 72, 145, 72))
    o.append(_block(145, 50, 90, 48, "Sensor", size=9.2))

    o.append(T(290, 62, "Electrical signal", 9))
    o.append(A(tag, 235, 72, 345, 72))
    o.append(_rect(345, 45, 220, 70, fill="#ffffff", sw=1.15))
    o.append(T(455, 79, "Signal conditioning circuits", 8.4))
    o.append(T(455, 96, "including data converter", 8.4))

    o.append(A(tag, 455, 115, 455, 160))
    o.append(_block(390, 160, 130, 50, "Processing unit", size=9.2))
    o.append(A(tag, 520, 185, 620, 185))
    o.append(T(628, 188, "Output", 9, anchor="start"))

    return _caption(
        "".join(o), 220,
        "Hình 18.1 · Hệ thống cảm biến với mạch điều hòa tín hiệu.",
        "Figure 18.1 · A sensor system with signal conditioning circuit.",
        "Sơ đồ hệ thống cảm biến gồm đầu vào không điện, cảm biến, tín hiệu điện, "
        "mạch điều hòa tín hiệu và bộ chuyển đổi dữ liệu, bộ xử lý và đầu ra.",
        "Block diagram of a sensor system with non-electrical input, sensor, electrical "
        "signal, signal conditioning circuits including a data converter, processing "
        "unit and output.")


# ----------------------------------------------------------------- 18.2
@_reg
def fig_f1802():
    tag = "f1802"
    o = [_defs_for(tag)]

    o.append(T(25, 53, "Non-electrical input", 9, anchor="start"))
    o.append(A(tag, 25, 72, 145, 72))
    o.append(_rect(145, 40, 290, 82, fill="#ffffff", sw=1.15))
    o.append(T(290, 62, "Integrated sensor", 9.4))
    o.append(_block(150, 72, 125, 44, "Sensor", size=9))
    o.append(_block(280, 72, 150, 44, "Preprocessor", size=9))

    o.append(A(tag, 290, 122, 290, 172))
    o.append(T(305, 145, "Electrical signal", 9, anchor="start"))
    o.append(_block(225, 172, 130, 50, "Processing unit", size=9.2))
    o.append(A(tag, 355, 197, 455, 197))
    o.append(T(465, 200, "Electrical output", 9, anchor="start"))

    return _caption(
        "".join(o), 240,
        "Hình 18.2 · Cảm biến tích hợp trong một hệ thống cảm biến.",
        "Figure 18.2 · An integrated sensor in a sensor system.",
        "Sơ đồ cảm biến tích hợp với cảm biến và bộ tiền xử lý nằm trong cùng một "
        "nhóm, tín hiệu điện đưa tới bộ xử lý rồi cho đầu ra điện.",
        "Diagram of an integrated sensor with sensor and preprocessor in one group, "
        "an electrical signal feeding a processing unit, and an electrical output.")


# ----------------------------------------------------------------- 18.3
@_reg
def fig_f1803():
    tag = "f1803"
    o = [_defs_for(tag)]

    o.append(T(25, 86, "Non-electrical input", 9, anchor="start"))
    o.append(A(tag, 25, 105, 125, 105))
    o.append(_rect(120, 48, 420, 82, fill="#ffffff", sw=1.15))
    o.append(T(330, 70, "Smart or integrated intelligent sensor", 9.2))
    o.append(_block(125, 85, 100, 40, "Sensor", size=8.8))
    o.append(_block(230, 85, 140, 40, "Preprocessor", size=8.8))
    o.append(_block(375, 85, 160, 40, "Processing unit", size=8.8))

    o.append(A(tag, 540, 105, 620, 105))
    o.append(T(590, 86, "Electrical output", 9))

    return _caption(
        "".join(o), 180,
        "Hình 18.3 · Cảm biến thông minh hoặc cảm biến trí tuệ tích hợp.",
        "Figure 18.3 · A smart sensor or integrated intelligent sensor.",
        "Sơ đồ cảm biến thông minh gồm cảm biến, bộ tiền xử lý và bộ xử lý nằm trong "
        "cùng một nhóm, có đầu vào không điện và đầu ra điện.",
        "Diagram of a smart sensor with sensor, preprocessor and processing unit in "
        "one group, with non-electrical input and electrical output.")


# ----------------------------------------------------------------- 18.4
@_reg
def fig_f1804():
    tag = "f1804"
    o = [_defs_for(tag)]

    o.append(T(28, 92, "Input", 9, anchor="start"))
    o.append(T(28, 107, "(Pressure)", 9, anchor="start"))
    o.append(A(tag, 28, 112, 100, 112))

    o.append(_rect(100, 85, 95, 60, fill="#ffffff", sw=1.15))
    o.append(_line(128, 105, 128, 121, sw=1.2))
    o.append(_line(122, 105, 134, 105, sw=1.3))
    o.append(_line(122, 121, 134, 121, sw=1.3))
    o.append(T(147.5, 137, "Sensor", 9))

    o.append(A(tag, 195, 105, 250, 105))
    o.append(A(tag, 195, 128, 250, 128))
    o.append(_rect(250, 85, 170, 60, fill="#ffffff", sw=1.15))
    o.append(T(335, 109, "Capacitance to voltage", 8.4))
    o.append(T(335, 126, "conversion circuit", 8.4))

    o.append(A(tag, 420, 105, 470, 105))
    o.append(A(tag, 420, 128, 470, 128))
    o.append(_rect(470, 85, 140, 60, fill="#ffffff", sw=1.15))
    o.append(T(540, 104, "Signal", 8.8))
    o.append(T(540, 121, "conditioning", 8.8))
    o.append(T(540, 138, "circuit", 8.8))

    o.append(A(tag, 610, 112, 655, 112))
    o.append(T(620, 94, "Output", 9, anchor="start"))
    o.append(T(625, 130, "Vout", 9, anchor="start"))
    o.append(T(585, 178, "Offset, gain", 9, anchor="start"))
    o.append(A(tag, 585, 168, 585, 147))

    o.append(_line(250, 245, 150, 245, sw=1.0))
    o.append(A(tag, 150, 245, 150, 147))
    o.append(A(tag, 285, 220, 285, 147))
    o.append(_line(420, 245, 500, 245, sw=1.0))
    o.append(A(tag, 500, 245, 500, 147))
    o.append(_rect(250, 220, 170, 50, fill="#ffffff", sw=1.15))
    o.append(T(335, 241, "Reference", 9))
    o.append(T(335, 258, "voltage, Vref", 9))

    return _caption(
        "".join(o), 300,
        "Hình 18.4 · Sơ đồ xử lý tín hiệu trong cảm biến áp suất điện dung thông minh.",
        "Figure 18.4 · Schematic representation of the signal processing in a smart "
        "capacitive pressure sensor.",
        "Sơ đồ cảm biến áp suất điện dung thông minh với đầu vào áp suất, cảm biến, "
        "mạch chuyển điện dung sang điện áp, mạch điều hòa tín hiệu, điện áp tham chiếu "
        "Vref, offset và gain, cho đầu ra Vout.",
        "Schematic of a smart capacitive pressure sensor with pressure input, sensor, "
        "capacitance-to-voltage conversion circuit, signal conditioning circuit, "
        "reference voltage Vref, offset and gain, and Vout output.")
