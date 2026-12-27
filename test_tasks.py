import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class TaskTests(unittest.TestCase):
    def command(self, folder, program, *args):
        return subprocess.run([sys.executable, ROOT / program, *args],
                              cwd=folder, capture_output=True, text=True)

    def test_numbering(self):
        with tempfile.TemporaryDirectory() as folder:
            for title in ("Read", "Commit"):
                self.command(folder, "add_task.py", title).check_returncode()
            output = self.command(folder, "list_tasks.py")
            self.assertEqual(output.stdout.splitlines(), ["1. Read", "2. Commit"])

    def test_blank_title(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.command(folder, "add_task.py", "  ")
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(folder) / "tasks.json").exists())

    def test_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            output = self.command(folder, "list_tasks.py")
            self.assertEqual(output.stdout.strip(), "No tasks yet.")
