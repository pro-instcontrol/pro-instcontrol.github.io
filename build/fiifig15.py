# -*- coding: utf-8 -*-
"""Merged vector figure registry for FII Unit 15 (Dissolved Oxygen Sensors)."""
from fiifig15_a import FIGS as FIGS_A
from fiifig15_b import FIGS as FIGS_B

FIGS = {}
FIGS.update(FIGS_A)
FIGS.update(FIGS_B)

for _name, _fn in FIGS.items():
    globals()[_name] = _fn
