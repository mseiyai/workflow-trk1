import unittest

from fastapi.testclient import TestClient

from backend.app import create_app


SEED = [
    {"id": 1, "title": "Prepare quotation", "status": "pending"},
    {"id": 7, "title": "Pack books", "status": "done"},
]


class WriteApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app(initial_tasks=SEED))
        self.addCleanup(self.client.close)

    def test_creation_assigns_unique_ids_and_pending_status(self):
        first = self.client.post("/tasks", json={"title": "First task"})
        second = self.client.post("/tasks", json={"title": "Second task"})

        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 201)
        self.assertEqual(first.json()["id"], 8)
        self.assertEqual(second.json()["id"], 9)
        self.assertEqual(first.json()["status"], "pending")
        self.assertEqual(second.json()["status"], "pending")

    def test_rejects_invalid_write_bodies(self):
        cases = [
            ("POST", "/tasks", {"title": ""}),
            ("POST", "/tasks", {"title": "   "}),
            ("POST", "/tasks", {"title": "Valid", "id": 99}),
            ("PATCH", "/tasks/1", {"status": "waiting"}),
            ("PATCH", "/tasks/1", {"status": None}),
            ("PATCH", "/tasks/1", {}),
            ("PATCH", "/tasks/1", {"status": "done", "title": "Changed"}),
        ]

        for method, path, payload in cases:
            with self.subTest(method=method, payload=payload):
                response = self.client.request(method, path, json=payload)
                self.assertEqual(response.status_code, 422)

        self.assertEqual(self.client.get("/tasks").json(), SEED)

    def test_status_update_changes_task_and_summary(self):
        response = self.client.patch(
            "/tasks/1",
            json={"status": "in_progress"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"id": 1, "title": "Prepare quotation", "status": "in_progress"},
        )
        self.assertEqual(
            self.client.get("/summary").json(),
            {"pending": 0, "in_progress": 1, "done": 1},
        )
        self.assertEqual(
            self.client.get("/tasks", params={"status": "pending"}).json(),
            [],
        )

    def test_updating_unknown_task_returns_404(self):
        response = self.client.patch(
            "/tasks/999",
            json={"status": "done"},
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"detail": "Task not found"})

    def test_applications_do_not_share_state(self):
        self.client.post("/tasks", json={"title": "Only in first app"})

        with TestClient(create_app(initial_tasks=SEED)) as other:
            self.assertEqual(len(other.get("/tasks").json()), 2)

        self.assertEqual(len(self.client.get("/tasks").json()), 3)

    def test_empty_application_can_create_first_task(self):
        with TestClient(create_app(initial_tasks=[])) as empty:
            response = empty.post("/tasks", json={"title": "First task"})

            self.assertEqual(response.status_code, 201)
            self.assertEqual(response.json()["id"], 1)

    def test_title_length_boundaries(self):
        accepted = self.client.post(
            "/tasks",
            json={"title": "A" * 200},
        )
        rejected = self.client.post(
            "/tasks",
            json={"title": "A" * 201},
        )

        self.assertEqual(accepted.status_code, 201)
        self.assertEqual(len(accepted.json()["title"]), 200)
        self.assertEqual(rejected.status_code, 422)
        self.assertEqual(len(self.client.get("/tasks").json()), 3)
