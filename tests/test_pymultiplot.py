"""Standalone tests for ``pymultiplot`` without ``xrdroot``."""

from __future__ import annotations

import sys

import numpy as np
from pyfit import Function, Graph
from pyhist import Histogram

import pymultiplot
from pymultiplot import color, palette, picture, plot


def test_standalone_text_plot_and_picture_without_xrdroot(monkeypatch) -> None:
    monkeypatch.setitem(sys.modules, "xrdroot", None)
    edges = np.linspace(-3.0, 3.0, 21)
    centres = 0.5 * (edges[:-1] + edges[1:])
    counts = 50.0 * np.exp(-0.5 * centres**2)
    h = Histogram.new("h", edges, counts)

    pic = picture(h, option="HIST")
    assert len(pic.layers) >= 1
    rendered = plot(h, backend="text")
    assert isinstance(rendered, str) and len(rendered) > 10

    g = Graph.new("g", np.array([0.0, 1.0, 2.0]), np.array([1.0, 4.0, 9.0]))
    assert len(picture(g, option="AP").layers) >= 1

    f = Function("f", "gaus", range=(-3.0, 3.0), parameters=[1.0, 0.0, 1.0])
    assert len(picture(f).layers) >= 1

    assert color("kRed+1").startswith("#")
    assert len(palette("bird")) > 0
    assert pymultiplot.__all__
