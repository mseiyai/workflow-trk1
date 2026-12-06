import json
import os
from pathlib import Path

from sqlalchemy import func, select, text

from backend.database import (
    create_database_engine,
    create_session_factory,
)
from backend.models import TaskRecord


def main():
    if os.environ.get("DB_NAME") != "workflow_trk1_dev":
        raise RuntimeError("This seed command requires workflow_trk1_dev.")

    engine = create_database_engine()
    factory = create_session_factory(engine)

    try:
        with factory.begin() as session:
            # Keep other seed runs and writes out until this transaction ends.
            session.execute(text("LOCK TABLE tasks IN SHARE ROW EXCLUSIVE MODE"))
            count = session.scalar(
                select(func.count()).select_from(TaskRecord)
            )

            if count:
                print("Seed skipped: database already contains tasks.")
                return

            path = Path(__file__).resolve().parent.parent / "data" / "tasks.json"
            rows = json.loads(path.read_text(encoding="utf-8"))

            session.add_all(
                [
                    TaskRecord(title=row["title"], status=row["status"])
                    for row in rows
                ]
            )

        print(f"Inserted {len(rows)} sample tasks.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
