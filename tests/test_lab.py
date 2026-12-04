import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer
from lab_vulnerable_app import LabHandler

class LabTests(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), LabHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.thread.join, 3)
        self.addCleanup(self.server.shutdown)

    def request(self, method, path, body=None, headers=None):
        conn = HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            conn.request(method, path, body=body, headers=headers or {})
            response = conn.getresponse()
            return response.status, dict(response.getheaders()), response.read().decode()
        finally:
            conn.close()

    def test_health_is_explicitly_simulated(self):
        status, headers, body = self.request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["mode"], "simulation")
        self.assertEqual(headers["X-DSCYBER-Mode"], "simulation")

    def test_html_escaped(self):
        status, _, body = self.request("GET", "/listproducts.php?cat=%3Cb%3E")
        self.assertEqual(status, 200)
        self.assertIn("&lt;b&gt;", body)

    def test_oversized_request_rejected(self):
        status, _, _ = self.request("POST", "/login", headers={"Content-Length": "65537"})
        self.assertEqual(status, 413)

    def test_invalid_length(self):
        status, _, _ = self.request("POST", "/login", headers={"Content-Length": "invalid"})
        self.assertEqual(status, 400)

    def test_missing_route(self):
        status, _, _ = self.request("GET", "/missing")
        self.assertEqual(status, 404)
