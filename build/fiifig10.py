# -*- coding: utf-8 -*-
"""Merged figure registry for FII Unit 10 (Piezoelectric Sensors).

Two suppliers split the 17 printed figures across pp. 182-191; this module
exposes them under the single ``fig_f10NN()`` namespace used by the prose.
"""
from fiifig10_a import FIGS as FIGS_A
from fiifig10_b import FIGS as FIGS_B

FIGS = {}
FIGS.update(FIGS_A)
FIGS.update(FIGS_B)

for _name, _fn in FIGS.items():
    globals()[_name] = _fn
