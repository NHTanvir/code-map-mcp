# How matching works

Files are parsed with Python's `ast` module and never imported or run.

- Names are matched by spelling, so two methods with the same name are not told apart.
- Code reached through `getattr`, plugins or templates can look unused.
- Files with syntax errors are skipped.
- `.venv`, `node_modules`, `build` and `dist` folders are skipped.
