import json
from pathlib import Path


def summarize_tasks(tasks):
    counts = {
        "pending": 0,
        "in_progress": 0,
        "done": 0,
    }

    for task in tasks:
        status = task["status"]

        if status not in counts:
            raise ValueError(f"Unknown status: {status}")

        counts[status] += 1

    return counts


def main():
    project_root = Path(__file__).resolve().parent.parent
    tasks_path = project_root / "data" / "tasks.json"

    with tasks_path.open(encoding="utf-8") as file:
        tasks = json.load(file)

    counts = summarize_tasks(tasks)

    for status, count in counts.items():
        print(f"{status}: {count}")


if __name__ == "__main__":
    main()
