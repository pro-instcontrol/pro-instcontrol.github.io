# -*- coding: utf-8 -*-
"""FII Unit 23 — Appendix II: Thermocouple Tables, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, ul, note, table

from fii_ch23_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI,
                           INTRO_VI, INTRO_EN, ROWS, note_terms, _source_note)

TYPES = [
    ("Type E", "Chromel–constantan", "Loại E", "Chromel–constantan"),
    ("Type J", "Iron–constantan", "Loại J", "Iron–constantan"),
    ("Type K", "Chromel–alumel", "Loại K", "Chromel–alumel"),
    ("Type N", "Nicrosil–nisil", "Loại N", "Nicrosil–nisil"),
    ("Type S", "Platinum/10% rhodium–platinum",
     "Loại S", "Platinum/10% rhodium–platinum"),
    ("Type T", "Copper–constantan", "Loại T", "Copper–constantan"),
]


def _temp(t):
    return "−%d" % -t if t < 0 else str(t)


def _rows_for(lang):
    out = []
    for r in ROWS:
        out.append([_temp(r["t"])] + [r.get(c, "") for c in "EJKNST"])
    return out


def body_vi():
    b = [h2("23 — " + TITLE_VI, "23 — " + TITLE_EN)]
    b.append(h3("Appendix II — Bảng nhiệt kế nhiệt điện",
                "Appendix II — Thermocouple Tables"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    b.append(p("<b>Các loại nhiệt kế nhiệt điện:</b>"))
    b.append(ul(["<b>%s:</b> %s" % (vi, mat) for _, _, vi, mat in TYPES]))
    b.append(table(
        ["Nhiệt độ (°C)", "Loại E", "Loại J", "Loại K", "Loại N", "Loại S", "Loại T"],
        _rows_for("vi"),
        caption="Bảng · Giá trị lực điện động của nhiệt kế nhiệt điện (mV)",
    ))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("23 — " + TITLE_EN, "23 — " + TITLE_EN)]
    b.append(h3("Appendix II — Thermocouple Tables",
                "Appendix II — Thermocouple Tables"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    b.append(p("<b>Thermocouple types:</b>"))
    b.append(ul(["<b>%s:</b> %s" % (en, mat) for en, mat, _, _ in TYPES]))
    b.append(table(
        ["Temp (°C)", "Type E", "Type J", "Type K", "Type N", "Type S", "Type T"],
        _rows_for("en"),
        caption="Table · Thermocouple electromotive force values (mV)",
    ))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
