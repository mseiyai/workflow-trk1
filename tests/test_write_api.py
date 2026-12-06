from tests.db_support import DatabaseTestCase

from sqlalchemy.exc import IntegrityError

from backend.models import TaskRecord

SEED = [
    {"title": "Prepare quotation", "status": "pending"},
    {"title": "Pack books", "status": "done"},
]


class WriteApiTests(DatabaseTestCase):
    def setUp(self):
        super().setUp()
        self.client = self.make_client()

    def test_creation_assigns_unique_ids_and_pending_status(self):
        first = self.client.post("/tasks", json={"title": "First task"})
        second = self.client.post("/tasks", json={"title": "Second task"})

        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 201)
        self.assertNotEqual(first.json()["id"], second.json()["id"])
        self.assertEqual(first.json()["status"], "pending")
        self.assertEqual(second.json()["status"], "pending")

    def test_rejects_invalid_write_bodies(self):
        tasks = self.seed_tasks(SEED)
        existing_id = tasks[0]["id"]
        cases = [
            ("POST", "/tasks", {"title": ""}),
            ("POST", "/tasks", {"title": "   "}),
            ("POST", "/tasks", {"title": "A\x00B"}),
            ("POST", "/tasks", {"title": "Valid", "id": 99}),
            ("PATCH", f"/tasks/{existing_id}", {"status": "waiting"}),
            ("PATCH", f"/tasks/{existing_id}", {"status": None}),
            ("PATCH", f"/tasks/{existing_id}", {}),
            (
                "PATCH",
                f"/tasks/{existing_id}",
                {"status": "done", "title": "Changed"},
            ),
        ]

        for method, path, payload in cases:
            with self.subTest(method=method, payload=payload):
                response = self.client.request(method, path, json=payload)
                self.assertEqual(response.status_code, 422)

        self.assertEqual(self.client.get("/tasks").json(), tasks)

    def test_status_update_changes_task_and_summary(self):
        tasks = self.seed_tasks(SEED)
        task = tasks[0]
        response = self.client.patch(
            f"/tasks/{task['id']}",
            json={"status": "in_progress"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "id": task["id"],
                "title": "Prepare quotation",
                "status": "in_progress",
            },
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

    def test_applications_share_database_state(self):
        created = self.client.post(
            "/tasks",
            json={"title": "Visible in both apps"},
        )
        self.assertEqual(created.status_code, 201)

        other = self.make_client()
        response = other.get("/tasks")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [created.json()])
        self.assertEqual(self.client.get("/tasks").json(), [created.json()])

    def test_empty_database_can_create_task(self):
        response = self.client.post("/tasks", json={"title": "First task"})

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["title"], "First task")
        self.assertEqual(response.json()["status"], "pending")
        self.assertEqual(self.client.get("/tasks").json(), [response.json()])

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
        self.assertEqual(self.client.get("/tasks").json(), [accepted.json()])

    def test_failed_transaction_rolls_back_all_its_changes(self):
        with self.assertRaises(IntegrityError) as caught:
            with self.factory.begin() as session:
                session.add(
                    TaskRecord(title="Must be rolled back", status="pending")
                )
                session.flush()

                session.add(
                    TaskRecord(title="Invalid task", status="waiting")
                )
                session.flush()

        self.assertEqual(
            caught.exception.orig.diag.constraint_name,
            "ck_tasks_status",
        )

        response = self.client.get("/tasks")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])
