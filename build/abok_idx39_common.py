# -*- coding: utf-8 -*-
"""Shared rendering helpers for the ABOK Unit 39 bilingual index.

Each writer module defines `PAGES`: an ordered list of
`(printed_page, rows)` pairs. Every row is `(en_term, vi_term, links)`.
Terms and links are plain text; this helper performs HTML escaping exactly
once, so writers should use a literal `&`, not `&amp;`, in their data.
"""
from html import escape

from abok_common import p


def _e(text):
    return escape(text or "", quote=False)


def pages(data):
    """Return `(vi_body, en_body)` for a sequence of printed-page groups."""
    vi, en = [], []
    for printed, rows in data:
        vi_items = ["%s %s" % (_e(term_vi), _e(links))
                    for _term_en, term_vi, links in rows]
        en_items = ["%s %s" % (_e(term_en), _e(links))
                    for term_en, _term_vi, links in rows]
        vi.append(p("<b>Trang in %d</b> — %s"
                    % (printed, "; ".join(vi_items))))
        en.append(p("<b>Printed p. %d</b> — %s"
                    % (printed, "; ".join(en_items))))
    return "".join(vi), "".join(en)
