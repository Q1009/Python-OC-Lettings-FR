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
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]

# Custom template context: URL of the OC Lettings website homepage, used by
# the breadcrumbs.html template override (docs/_templates/breadcrumbs.html)
# to replace the theme's "View page source" link.
html_context = {
    "website_homepage_url": "https://oc-lettings-m0gc.onrender.com",
}
