# -*- coding: utf-8 -*-
"""Runner for the Hydrocarbon Processing advanced-control handbook reader."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hp_common as C  # noqa: E402

MODULES = {
    1: "hp_ch01",
    2: "hp_ch02",
    3: "hp_ch03",
    4: "hp_ch04",
    5: "hp_ch05",
    6: "hp_ch06",
    7: "hp_ch07",
    8: "hp_ch08",
    9: "hp_ch09",
    10: "hp_ch10",
    11: "hp_ch11",
    12: "hp_ch12",
    13: "hp_ch13",
    14: "hp_ch14",
    15: "hp_ch15",
    16: "hp_ch16",
    17: "hp_ch17",
    18: "hp_ch18",
    19: "hp_ch19",
}


def main():
    only = int(sys.argv[1]) if len(sys.argv) > 1 else None
    for num, mod in sorted(MODULES.items()):
        if only is not None and num != only:
            continue
        try:
            m = C.build("hp", num, mod)
        except ImportError:
            print("  (unit %d has no module yet — skipped)" % num)
            continue
        print("  unit %d: %d pages source, figures %d"
              % (num, m.PAGES_SRC, m.body_vi().count('class="figure"')))


if __name__ == "__main__":
    main()
