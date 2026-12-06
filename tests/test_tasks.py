from copy import deepcopy

import unittest

from backend.tasks import filter_tasks


class FilterTasksTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": 1, "title": "Prepare quotation", "status": "pending"},
            {"id": 2, "title": "Print business cards", "status": "in_progress"},
            {"id": 3, "title": "Pack exercise books", "status": "done"},
            {"id": 4, "title": "Confirm delivery", "status": "pending"},
        ]

    def test_filters_pending_and_preserves_order(self):
        result = filter_tasks(self.tasks, "pending")

        self.assertEqual(result, [self.tasks[0], self.tasks[3]])

    def test_accepts_other_valid_statuses(self):
        self.assertEqual(
            filter_tasks(self.tasks, "in_progress"),
            [self.tasks[1]],
        )
        self.assertEqual(
            filter_tasks(self.tasks, "done"),
            [self.tasks[2]],
        )

    def test_no_filter_returns_all_tasks_in_a_new_list(self):
        result = filter_tasks(self.tasks)

        self.assertEqual(result, self.tasks)
        self.assertIsNot(result, self.tasks)

    def test_valid_filter_with_no_matches_returns_empty(self):
        tasks = [{"id": 1, "title": "Prepare quotation", "status": "pending"}]

        self.assertEqual(filter_tasks(tasks, "done"), [])

    def test_empty_input_returns_empty(self):
        self.assertEqual(filter_tasks([]), [])
        self.assertEqual(filter_tasks([], "pending"), [])

    def test_rejects_unknown_filter_even_for_empty_input(self):
        with self.assertRaises(ValueError):
            filter_tasks(self.tasks, "waiting")

        with self.assertRaises(ValueError):
            filter_tasks([], "waiting")

    def test_filtering_does_not_change_input(self):
        original_tasks = deepcopy(self.tasks)

        filter_tasks(self.tasks, "pending")

        self.assertEqual(self.tasks, original_tasks)
