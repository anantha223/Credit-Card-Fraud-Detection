#!/usr/bin/env python3
"""Validate notebook structure and compile ordinary Python code cells.

This is a fast CI guard. It does not execute data-dependent notebook cells.
Notebook magics and shell commands are skipped because they require IPython.
"""
from pathlib import Path
import ast
import sys
import nbformat

ROOT = Path(__file__).resolve().parents[2]
notebooks = sorted(ROOT.rglob("*.ipynb"))
if not notebooks:
    print("No notebooks found; nothing to validate.")
    raise SystemExit(0)

errors = []
for path in notebooks:
    try:
        notebook = nbformat.read(path, as_version=4)
        nbformat.validate(notebook)
        for index, cell in enumerate(notebook.cells):
            if cell.cell_type != "code":
                continue
            source = cell.source
            lines = source.splitlines()
            # Skip cells whose execution depends on IPython cell magics.
            if any(line.lstrip().startswith("%%") for line in lines):
                continue
            cleaned = []
            for line in lines:
                stripped = line.lstrip()
                if stripped.startswith(("%", "!")):
                    cleaned.append("pass  # IPython command omitted during static validation")
                else:
                    cleaned.append(line)
            code = "\n".join(cleaned)
            if code.strip():
                compile(code, f"{path}:cell-{index}", "exec")
        print(f"PASS {path.relative_to(ROOT)}")
    except Exception as exc:
        errors.append((path, exc))
        print(f"FAIL {path.relative_to(ROOT)}: {exc}")

if errors:
    print(f"\n{len(errors)} notebook(s) failed validation.")
    raise SystemExit(1)
print(f"\nValidated {len(notebooks)} notebook(s).")
