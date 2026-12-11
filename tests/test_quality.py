import unittest

from code_map_mcp.tools import quality
from helper import ProjectTest


class QualityTest(ProjectTest):
    FILES = {"a.py": (
        "def simple():\n    return 1\n\n\n"
        "def busy(x):\n    if x and x > 1:\n        return [i for i in x if i]\n"
        "    return simple()\n"
    )}

    def test_complexity(self):
        result = quality.complex_functions(self.root)
        self.assertEqual([(r["name"], r["complexity"]) for r in result],
                         [("busy", 5), ("simple", 1)])

    def test_unused(self):
        self.assertEqual([r["name"] for r in quality.find_unused(self.root)], ["busy"])


if __name__ == "__main__":
    unittest.main()
