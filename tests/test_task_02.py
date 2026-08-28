from io import StringIO
import unittest
from unittest.mock import patch

from goit_algo2_hw_02.task_02 import (
    main,
    parse_args,
    rod_cutting_memo,
    rod_cutting_table,
)


ALGORITHMS = (rod_cutting_memo, rod_cutting_table)


class Task02Tests(unittest.TestCase):
    def test_assignment_base_case(self):
        memo_result = rod_cutting_memo(5, [2, 5, 7, 8, 10])
        table_result = rod_cutting_table(5, [2, 5, 7, 8, 10])

        self.assertEqual(
            memo_result,
            {"max_profit": 12, "cuts": [1, 2, 2], "number_of_cuts": 2},
        )
        self.assertEqual(
            table_result,
            {"max_profit": 12, "cuts": [2, 2, 1], "number_of_cuts": 2},
        )

    def test_assignment_no_cut_case(self):
        expected = {"max_profit": 8, "cuts": [3], "number_of_cuts": 0}

        for algorithm in ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(3, [1, 3, 8]), expected)

    def test_assignment_unit_pieces_case(self):
        expected = {
            "max_profit": 12,
            "cuts": [1, 1, 1, 1],
            "number_of_cuts": 3,
        }

        for algorithm in ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                self.assertEqual(algorithm(4, [3, 5, 6, 7]), expected)

    def test_both_algorithms_find_same_profit_for_additional_cases(self):
        cases = [
            (1, [4]),
            (4, [1, 5, 8, 9]),
            (8, [1, 5, 8, 9, 10, 17, 17, 20]),
        ]

        for length, prices in cases:
            with self.subTest(length=length):
                memo = rod_cutting_memo(length, prices)
                table = rod_cutting_table(length, prices)
                self.assertEqual(memo["max_profit"], table["max_profit"])
                self.assertEqual(sum(memo["cuts"]), length)
                self.assertEqual(sum(table["cuts"]), length)
                self.assertEqual(memo["number_of_cuts"], len(memo["cuts"]) - 1)
                self.assertEqual(table["number_of_cuts"], len(table["cuts"]) - 1)

    def test_rejects_invalid_length(self):
        invalid_lengths = [
            (True, TypeError),
            (2.0, TypeError),
            (0, ValueError),
            (-1, ValueError),
        ]

        for algorithm in ALGORITHMS:
            for length, error in invalid_lengths:
                with self.subTest(algorithm=algorithm.__name__, length=length):
                    with self.assertRaises(error):
                        algorithm(length, [1])  # type: ignore[arg-type]

    def test_rejects_invalid_price_collection(self):
        cases = [
            ("prices", TypeError),
            (("1",), TypeError),
            ([], ValueError),
            ([1, 2], ValueError),
        ]

        for algorithm in ALGORITHMS:
            for prices, error in cases:
                with self.subTest(algorithm=algorithm.__name__, prices=prices):
                    with self.assertRaises(error):
                        algorithm(1, prices)  # type: ignore[arg-type]

    def test_rejects_invalid_price_values(self):
        cases = [([1, True], TypeError), ([1, 2.5], TypeError), ([1, 0], ValueError)]

        for algorithm in ALGORITHMS:
            for prices, error in cases:
                with self.subTest(algorithm=algorithm.__name__, prices=prices):
                    with self.assertRaises(error):
                        algorithm(2, prices)  # type: ignore[arg-type]

    def test_parse_args_supports_assignment_defaults(self):
        args = parse_args([])

        self.assertEqual(args.length, 5)
        self.assertEqual(args.prices, [2, 5, 7, 8, 10])

    def test_main_prints_both_approaches(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            exit_code = main(["--length", "3", "--prices", "1", "3", "8"])

        self.assertEqual(exit_code, 0)
        printed = output.getvalue()
        self.assertIn("'max_profit': 8", printed)
        self.assertIn("Memoization", printed)
        self.assertIn("Tabulation", printed)


if __name__ == "__main__":
    unittest.main()
