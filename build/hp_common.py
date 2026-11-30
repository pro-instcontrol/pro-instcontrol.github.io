# -*- coding: utf-8 -*-
"""Page shell for the Hydrocarbon Processing advanced-control handbook reader.

Reuses the proven `bolton_common.py` markup helpers and bilingual page shell.
The 215-page application directory is presented as 19 editorial units: the
front matter and indexes, then alphabetical groups of process applications.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bolton_common as _B  # noqa: E402
from reader_book import BOOKS  # noqa: E402

ROOT = _B.ROOT
BOOK = _B.BOOK
SLUGS = _B.SLUGS

BOOK["hp"] = {
    "spec": BOOKS["hp"],
    "base": "/books/read/hydrocarbon-processing-advanced-process-control/",
    "base_vi": "/vi/books/read/hydrocarbon-processing-advanced-process-control/",
}

# Only translated units are registered; unbuilt units stay out of the navigation.
SLUGS["hp"] = {
    1: "ch01-handbook-requirements-and-indexes",
    2: "ch02-process-applications-a",
    3: "ch03-process-applications-b",
    4: "ch04-process-applications-c",
    5: "ch05-process-applications-d",
    6: "ch06-process-applications-e",
    7: "ch07-process-applications-f-fccu",
    8: "ch08-process-applications-f-fractionator",
    9: "ch09-process-applications-g",
    10: "ch10-process-applications-h",
    11: "ch11-process-applications-l",
    12: "ch12-process-applications-m",
    13: "ch13-process-applications-n",
    14: "ch14-process-applications-o",
    15: "ch15-process-applications-p1",
    16: "ch16-process-applications-p2",
    17: "ch17-process-applications-p3",
    18: "ch18-process-applications-s-v",
    19: "ch19-process-applications-w",
}

(p, lead, h2, h3, h4, eq, quote, ul, ol, note, refs, table, fig, keyterms,
 nav, page, write, build) = (
    _B.p, _B.lead, _B.h2, _B.h3, _B.h4, _B.eq, _B.quote, _B.ul, _B.ol,
    _B.note, _B.refs, _B.table, _B.fig, _B.keyterms, _B.nav, _B.page,
    _B.write, _B.build,
)


def T(vi, en, lang):
    """Pick the Vietnamese or English rendering of one content fragment."""
    return vi if lang == "vi" else en
