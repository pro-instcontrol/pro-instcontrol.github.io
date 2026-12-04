# -*- coding: utf-8 -*-
"""FII Unit 20 — Solutions to Problems, bilingual EN/VI integrator."""
from fii_common import h2, h3, p, note

from fii_ch20_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI,
                           INTRO_VI, INTRO_EN, note_terms, _source_note)

from fii_ch20a import body_vi as _a_vi, body_en as _a_en
from fii_ch20b import body_vi as _b_vi, body_en as _b_en
from fii_ch20c import body_vi as _c_vi, body_en as _c_en
from fii_ch20d import body_vi as _d_vi, body_en as _d_en
from fii_ch20e import body_vi as _e_vi, body_en as _e_en
from fii_ch20f import body_vi as _f_vi, body_en as _f_en
from fii_ch20g import body_vi as _g_vi, body_en as _g_en
from fii_ch20h import body_vi as _h_vi, body_en as _h_en


def body_vi():
    b = [h2("20 — " + TITLE_VI, "20 — " + TITLE_EN)]
    b.append(h3("Lời giải bài tập", "Solutions to Problems"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    for part in (_a_vi, _b_vi, _c_vi, _d_vi, _e_vi, _f_vi, _g_vi, _h_vi):
        b.append(part())
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("20 — " + TITLE_EN, "20 — " + TITLE_EN)]
    b.append(h3("Solutions to Problems", "Solutions to Problems"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    for part in (_a_en, _b_en, _c_en, _d_en, _e_en, _f_en, _g_en, _h_en):
        b.append(part())
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
