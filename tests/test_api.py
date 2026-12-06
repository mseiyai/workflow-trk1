import json
from pathlib import Path

from tests.db_support import DatabaseTestCase


class ApiTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()

        seed_rows = json.loads(
            Path("data/tasks.json").read_text(encoding="utf-8")
        )
        self.tasks = self.seed_tasks(seed_rows)
        self.client = self.make_client()

    def test_health(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_lists_all_tasks(self):
        response = self.client.get("/tasks")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), self.tasks)

    def test_filters_pending_tasks(self):
        response = self.client.get("/tasks", params={"status": "pending"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [task["id"] for task in response.json()],
            [
                task["id"]
                for task in self.tasks
                if task["status"] == "pending"
            ],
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
                "id": response.json()["id"],
                "title": "Prepare delivery note",
                "status": "pending",
            },
        )
        self.assertNotIn(
            response.json()["id"],
            [task["id"] for task in self.tasks],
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
