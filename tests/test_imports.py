import unittest

from code_map_mcp.tools import imports
from helper import ProjectTest


class ImportsTest(ProjectTest):
    FILES = {
        "pkg/__init__.py": "",
        "pkg/a.py": "import os\nfrom . import b\n",
        "pkg/b.py": "from .c import thing\n",
        "pkg/c.py": "import pkg.a\nthing = 1\n",
        "main.py": "from pkg.a import x\n",
    }

    def test_graph(self):
        graph = imports.import_graph(self.root)
        self.assertEqual(graph["pkg.a"], ["pkg.b"])
        self.assertEqual(graph["main"], ["pkg.a"])

    def test_cycles(self):
        self.assertEqual(imports.find_import_cycles(self.root),
                         [["pkg.a", "pkg.b", "pkg.c"]])


if __name__ == "__main__":
    unittest.main()
