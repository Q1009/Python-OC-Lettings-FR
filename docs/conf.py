# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "oc-lettings"
copyright = "2026, Quentin Tellier"
author = "Quentin Tellier"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ["_templates"]
# The topic files are included into index.rst with the ".. include::"
# directive, so they are excluded from the standalone build.
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "project_description.rst",
    "installation.rst",
    "quick_start.rst",
    "technologies.rst",
    "database.rst",
    "interfaces.rst",
    "usage.rst",
    "deployment.rst",
]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "alabaster"
html_static_path = ["_static"]
