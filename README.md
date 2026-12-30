# tkinterex

A package that adds extension features to tkinter.

## Requirements

- Python >= 3.9
- No additional dependencies (uses standard library `tkinter` only)

## Development Setup

```bash
# Install uv (if not already installed)
# https://docs.astral.sh/uv/getting-started/installation/

# Create virtual environment and install dev dependencies
uv sync

# Run tests
uv run pytest

# Run tests with coverage
uv run coverage run -m pytest
uv run coverage report
```

## API Documentation

The API documentation is generated from docstrings with Sphinx and published
to [GitHub Pages](https://fangface-hub.github.io/tkinterex/). It includes HTML
and PDF versions.

To build the documentation locally, install the documentation dependencies and
the system LaTeX packages used to create the PDF:

```bash
uv sync --group docs
sudo apt-get install -y \
  python3-tk latexmk texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-plain-generic
bash docs/build.sh
```

On Windows, run `.\docs\build.ps1` after installing `uv` and `latexmk`.

The output is written to `docs/_build/html`, including `tkinterex.pdf`. The
`API documentation` workflow builds and publishes the docs when a release is
published, or when run manually from the Actions tab.

## Project Structure

```text
src/
  tkinterex/
    __init__.py       # Public API
    tkinterex.py      # Implementation
tests/                # Test files
docs/                 # Sphinx API documentation
pyproject.toml        # Project metadata and tool config
README.md             # This file (developer notes)
README_pypi.md        # User-facing documentation published to PyPI
```

## Example Usage

```python
import tkinter as tk

from tkinterex import (
    CheckbuttonEx,
    ComboboxEx,
    EntryEx,
    TextEx,
)

root = tk.Tk()

name = EntryEx(root)
name.value = "Alice"

enabled = CheckbuttonEx(root, text="Enabled")
enabled.value = True

city = ComboboxEx(root, values=["Tokyo", "Osaka", "Kyoto"])
city.value = "Tokyo"

memo = TextEx(root, height=5, width=30)
memo.value = "hello\nworld"

print(name.value)
print(enabled.value)
print(city.value)
print(memo.value)

root.mainloop()
```

## Running Work with Progress

Use `run_with_progress` to run a long-running operation in a background
thread while displaying a modal progress dialog. The worker receives a
progress callback, which accepts a value from `0.0` to `1.0`, and its return
value is returned by `run_with_progress`.

```python
from tkinterex import run_with_progress


def worker(report_progress):
  for index in range(100):
    do_work(index)
    report_progress((index + 1) / 100)
  return "completed"


result = run_with_progress(root, "Working...", worker)
print(result)  # "completed"
```

The dialog can be cancelled by the user. When that happens, the next call to
the progress callback raises `OperationCanceledError`. Exceptions raised by
the worker are also propagated to the caller.

## Version Bumping

Use the provided PowerShell scripts to bump the version in `pyproject.toml`:

```powershell
.\bump_patch.ps1   # 0.1.0 -> 0.1.1
.\bump_minor.ps1   # 0.1.0 -> 0.2.0
.\bump_major.ps1   # 0.1.0 -> 1.0.0
```

## Publishing

```bash
uv build
uv publish
```
