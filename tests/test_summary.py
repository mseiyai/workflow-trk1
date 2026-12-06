import unittest

from backend.summary import summarize_tasks


class SummaryTests(unittest.TestCase):
    def test_counts_each_status(self):
        tasks = [
            {"status": "pending"},
            {"status": "in_progress"},
            {"status": "done"},
            {"status": "pending"},
        ]

        self.assertEqual(
            summarize_tasks(tasks),
            {"pending": 2, "in_progress": 1, "done": 1},
        )

    def test_empty_input_returns_zero_counts(self):
        self.assertEqual(
            summarize_tasks([]),
            {"pending": 0, "in_progress": 0, "done": 0},
        )

    def test_unknown_status_is_rejected(self):
        with self.assertRaises(ValueError):
            summarize_tasks([{"status": "waiting"}])

    def test_only_done_tasks(self):
        tasks = [
            {"status": "done"},
            {"status": "done"},
        ]

        self.assertEqual(
            summarize_tasks(tasks),
            {"pending": 0, "in_progress": 0, "done": 2},
        )
