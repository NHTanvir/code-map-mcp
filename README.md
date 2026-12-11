# code-map-mcp: Python code navigation for AI assistants

**code-map-mcp is an MCP server that gives Claude, Cursor and other AI assistants a map of a Python project: where things are defined, who calls them, which modules import each other, and what looks unused.**

```bash
pip install git+https://github.com/NHTanvir/code-map-mcp
claude mcp add code-map -- code-map-mcp
```

Then ask: *"Who calls `save_user` in ./my-project, and are there import cycles?"*

No dependencies, no API key, Python 3.10 or later. Works with Claude Code, Claude Desktop, Cursor and any other MCP client that runs stdio servers.

## Tools

| Tool | What it does |
|---|---|
| `list_symbols` | List the functions and classes in a project or in one file. |
| `find_definition` | Find where a function, method or class is defined. |
| `find_references` | Find every place a name is used or imported. |
| `find_callers` | Find which functions call a function. |
| `import_graph` | Show which project modules import each other. |
| `find_import_cycles` | Find groups of modules that import each other in a circle. |
| `complex_functions` | Rank functions by cyclomatic complexity. |
| `find_unused` | Find top-level functions and classes that nothing seems to use. |

## Other MCP clients

```json
{ "mcpServers": { "code-map": { "command": "code-map-mcp" } } }
```

## FAQ

### Does it change anything?

No. Files are parsed, never imported, run or edited.

### What are its limits?

It covers Python only and matches names by spelling, so results are leads to check. See [how matching works](docs/limits.md).

## Develop

```bash
python -m unittest discover -s tests
```

MIT licensed. Early release (0.1.0): bug reports are welcome.
