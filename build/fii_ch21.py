# -*- coding: utf-8 -*-
"""FII Unit 21 — Objective Type Questions and Answers, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, note

from fii_ch21_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI,
                           INTRO_VI, INTRO_EN, note_terms, _source_note)

from fii_ch21a import body_vi as _a_vi, body_en as _a_en
from fii_ch21b import body_vi as _b_vi, body_en as _b_en
from fii_ch21c import body_vi as _c_vi, body_en as _c_en
from fii_ch21d import body_vi as _d_vi, body_en as _d_en
from fii_ch21e import body_vi as _e_vi, body_en as _e_en


def body_vi():
    b = [h2("21 — " + TITLE_VI, "21 — " + TITLE_EN)]
    b.append(h3("Câu hỏi trắc nghiệm và đáp án", "Objective Type Questions and Answers"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    for part in (_a_vi, _b_vi, _c_vi, _d_vi, _e_vi):
        b.append(part())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("21 — " + TITLE_EN, "21 — " + TITLE_EN)]
    b.append(h3("Objective Type Questions and Answers",
                "Objective Type Questions and Answers"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    for part in (_a_en, _b_en, _c_en, _d_en, _e_en):
        b.append(part())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
