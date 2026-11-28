# -*- coding: utf-8 -*-
"""Aggregated vector figures for McMillan Chapter 18.

Three supplier modules (1-6, 7-13, 14-17) register their evaluated 5-tuples
in ``mcmillanfig18_common.make_registry()``. This module merges them and
exposes the conventional ``fig_f18NN()`` callables to prose writers.
"""
import importlib

FIGS = {}

for _mod in ("mcmillanfig18_a", "mcmillanfig18_b", "mcmillanfig18_c"):
    try:
        _supplier = importlib.import_module(_mod)
    except ImportError as exc:
        print("mcmillanfig18: %s not available yet (%s)" % (_mod, exc))
        continue
    FIGS.update(_supplier.FIGS)

for _name, _tuple in FIGS.items():
    globals()[_name] = (lambda _t=_tuple: _t)
