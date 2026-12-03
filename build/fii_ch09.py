# -*- coding: utf-8 -*-
"""FII Unit 9 — Signal Conditioning Circuits, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, ul, note

from fii_ch09_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI, HI_EN, HI_VI,
                           note_terms, _source_note)
import fii_ch09a as A
import fii_ch09b as B
import fii_ch09c as C
import fii_ch09d as D


def body_vi():
    b = [h2("9 — " + TITLE_VI, "9 — " + TITLE_EN)]
    b.append(h3("Chương 9 — Mạch điều hòa tín hiệu",
                "Chapter 9 — Signal Conditioning Circuits"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(note_terms("vi"))
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    b.append(D.body_vi())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("9 — " + TITLE_EN, "9 — " + TITLE_EN)]
    b.append(h3("Chapter 9 — Signal Conditioning Circuits",
                "Chapter 9 — Signal Conditioning Circuits"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(note_terms("en"))
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    b.append(D.body_en())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
