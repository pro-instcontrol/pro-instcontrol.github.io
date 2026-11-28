# -*- coding: utf-8 -*-
"""Aggregated vector figures for McMillan Chapter 20.

Four supplier modules (1-2, 3-10, 11-16 and 17-21) register their evaluated
5-tuples in ``mcmillanfig20_common.make_registry()``. This module merges them
and exposes the conventional ``fig_f20NN()`` callables to prose writers.
"""
import importlib

FIGS = {}

for _mod in ("mcmillanfig20_a", "mcmillanfig20_b", "mcmillanfig20_c", "mcmillanfig20_d"):
    try:
        _supplier = importlib.import_module(_mod)
    except ImportError as exc:
        print("mcmillanfig20: %s not available yet (%s)" % (_mod, exc))
        continue
    FIGS.update(_supplier.FIGS)

for _name, _tuple in FIGS.items():
    globals()[_name] = (lambda _t=_tuple: _t)
