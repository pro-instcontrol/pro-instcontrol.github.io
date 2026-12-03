# -*- coding: utf-8 -*-
"""FII Unit 7 — Flowmeter, bilingual EN/VI prose integration."""
from fii_common import h2, h3, p, ul

from fii_ch07_data import (PAGES_SRC, BYLINE, TITLE_EN, TITLE_VI, HI_EN, HI_VI,
                           note_terms)
import fii_ch07a as A
import fii_ch07b as B
import fii_ch07c as C


def body_vi():
    b = [h2("7 — " + TITLE_VI, "7 — " + TITLE_EN)]
    b.append(h3("Chương 7 — Lưu lượng kế", "Chapter 7 — Flowmeter"))
    b.append(p("<b>Mục tiêu học tập:</b>"))
    b.append(ul(HI_VI))
    b.append(p("<i>Tác giả: " + BYLINE + "</i>"))
    b.append(A.body_vi())
    b.append(B.body_vi())
    b.append(C.body_vi())
    return "".join(b)


def body_en():
    b = [h2("7 — " + TITLE_EN, "7 — " + TITLE_EN)]

    b.append(h3("Chapter 7 — Flowmeter", "Chapter 7 — Flowmeter"))
    b.append(p("<b>Learning objectives:</b>"))
    b.append(ul(HI_EN))
    b.append(p("<i>By " + BYLINE + "</i>"))
    b.append(A.body_en())
    b.append(B.body_en())
    b.append(C.body_en())
    return "".join(b)
