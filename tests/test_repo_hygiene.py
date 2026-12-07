import unittest

from scripts.check_tracked_env import forbidden_env_paths


class RepoHygieneTests(unittest.TestCase):
    def test_rejects_private_environment_files(self):
        self.assertEqual(
            forbidden_env_paths(
                [".env", "frontend/.env.local", ".env.compose", "README.md"]
            ),
            [".env", ".env.compose", "frontend/.env.local"],
        )

    def test_allows_templates_and_normal_files(self):
        self.assertEqual(
            forbidden_env_paths(
                [
                    ".env.example",
                    ".env.compose.example",
                    "frontend/.env.example",
                    "README.md",
                ]
            ),
            [],
        )
