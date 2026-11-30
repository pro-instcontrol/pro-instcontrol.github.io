# -*- coding: utf-8 -*-
"""Combined vector figure registry for Hydrocarbon Processing unit 16.

Suppliers A and B each own a contiguous half of the 16 printed diagrams; this
module merges their registries and exposes the same ``fig_f16N`` names so prose
modules can simply import ``hpfig16 as F``.
"""
from hpfig16_a import FIGS as FIGS_A
from hpfig16_b import FIGS as FIGS_B

FIGS = {}
FIGS.update(FIGS_A)
FIGS.update(FIGS_B)

for _name, _fn in FIGS.items():
    globals()[_name] = _fn

__all__ = ["FIGS"] + sorted(FIGS)
