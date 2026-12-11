import unittest

from code_map_mcp.tools import lookup
from helper import ProjectTest


class LookupTest(ProjectTest):
    FILES = {
        "a.py": "class Dog:\n    def bark(self):\n        return noise()\n\n\ndef noise():\n    pass\n",
        "b.py": "from a import noise\nnoise()\n",
        "broken.py": "def (:\n",
    }

    def test_list_symbols(self):
        names = [s["name"] for s in lookup.list_symbols(self.root, "a.py")]
        self.assertEqual(names, ["Dog", "Dog.bark", "noise"])

    def test_definition(self):
        found = lookup.find_definition(self.root, "bark")
        self.assertEqual((found[0]["file"], found[0]["line"]), ("a.py", 2))

    def test_references(self):
        lines = [(r["file"], r["line"]) for r in lookup.find_references(self.root, "noise")]
        self.assertEqual(sorted(lines), [("a.py", 3), ("b.py", 1), ("b.py", 2)])

    def test_callers(self):
        callers = [c["caller"] for c in lookup.find_callers(self.root, "noise")]
        self.assertEqual(callers, ["Dog.bark", "<module>"])


if __name__ == "__main__":
    unittest.main()
