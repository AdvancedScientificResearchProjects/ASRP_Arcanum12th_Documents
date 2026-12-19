import datetime
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


class PatentApplicationsTest(unittest.TestCase):
    """metadata.yaml patents: applications only (never patents), each with a review state the owner keeps."""

    def test_applications_carry_review_state(self):
        apps = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))["patents"]["applications"]
        self.assertTrue(apps)
        for a in apps:
            self.assertTrue(a["application"].startswith("KZ "), a["name"])
            self.assertIn(a["review_status"], {"overdue", "checked"}, a["name"])
            checked = a["last_checked_at"]
            self.assertTrue(checked is None or isinstance(checked, datetime.date), a["name"])
            if a["review_status"] == "overdue":
                self.assertIsNone(checked, a["name"])
            else:
                self.assertIsNotNone(checked, a["name"])


class CitationTest(unittest.TestCase):
    def test_citation_has_version_and_release_date(self):
        c = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        self.assertRegex(str(c["version"]), r"^\d+\.\d+\.\d+$")
        self.assertIsInstance(c["date-released"], datetime.date)
        self.assertIn(f"## {c['version']} ({c['date-released']})", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
