"""Task 2: solve the rod-cutting problem with dynamic programming."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from functools import lru_cache
from typing import TypedDict


DEFAULT_ROD_LENGTH = 5
DEFAULT_PRICES: tuple[int, ...] = (2, 5, 7, 8, 10)


class RodCuttingResult(TypedDict):
    """Shape returned by both rod-cutting implementations."""

    max_profit: int
    cuts: list[int]
    number_of_cuts: int


def _validate_inputs(length: int, prices: Sequence[int]) -> tuple[int, ...]:
    """Validate assignment constraints and return immutable prices."""

    if isinstance(length, bool) or not isinstance(length, int):
        raise TypeError("length must be an integer")
    if length <= 0:
        raise ValueError("length must be greater than zero")
    if isinstance(prices, (str, bytes)) or not isinstance(prices, Sequence):
        raise TypeError("prices must be a sequence")
    if not prices:
        raise ValueError("prices must not be empty")
    if len(prices) != length:
        raise ValueError("the number of prices must equal the rod length")

    normalized: list[int] = []
    for price in prices:
        if isinstance(price, bool) or not isinstance(price, int):
            raise TypeError("every price must be an integer")
        if price <= 0:
            raise ValueError("every price must be greater than zero")
        normalized.append(price)
    return tuple(normalized)


def _result(max_profit: int, cuts: Sequence[int]) -> RodCuttingResult:
    """Build the required result dictionary."""

    normalized_cuts = list(cuts)
    return {
        "max_profit": max_profit,
        "cuts": normalized_cuts,
        "number_of_cuts": len(normalized_cuts) - 1,
    }


def rod_cutting_memo(length: int, prices: Sequence[int]) -> RodCuttingResult:
    """Find a maximum-profit rod decomposition using top-down memoization.

    Each rod length from ``0`` through ``length`` is solved at most once. For
    equal-profit decompositions, the first one encountered while trying the
    first piece from shortest to longest is retained. This produces the
    assignment's deterministic ``[1, 2, 2]`` decomposition for its base case.

    Time complexity is ``O(n²)`` and memoization plus recursion uses ``O(n)``
    space.

    Args:
        length: Positive rod length.
        prices: Price at index ``i`` for a piece of length ``i + 1``.

    Returns:
        Maximum profit, chosen piece lengths, and physical cut count.
    """

    validated_prices = _validate_inputs(length, prices)

    @lru_cache(maxsize=None)
    def solve(remaining: int) -> tuple[int, tuple[int, ...]]:
        if remaining == 0:
            return 0, ()

        best_profit = -1
        best_cuts: tuple[int, ...] = ()
        for first_piece in range(1, remaining + 1):
            suffix_profit, suffix_cuts = solve(remaining - first_piece)
            candidate_profit = validated_prices[first_piece - 1] + suffix_profit
            if candidate_profit > best_profit:
                best_profit = candidate_profit
                best_cuts = (first_piece, *suffix_cuts)
        return best_profit, best_cuts

    max_profit, cuts = solve(length)
    return _result(max_profit, cuts)


def rod_cutting_table(length: int, prices: Sequence[int]) -> RodCuttingResult:
    """Find a maximum-profit rod decomposition using bottom-up tabulation.

    This is the unbounded-knapsack view of rod cutting. Piece lengths are
    introduced from shortest to longest; each may be reused. Strict comparison
    keeps the earliest optimal state on ties and reproduces the assignment's
    deterministic ``[2, 2, 1]`` base-case decomposition.

    Time complexity is ``O(n²)`` and table storage is ``O(n)``.

    Args:
        length: Positive rod length.
        prices: Price at index ``i`` for a piece of length ``i + 1``.

    Returns:
        Maximum profit, chosen piece lengths, and physical cut count.
    """

    validated_prices = _validate_inputs(length, prices)
    best_profit = [0] * (length + 1)
    last_piece = [0] * (length + 1)

    for piece_length, price in enumerate(validated_prices, start=1):
        for current_length in range(piece_length, length + 1):
            candidate_profit = price + best_profit[current_length - piece_length]
            if candidate_profit > best_profit[current_length]:
                best_profit[current_length] = candidate_profit
                last_piece[current_length] = piece_length

    cuts: list[int] = []
    remaining = length
    while remaining > 0:
        piece_length = last_piece[remaining]
        cuts.append(piece_length)
        remaining -= piece_length

    return _result(best_profit[length], cuts)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments for the Task 2 demo."""

    parser = argparse.ArgumentParser(
        description="Solve rod cutting with memoization and tabulation."
    )
    parser.add_argument(
        "--length",
        type=int,
        default=DEFAULT_ROD_LENGTH,
        help="Rod length.",
    )
    parser.add_argument(
        "--prices",
        nargs="+",
        type=int,
        default=list(DEFAULT_PRICES),
        help="Prices for piece lengths 1 through length.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """Run both Task 2 approaches and print their results."""

    args = parse_args(argv)
    memo_result = rod_cutting_memo(args.length, args.prices)
    table_result = rod_cutting_table(args.length, args.prices)

    print("Task 2: Rod cutting")
    print(f"Rod length: {args.length}")
    print(f"Prices: {args.prices}")
    print(f"Memoization: {memo_result}")
    print(f"Tabulation: {table_result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
