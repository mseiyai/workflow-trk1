import os
import unittest

from fastapi.testclient import TestClient
from sqlalchemy import func, select, text
from sqlalchemy.orm import sessionmaker

from backend.app import create_app
from backend.database import create_database_engine
from backend.models import TaskRecord


class DatabaseTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        expected = (
            "workflow_trk1_test",
            "workflow_trk1_test_owner",
        )

        configured = (
            os.environ.get("TEST_DB_NAME"),
            os.environ.get("TEST_DB_USER"),
        )

        if configured != expected:
            raise RuntimeError(
                "Tests require workflow_trk1_test "
                "and workflow_trk1_test_owner."
            )

        cls.engine = create_database_engine("TEST_DB")
        cls.addClassCleanup(cls.engine.dispose)

        with cls.engine.connect() as connection:
            actual = connection.execute(
                text("SELECT current_database(), current_user")
            ).one()

            if tuple(actual) != expected:
                raise RuntimeError("Connected to an unexpected test target.")

            count = connection.scalar(
                select(func.count()).select_from(TaskRecord)
            )

            if count != 0:
                raise RuntimeError(
                    "The test database contains rows. "
                    "Inspect them; this helper will not delete existing data."
                )

    def setUp(self):
        super().setUp()

        self.connection = self.engine.connect()
        self.addCleanup(self.connection.close)

        self.outer_transaction = self.connection.begin()
        self.addCleanup(self.outer_transaction.rollback)

        self.factory = sessionmaker(
            bind=self.connection,
            expire_on_commit=False,
            join_transaction_mode="create_savepoint",
        )

    def seed_tasks(self, rows):
        records = [
            TaskRecord(title=row["title"], status=row["status"])
            for row in rows
        ]

        with self.factory.begin() as session:
            session.add_all(records)
            session.flush()

            return [
                {
                    "id": record.id,
                    "title": record.title,
                    "status": record.status,
                }
                for record in records
            ]

    def make_client(self):
        client = TestClient(create_app(session_factory=self.factory))
        self.addCleanup(client.close)
        return client