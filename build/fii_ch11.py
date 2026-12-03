# -*- coding: utf-8 -*-
"""FII Unit 11 — Ultrasonic Sensors, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, ul, note

from fii_ch11_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI, HI_EN, HI_VI,
                           note_terms, _source_note)
import fii_ch11a as A
import fii_ch11b as B
import fii_ch11c as C


def body_vi():
    b = [h2("11 — " + TITLE_VI, "11 — " + TITLE_EN)]
    b.append(h3("Chương 11 — Cảm biến siêu âm",
                "Chapter 11 — Ultrasonic Sensors"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(note_terms("vi"))
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("11 — " + TITLE_EN, "11 — " + TITLE_EN)]
    b.append(h3("Chapter 11 — Ultrasonic Sensors",
                "Chapter 11 — Ultrasonic Sensors"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(note_terms("en"))
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
