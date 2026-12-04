import io
import unittest
from evidence_report import summarize, MAX_LINE

class EvidenceTests(unittest.TestCase):
    def test_counts(self):
        report = summarize(io.BytesIO(b'{"status":200}\n{"status":503}\n{"status":200}\n'))
        self.assertEqual(report["http_status_counts"], {200: 2, 503: 1})
        self.assertEqual(report["server_error_count"], 1)
        self.assertEqual(report["valid_records"], 3)

    def test_invalid(self):
        report = summarize(io.BytesIO(b'null\n{"status":true}\n{"status":999}\nnot-json\n'))
        self.assertEqual(report["invalid_records"], 4)

    def test_oversize_recovers(self):
        report = summarize(io.BytesIO(b"x" * (MAX_LINE + 10) + b'\n{"status":204}\n'))
        self.assertEqual(report["invalid_records"], 1)
        self.assertEqual(report["valid_records"], 1)

    def test_empty(self):
        self.assertEqual(summarize(io.BytesIO(b""))["valid_records"], 0)

    def test_no_private_fields_in_report(self):
        report = summarize(io.BytesIO(b'{"status":200,"token":"private"}\n'))
        self.assertNotIn("private", str(report))
