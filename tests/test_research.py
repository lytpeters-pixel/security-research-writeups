import json
from pathlib import Path
import re
import unittest

from research_checks.__main__ import summarize

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence"


class ResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary = summarize(EVIDENCE)

    def test_header_status_counts(self):
        self.assertEqual(self.summary["headers"]["baseline"], {"missing": 5, "not_applicable": 1})
        self.assertEqual(self.summary["headers"]["hardened"], {"review": 2, "pass": 3, "not_applicable": 1})

    def test_tls_record_is_one_verified_observation(self):
        record = self.summary["tls"]
        self.assertEqual(record["evidence_source"], "verified_loopback_handshake")
        self.assertTrue(record["verified"])
        self.assertEqual(record["protocol"], "TLSv1.2")
        self.assertEqual(record["identity"], "localhost")

    def test_api_denials_match_on_recorded_fields(self):
        self.assertEqual(self.summary["api"], {
            "absent_record_status": 404, "denied_record_status": 404,
            "captured_bodies_equal": True, "captured_headers_equal": True,
        })

    def test_summary_reproduces_published_output(self):
        self.assertEqual(self.summary, json.loads((EVIDENCE / "summary.json").read_text()))

    def test_writeups_have_valid_local_evidence_links(self):
        notes = sorted((ROOT / "writeups").glob("*.md"))
        self.assertEqual(len(notes), 4)
        for path in notes:
            links = re.findall(r"\]\((\.\./evidence/[^)]+)\)", path.read_text())
            self.assertTrue(links)
            self.assertTrue(all((path.parent / link).is_file() for link in links))


    def test_fixed_window_article_matches_captured_evidence(self):
        cases = {case["case"]: case["observed"] for case in
                 json.loads((EVIDENCE / "api-control-results.json").read_text())}
        self.assertEqual(cases["principal_budget"]["status"], 429)
        self.assertEqual(cases["principal_budget"]["headers"]["retry-after"], "30")
        self.assertEqual(cases["separate_principal_and_ownership"]["status"], 404)
        self.assertEqual(cases["window_boundary"]["status"], 200)
