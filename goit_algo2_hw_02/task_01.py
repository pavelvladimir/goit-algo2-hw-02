"""Task 1: optimize a 3D-printer queue with a greedy strategy."""

from __future__ import annotations

import argparse
import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from numbers import Real
from typing import Any


DEFAULT_PRINT_JOBS: tuple[dict[str, str | int | float], ...] = (
    {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
    {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
    {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
)
DEFAULT_PRINTER_CONSTRAINTS: dict[str, int | float] = {
    "max_volume": 300,
    "max_items": 2,
}


def _require_positive_number(value: Any, name: str) -> float:
    """Validate and normalize a finite number greater than zero."""

    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a number")

    normalized = float(value)
    if not math.isfinite(normalized) or normalized <= 0:
        raise ValueError(f"{name} must be finite and greater than zero")
    return normalized


def _require_positive_integer(value: Any, name: str) -> int:
    """Validate an integer greater than zero."""

    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


@dataclass(frozen=True, slots=True)
class PrintJob:
    """One model waiting in the 3D-printer queue."""

    id: str
    volume: float
    priority: int
    print_time: int

    def __post_init__(self) -> None:
        """Reject malformed jobs before the scheduler uses them."""

        if not isinstance(self.id, str) or not self.id.strip():
            raise ValueError("job id must be a non-empty string")

        object.__setattr__(
            self, "volume", _require_positive_number(self.volume, "job volume")
        )
        priority = _require_positive_integer(self.priority, "job priority")
        if priority not in {1, 2, 3}:
            raise ValueError("job priority must be 1, 2, or 3")
        object.__setattr__(self, "priority", priority)
        object.__setattr__(
            self,
            "print_time",
            _require_positive_integer(self.print_time, "job print_time"),
        )


@dataclass(frozen=True, slots=True)
class PrinterConstraints:
    """Technical limits of one simultaneous print batch."""

    max_volume: float
    max_items: int

    def __post_init__(self) -> None:
        """Reject limits that cannot describe a usable printer."""

        object.__setattr__(
            self,
            "max_volume",
            _require_positive_number(self.max_volume, "max_volume"),
        )
        object.__setattr__(
            self,
            "max_items",
            _require_positive_integer(self.max_items, "max_items"),
        )


def _job_from_mapping(data: Mapping[str, Any]) -> PrintJob:
    """Build a validated :class:`PrintJob` from assignment-style input."""

    required = {"id", "volume", "priority", "print_time"}
    missing = required.difference(data)
    if missing:
        raise ValueError(f"print job is missing fields: {', '.join(sorted(missing))}")

    return PrintJob(
        id=data["id"],
        volume=data["volume"],
        priority=data["priority"],
        print_time=data["print_time"],
    )


def _constraints_from_mapping(data: Mapping[str, Any]) -> PrinterConstraints:
    """Build validated printer limits from assignment-style input."""

    required = {"max_volume", "max_items"}
    missing = required.difference(data)
    if missing:
        raise ValueError(
            f"printer constraints are missing fields: {', '.join(sorted(missing))}"
        )
    return PrinterConstraints(
        max_volume=data["max_volume"],
        max_items=data["max_items"],
    )


def optimize_printing(
    print_jobs: Sequence[Mapping[str, Any] | PrintJob],
    constraints: Mapping[str, Any] | PrinterConstraints,
) -> dict[str, list[str] | int]:
    """Return a priority-respecting greedy schedule and its total print time.

    Jobs are stably sorted by priority, where ``1`` is the highest priority.
    The sorted stream is packed into consecutive batches until adding the next
    model would exceed either the volume or item limit. A batch takes as long
    as its slowest model because all of its models print simultaneously.

    The input collections are not modified. The algorithm runs in
    ``O(n log n)`` time due to sorting and uses ``O(n)`` auxiliary space.

    Args:
        print_jobs: Assignment dictionaries or validated :class:`PrintJob`
            instances.
        constraints: Assignment dictionary or :class:`PrinterConstraints`.

    Returns:
        A dictionary with ``print_order`` and ``total_time`` in minutes.

    Raises:
        TypeError: If a job, constraint, or one of its values has a wrong type.
        ValueError: If input values are invalid, IDs repeat, or one model cannot
            fit into an empty printer batch.
    """

    if isinstance(print_jobs, (str, bytes)) or not isinstance(print_jobs, Sequence):
        raise TypeError("print_jobs must be a sequence")

    jobs: list[PrintJob] = []
    for raw_job in print_jobs:
        if isinstance(raw_job, PrintJob):
            job = raw_job
        elif isinstance(raw_job, Mapping):
            job = _job_from_mapping(raw_job)
        else:
            raise TypeError("each print job must be a mapping or PrintJob")
        jobs.append(job)

    if isinstance(constraints, PrinterConstraints):
        printer = constraints
    elif isinstance(constraints, Mapping):
        printer = _constraints_from_mapping(constraints)
    else:
        raise TypeError("constraints must be a mapping or PrinterConstraints")

    job_ids = [job.id for job in jobs]
    if len(set(job_ids)) != len(job_ids):
        raise ValueError("print job IDs must be unique")

    oversized = [job.id for job in jobs if job.volume > printer.max_volume]
    if oversized:
        raise ValueError(
            "jobs exceed the printer's max_volume: " + ", ".join(oversized)
        )

    ordered_jobs = sorted(jobs, key=lambda job: job.priority)
    total_time = 0
    batch: list[PrintJob] = []
    batch_volume = 0.0

    for job in ordered_jobs:
        candidate_volume = math.fsum((batch_volume, job.volume))
        fits_volume = candidate_volume <= printer.max_volume or math.isclose(
            candidate_volume,
            printer.max_volume,
            rel_tol=1e-12,
            abs_tol=1e-12,
        )
        fits_items = len(batch) < printer.max_items

        if batch and (not fits_volume or not fits_items):
            total_time += max(item.print_time for item in batch)
            batch = []
            batch_volume = 0.0
            candidate_volume = job.volume

        batch.append(job)
        batch_volume = candidate_volume

    if batch:
        total_time += max(item.print_time for item in batch)

    return {
        "print_order": [job.id for job in ordered_jobs],
        "total_time": total_time,
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments for the Task 1 demo."""

    parser = argparse.ArgumentParser(
        description="Optimize a priority-aware 3D-printer queue."
    )
    parser.add_argument(
        "--jobs-json",
        help="JSON list of print-job objects; defaults to the assignment demo.",
    )
    parser.add_argument(
        "--max-volume",
        type=float,
        default=DEFAULT_PRINTER_CONSTRAINTS["max_volume"],
        help="Maximum total model volume in one batch.",
    )
    parser.add_argument(
        "--max-items",
        type=int,
        default=DEFAULT_PRINTER_CONSTRAINTS["max_items"],
        help="Maximum number of models in one batch.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the Task 1 command-line demo."""

    args = parse_args(argv)
    jobs = json.loads(args.jobs_json) if args.jobs_json else list(DEFAULT_PRINT_JOBS)
    result = optimize_printing(
        jobs,
        {"max_volume": args.max_volume, "max_items": args.max_items},
    )

    print("Task 1: 3D-printer queue optimization")
    print(f"Print order: {result['print_order']}")
    print(f"Total time: {result['total_time']} minutes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
