from dataclasses import is_dataclass
from io import StringIO
import math
import unittest
from unittest.mock import patch

from goit_algo2_hw_02.task_01 import (
    PrintJob,
    PrinterConstraints,
    main,
    optimize_printing,
    parse_args,
)


CONSTRAINTS = {"max_volume": 300, "max_items": 2}


class Task01Tests(unittest.TestCase):
    def test_required_structures_are_dataclasses(self):
        self.assertTrue(is_dataclass(PrintJob))
        self.assertTrue(is_dataclass(PrinterConstraints))

    def test_same_priority_assignment_scenario(self):
        jobs = [
            {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
            {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
            {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
        ]

        result = optimize_printing(jobs, CONSTRAINTS)

        self.assertEqual(result, {"print_order": ["M1", "M2", "M3"], "total_time": 270})

    def test_mixed_priority_assignment_scenario(self):
        jobs = [
            {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
            {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
            {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
        ]

        result = optimize_printing(jobs, CONSTRAINTS)

        self.assertEqual(result, {"print_order": ["M2", "M1", "M3"], "total_time": 270})

    def test_combined_volume_assignment_scenario(self):
        jobs = [
            {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
            {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
            {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
        ]

        result = optimize_printing(jobs, CONSTRAINTS)

        self.assertEqual(result, {"print_order": ["M1", "M2", "M3"], "total_time": 450})

    def test_batch_time_is_slowest_model_and_item_limit_is_respected(self):
        jobs = [
            PrintJob("A", 10, 1, 30),
            PrintJob("B", 10, 1, 90),
            PrintJob("C", 10, 1, 15),
        ]

        result = optimize_printing(jobs, PrinterConstraints(100, 2))

        self.assertEqual(result["total_time"], 105)

    def test_stable_sort_preserves_order_within_each_priority(self):
        jobs = [
            {"id": "A", "volume": 10, "priority": 2, "print_time": 10},
            {"id": "B", "volume": 10, "priority": 1, "print_time": 10},
            {"id": "C", "volume": 10, "priority": 2, "print_time": 10},
            {"id": "D", "volume": 10, "priority": 1, "print_time": 10},
        ]

        result = optimize_printing(jobs, {"max_volume": 100, "max_items": 4})

        self.assertEqual(result["print_order"], ["B", "D", "A", "C"])

    def test_empty_queue_has_zero_time(self):
        self.assertEqual(
            optimize_printing([], CONSTRAINTS),
            {"print_order": [], "total_time": 0},
        )

    def test_float_rounding_does_not_split_exact_decimal_capacity(self):
        jobs = [
            {"id": "A", "volume": 0.1, "priority": 1, "print_time": 10},
            {"id": "B", "volume": 0.2, "priority": 1, "print_time": 20},
        ]

        result = optimize_printing(jobs, {"max_volume": 0.3, "max_items": 2})

        self.assertEqual(result["total_time"], 20)

    def test_rejects_duplicate_ids_and_oversized_job(self):
        duplicate_jobs = [
            {"id": "M1", "volume": 10, "priority": 1, "print_time": 10},
            {"id": "M1", "volume": 20, "priority": 2, "print_time": 20},
        ]
        oversized_job = [
            {"id": "M2", "volume": 301, "priority": 1, "print_time": 10}
        ]

        with self.assertRaisesRegex(ValueError, "unique"):
            optimize_printing(duplicate_jobs, CONSTRAINTS)
        with self.assertRaisesRegex(ValueError, "max_volume"):
            optimize_printing(oversized_job, CONSTRAINTS)

    def test_rejects_missing_job_or_constraint_fields(self):
        incomplete_job = [{"id": "M1", "volume": 10, "priority": 1}]

        with self.assertRaisesRegex(ValueError, "print_time"):
            optimize_printing(incomplete_job, CONSTRAINTS)
        with self.assertRaisesRegex(ValueError, "max_items"):
            optimize_printing([], {"max_volume": 300})

    def test_rejects_wrong_container_types(self):
        for jobs in ("jobs", [42]):
            with self.subTest(jobs=jobs):
                with self.assertRaises(TypeError):
                    optimize_printing(jobs, CONSTRAINTS)  # type: ignore[arg-type]

        with self.assertRaisesRegex(TypeError, "constraints"):
            optimize_printing([], 300)  # type: ignore[arg-type]

    def test_print_job_validation(self):
        invalid_values = [
            ({"id": "", "volume": 1, "priority": 1, "print_time": 1}, ValueError),
            ({"id": 7, "volume": 1, "priority": 1, "print_time": 1}, ValueError),
            ({"id": "A", "volume": True, "priority": 1, "print_time": 1}, TypeError),
            (
                {
                    "id": "A",
                    "volume": math.inf,
                    "priority": 1,
                    "print_time": 1,
                },
                ValueError,
            ),
            ({"id": "A", "volume": 1, "priority": 4, "print_time": 1}, ValueError),
            ({"id": "A", "volume": 1, "priority": 1.0, "print_time": 1}, TypeError),
            ({"id": "A", "volume": 1, "priority": 1, "print_time": 0}, ValueError),
        ]

        for job, error in invalid_values:
            with self.subTest(job=job):
                with self.assertRaises(error):
                    optimize_printing([job], CONSTRAINTS)

    def test_printer_constraint_validation(self):
        invalid_constraints = [
            ({"max_volume": 0, "max_items": 1}, ValueError),
            ({"max_volume": "300", "max_items": 1}, TypeError),
            ({"max_volume": 300, "max_items": 0}, ValueError),
            ({"max_volume": 300, "max_items": True}, TypeError),
        ]

        for constraints, error in invalid_constraints:
            with self.subTest(constraints=constraints):
                with self.assertRaises(error):
                    optimize_printing([], constraints)

    def test_parse_args_has_assignment_defaults(self):
        args = parse_args([])

        self.assertEqual(args.max_volume, 300)
        self.assertEqual(args.max_items, 2)
        self.assertIsNone(args.jobs_json)

    def test_main_accepts_custom_json(self):
        jobs_json = (
            '[{"id":"A","volume":10,"priority":1,"print_time":15},'
            '{"id":"B","volume":10,"priority":1,"print_time":25}]'
        )

        with patch("sys.stdout", new_callable=StringIO) as output:
            exit_code = main(
                ["--jobs-json", jobs_json, "--max-volume", "20", "--max-items", "2"]
            )

        self.assertEqual(exit_code, 0)
        self.assertIn("Print order: ['A', 'B']", output.getvalue())
        self.assertIn("Total time: 25 minutes", output.getvalue())


if __name__ == "__main__":
    unittest.main()
