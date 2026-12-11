"""Exception hierarchy and host-override seam for ``pymultiplot``."""

from __future__ import annotations

from pyfit.errors import FormulaError as _PyfitFormulaError
from pyformula.errors import FormulaError as _BaseFormulaError

__all__ = [
    "PlotError",
    "FormatError",
    "UnsupportedFeatureError",
    "use_error_types",
    "format_error",
    "unsupported_error",
    "plot_error_types",
]


class PlotError(Exception):
    """Base error for ``pymultiplot`` multi-backend plotting."""


class FormatError(PlotError, ValueError):
    """Raised when an input object's structure is malformed for plotting."""


class UnsupportedFeatureError(PlotError, NotImplementedError):
    """Raised when a draw option, backend or object kind is not supported."""


_FORMAT_ERROR: type[Exception] = FormatError
_UNSUPPORTED_ERROR: type[Exception] = UnsupportedFeatureError
_FORMULA_ERROR: type[Exception] = _PyfitFormulaError


def use_error_types(
    format_error_type: type[Exception] | None = None,
    unsupported_error_type: type[Exception] | None = None,
    formula_error_type: type[Exception] | None = None,
) -> None:
    """Install host exception types raised and caught by ``pymultiplot``."""
    global _FORMAT_ERROR, _UNSUPPORTED_ERROR, _FORMULA_ERROR
    if format_error_type is not None:
        _FORMAT_ERROR = format_error_type
    if unsupported_error_type is not None:
        _UNSUPPORTED_ERROR = unsupported_error_type
    if formula_error_type is not None:
        _FORMULA_ERROR = formula_error_type


def format_error(message: str) -> Exception:
    """Construct the active format-error exception."""
    return _FORMAT_ERROR(message)


def unsupported_error(message: str) -> Exception:
    """Construct the active unsupported-feature exception."""
    return _UNSUPPORTED_ERROR(message)


def plot_error_types() -> tuple[type[Exception], ...]:
    """Tuple of recoverable formula/format/unsupported errors caught during drawing."""
    return (
        _BaseFormulaError,
        _PyfitFormulaError,
        _FORMULA_ERROR,
        FormatError,
        _FORMAT_ERROR,
        UnsupportedFeatureError,
        _UNSUPPORTED_ERROR,
    )
