import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

project = "tkinterex"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]
html_theme = "alabaster"
latex_documents = [
    (
        "index",
        "tkinterex.tex",
        "tkinterex API Documentation",
        "Contributors",
        "manual",
    ),
]
