import tempfile
import unittest
from pathlib import Path


class ProjectTest(unittest.TestCase):
    """Writes the files in FILES to a temporary project."""

    FILES = {}

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = temp.name
        for name, text in self.FILES.items():
            path = Path(temp.name) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
