# -*- coding: utf-8 -*-
"""Vector figures A-1 through A-4 for ABOK Unit 38, Appendix A.

Source: *A Guide to the Automation Body of Knowledge*, 2nd ed. (ISA, 2006),
PDF pp.500-501 / printed pp.484-485. The printed diagrams are redrawn as
clean inline schematics: A-1 pneumatic recorder mechanism, A-2 interactive
P/I/D mechanism, A-3 traditional single-loop control and A-4 an SLC
faceplate. Printed labels stay in English; captions and aria text are
bilingual. Each callable returns the standard five-tuple via vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from vfig import (GREY, INK, _arrow, _circle, _defs, _ellipse, _fig,
                  _line, _poly, _rect, _txt, svg)

AMP = chr(38) + "amp;"

FIGS = {}


def _reg(f):
    """Register a figure callable under its function name."""
    FIGS[f.__name__] = f
    return f


def esc(s):
    """Escape one string: literal '&' -> '&amp;' exactly once, '<'/'>' too."""
    s = str(s).replace(AMP, chr(1))
    s = s.replace(chr(38), AMP).replace(chr(1), AMP)
    return s.replace("<", chr(38) + "lt;").replace(">", chr(38) + "gt;")


def T(x, y, s, size=7, anchor="middle", color=INK, weight=""):
    """One contiguous, escaped SVG text node."""
    return _txt(x, y, esc(s), size, anchor=anchor, color=color, weight=weight)


def defs(tag):
    """Shared marker/pattern definitions with figure-specific IDs."""
    return (_defs().replace('"a6"', '"%s_a6"' % tag)
                   .replace('"a7"', '"%s_a7"' % tag)
                   .replace('"h6"', '"%s_h6"' % tag)
                   .replace('"h7"', '"%s_h7"' % tag))


def ar(x1, y1, x2, y2, tag, sw=1.2, color=INK, dash=""):
    """Arrow using this figure's private marker ID."""
    return _arrow(x1, y1, x2, y2, sw=sw, color=color, dash=dash,
                  head=tag + "_a6")


# ---------------------------------------------------------------- A-1
@_reg
def fig_f3801():
    """Figure A-1: pneumatic measurement and control recorder mechanism."""
    tag = "f3801"
    o = [defs(tag)]

    # Sloping scale and the pointer/setting-index arm.
    o.append(_poly([(80, 78), (118, 52), (300, 55), (292, 72)],
                   fill="#eef3fb", sw=1.2, close=True))
    o.append(_poly([(95, 82), (300, 88), (560, 96)], sw=1.6))
    o.append(_circle(300, 88, 5, fill="#fbfaf7"))
    o.append(_line(150, 90, 150, 100, sw=1.0))

    # Bellows housing with a stack of convolutions.
    o.append(_rect(190, 125, 90, 175, "#fbfaf7", 1.2))
    for i in range(4):
        o.append(_ellipse(235, 162 + i * 13, 26, 6, sw=0.9))
    o.append(_line(209, 155, 209, 210, sw=0.9, color=GREY))
    o.append(_line(261, 155, 261, 210, sw=0.9, color=GREY))

    # Flapper/nozzle and the link to the control relay.
    o.append(_circle(215, 255, 4, fill="#fbfaf7"))
    o.append(_line(198, 268, 228, 248, sw=1.6))
    o.append(_line(280, 165, 440, 165, sw=1.4))
    o.append(_line(280, 255, 500, 255, sw=1.4))

    # Control relay with its internal lever, and output take-off.
    o.append(_rect(440, 175, 150, 60, "#ffffff", 1.2))
    o.append(_line(455, 214, 575, 206, sw=1.3))
    o.append(_circle(515, 210, 4, fill="#fbfaf7"))
    o.append(_rect(450, 200, 22, 12, "#e9e3d6", 1.0))

    # Reducing tube and the air-supply line feeding it.
    o.append(_rect(500, 255, 30, 60, "#e9e3d6", 1.2))
    for k in range(5):
        o.append(_line(500 + k * 6, 255, 500 + k * 6, 315,
                       sw=0.6, color=GREY))
    o.append(_poly([(590, 395), (590, 320), (515, 315)], sw=1.4))
    o.append(ar(590, 395, 590, 322, tag))
    o.append(_line(560, 215, 560, 255, sw=1.2))

    # Printed labels (all inside the viewBox, separated under the QA model).
    o.append(T(150, 44, "SCALE", 8))
    o.append(T(150, 105, "SETTING INDEX", 7))
    o.append(T(100, 165, "FEEDBACK BELLOWS", 7))
    o.append(_line(135, 165, 205, 165, sw=0.8, color=GREY))
    o.append(T(100, 255, "FLAPPER AND NOZZLE", 7))
    o.append(_line(140, 255, 208, 255, sw=0.8, color=GREY))
    o.append(T(490, 130, "OUTPUT TO CONTROLLER", 7))
    o.append(ar(490, 190, 490, 138, tag))
    o.append(T(515, 190, "CONTROL RELAY", 7))
    o.append(T(580, 275, "REDUCING TUBE", 7))
    o.append(_line(532, 275, 552, 275, sw=0.8, color=GREY))
    o.append(T(625, 390, "AIR SUPPLY", 7))
    o.append(_line(600, 390, 604, 390, sw=0.8, color=GREY))

    return _fig(
        svg(680, 440, "".join(o),
            esc("A-1 Measurement and Control Mechanism with Indicator and Recorder")),
        "Hình A-1: Cơ chế đo lường và điều khiển là một với bộ chỉ thị và máy ghi",
        "Figure A-1: Measurement and Control Mechanism was One with the Indicator and Recorder",
        "Sơ đồ cơ chế đo lường và điều khiển gồm SCALE, SETTING INDEX, "
        "FEEDBACK BELLOWS, FLAPPER AND NOZZLE, OUTPUT TO CONTROLLER, "
        "CONTROL RELAY, REDUCING TUBE và AIR SUPPLY.",
        "Schematic of the measurement and control mechanism with SCALE, "
        "SETTING INDEX, FEEDBACK BELLOWS, FLAPPER AND NOZZLE, "
        "OUTPUT TO CONTROLLER, CONTROL RELAY, REDUCING TUBE and AIR SUPPLY.")


# ---------------------------------------------------------------- A-2
@_reg
def fig_f3802():
    """Figure A-2: interactive pneumatic/electronic mechanism."""
    tag = "f3802"
    o = [defs(tag)]

    # Measuring element and set-point input at the upper left.
    o.append(_circle(85, 65, 26, fill="#fbfaf7"))
    o.append(_line(85, 91, 85, 105, sw=1.0))
    o.append(ar(115, 115, 175, 115, tag))
    o.append(_line(85, 105, 115, 115, sw=1.0))

    # Proportional (Gain) oval and the top restrictor line.
    o.append(_ellipse(245, 85, 105, 30, fill="#e9e3d6"))
    o.append(_poly([(350, 60), (600, 60)], sw=1.4))
    o.append(_rect(410, 55, 16, 10, "#fbfaf7", 1.0))
    o.append(_rect(520, 55, 16, 10, "#fbfaf7", 1.0))

    # Central bellows stack / summing mechanism.
    o.append(_rect(215, 150, 70, 150, "#fbfaf7", 1.2))
    for i in range(4):
        o.append(_ellipse(250, 165 + i * 14, 26, 6, sw=0.9))
    o.append(_line(250, 300, 250, 330, sw=1.2))
    o.append(_line(245, 120, 245, 150, sw=1.2))
    o.append(_line(285, 140, 350, 140, sw=1.1, color=GREY))
    o.append(_line(285, 200, 350, 200, sw=1.1, color=GREY))
    o.append(_line(285, 290, 350, 290, sw=1.1, color=GREY))

    # Air Relay bubble and its link to the summing node.
    o.append(_ellipse(505, 125, 75, 42, fill="#e9e3d6"))
    o.append(_poly([(480, 160), (505, 125), (470, 172)],
                   fill="#e9e3d6", sw=1.0, close=True))
    o.append(_line(350, 200, 470, 172, sw=1.2))
    o.append(_circle(470, 172, 4, fill="#fbfaf7"))
    o.append(_line(505, 167, 505, 235, sw=1.2))

    # Technology list on the right, with a leader into the mechanism.
    o.append(_line(570, 245, 500, 245, sw=0.9, color=GREY))
    o.append(_rect(285, 326, 30, 12, "#fbfaf7", 1.0))
    o.append(_rect(375, 326, 30, 12, "#fbfaf7", 1.0))
    o.append(_rect(475, 326, 30, 12, "#fbfaf7", 1.0))

    # Rate / Reset contribution bubbles at the foot.
    o.append(_ellipse(200, 390, 95, 32, fill="#e9e3d6"))
    o.append(_ellipse(470, 390, 95, 32, fill="#e9e3d6"))
    o.append(ar(200, 358, 230, 332, tag))
    o.append(ar(470, 358, 440, 332, tag))

    # Printed labels.
    o.append(T(85, 62, "MEASURING", 6.5))
    o.append(T(85, 72, "ELEMENT", 6.5))
    o.append(T(80, 115, "SET POINT INPUT", 6.5))
    o.append(T(245, 90, "Proportional (Gain)", 9, weight="600"))
    o.append(T(330, 140, "NARROW PROPORTIONAL BAND POSITION", 6))
    o.append(T(105, 200, "RESET BELLOWS", 6.5))
    o.append(T(130, 290, "PROPORTIONAL + DERIVATIVE BELLOWS", 6))
    o.append(T(300, 318, "RESTRICTOR", 6.5))
    o.append(T(390, 318, "ADJUSTABLE ORIFICE", 6.5))
    o.append(T(490, 318, "CAPACITY OR VOLUME", 6.5))
    o.append(T(505, 120, "Air Relay", 11, weight="600"))
    o.append(T(600, 195, "Technology:", 8, weight="600"))
    o.append(T(600, 217, "Resistor", 8))
    o.append(T(600, 237, "Capacitor", 8))
    o.append(T(600, 257, "Vacuum Tube", 8))
    o.append(T(600, 277, "Transistor", 8))
    o.append(T(200, 395, "Rate (Derivative)", 9, weight="600"))
    o.append(T(470, 395, "Reset (Integral)", 9, weight="600"))

    return _fig(
        svg(680, 450, "".join(o),
            esc("A-2 Interactive Mechanism, Pneumatic or Electronic Counterpart")),
        "Hình A-2: Cơ chế tương tác, khí nén hoặc tương đương điện tử, tính linh hoạt bị hạn chế của tác động điều khiển",
        "Figure A-2: Interactive Mechanism, Pneumatic or Its Electronic Counterpart, Restricted Control Action Flexibility",
        "Sơ đồ cơ chế tương tác gồm Proportional (Gain), Rate (Derivative), "
        "Reset (Integral), Air Relay, Technology: Resistor, Capacitor, "
        "Vacuum Tube, Transistor và các phần khí nén RESTRICTOR, "
        "ADJUSTABLE ORIFICE, CAPACITY OR VOLUME.",
        esc("Interactive mechanism with Proportional (Gain), Rate (Derivative), "
            "Reset (Integral), Air Relay and Technology: Resistor, Capacitor, "
            "Vacuum Tube & Transistor; pneumatic RESTRICTOR, ADJUSTABLE ORIFICE "
            "and CAPACITY OR VOLUME."))


# ---------------------------------------------------------------- A-3
@_reg
def fig_f3803():
    """Figure A-3: traditional analog single-loop control."""
    tag = "f3803"
    o = [defs(tag)]

    # Controller cabinet and its face.
    o.append(_rect(240, 45, 140, 200, "#eef3fb", 1.3))
    o.append(_rect(255, 60, 110, 120, "#fbfaf7", 1.0))
    for i in range(5):
        o.append(_line(265, 80 + i * 18, 355, 80 + i * 18,
                       sw=0.7, color=GREY))
    o.append(_rect(265, 190, 40, 12, "#e9e3d6", 1.0))
    o.append(_rect(315, 190, 40, 12, "#e9e3d6", 1.0))

    # Set point and process variable entering from the left.
    o.append(ar(180, 100, 238, 100, tag))
    o.append(ar(190, 150, 238, 150, tag))
    o.append(_line(170, 150, 190, 150, sw=1.2))
    o.append(_line(170, 150, 170, 240, sw=1.2))

    # Transmitter on the pipe.
    o.append(_circle(170, 270, 30, fill="#fbfaf7"))
    o.append(_circle(170, 270, 18, fill="#eef3fb", sw=1.0))
    o.append(_line(170, 300, 170, 320, sw=1.2))

    # Output path down to the control valve.
    o.append(_line(380, 170, 450, 170, sw=1.4))
    o.append(ar(450, 170, 450, 243, tag))
    o.append(_rect(420, 243, 60, 28, "#eef3fb", 1.2))
    o.append(_line(450, 271, 450, 310, sw=1.4))
    o.append(_circle(450, 320, 15, fill="#e9e3d6", sw=1.2))
    o.append(_rect(425, 310, 12, 20, "#d9dde2", 1.0))
    o.append(_rect(463, 310, 12, 20, "#d9dde2", 1.0))

    # Process pipe with a flow arrow at the right end.
    o.append(_line(60, 320, 610, 320, sw=8, color="#c9ced4"))
    o.append(ar(610, 320, 650, 320, tag, sw=1.6))

    # Printed labels.
    o.append(T(140, 100, "Set point (SP)", 9))
    o.append(T(135, 150, "Process Variable (PV)", 9))
    o.append(T(420, 80, "Analog Loop", 10))
    o.append(T(415, 170, "Output", 9))
    o.append(T(320, 300, "Process", 10))

    return _fig(
        svg(680, 380, "".join(o),
            esc("A-3 Traditional Single-loop Control")),
        "Hình A-3: Điều khiển vòng đơn truyền thống",
        "Figure A-3: Traditional Single-loop Control",
        "Sơ đồ điều khiển vòng đơn: Analog Loop nhận Set point (SP) và "
        "Process Variable (PV), Output điều khiển van trên đường ống Process.",
        "Single-loop control diagram: Analog Loop receives Set point (SP) "
        "and Process Variable (PV); Output drives a valve on the Process pipe.")


# ---------------------------------------------------------------- A-4
@_reg
def fig_f3804():
    """Figure A-4: microprocessor-based SLC faceplate."""
    tag = "f3804"
    o = [defs(tag)]

    # Panel body, display and the two bargraphs.
    o.append(_rect(250, 30, 180, 470, "#fbfaf7", 1.4))
    o.append(_rect(265, 45, 150, 320, "#ffffff", 1.0))
    o.append(_rect(310, 60, 60, 25, "#eef3fb", 1.0))
    for i in range(4):
        o.append(_line(317 + i * 14, 66, 317 + i * 14, 79,
                       sw=0.8, color=GREY))
    o.append(_rect(300, 100, 18, 150, "#f4f6fa", 1.0))
    o.append(_rect(360, 100, 18, 150, "#f4f6fa", 1.0))
    for i in range(10):
        o.append(_line(300, 112 + i * 14, 318, 112 + i * 14,
                       sw=0.5, color=GREY))
        o.append(_line(360, 112 + i * 14, 378, 112 + i * 14,
                       sw=0.5, color=GREY))

    # Mode keys, set-point readout, valve bar and configuration buttons.
    for i, lab in enumerate(("C/L", "E/I", "A/M")):
        o.append(_rect(275, 120 + i * 25, 18, 18, "#eef3fb", 1.0))
        o.append(_line(293, 129 + i * 25, 300, 129 + i * 25,
                       sw=0.7, color=GREY))
    o.append(_rect(275, 200, 45, 18, "#eef3fb", 1.0))
    o.append(_rect(275, 244, 120, 10, "#e9e3d6", 1.0))
    for i in range(4):
        o.append(_rect(275 + i * 30, 270, 26, 12, "#f4f6fa", 1.0))

    # Right-hand buttons, knob and quick-access keypad.
    o.append(_rect(400, 135, 20, 18, "#eef3fb", 1.0))
    o.append(_rect(400, 175, 20, 18, "#eef3fb", 1.0))
    o.append(_circle(400, 255, 12, fill="#e9e3d6"))
    o.append(_line(400, 255, 408, 247, sw=1.0))
    for r in range(2):
        for c in range(4):
            o.append(_rect(272 + c * 36, 292 + r * 28, 32, 22,
                           "#f4f6fa", 1.0))

    # Lower door with a small handle.
    o.append(_rect(265, 380, 150, 105, "#f4f6fa", 1.0))
    o.append(_rect(330, 380, 20, 12, "#eef3fb", 1.0))
    o.append(_rect(337, 392, 6, 14, "#d9dde2", 1.0))

    # Leader lines from the printed callouts to the faceplate.
    for y in (130, 175, 215, 255, 300):
        o.append(_line(228, y, 263, y, sw=0.8, color=GREY))
    for y in (145, 185, 225, 265, 305, 430):
        o.append(_line(437, y, 405 if y < 400 else 415, y,
                       sw=0.8, color=GREY))
    o.append(_line(340, 30, 340, 36, sw=0.8, color=GREY))

    # Printed labels.
    o.append(T(340, 25, "Analog Display", 8))
    o.append(T(225, 130, "Operating Modes", 8, anchor="end"))
    o.append(T(225, 175, "Set Point Display", 8, anchor="end"))
    o.append(T(225, 215, "Valve Bargraph", 8, anchor="end"))
    o.append(T(225, 255, "Configuration Buttons", 8, anchor="end"))
    o.append(T(225, 300, "Process Variable Display", 8, anchor="end"))
    o.append(T(440, 145, "Process Bargraph", 8))
    o.append(T(440, 185, "Duty Button", 8))
    o.append(T(440, 225, "Acknowledge Button", 8))
    o.append(T(440, 265, "Pull Knobs", 8))
    o.append(T(440, 305, "Quick Access Buttons", 8))
    o.append(T(440, 430, "Panel Door", 8))

    return _fig(
        svg(680, 520, "".join(o),
            esc("A-4 Microprocessors Made Powerful SLC Possible")),
        "Hình A-4: Bộ vi xử lý giúp SLC mạnh mẽ hơn",
        "Figure A-4: Microprocessors Made Powerful SLC Possible",
        "Mặt bảng SLC với Analog Display, Operating Modes, Set Point Display, "
        "Process Variable Display, Valve Bargraph, Configuration Buttons, "
        "Process Bargraph, Duty Button, Acknowledge Button, Pull Knobs, "
        "Quick Access Buttons và Panel Door.",
        "SLC faceplate with Analog Display, Operating Modes, Set Point Display, "
        "Process Variable Display, Valve Bargraph, Configuration Buttons, "
        "Process Bargraph, Duty Button, Acknowledge Button, Pull Knobs, "
        "Quick Access Buttons and Panel Door.")
