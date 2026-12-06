import unittest

from fastapi.testclient import TestClient

from backend.app import create_app


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app())
        self.addCleanup(self.client.close)

    def test_health(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_lists_all_tasks(self):
        response = self.client.get("/tasks")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [task["id"] for task in response.json()],
            [1, 2, 3, 4],
        )

    def test_filters_pending_tasks(self):
        response = self.client.get("/tasks", params={"status": "pending"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [task["id"] for task in response.json()],
            [1, 4],
        )
        self.assertTrue(
            all(task["status"] == "pending" for task in response.json())
        )

    def test_rejects_unknown_status(self):
        response = self.client.get("/tasks", params={"status": "waiting"})

        self.assertEqual(response.status_code, 422)

    def test_returns_summary(self):
        response = self.client.get("/summary")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"pending": 2, "in_progress": 1, "done": 1},
        )

    def test_creates_task(self):
        response = self.client.post(
            "/tasks",
            json={"title": "  Prepare delivery note  "},
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.json(),
            {
                "id": 5,
                "title": "Prepare delivery note",
                "status": "pending",
            },
        )

    def test_filters_summary_and_rejects_unknown_status(self):
        response = self.client.get("/summary", params={"status": "pending"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"pending": 2, "in_progress": 0, "done": 0},
        )

        invalid_response = self.client.get(
            "/summary",
            params={"status": "waiting"},
        )

        self.assertEqual(invalid_response.status_code, 422)
