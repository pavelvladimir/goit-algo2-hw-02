"""Public package exports for the second GoIT Algorithms 2 homework."""

from __future__ import annotations

from importlib import import_module
from typing import Any


__all__ = [
    "DEFAULT_PRINT_JOBS",
    "DEFAULT_PRINTER_CONSTRAINTS",
    "PrintJob",
    "PrinterConstraints",
    "optimize_printing",
    "DEFAULT_ROD_LENGTH",
    "DEFAULT_PRICES",
    "rod_cutting_memo",
    "rod_cutting_table",
    "main",
]

_EXPORTS = {
    "DEFAULT_PRINT_JOBS": (
        "goit_algo2_hw_02.task_01",
        "DEFAULT_PRINT_JOBS",
    ),
    "DEFAULT_PRINTER_CONSTRAINTS": (
        "goit_algo2_hw_02.task_01",
        "DEFAULT_PRINTER_CONSTRAINTS",
    ),
    "PrintJob": ("goit_algo2_hw_02.task_01", "PrintJob"),
    "PrinterConstraints": (
        "goit_algo2_hw_02.task_01",
        "PrinterConstraints",
    ),
    "optimize_printing": ("goit_algo2_hw_02.task_01", "optimize_printing"),
    "DEFAULT_ROD_LENGTH": (
        "goit_algo2_hw_02.task_02",
        "DEFAULT_ROD_LENGTH",
    ),
    "DEFAULT_PRICES": ("goit_algo2_hw_02.task_02", "DEFAULT_PRICES"),
    "rod_cutting_memo": ("goit_algo2_hw_02.task_02", "rod_cutting_memo"),
    "rod_cutting_table": ("goit_algo2_hw_02.task_02", "rod_cutting_table"),
    "main": ("goit_algo2_hw_02.cli", "main"),
}


def __getattr__(name: str) -> Any:
    """Load public exports lazily so importing the package stays lightweight."""

    if name not in _EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, attribute_name = _EXPORTS[name]
    module = import_module(module_name)
    value = getattr(module, attribute_name)
    globals()[name] = value
    return value
