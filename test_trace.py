"""Structural tests for edition 0.1.0. Mutations affect temporary copies only."""
import contextlib
import csv
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import trace_observation as reader
import validate


class Links(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.urls = []
        self.tags = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        if tag == "a":
            self.urls.append(dict(attrs)["href"])


class TraceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name) / "data"
        shutil.copytree(validate.DATA, self.folder)
        use_copy = patch.object(validate, "DATA", self.folder)
        use_copy.start()
        self.addCleanup(use_copy.stop)

    def alter(self, name, index, **fields):
        rows = validate.load_table(name)
        rows[index].update(fields)
        with (self.folder / (name + ".csv")).open("w", encoding="utf-8", newline="") as f:
            output = csv.DictWriter(f, fieldnames=validate.COLUMNS[name].split())
            output.writeheader()
            output.writerows(rows)

    def test_all_records_round_trip_and_all_links_come_from_register(self):
        obs, sources, evidence = validate.validate()
        records = []
        for key, row in obs.items():
            with self.subTest(key=key):
                result = reader.trace(key)
                record, = result["records"]
                self.assertEqual(record["observation"], row)
                self.assertIn("pending", result["scope"])
                links = Links(reader.html_report(result))
                self.assertNotIn("script", links.tags)
                self.assertEqual(links.urls, [r["source"]["url"] for r in record["clauses"]])
                for clause in record["clauses"]:
                    n = clause["evidence_record"]
                    anchor = evidence[n - 2]
                    self.assertEqual(anchor["observation_id"], key)
                    self.assertEqual(anchor["pinpoint"], clause["pinpoint"])
                    self.assertEqual(anchor["role"], clause["role"])
                    self.assertEqual(sources[anchor["source_id"]], clause["source"])
                    records.append(n)
        self.assertCountEqual(records, range(2, 23))

    def test_both_guide_editions_and_renumbering_remain_visible(self):
        r = reader.trace("sg-stakeholders-2025", True)
        earlier, later = r["records"]
        self.assertEqual(r["comparison"]["recorded_change"], "renumbered_same_reading")
        self.assertEqual(r["comparison"]["changed_coding_fields"], [])
        self.assertIn("3.6", earlier["clauses"][0]["pinpoint"])
        self.assertEqual([x["source"]["source_id"] for x in later["clauses"]],
                         ["sg-guide-2025-jan", "sg-guide-2025-aug"])
        self.assertTrue(all("3.5" in x["pinpoint"] for x in later["clauses"]))

    def test_thai_successor_is_only_applicability_evidence(self):
        rows = reader.trace("th-stakeholders-2025", True)["records"][1]["clauses"]
        self.assertEqual([x["role"] for x in rows], ["instruction", "qualification", "applicability", "applicability"])
        self.assertEqual(rows[2]["source"]["source_id"], "th-successor")
        self.assertEqual(rows[0]["source"]["language"], "th")

    def test_non_panel_years_and_unavailable_predecessor_fail(self):
        for key in ["sg-targets-2024", "th-stakeholders-2026", "sg-targets-2023", "th-targets-2027"]:
            with self.assertRaises(ValueError):
                reader.trace(key, True)

    def test_unresolved_foreign_key(self):
        self.alter("evidence", 0, source_id="missing")
        with self.assertRaisesRegex(ValueError, "Unresolved evidence"):
            reader.trace("sg-targets-2023")

    def test_cross_jurisdiction_substitution(self):
        self.alter("evidence", 0, source_id="th-form-2023")
        with self.assertRaisesRegex(ValueError, "jurisdiction mismatch"):
            reader.trace("sg-targets-2023")

    def test_right_country_wrong_edition(self):
        self.alter("evidence", 0, source_id="sg-rule-2025")
        with self.assertRaisesRegex(ValueError, "exact pinpoint"):
            reader.trace("sg-targets-2023")

    def test_changed_pinpoint_fails_before_any_output(self):
        self.alter("evidence", 3, pinpoint="Paragraph 3.5")
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(reader.main(["sg-stakeholders-2025", "--compare", "--format", "json"]), 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("exact pinpoint", err.getvalue())

    def test_changed_instrument_and_changed_role_are_rejected(self):
        self.alter("sources", 0, document_type="practice_note")
        with self.assertRaisesRegex(ValueError, "Data differ"):
            reader.trace("sg-targets-2023")
        self.alter("evidence", 1, role="instruction")
        with self.assertRaisesRegex(ValueError, "source, role"):
            reader.trace("sg-targets-2023")

    def test_no_automatic_human_review(self):
        self.alter("observations", 0, human_review="approved")
        with self.assertRaisesRegex(ValueError, "review declaration"):
            reader.trace("sg-targets-2023")

    def test_json_text_and_html_are_deterministic(self):
        for key in sorted(k for k in reader.PANEL if k.endswith("2025")):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(reader.main([key, "--compare", "--format", "json"]), 0)
            loaded = json.loads(out.getvalue())
            again = reader.trace(key, True)
            self.assertEqual(reader.html_report(loaded), reader.html_report(again))
            self.assertEqual(list(reader.lines(loaded)), list(reader.lines(again)))


if __name__ == "__main__":
    unittest.main()
