"""Find and parse the Python files of a project."""

import ast
from pathlib import Path

SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__", "build", "dist"}
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
DEFINITIONS = FUNCTIONS + (ast.ClassDef,)


def project(root):
    base = Path(root).expanduser().resolve()
    if not base.is_dir():
        raise ValueError(f"Not a directory: {root}")
    return base


def trees(root):
    """Yield (relative path, syntax tree) for each file that parses."""
    base = project(root)
    for file in sorted(base.rglob("*.py")):
        relative = file.relative_to(base)
        if SKIP.intersection(relative.parts) or file.is_symlink() or not file.is_file():
            continue
        try:
            tree = ast.parse(file.read_text(encoding="utf-8", errors="replace"))
        except (SyntaxError, ValueError):
            continue
        yield relative.as_posix(), tree


def symbols(node, prefix=""):
    """Yield (qualified name, node) for every function and class."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, DEFINITIONS):
            name = prefix + child.name
            yield name, child
            yield from symbols(child, name + ".")
        else:
            yield from symbols(child, prefix)


def kind(node):
    return "class" if isinstance(node, ast.ClassDef) else "function"
