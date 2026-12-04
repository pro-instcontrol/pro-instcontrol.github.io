# -*- coding: utf-8 -*-
"""Page shell for the Wiley India Fundamentals of Industrial Instrumentation reader.

The 348-page 2011 textbook is presented as 24 editorial units: 18 numbered
chapters, Bibliography, Solutions, Objective Questions, two Appendices and the
Index. Only translated units are registered for navigation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bolton_common as _B  # noqa: E402
from reader_book import BOOKS  # noqa: E402

ROOT = _B.ROOT
BOOK = _B.BOOK
SLUGS = _B.SLUGS

BOOK["fii"] = {
    "spec": BOOKS["fii"],
    "base": "/books/read/fundamentals-industrial-instrumentation/",
    "base_vi": "/vi/books/read/fundamentals-industrial-instrumentation/",
}

SLUGS["fii"] = {
    1: "ch01-introduction",
    2: "ch02-dynamic-characteristics",
    3: "ch03-strain-load-and-torque-measurement",
    4: "ch04-temperature-sensors",
    5: "ch05-displacement-measurement",
    6: "ch06-pressure-sensors",
    7: "ch07-flowmeter",
    8: "ch08-flapper-nozzle-system",
    9: "ch09-signal-conditioning-circuits",
    10: "ch10-piezoelectric-sensors",
    11: "ch11-ultrasonic-sensors",
    12: "ch12-measurement-of-magnetic-field",
    13: "ch13-optoelectronic-sensors",
    14: "ch14-ph-and-viscosity-measurement",
    15: "ch15-dissolved-oxygen-sensors",
    16: "ch16-gas-chromatography",
    17: "ch17-pollution-measurement",
    18: "ch18-smart-sensors",
    19: "ch19-bibliography",
    20: "ch20-solutions-to-problems",
    21: "ch21-objective-type-questions",
    22: "ch22-appendix-i-orifice-venturi-tables",
    23: "ch23-appendix-ii-thermocouple-tables",
    24: "ch24-index",
}

(p, lead, h2, h3, h4, eq, quote, ul, ol, note, refs, table, fig, keyterms,
 nav, page, write, build) = (
    _B.p, _B.lead, _B.h2, _B.h3, _B.h4, _B.eq, _B.quote, _B.ul, _B.ol,
    _B.note, _B.refs, _B.table, _B.fig, _B.keyterms, _B.nav, _B.page,
    _B.write, _B.build,
)
