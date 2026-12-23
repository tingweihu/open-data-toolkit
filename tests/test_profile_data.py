import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from profile_data import profile


class DataProfileTests(unittest.TestCase):
    def test_csv(self):
        report = profile(ROOT / "fixtures" / "campaign_sample.csv")
        self.assertEqual(report["rows"], 3)
        by_name = {f["field"]: f["counts"] for f in report["fields"]}
        self.assertEqual(by_name["clicks"]["missing"], 1)
        self.assertEqual(by_name["impressions"]["text"], 3)

    def test_json(self):
        report = profile(ROOT / "fixtures" / "research_sample.json")
        by_name = {f["field"]: f["counts"] for f in report["fields"]}
        self.assertEqual(by_name["sample_score"]["number"], 2)
        self.assertEqual(by_name["sample_score"]["missing"], 1)
        self.assertEqual(by_name["complete"]["boolean"], 3)

    def test_inconsistent_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "data.csv"
            p.write_text("a,b\n1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "expected 2"):
                profile(p)

    def test_json_duplicate_and_non_array(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "data.json"
            p.write_text('[{"a":1,"a":2}]', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                profile(p)
            p.write_text('{"a":1}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "array of objects"):
                profile(p)


if __name__ == "__main__":
    unittest.main()
