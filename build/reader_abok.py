# -*- coding: utf-8 -*-
"""Runner for the ISA Automation Body of Knowledge reader."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import abok_common as C  # noqa: E402

MODULES = {
    1: "abok_ch01",
    2: "abok_ch02",
    3: "abok_ch03",
    4: "abok_ch04",
    5: "abok_ch05",
    6: "abok_ch06",
    7: "abok_ch07",
    8: "abok_ch08",
    9: "abok_ch09",
    10: "abok_ch10",
    11: "abok_ch11",
    12: "abok_ch12",
    13: "abok_ch13",
    14: "abok_ch14",
    15: "abok_ch15",
    16: "abok_ch16",
    17: "abok_ch17",
    18: "abok_ch18",
    19: "abok_ch19",
    20: "abok_ch20",
    21: "abok_ch21",
    22: "abok_ch22",
    23: "abok_ch23",
    24: "abok_ch24",
    25: "abok_ch25",
    26: "abok_ch26",
    27: "abok_ch27",
    28: "abok_ch28",
    29: "abok_ch29",
    30: "abok_ch30",
    31: "abok_ch31",
    32: "abok_ch32",
    33: "abok_ch33",
    34: "abok_ch34",
    35: "abok_ch35",
    36: "abok_ch36",
    37: "abok_ch37",
    38: "abok_ch38",
    39: "abok_ch39",
}


def main():
    only = int(sys.argv[1]) if len(sys.argv) > 1 else None
    for num, mod in sorted(MODULES.items()):
        if only is not None and num != only:
            continue
        try:
            m = C.build("abok", num, mod)
        except ImportError:
            print("  (unit %d has no module yet — skipped)" % num)
            continue
        print("  unit %d: %d pages source, figures %d"
              % (num, m.PAGES_SRC, m.body_vi().count('class="figure"')))


if __name__ == "__main__":
    main()
