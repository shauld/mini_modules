# Configuration file for the Sphinx documentation builder.

import os
import sys

# Add the src directory to the path so autodoc can find the package
sys.path.insert(0, os.path.abspath("../src"))

# -- Project information -----------------------------------------------------
project = "mini_modules"
copyright = "2025, Your Name"
author = "Your Name"
release = "0.1.0"

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx.ext.autodoc",      # Auto-generate docs from docstrings
    "sphinx.ext.napoleon",     # Support Google/NumPy style docstrings
    "sphinx.ext.viewcode",     # Add links to source code
    "sphinx.ext.intersphinx",  # Link to other projects' documentation
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- Options for HTML output -------------------------------------------------
html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]

# -- Intersphinx configuration -----------------------------------------------
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}
