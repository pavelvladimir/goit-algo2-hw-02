from io import StringIO
import unittest
from unittest.mock import patch

import goit_algo2_hw_02 as package

from goit_algo2_hw_02.cli import main as cli_main


class PackageExportTests(unittest.TestCase):
    def test_lazy_exports_load_known_attributes(self):
        package.__dict__.pop("optimize_printing", None)

        exported = package.optimize_printing

        self.assertTrue(callable(exported))
        self.assertIn("optimize_printing", package.__dict__)

    def test_all_declared_exports_are_available(self):
        for name in package.__all__:
            with self.subTest(name=name):
                self.assertTrue(hasattr(package, name))

    def test_unknown_attribute_raises_attribute_error(self):
        with self.assertRaises(AttributeError):
            getattr(package, "definitely_missing_export")

    def test_cli_prints_overview_sections(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            exit_code = cli_main()

        self.assertEqual(exit_code, 0)
        printed = output.getvalue()
        self.assertIn("GoIT Algorithms 2 homework 02", printed)
        self.assertIn("Task 1 demo", printed)
        self.assertIn("Task 2 demo", printed)


if __name__ == "__main__":
    unittest.main()
