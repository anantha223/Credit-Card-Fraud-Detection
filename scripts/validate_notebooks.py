#!/usr/bin/env python3
"""Validate notebook JSON and Python syntax without requiring project datasets."""
from __future__ import annotations
import ast
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
NOTEBOOKS = sorted(ROOT.rglob("*.ipynb"))
if not NOTEBOOKS:
    print("No notebooks found.")
    sys.exit(0)

errors = []
for path in NOTEBOOKS:
    try:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        if notebook.get("nbformat") != 4 or not isinstance(notebook.get("cells"), list):
            raise ValueError("invalid nbformat 4 structure")
        for index, cell in enumerate(notebook["cells"]):
            if cell.get("cell_type") != "code":
                continue
            source = cell.get("source", "")
            source = "".join(source) if isinstance(source, list) else source
            cleaned = []
            for line in source.splitlines():
                stripped = line.lstrip()
                if stripped.startswith(("%", "!")):
                    continue
                cleaned.append(line)
            code = "\n".join(cleaned).strip()
            if not code:
                continue
            try:
                ast.parse(code, filename=f"{path.name}:cell-{index}")
            except SyntaxError as exc:
                errors.append(f"{path.relative_to(ROOT)} cell {index}: {exc}")
        print(f"OK  {path.relative_to(ROOT)}")
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: {exc}")

if errors:
    print("\nNotebook validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"\nValidated {len(NOTEBOOKS)} notebook(s): JSON structure and Python syntax.")
