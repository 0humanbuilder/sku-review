import tempfile
import unittest
from pathlib import Path
from sku_review import compare


class CatalogTest(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(compare(Path("before.csv"), Path("after.csv")), {
            "added": ["004"], "missing": ["002"], "duplicates_before": {},
            "duplicates_after": {"003": 2}, "blank_records_before": [],
            "blank_records_after": [6]})

    def test_custom_key(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "catalog.csv"
            file.write_text("Code\tName\n 001 \tA\n001\tB\n1\tC\n", encoding="utf-8-sig")
            self.assertEqual(compare(file, file, "Code")["duplicates_before"], {"001": 2})
            for text in ["SKU,SKU\na,b", "SKU,Title\na,b,c", "id,Title\na,b"]:
                file.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    compare(file, file)

    def test_single_column_with_blank_records(self):
        with tempfile.TemporaryDirectory() as directory:
            a, b = [Path(directory) / name for name in ("store.csv", "supplier.csv")]
            a.write_text('SKU\n001\n\n""\n002\n', encoding="utf-8")
            b.write_text('Part;Title\n001;Hat\n003;Coat\n', encoding="utf-8")
            report = compare(a, b, after_key="Part")
            self.assertEqual(report["blank_records_before"], [3, 4])
            self.assertEqual(report["missing"], ["002"])
            self.assertEqual(report["added"], ["003"])
