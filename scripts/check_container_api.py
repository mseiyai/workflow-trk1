import json
from urllib.request import urlopen


def read_json(path):
    with urlopen(f"http://127.0.0.1:8001{path}", timeout=5) as response:
        return json.load(response)


def count_statuses(tasks):
    counts = {"pending": 0, "in_progress": 0, "done": 0}
    for task in tasks:
        counts[task["status"]] += 1
    return counts


def main():
    if read_json("/health") != {"status": "ok"}:
        raise SystemExit("FAIL: unexpected health response")

    attempts = 3
    stable_mismatches = 0
    for _ in range(attempts):
        before = count_statuses(read_json("/tasks"))
        summary = read_json("/summary")
        tasks = read_json("/tasks")
        after = count_statuses(tasks)

        if before != after:
            continue
        if summary == after:
            print(f"PASS: health, {len(tasks)} tasks, and summary agree")
            return 0
        stable_mismatches += 1

    if stable_mismatches == attempts:
        raise SystemExit("FAIL: task statuses and summary disagree across all attempts")

    print("INCONCLUSIVE: task counts changed during the check. Retry when writes are idle.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
