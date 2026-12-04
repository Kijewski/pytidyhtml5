import os, sys

sys.path.insert(0, os.path.abspath(".."))

import pytidyhtml5

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx.ext.inheritance_diagram",
    "sphinx_autodoc_typehints",
]

templates_path = ["_templates"]

source_suffix = ".rst"
master_doc = "index"

# General information about the project.
project = "PyTidyHTML5"
copyright = "2018-2026, René Kijewski"
author = "René Kijewski"
release = version = pytidyhtml5.__version__
language = "en-US"

exclude_patterns = []
pygments_style = "sphinx"
todo_include_todos = False

html_theme = "sphinx_book_theme"
htmlhelp_basename = "PyJSON5doc"
display_toc = True
autodoc_default_flags = ["members"]
autosummary_generate = True

intersphinx_mapping = {
    "python": ("https://docs.python.org/3.15", None),
}

inheritance_graph_attrs = {
    "size": '"6.0, 8.0"',
    "fontsize": 32,
    "bgcolor": "transparent",
}
inheritance_node_attrs = {
    "color": "black",
    "fillcolor": "white",
    "style": '"filled,solid"',
}
inheritance_edge_attrs = {
    "penwidth": 1.2,
    "arrowsize": 0.8,
}
