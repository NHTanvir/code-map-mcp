"""Tools for understanding how modules import each other."""

import ast

from ..core import trees
from ..protocol import tool

ROOT = "Project folder"


def module_parts(path):
    parts = path.removesuffix(".py").split("/")
    if parts[0] == "src":
        parts = parts[1:]
    return parts[:-1] if parts and parts[-1] == "__init__" else parts


def targets(node, package):
    """Return the dotted names that an import statement may refer to."""
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    prefix = package[:len(package) - node.level + 1] if node.level else []
    base = [*prefix, *([node.module] if node.module else [])]
    return [".".join([*base, alias.name]) for alias in node.names]


def graph(root):
    files = {}
    for path, tree in trees(root):
        files[".".join(module_parts(path))] = (path, tree)
    files.pop("", None)
    edges = {module: set() for module in files}
    for module, (path, tree) in files.items():
        parts = module.split(".")
        package = parts if path.endswith("__init__.py") else parts[:-1]
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Import, ast.ImportFrom)):
                continue
            for name in targets(node, package):
                while name and name not in files:
                    name = name.rpartition(".")[0]
                if name and name != module:
                    edges[module].add(name)
    return edges


@tool("Show which project modules import each other.", root=ROOT)
def import_graph(root: str):
    return {module: sorted(names) for module, names in sorted(graph(root).items())}


@tool("Find groups of modules that import each other in a circle.", root=ROOT)
def find_import_cycles(root: str):
    edges = graph(root)

    def reachable(start):
        seen, queue = set(), list(edges[start])
        while queue:
            module = queue.pop()
            if module not in seen:
                seen.add(module)
                queue.extend(edges[module])
        return seen

    reach = {module: reachable(module) for module in edges}
    groups = {tuple(sorted(other for other in reach[module] if module in reach[other]))
              for module in edges if module in reach[module]}
    return [list(group) for group in sorted(groups)]
