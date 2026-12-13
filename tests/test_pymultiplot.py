"""Standalone tests for ``pymultiplot`` without ``xrdroot``."""

from __future__ import annotations

import sys

import numpy as np
from pyfit import Function, Graph
from pyhist import Histogram

import pymultiplot
from pymultiplot import color, palette, picture, plot
from pymultiplot.model import Labels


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


def test_the_numbers_text_writes_are_kept_for_a_canvas_with_a_format_of_its_own() -> None:
    flat = Histogram.new("h", np.arange(3.0), np.array([0.25, 1234567.0]))
    (labels,) = [one for one in picture(flat, option="TEXT").layers if isinstance(one, Labels)]
    assert (labels.texts, labels.values) == (("0.25", "1.23457e+06"), (0.25, 1234567.0))
    table = Histogram.new("t", (np.arange(3.0), np.arange(2.0)), np.array([[0.5], [0.0]]))
    (labels,) = [one for one in picture(table, option="TEXT").layers if isinstance(one, Labels)]
    assert (labels.texts, labels.values) == (("0.5",), (0.5,))  # an empty cell says nothing
