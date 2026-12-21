import unittest
from fastapi.testclient import TestClient
from app import app


class Dashboard(unittest.TestCase):
    client = TestClient(app)

    def test_consistency(self):
        data = self.client.get("/api/events").json()
        self.assertEqual(len(data["hourly"]), 24)
        self.assertEqual(sum(data["hourly"]), len(data["rows"]))
        self.assertEqual((data["assets"], data["high"]), (3, 3))
        self.assertIn("Signal Desk", self.client.get("/").text)

    def test_intersection(self):
        data = self.client.get("/api/events?severity=high&q=LAPTOP").json()
        self.assertEqual(len(data["rows"]), 1)
        self.assertEqual(data["hourly"][9], 1)

    def test_empty(self):
        data = self.client.get("/api/events?q=nothing").json()
        self.assertEqual(data["rows"], [])
        self.assertEqual(sum(data["hourly"]), 0)

    def test_validation(self):
        self.assertEqual(self.client.get("/api/events?severity=x").status_code, 422)
        self.assertEqual(self.client.get("/api/events?q=" + "x"*61).status_code, 422)
