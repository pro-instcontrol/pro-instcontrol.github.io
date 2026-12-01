# -*- coding: utf-8 -*-
"""Merged vector figures for ABOK Topic 13 (Advanced Process Control).

The eleven figures are supplied by abokfig13a (13-1..13-5) and
abokfig13b (13-6..13-11); this shell exposes the campaign-standard API.
"""
import abokfig13a as _a
import abokfig13b as _b

FIGS = {}
FIGS.update(_a.FIGS)
FIGS.update(_b.FIGS)


for _n in range(1, 12):
    globals()["fig_f13%02d" % _n] = FIGS["fig_f13%02d" % _n]
