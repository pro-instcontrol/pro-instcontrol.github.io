# -*- coding: utf-8 -*-
"""Merged vector figure registry for FII Unit 13 (Optoelectronic Sensors)."""
from fiifig13_a import FIGS as FIGS_A
from fiifig13_b import FIGS as FIGS_B

FIGS = {}
FIGS.update(FIGS_A)
FIGS.update(FIGS_B)

for _name, _fn in FIGS.items():
    globals()[_name] = _fn
