# -*- coding: utf-8 -*-
"""Aggregated vector figures for McMillan Chapter 19.

Two supplier modules (1-4 and 5-8) register their evaluated 5-tuples in
``mcmillanfig19_common.make_registry()``. This module merges them and
exposes the conventional ``fig_f19NN()`` callables to prose writers.
"""
import importlib

FIGS = {}

for _mod in ("mcmillanfig19_a", "mcmillanfig19_b"):
    try:
        _supplier = importlib.import_module(_mod)
    except ImportError as exc:
        print("mcmillanfig19: %s not available yet (%s)" % (_mod, exc))
        continue
    FIGS.update(_supplier.FIGS)

for _name, _tuple in FIGS.items():
    globals()[_name] = (lambda _t=_tuple: _t)
