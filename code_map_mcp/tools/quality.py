"""Tools that point at code worth reviewing."""

import ast

from ..core import DEFINITIONS, FUNCTIONS, kind, symbols, trees
from ..protocol import tool

ROOT = "Project folder"
BRANCHES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler,
            ast.IfExp, ast.match_case)


def complexity(function):
    score = 1
    for node in ast.walk(function):
        if isinstance(node, BRANCHES):
            score += 1
        elif isinstance(node, ast.BoolOp):
            score += len(node.values) - 1
        elif isinstance(node, ast.comprehension):
            score += 1 + len(node.ifs)
    return score


@tool("Rank functions by cyclomatic complexity.",
      root=ROOT, limit="Maximum functions to return")
def complex_functions(root: str, limit: int = 20):
    found = [{"name": name, "file": path, "line": node.lineno,
              "complexity": complexity(node)}
             for path, tree in trees(root)
             for name, node in symbols(tree) if isinstance(node, FUNCTIONS)]
    found.sort(key=lambda entry: -entry["complexity"])
    return found[:max(1, limit)]


@tool("Find top-level functions and classes that nothing seems to use.", root=ROOT)
def find_unused(root: str):
    used, defined = {"main"}, []
    for path, tree in trees(root):
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                used.add(node.id)
            elif isinstance(node, ast.Attribute):
                used.add(node.attr)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                used.update(alias.name for alias in node.names)
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                used.add(node.value)
        for node in tree.body:
            if isinstance(node, DEFINITIONS) and not node.decorator_list:
                defined.append((path, node))
    return [{"name": node.name, "kind": kind(node), "file": path, "line": node.lineno}
            for path, node in defined
            if node.name not in used and not node.name.lower().startswith("test")]
