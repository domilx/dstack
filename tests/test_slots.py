import concurrent.futures
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/dstack/scripts/slots.py"


class WorkerReservations(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "slots.sqlite3"

    def cli(self, *args, env=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--db", str(self.db), *args],
            capture_output=True, text=True, env=env,
        )

    def test_capacity_from_environment(self):
        env = {**os.environ, "DSTACK_SLOTS": "3"}
        issue = "https://github.com/example/demo/issues/%d"
        for n in (1, 2, 3):
            self.assertEqual(self.cli("reserve", "sample", issue % n, f"fix-{n}", env=env).returncode, 0)
        self.assertNotEqual(self.cli("reserve", "sample", issue % 4, "fix-4", env=env).returncode, 0)

    def reserve(self, number):
        return self.cli("reserve", "sample", f"https://github.com/example/demo/issues/{number}", f"fix-{number}")

    def test_duplicate_dispatch_and_global_capacity(self):
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            replies = list(pool.map(self.reserve, [1] * 8))
        self.assertEqual(sum(reply.returncode == 0 for reply in replies), 1)
        self.assertEqual(self.reserve(2).returncode, 0)
        other = self.cli("reserve", "second-project", "https://github.com/example/other/issues/1", "other")
        self.assertNotEqual(other.returncode, 0)
        self.assertEqual(len(json.loads(self.cli("list").stdout)), 2)

    def test_same_issue_with_different_url_spelling(self):
        self.assertEqual(self.reserve(1).returncode, 0)
        again = self.cli("reserve", "sample", "https://github.com/Example/Demo/issues/1/", "fix-1")
        self.assertNotEqual(again.returncode, 0)

    def test_restart_replay_and_stale_release(self):
        token = self.reserve(1).stdout.strip()
        for _ in range(2):
            self.assertEqual(self.cli("bind", token, "worker-one").returncode, 0)
        self.assertNotEqual(self.cli("bind", token, "worker-two").returncode, 0)
        self.assertEqual(json.loads(self.cli("list").stdout)[0]["thread"], "worker-one")
        self.assertEqual(self.cli("release", token).returncode, 0)
        replacement = self.reserve(1).stdout.strip()
        self.assertNotEqual(token, replacement)
        self.assertEqual(self.cli("release", token).returncode, 0)
        self.assertEqual(json.loads(self.cli("list").stdout)[0]["reservation"], replacement)
