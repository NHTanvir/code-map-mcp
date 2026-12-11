"""Stdio transport: one JSON message per line."""

import importlib
import json
import pkgutil
import sys

from . import tools
from .protocol import error, handle


def load_tools():
    for module in pkgutil.iter_modules(tools.__path__):
        importlib.import_module(f"{tools.__name__}.{module.name}")


def serve(stdin, stdout):
    for line in stdin:
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except ValueError:
            reply = error(None, -32700, "Parse error")
        else:
            reply = handle(message)
        if reply is not None:
            stdout.write(json.dumps(reply) + "\n")
            stdout.flush()


def main():
    load_tools()
    serve(sys.stdin, sys.stdout)
