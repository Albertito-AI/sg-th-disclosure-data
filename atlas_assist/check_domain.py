import csv
import unittest
from pathlib import Path

from domain import EXAMPLE, PANEL, analyse

DATA = Path(__file__).resolve().parents[1] / "data"


class ReadingTests(unittest.TestCase):
    def test_renumbering_and_omitted_edition(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["differences"], ["change_class"])
        self.assertEqual(result["missing_source_ids"], ["sg-guide-2025-jan"])
        self.assertEqual(result["trace"][0]["line"], 14)

    def test_thai_successor_is_context(self):
        result = analyse(dict(EXAMPLE, observation_id="th-targets-2025",
                              source_ids=["th-successor", "sg-guide-2023"]))
        self.assertEqual(result["trace"][1]["role"], "applicability")
        self.assertIn("th-form-2023", result["missing_source_ids"])
        self.assertEqual(result["outside_observation"], ["sg-guide-2023"])

    def test_projection_matches_historical_tables(self):
        with (DATA / "observations.csv").open(encoding="utf8", newline="") as f:
            rows = list(csv.DictReader(f))
        with (DATA / "evidence.csv").open(encoding="utf8", newline="") as f:
            links = list(csv.DictReader(f))
        self.assertEqual(set(PANEL), {row["observation_id"] for row in rows})
        for row in rows:
            key = row["observation_id"]
            trace = [dict(line=i, source_id=r["source_id"], role=r["role"], pinpoint=r["pinpoint"])
                     for i, r in enumerate(links, 2) if r["observation_id"] == key]
            result = analyse(dict(row, source_ids=[r["source_id"] for r in trace]))
            self.assertEqual(result["trace"], trace)
            self.assertEqual(result["differences"], [])
            self.assertEqual(row["human_review"], "pending")
