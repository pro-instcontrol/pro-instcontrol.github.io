# -*- coding: utf-8 -*-
"""FII Unit 24 — Index, bilingual EN/VI integrator (final unit)."""
from fii_common import h2, h3, p, ul, note

from fii_ch24_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI,
                           INTRO_VI, INTRO_EN, ENTRIES, note_terms,
                           _source_note)

LETTERS = []
for _e in ENTRIES:
    if _e["letter"] not in LETTERS:
        LETTERS.append(_e["letter"])


def _groups():
    return [(L, [e["text"] for e in ENTRIES if e["letter"] == L]) for L in LETTERS]


def body_vi():
    b = [h2("24 — " + TITLE_VI, "24 — " + TITLE_EN)]
    b.append(h3("Chỉ mục", "Index"))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(p(INTRO_VI))
    b.append(note_terms("vi"))
    for letter, items in _groups():
        b.append(h3("<b>" + letter + "</b>", letter))
        b.append(ul(items))
    b.append(note(_source_note("vi")))
    b.append(p("<i>Đây là bản dịch không chính thức để học tập. Nội dung gốc © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)


def body_en():
    b = [h2("24 — " + TITLE_EN, "24 — " + TITLE_EN)]
    b.append(h3("Index", "Index"))
    b.append(p("<i>Author: " + BYLINE + "</i>"))
    b.append(p(INTRO_EN))
    b.append(note_terms("en"))
    for letter, items in _groups():
        b.append(h3("<b>" + letter + "</b>", letter))
        b.append(ul(items))
    b.append(note(_source_note("en")))
    b.append(p("<i>Unofficial translation for study. Original content © 2011 "
               "Wiley India Pvt. Ltd.</i>"))
    return "".join(b)
