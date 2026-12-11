"""Tools for finding definitions and their uses."""

import ast

from ..core import DEFINITIONS, kind, symbols, trees
from ..protocol import tool

ROOT = "Project folder"
NAME = "Function, method or class name"


@tool("List the functions and classes in a project or in one file.",
      root=ROOT, file="Only this file, relative to the project")
def list_symbols(root: str, file: str = ""):
    return [{"name": name, "kind": kind(node), "file": path, "line": node.lineno}
            for path, tree in trees(root) if file in ("", path)
            for name, node in symbols(tree)]


@tool("Find where a function, method or class is defined.", root=ROOT, name=NAME)
def find_definition(root: str, name: str):
    return [entry for entry in list_symbols(root)
            if entry["name"] == name or entry["name"].endswith("." + name)]


@tool("Find every place a name is used or imported.", root=ROOT, name=NAME)
def find_references(root: str, name: str):
    found = []
    for path, tree in trees(root):
        for node in ast.walk(tree):
            if ((isinstance(node, ast.Name) and node.id == name)
                    or (isinstance(node, ast.Attribute) and node.attr == name)):
                found.append({"file": path, "line": node.lineno})
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                if any(alias.name == name for alias in node.names):
                    found.append({"file": path, "line": node.lineno})
    return found


@tool("Find which functions call a function.", root=ROOT, name=NAME)
def find_callers(root: str, name: str):
    found = []

    def visit(node, path, scope):
        if isinstance(node, DEFINITIONS):
            scope = f"{scope}.{node.name}" if scope else node.name
        elif isinstance(node, ast.Call):
            called = getattr(node.func, "id", getattr(node.func, "attr", None))
            if called == name:
                found.append({"caller": scope or "<module>", "file": path,
                              "line": node.lineno})
        for child in ast.iter_child_nodes(node):
            visit(child, path, scope)

    for path, tree in trees(root):
        visit(tree, path, "")
    return found
