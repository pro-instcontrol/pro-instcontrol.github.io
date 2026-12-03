# -*- coding: utf-8 -*-
"""Page shell for the ISA Automation Body of Knowledge reader.

The 511-page second edition is presented as 39 editorial units: the preface
plus Topic 1 in Unit 1, Topics 2-37 in Units 2-37, Appendix A in Unit 38 and
the Index in Unit 39. Only translated units are registered for navigation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bolton_common as _B  # noqa: E402
from reader_book import BOOKS  # noqa: E402

ROOT = _B.ROOT
BOOK = _B.BOOK
SLUGS = _B.SLUGS

BOOK["abok"] = {
    "spec": BOOKS["abok"],
    "base": "/books/read/guide-automation-body-of-knowledge/",
    "base_vi": "/vi/books/read/guide-automation-body-of-knowledge/",
}

SLUGS["abok"] = {
    1: "ch01-preface-and-process-instrumentation",
    2: "ch02-analytical-instrumentation",
    3: "ch03-continuous-control",
    4: "ch04-control-valves",
    5: "ch05-analog-communications",
    6: "ch06-control-system-documentation",
    7: "ch07-control-equipment",
    8: "ch08-discrete-input-output-devices",
    9: "ch09-discrete-and-sequencing-control",
    10: "ch10-motor-and-drive-control",
    11: "ch11-motion-control",
    12: "ch12-process-modeling",
    13: "ch13-advanced-process-control",
    14: "ch14-control-of-batch-processes",
    15: "ch15-environmental",
    16: "ch16-environmental-monitoring",
    17: "ch17-building-automation",
    18: "ch18-alarm-management",
    19: "ch19-reliability",
    20: "ch20-process-safety-and-sis",
    21: "ch21-electrical-installations",
    22: "ch22-safe-use-of-electrical-apparatus",
    23: "ch23-digital-communications",
    24: "ch24-industrial-networks",
    25: "ch25-manufacturing-execution-systems",
    26: "ch26-system-and-network-security",
    27: "ch27-operator-interface",
    28: "ch28-data-management",
    29: "ch29-software",
    30: "ch30-custom-software",
    31: "ch31-operator-training",
    32: "ch32-checkout-system-testing-and-startup",
    33: "ch33-troubleshooting",
    34: "ch34-maintenance-long-term-support-and-system-management",
    35: "ch35-automation-benefits-and-project-justifications",
    36: "ch36-project-management-and-execution",
    37: "ch37-interpersonal-skills",
    38: "ch38-control-equipment-structure",
    39: "ch39-index",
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
