# -*- coding: utf-8 -*-
"""Merged figure registry for FII Unit 9 (Signal Conditioning Circuits).

Three suppliers split the 22 printed circuits across pp. 157-180; this module
exposes them under the single ``fig_f09NN()`` namespace used by the prose.
"""
from fiifig09_a import FIGS as FIGS_A
from fiifig09_b import FIGS as FIGS_B
from fiifig09_c import FIGS as FIGS_C

FIGS = {}
FIGS.update(FIGS_A)
FIGS.update(FIGS_B)
FIGS.update(FIGS_C)

for _name, _fn in FIGS.items():
    globals()[_name] = _fn
