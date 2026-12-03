# -*- coding: utf-8 -*-
"""Runner for the Wiley India Fundamentals of Industrial Instrumentation reader."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fii_common as C  # noqa: E402

MODULES = {
    1: "fii_ch01",
    2: "fii_ch02",
    3: "fii_ch03",
    4: "fii_ch04",
    5: "fii_ch05",
    6: "fii_ch06",
    7: "fii_ch07",
    8: "fii_ch08",
    9: "fii_ch09",
    10: "fii_ch10",
    11: "fii_ch11",
    12: "fii_ch12",
    13: "fii_ch13",
    14: "fii_ch14",
    15: "fii_ch15",
    16: "fii_ch16",
    17: "fii_ch17",
    18: "fii_ch18",
    19: "fii_ch19",
    20: "fii_ch20",
    21: "fii_ch21",
    22: "fii_ch22",
    23: "fii_ch23",
    24: "fii_ch24",
}


def main():
    only = int(sys.argv[1]) if len(sys.argv) > 1 else None
    for num, mod in sorted(MODULES.items()):
        if only is not None and num != only:
            continue
        try:
            m = C.build("fii", num, mod)
        except ImportError:
            print("  (unit %d has no module yet — skipped)" % num)
            continue
        print("  unit %d: %d pages source, figures %d"
              % (num, m.PAGES_SRC, m.body_vi().count('class="figure"')))


if __name__ == "__main__":
    main()
