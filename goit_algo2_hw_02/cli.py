"""Small CLI that demonstrates both homework solutions."""

from __future__ import annotations

from .task_01 import (
    DEFAULT_PRINT_JOBS,
    DEFAULT_PRINTER_CONSTRAINTS,
    optimize_printing,
)
from .task_02 import (
    DEFAULT_PRICES,
    DEFAULT_ROD_LENGTH,
    rod_cutting_memo,
    rod_cutting_table,
)


def main() -> int:
    """Print a concise overview and deterministic demos for both tasks."""

    printing_result = optimize_printing(
        DEFAULT_PRINT_JOBS,
        DEFAULT_PRINTER_CONSTRAINTS,
    )
    memo_result = rod_cutting_memo(DEFAULT_ROD_LENGTH, DEFAULT_PRICES)
    table_result = rod_cutting_table(DEFAULT_ROD_LENGTH, DEFAULT_PRICES)

    print("GoIT Algorithms 2 homework 02")
    print("Run: uv --cache-dir .uv-cache run python main.py")
    print("Tasks:")
    print("  - uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_01")
    print("  - uv --cache-dir .uv-cache run python -m goit_algo2_hw_02.task_02")

    print()
    print("Task 1 demo")
    print(f"Print order: {printing_result['print_order']}")
    print(f"Total time: {printing_result['total_time']} minutes")

    print()
    print("Task 2 demo")
    print(f"Memoization: {memo_result}")
    print(f"Tabulation: {table_result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
