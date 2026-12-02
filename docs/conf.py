import os
import sys
from datetime import date

sys.path.insert(0, os.path.abspath(".."))

project = "Mars Rover Kata"
author = "Nemanja Vucic"
copyright = f"{date.today().year}, {author}"
release = "1.0"

extensions = ["myst_parser"]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

root_doc = "index"

html_theme = "sphinx_rtd_theme"
html_title = f"{project} Documentation"

myst_enable_extensions = [
    "colon_fence",
    "deflist",
]
