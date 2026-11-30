# -*- coding: utf-8 -*-
"""Vector figures for ABOK Topic 9, Discrete and Sequencing Control
(PDF pp. 124, 125, 127, 132-136; printed pp. 119-131).

All twelve printed figures are redrawn as simplified labelled vector diagrams.
Each callable returns the standard five-tuple through vfig._fig().
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from vfig import (BLUE, GREEN, GREY, INK, RED, _arrow, _circle, _defs,
                  _ellipse, _fig, _line, _path, _poly, _rect, _txt, svg)

FIGS = {}


def _reg(f):
    FIGS[f.__name__] = f
    return f


def esc(s):
    s = str(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;")


def _aria(vi, en):
    return vi.replace("&amp;", "&") + " — " + en.replace("&amp;", "&")


def _finish(h, body, vi, en):
    return _fig(svg(680, h, "".join(body), esc(_aria(vi, en))), vi, en, vi, en)


# ------------------------------------------------------------------ helpers
def _lines(x, y, lines, size=7.2, pitch=11.0, anchor="middle",
           color=INK, weight=""):
    """A stack of text lines with generous vertical pitch."""
    return "".join(
        _txt(x, y + i * pitch, ln, size, anchor=anchor, color=color,
             weight=weight)
        for i, ln in enumerate(lines))


def _code(x, y, s, size=9.0, color=INK):
    """Monospaced-looking code text; whitespace is preserved verbatim."""
    return ('<text x="%s" y="%s" text-anchor="start" xml:space="preserve" '
            'style="font:%spx \'Courier New\',monospace;fill:%s">%s</text>'
            % (x, y, size, color, esc(s)))


def _sbox(x, y, w, h, title, lines=(), fill="#eef3fb", size=6.4):
    """A small labelled block: title above, optional lines inside."""
    o = [_rect(x, y, w, h, fill=fill, sw=1.0),
         _txt(x + w / 2.0, y - 4, esc(title), size + 0.4, weight="bold")]
    for i, ln in enumerate(lines):
        o.append(_txt(x + w / 2.0, y + 13 + i * 12, esc(ln), size))
    return "".join(o)


def _contact(x, y, label, size=6.8):
    """A normally-open ladder contact with its label above."""
    o = [_line(x, y - 10, x, y + 10, sw=1.2, color=BLUE),
         _line(x + 16, y - 10, x + 16, y + 10, sw=1.2, color=BLUE),
         _txt(x + 8, y - 14, label, size)]
    return "".join(o)


def _coil(x, y, label, size=6.8):
    """A ladder output coil with its label above-left."""
    return (_path("M%s,%s C%s,%s %s,%s %s,%s" %
                  (x, y - 8, x + 14, y - 8, x + 14, y + 8, x, y + 8),
                  sw=1.2, color=BLUE)
            + _txt(x - 6, y - 14, label, size, anchor="end"))


# ---------------------------------------------------------------- 9-1
@_reg
def fig_f901():
    """Figure 9-1 · Basic Functional Structure of a PLC System."""
    o = [_defs()]
    # Outer PLC envelope.
    o.append(_rect(150, 38, 380, 290, fill="#ffffff", sw=1.3))

    # Power supply column, fed from the mains.
    o.append(_rect(160, 70, 28, 200, fill="#f2f4f7", sw=1.0))
    o.append(_lines(174, 158, ["POWER", "SUPPLY", "function"],
                    size=6.2, pitch=10))
    o.append(_lines(80, 164, ["Mains", "Supply"], size=7.0, pitch=11))
    o.append(_arrow(98, 170, 160, 170, sw=1.1))

    # Communication block and its external link.
    o.append(_rect(205, 52, 120, 80, fill="#eef3fb", sw=1.1))
    o.append(_lines(265, 86, ["COMMUNICATION", "functions"], size=7.2, pitch=11))
    o.append(_arrow(265, 52, 265, 26, sw=1.1))
    o.append(_txt(265, 20, "Other systems", 7.0))

    # Middle signal-processing / application-program area.
    o.append(_rect(205, 145, 160, 90, fill="#f7f4ec", sw=1.1))
    o.append(_lines(285, 180, ["SIGNAL PROCESSING", "functions"],
                    size=7.0, pitch=11))
    o.append(_rect(215, 190, 110, 44, fill="#ffffff", sw=1.0))
    o.append(_lines(270, 203, ["APPLICATION", "PROGRAM", "functions"],
                    size=6.4, pitch=10))

    # Vertical bus linking the middle area to the right-hand functions.
    o.append(_line(375, 52, 375, 318, sw=1.0, color=GREY))
    o.append(_arrow(375, 95, 325, 95, sw=1.0))
    o.append(_arrow(375, 212, 325, 212, sw=1.0))
    for yy in (76, 134, 191, 244, 297):
        o.append(_arrow(375, yy, 385, yy, sw=1.0))

    # Right-hand function column.
    o.append(_rect(385, 52, 130, 48, fill="#eef3fb", sw=1.0))
    o.append(_lines(450, 68, ["HUMAN-MACHINE", "INTERFACE", "functions"],
                    size=6.6, pitch=10.5))
    o.append(_rect(385, 106, 130, 58, fill="#eef3fb", sw=1.0))
    o.append(_lines(450, 120, ["PROGRAMMING,", "DEBUGGING,", "TESTING",
                              "functions"], size=6.6, pitch=10.5))
    o.append(_rect(385, 170, 130, 42, fill="#eef3fb", sw=1.0))
    o.append(_lines(450, 183, ["OPERATING", "SYSTEM", "functions"],
                    size=6.6, pitch=10.5))
    o.append(_rect(385, 218, 130, 52, fill="#eef3fb", sw=1.0))
    o.append(_lines(450, 231, ["APPLICATION", "PROGRAM", "STORAGE",
                              "functions"], size=6.6, pitch=10.5))
    o.append(_rect(385, 276, 130, 42, fill="#eef3fb", sw=1.0))
    o.append(_lines(450, 289, ["DATA", "STORAGE", "functions"],
                    size=6.6, pitch=10.5))

    # External operator / programmer arrows.
    o.append(_arrow(515, 76, 540, 76, sw=1.1))
    o.append(_txt(545, 79, "OPERATOR", 7.0, anchor="start"))
    o.append(_arrow(515, 134, 540, 134, sw=1.1))
    o.append(_txt(545, 137, "APPLICATION", 7.0, anchor="start"))
    o.append(_txt(545, 148, "programmer", 7.0, anchor="start"))

    # Interface functions to the machine / process.
    o.append(_rect(205, 282, 170, 32, fill="#f2f4f7", sw=1.0))
    o.append(_lines(290, 294, ["INTERFACE functions to",
                              "Sensors and Actuators"], size=6.6, pitch=11))
    o.append(_arrow(240, 314, 240, 336, sw=1.1))
    o.append(_arrow(340, 314, 340, 336, sw=1.1))
    o.append(_txt(290, 344, "Machine/Process", 7.0))
    return _finish(360, o,
        "Hình 9-1 · Cấu trúc chức năng cơ bản của hệ thống PLC",
        "Figure 9-1 · Basic functional structure of a PLC system")


# ---------------------------------------------------------------- 9-2
@_reg
def fig_f902():
    """Figure 9-2 · Programmable Controller Hardware Model."""
    o = [_defs()]
    o.append(_txt(420, 40, "Peripherals (permanently / non-permanently installed)",
                  7.0, weight="bold"))

    # Basic PLC with its internal modules.
    o.append(_rect(120, 62, 150, 198, fill="#ffffff", sw=1.3))
    for x, y, w, h, lab in [
            (132, 72, 56, 30, "Memory"),
            (132, 108, 56, 34, "Central\nModule"),
            (132, 148, 56, 34, "Communication\nModule"),
            (132, 188, 56, 28, "Power"),
            (200, 188, 60, 28, "Auxiliary\nPower Supply")]:
        o.append(_rect(x, y, w, h, fill="#eef3fb", sw=0.9))
        parts = lab.split("\n")
        for i, ln in enumerate(parts):
            o.append(_txt(x + w / 2.0, y + 13 + i * 9, ln, 5.8))

    # Local extension rack and remote I/O.
    o.append(_rect(290, 62, 84, 110, fill="#f7f4ec", sw=1.1))
    o.append(_txt(332, 54, "Local extension rack", 6.8))
    o.append(_rect(392, 62, 96, 130, fill="#f7f4ec", sw=1.1))
    o.append(_txt(440, 54, "Remote", 6.8))
    o.append(_line(270, 100, 290, 100, sw=1.0, color=BLUE))
    o.append(_line(374, 100, 392, 100, sw=1.0, color=BLUE))

    # Port letters exactly as printed (Al uses a lower-case L).
    ports = ["Al", "Ar", "Be", "Bi", "C", "D", "E", "F", "G", "H", "J", "K"]
    for i, p in enumerate(ports):
        o.append(_txt(280, 70 + i * 15, p, 6.8, anchor="end", weight="bold"))
    for i, p in enumerate(("C", "D", "E", "F", "G", "H", "J", "K")):
        o.append(_txt(498, 75 + i * 15, p, 6.4, anchor="start", weight="bold"))

    # Scope boundary and the interfaced-devices arrow.
    o.append(_arrow(120, 292, 560, 292, sw=1.1))
    o.append(_arrow(560, 292, 120, 292, sw=1.1))
    o.append(_txt(250, 284, "Limit of the scope of this interface/port", 7.0))
    o.append(_txt(470, 312, "Interfaced devices and Open communication signals",
                  7.0))
    return _finish(330, o,
        "Hình 9-2 · Mô hình phần cứng bộ điều khiển lập trình được",
        "Figure 9-2 · Programmable controller hardware model")


# ---------------------------------------------------------------- 9-3
@_reg
def fig_f903():
    """Figure 9-3 · Interface/Port Descriptions for Figure 9-2."""
    rows = [
        ("Al", ["Communication interface/port for local I/O"]),
        ("Ar", ["Communication interface/port for remote I/O station"]),
        ("Be", ["Open communication interface/port also open to third party "
                "devices (e.g., personal computer used for",
                "programming instead of a PADT)"]),
        ("Bi", ["Internal communication interface/port for peripherals"]),
        ("C", ["Interface/port for digital and analog input signals"]),
        ("D", ["Interface/port for digital and analog output signals"]),
        ("E", ["Serial or parallel communication interfaces/ports for data "
               "communication with third party devices"]),
        ("F", ["Mains power interface/port. Devices with F ports have "
               "requirements on keeping downstream devices",
               "intelligent during power up, power down and power "
               "interruptions."]),
        ("G", ["Port for protective earthing"]),
        ("H", ["Port for functional earthing"]),
        ("J", ["I/O power interface/port used to power sensors and actuators"]),
        ("K", ["Auxiliary power output interface/port"]),
    ]
    o = [_defs(), _rect(40, 18, 600, 290, fill="#ffffff", sw=1.2)]
    y = 40.0
    for letter, lines in rows:
        o.append(_txt(52, y, letter, 6.8, anchor="start", weight="bold"))
        for i, ln in enumerate(lines):
            o.append(_txt(88, y + i * 12, ln, 6.8, anchor="start"))
        y += 21 if len(lines) == 1 else 29
    return _finish(330, o,
        "Hình 9-3 · Mô tả giao diện/cổng cho Hình 9-2",
        "Figure 9-3 · Interface/port descriptions for Figure 9-2")


# ---------------------------------------------------------------- 9-4
@_reg
def fig_f904():
    """Figure 9-4 · System Description Information Flow."""
    o = [_defs()]
    boxes = [
        (40, ["PC manufacturer", "and/or", "software", "developer",
              "and/or", "supplier of", "the PC system"]),
        (255, ["User's own system", "engineering", "and/or",
               "third party system", "engineer", "and/or", "contactor"]),
        (470, ["Plant engineering", "and/or", "production engineering",
               "and/or", "maintenance", "engineering"]),
    ]
    for x, lines in boxes:
        o.append(_rect(x, 40, 170, 140, fill="#ffffff", sw=1.1))
        o.append(_lines(x + 85, 62, lines, size=7.2, pitch=15))
    o.append(_arrow(210, 80, 255, 80, sw=1.3))
    o.append(_arrow(425, 80, 470, 80, sw=1.3))
    o.append(_arrow(255, 120, 210, 120, sw=1.1, dash="5 4"))
    o.append(_arrow(470, 120, 425, 120, sw=1.1, dash="5 4"))

    o.append(_txt(40, 196, "Information flow:", 7.2, anchor="start",
                  weight="bold"))
    o.append(_arrow(110, 193, 145, 193, sw=1.3))
    o.append(_txt(152, 196, "Guidelines, recommendations, manuals", 7.2,
                  anchor="start"))
    o.append(_arrow(110, 212, 145, 212, sw=1.1, dash="5 4"))
    o.append(_txt(152, 215, "Specifications , need, operational experience",
                  7.2, anchor="start"))
    return _finish(240, o,
        "Hình 9-4 · Luồng thông tin mô tả hệ thống",
        "Figure 9-4 · System description information flow")


# ---------------------------------------------------------------- 9-5
@_reg
def fig_f905():
    """Figure 9-5 · Sequential Function Chart."""
    o = [_defs()]
    o.append(_rect(30, 20, 620, 290, fill="#ffffff", sw=1.2))
    o.append(_rect(30, 20, 620, 18, fill="#2b4b8b", sw=0.8))
    o.append(_txt(38, 33, "MainProgram - sfc4*", 6.5, anchor="start",
                  color="#ffffff", weight="bold"))
    for x in (612, 622, 632):
        o.append(_rect(x, 24, 8, 8, fill="#dfe6ee", sw=0.6))

    # Steps.
    for x, y, w, h, lab in [
            (140, 60, 70, 34, "Start"),
            (280, 60, 110, 34, "Pumps"),
            (180, 175, 70, 34, "Vacuum"),
            (270, 175, 80, 34, "Depress"),
            (410, 175, 70, 34, "Checks"),
            (500, 175, 110, 34, "Pressure_Check")]:
        o.append(_rect(x, y, w, h, fill="#eef3fb", sw=1.0))
        o.append(_txt(x + w / 2.0, y + 22, lab, 6.8))
    o.append(_txt(390, 82, "Ready", 6.6))

    # Directed links: Start -> Ready -> Pumps.
    o.append(_line(175, 94, 175, 110, sw=1.1, color=BLUE))
    o.append(_line(175, 110, 335, 110, sw=1.1, color=BLUE))
    o.append(_arrow(335, 110, 335, 94, sw=1.1, color=BLUE))
    o.append(_txt(255, 105, "Ready", 6.6))

    # Split from Pumps to the four lower steps.
    o.append(_line(335, 94, 335, 145, sw=1.1, color=BLUE))
    o.append(_line(215, 145, 555, 145, sw=1.1, color=BLUE))
    for xx in (215, 310, 445, 555):
        o.append(_arrow(xx, 145, xx, 175, sw=1.1, color=BLUE))

    # Transitions and their condition markers.
    for x, lab in ((180, "Tran_000"), (410, "Tran_003")):
        o.append(_rect(x, 235, 70, 26, fill="#f7f4ec", sw=1.0))
        o.append(_txt(x + 35, 252, lab, 6.2))
    o.append(_arrow(215, 209, 215, 235, sw=1.1, color=BLUE))
    o.append(_arrow(445, 209, 445, 235, sw=1.1, color=BLUE))
    o.append(_txt(215, 272, "?", 6.8))
    o.append(_txt(445, 272, "?", 6.8))
    return _finish(330, o,
        "Hình 9-5 · Sơ đồ tuần tự chức năng",
        "Figure 9-5 · Sequential function chart")


# ---------------------------------------------------------------- 9-6
@_reg
def fig_f906():
    """Figure 9-6 · Instruction List."""
    o = [_defs()]
    o.append(_rect(40, 20, 600, 200, fill="#ffffff", sw=1.2))
    o.append(_txt(48, 42, "Instruction List", 8.0, anchor="start",
                  weight="bold"))
    code = ["LD       T1", "JMPC     Reset", "LD       Temp_1",
            "ST       Max_Temp", "Set: LD  0", "ST       D_V76"]
    for i, ln in enumerate(code):
        o.append(_code(170, 70 + i * 25, ln, 10.0))
    return _finish(240, o,
        "Hình 9-6 · Danh sách lệnh",
        "Figure 9-6 · Instruction list")


# ---------------------------------------------------------------- 9-7
@_reg
def fig_f907():
    """Figure 9-7 · Structured Text."""
    o = [_defs()]
    o.append(_rect(30, 18, 620, 245, fill="#ffffff", sw=1.2))
    o.append(_txt(38, 36, "Structured Text", 8.0, anchor="start",
                  weight="bold"))
    code = [
        "INT_CMD := MANUAL_CMD & MANUAL_MODE OR AUTO_CMD & NOT",
        "AUTO_CMD_CHECK & NOT MANUAL_MODE",
        "CMD_ON_TMR(IN := INT_CMD, PT := T_CMD_MIN)",
        "ALRM_XY(S1 := CMD_ON_TMR.Q & NOT PERM, R := OK)",
        "ALRM := ALRM_XY.Q1",
    ]
    for y, ln in zip((68, 92, 128, 164, 200), code):
        o.append(_code(38, y, ln, 9.5))
    return _finish(280, o,
        "Hình 9-7 · Văn bản có cấu trúc",
        "Figure 9-7 · Structured text")


# ---------------------------------------------------------------- 9-8
@_reg
def fig_f908():
    """Figure 9-8 · Ladder Diagram."""
    o = [_defs()]
    o.append(_rect(40, 20, 600, 255, fill="#ffffff", sw=1.2))
    o.append(_rect(40, 20, 600, 18, fill="#2b4b8b", sw=0.8))
    o.append(_txt(48, 33, "MainProgram - MainRoutine*", 6.5, anchor="start",
                  color="#ffffff", weight="bold"))
    o.append(_line(80, 48, 80, 240, sw=1.3, color=BLUE))
    o.append(_line(620, 48, 620, 240, sw=1.3, color=BLUE))
    o.append(_txt(60, 84, "0", 6.8, anchor="start"))
    o.append(_txt(60, 149, "1", 6.8, anchor="start"))
    o.append(_txt(60, 219, "2", 6.8, anchor="start"))

    # Rung 0: SW1 / SW2 in parallel, then Start.
    o.append(_contact(120, 84, "SW1"))
    o.append(_line(80, 84, 120, 84, sw=1.1, color=BLUE))
    o.append(_contact(120, 114, "SW2"))
    o.append(_line(80, 84, 80, 114, sw=1.1, color=BLUE))
    o.append(_line(136, 84, 136, 114, sw=1.1, color=BLUE))
    o.append(_line(136, 114, 470, 114, sw=1.1, color=BLUE))
    o.append(_line(470, 114, 470, 84, sw=1.1, color=BLUE))
    o.append(_line(136, 84, 470, 84, sw=1.1, color=BLUE))
    o.append(_contact(470, 84, "Start"))
    o.append(_line(486, 84, 620, 84, sw=1.1, color=BLUE))

    # Rung 1: limit-test function block and X54 contact.
    o.append(_line(80, 149, 130, 149, sw=1.1, color=BLUE))
    o.append(_rect(130, 125, 90, 55, fill="#eef3fb", sw=1.0))
    o.append(_txt(175, 138, "LIM_C(B)?", 6.2, weight="bold"))
    o.append(_lines(175, 151, ["Low Limit 34.5", "Test PDE_01.PV 0.0",
                              "High Limit 46.2"], size=6.2, pitch=11))
    o.append(_line(220, 149, 500, 149, sw=1.1, color=BLUE))
    o.append(_contact(500, 149, "X54"))
    o.append(_line(516, 149, 620, 149, sw=1.1, color=BLUE))

    # Rung 2: Pump1 / Enable contacts and Q100 coil.
    o.append(_line(80, 219, 140, 219, sw=1.1, color=BLUE))
    o.append(_contact(140, 219, "Pump1"))
    o.append(_line(156, 219, 230, 219, sw=1.1, color=BLUE))
    o.append(_contact(230, 219, "Enable"))
    o.append(_line(246, 219, 620, 219, sw=1.1, color=BLUE))
    o.append(_coil(606, 219, "Q100"))
    o.append(_txt(60, 258, "(End)", 6.5, anchor="start"))
    return _finish(300, o,
        "Hình 9-8 · Sơ đồ thang",
        "Figure 9-8 · Ladder diagram")


# ---------------------------------------------------------------- 9-9
@_reg
def fig_f909():
    """Figure 9-9 · Function Block Diagram."""
    o = [_defs()]
    o.append(_rect(30, 18, 620, 260, fill="#ffffff", sw=1.2))
    o.append(_rect(30, 18, 620, 18, fill="#2b4b8b", sw=0.8))
    o.append(_txt(38, 31, "MainProgram - FBD_1*", 6.5, anchor="start",
                  color="#ffffff", weight="bold"))

    # Function blocks.
    o.append(_sbox(170, 55, 110, 60, "TON_01",
                   ["TON", "TimeOnDelayWithReset", "TimeEnable  CPRE",
                    "ACC  DN"], size=5.8))
    o.append(_sbox(170, 150, 80, 45, "BAND_01",
                   ["BAND", "Broken Arm"], size=6.2))
    o.append(_sbox(300, 150, 80, 45, "RES_01",
                   ["RES", "Reset Command"], size=6.2))
    o.append(_sbox(300, 220, 80, 45, "ADD_01", ["ADD", "Add"], size=6.2))
    o.append(_sbox(470, 150, 100, 70, "PIDE_01",
                   ["PIDE", "Enhanced PID", "PV  CV  SP"], size=6.2))

    # Signal links between blocks.
    o.append(_arrow(280, 88, 300, 165, sw=1.0, color=BLUE))
    o.append(_arrow(250, 110, 250, 150, sw=1.0, color=BLUE))
    o.append(_arrow(250, 195, 300, 195, sw=1.0, color=BLUE))
    o.append(_arrow(380, 165, 470, 195, sw=1.0, color=BLUE))
    o.append(_arrow(380, 195, 470, 245, sw=1.0, color=BLUE))
    o.append(_arrow(380, 240, 470, 170, sw=1.0, dash="5 4"))
    o.append(_arrow(570, 190, 620, 190, sw=1.0, color=RED))

    # External tags and literals.
    for x, y, lab in [
            (55, 70, "OVER1"), (55, 160, "Enable"),
            (55, 210, "PIDE_01.SPAlarm"), (55, 235, "Ready_Temp"),
            (55, 260, "Heat_Temp"), (600, 150, "XS4"),
            (600, 180, "XPF_01"), (410, 255, "56.7"),
            (510, 255, "44.5")]:
        anchor = "start" if x < 100 else ("end" if x > 590 else "middle")
        o.append(_txt(x, y, lab, 6.5, anchor=anchor))
    return _finish(300, o,
        "Hình 9-9 · Sơ đồ khối chức năng",
        "Figure 9-9 · Function block diagram")


# ---------------------------------------------------------------- 9-10
@_reg
def fig_f910():
    """Figure 9-10 · Application Using Ladder Diagram Language."""
    o = [_defs()]
    o.append(_rect(90, 20, 500, 260, fill="#ffffff", sw=1.2))
    o.append(_line(130, 48, 130, 235, sw=1.3, color=BLUE))
    o.append(_line(560, 48, 560, 235, sw=1.3, color=BLUE))

    # Rung 1: AUTO_MODE AND AUTO_CMD -> CMD.
    o.append(_line(130, 70, 160, 70, sw=1.1, color=BLUE))
    o.append(_contact(160, 70, "AUTO_MODE"))
    o.append(_line(176, 70, 260, 70, sw=1.1, color=BLUE))
    o.append(_contact(260, 70, "AUTO_CMD"))
    o.append(_line(276, 70, 560, 70, sw=1.1, color=BLUE))
    o.append(_coil(546, 70, "CMD"))

    # Rung 2: manual command monitoring -> ACK / ALARM.
    o.append(_line(130, 120, 160, 120, sw=1.1, color=BLUE))
    o.append(_contact(160, 120, "AUTO_MODE"))
    o.append(_line(176, 120, 260, 120, sw=1.1, color=BLUE))
    o.append(_contact(260, 120, "MAN_CMD"))
    o.append(_line(276, 120, 360, 120, sw=1.1, color=BLUE))
    o.append(_contact(360, 120, "MAN_CMD_CHECK"))
    o.append(_line(376, 120, 560, 120, sw=1.1, color=BLUE))
    o.append(_coil(546, 120, "ACK"))
    o.append(_txt(520, 142, "ALARM", 6.8, anchor="end"))

    # Rung 3: TON timer CMD_TMR followed by FBDK and ALRM.
    o.append(_line(130, 200, 160, 200, sw=1.1, color=BLUE))
    o.append(_contact(160, 200, "CMD"))
    o.append(_line(176, 200, 260, 200, sw=1.1, color=BLUE))
    o.append(_rect(260, 175, 90, 60, fill="#eef3fb", sw=1.0))
    o.append(_txt(305, 190, "CMD_TMR", 6.2, weight="bold"))
    o.append(_txt(305, 202, "TON", 6.2))
    o.append(_txt(270, 214, "IN", 6.2, anchor="start"))
    o.append(_txt(340, 214, "Q", 6.2, anchor="start"))
    o.append(_txt(270, 226, "PT", 6.2, anchor="start"))
    o.append(_txt(340, 226, "ET", 6.2, anchor="start"))
    o.append(_txt(305, 247, "T_CMD_MAX", 6.2))
    o.append(_line(350, 200, 430, 200, sw=1.1, color=BLUE, dash="5 4"))
    o.append(_contact(430, 200, "FBDK"))
    o.append(_line(446, 200, 560, 200, sw=1.1, color=BLUE))
    o.append(_coil(546, 200, "ALRM"))
    return _finish(300, o,
        "Hình 9-10 · Ứng dụng dùng ngôn ngữ sơ đồ thang",
        "Figure 9-10 · Application using ladder diagram language")


# ---------------------------------------------------------------- 9-11
@_reg
def fig_f911():
    """Figure 9-11 · Application Using Structured Text Language."""
    o = [_defs()]
    o.append(_rect(30, 18, 620, 215, fill="#ffffff", sw=1.2))
    o.append(_txt(38, 36, "Application using Structured Text", 8.0,
                  anchor="start", weight="bold"))
    code = [
        "CMD := AUTO_CMD & AUTO_MODE OR MAN_CMD & NOT MAN_CMD_CHECK & NOT",
        "AUTO_MODE",
        "CMD_TMR(IN := CMD, PT := T_CMD_MAX)",
        "ALRM_FF(S1 := CMD_TMR.Q & NOT FBDK, R := ACK)",
        "ALRM := ALRM_FF.Q1",
    ]
    for y, ln in zip((68, 92, 128, 164, 200), code):
        o.append(_code(38, y, ln, 9.0))
    return _finish(250, o,
        "Hình 9-11 · Ứng dụng dùng ngôn ngữ văn bản có cấu trúc",
        "Figure 9-11 · Application using structured text language")


# ---------------------------------------------------------------- 9-12
@_reg
def fig_f912():
    """Figure 9-12 · Application Using Function Block Diagram Language."""
    o = [_defs()]
    # Boolean network drawn left to right.
    o.append(_sbox(230, 45, 50, 46, "and1", ["&", "1 Q"], size=6.2))
    o.append(_sbox(360, 45, 50, 46, "or1", ["OR", "1 Q", "2"], size=6.2))
    o.append(_sbox(230, 125, 50, 40, "not1", ["in Q"], size=6.2))
    o.append(_sbox(360, 125, 50, 40, "and2b", ["&", "1 Q"], size=6.2))
    o.append(_sbox(300, 165, 50, 40, "and2a", ["&", "1 Q"], size=6.2))
    o.append(_sbox(230, 205, 50, 40, "not2", ["in Q"], size=6.2))
    o.append(_sbox(460, 45, 60, 50, "CMD_TMR",
                   ["TON", "IN  Q", "PT  ET"], size=6.2))
    o.append(_sbox(560, 125, 50, 40, "and3", ["&", "1 Q"], size=6.2))
    o.append(_sbox(560, 195, 50, 44, "ALRM_FF",
                   ["SR", "S1 Q1", "R"], size=6.2))

    # Boolean links.
    o.append(_arrow(95, 60, 230, 60, sw=1.0, color=BLUE))
    o.append(_arrow(95, 80, 230, 80, sw=1.0, color=BLUE))
    o.append(_arrow(280, 60, 360, 60, sw=1.0, color=BLUE))
    o.append(_arrow(95, 145, 230, 145, sw=1.0, color=BLUE))
    o.append(_arrow(280, 145, 360, 145, sw=1.0, color=BLUE))
    o.append(_arrow(280, 185, 360, 175, sw=1.0, color=BLUE))
    o.append(_arrow(280, 225, 300, 190, sw=1.0, color=BLUE))
    o.append(_arrow(350, 185, 360, 155, sw=1.0, color=BLUE))
    o.append(_arrow(410, 60, 460, 60, sw=1.0, color=BLUE))
    o.append(_arrow(520, 60, 560, 145, sw=1.0, color=BLUE))
    o.append(_arrow(520, 85, 560, 145, sw=1.0, color=BLUE, dash="5 4"))
    o.append(_arrow(610, 145, 610, 195, sw=1.0, color=BLUE))
    o.append(_arrow(610, 217, 625, 217, sw=1.0, color=RED))

    # Signal and parameter labels.
    for x, y, lab, anchor in [
            (95, 64, "AUTO_CMD", "end"),
            (95, 84, "AUTO_MODE", "end"),
            (95, 149, "AUTO_MODE", "end"),
            (285, 184, "MAN_CMD", "end"),
            (215, 228, "MAN_CMD_CHK", "end"),
            (425, 58, "CMD", "middle"),
            (445, 94, "T_CMD_MAX", "end"),
            (545, 168, "FBDK", "end"),
            (545, 239, "ACK", "end"),
            (625, 225, "ALRM", "start")]:
        o.append(_txt(x, y, lab, 6.2, anchor=anchor))
    return _finish(300, o,
        "Hình 9-12 · Ứng dụng dùng ngôn ngữ sơ đồ khối chức năng",
        "Figure 9-12 · Application using function block diagram language")
