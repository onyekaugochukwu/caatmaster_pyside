"""Display formatting for data grids: numbers with thousands separators,
right-aligned, negatives in the danger colour; empty cells shown faintly;
and the per-column profile drawn in FilterableHeaderView."""
from datetime import date, datetime
from typing import List, Optional, Tuple

import polars as pl
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

from gui.theme import Colors

_RIGHT = int(Qt.AlignRight | Qt.AlignVCenter)
_LEFT = int(Qt.AlignLeft | Qt.AlignVCenter)


def format_cell(value, numeric: bool) -> Tuple[str, int, Optional[QColor]]:
    """Return (text, alignment, foreground or None) for one cell."""
    if value is None:
        return ("", _LEFT, None)
    if isinstance(value, bool):
        return ("TRUE" if value else "FALSE", _LEFT, None)
    if numeric and isinstance(value, (int, float)):
        if isinstance(value, float):
            if value != value:  # NaN
                return ("NaN", _RIGHT, QColor(Colors.TEXT_TERTIARY))
            text = f"{value:,.2f}" if abs(value) < 1e15 else f"{value:.6g}"
        else:
            text = f"{value:,}"
        color = QColor(Colors.DANGER) if value < 0 else None
        return (text, _RIGHT, color)
    if isinstance(value, datetime):
        return (value.strftime("%Y-%m-%d %H:%M") if (value.hour or value.minute) else value.strftime("%Y-%m-%d"), _LEFT, None)
    if isinstance(value, date):
        return (value.isoformat(), _LEFT, None)
    return (str(value), _LEFT, None)


def _kind(dtype) -> Tuple[str, str]:
    if dtype == pl.Boolean:
        return ("T/F", "bool")
    if dtype.is_integer():
        return ("123", "num")
    if dtype.is_numeric():
        return ("1.2", "num")
    if dtype in (pl.Date, pl.Datetime) or isinstance(dtype, pl.Datetime):
        return ("Date", "date")
    return ("Abc", "text")


def column_profiles(df: pl.DataFrame, max_rows: int = 200_000) -> List[dict]:
    """Type badge, valid share and a short note per column, computed over the
    whole frame (or the first ``max_rows`` rows of a very large one)."""
    sample = df if df.height <= max_rows else df.head(max_rows)
    n = max(sample.height, 1)
    out = []
    for name, dtype in sample.schema.items():
        col = sample[name]
        nulls = col.null_count()
        if dtype == pl.Utf8:
            nulls += int((col.str.strip_chars() == "").sum() or 0)
        badge, kind = _kind(dtype)
        if nulls:
            note = f"{nulls:,} empty"
        else:
            try:
                distinct = col.n_unique()
                note = f"{distinct:,} distinct" if distinct < n else "all unique"
            except Exception:
                note = ""
        if sample.height < df.height:
            note += " (sample)"
        out.append({"type": badge, "kind": kind, "valid": 1 - nulls / n, "empty": nulls / n, "note": note})
    return out
