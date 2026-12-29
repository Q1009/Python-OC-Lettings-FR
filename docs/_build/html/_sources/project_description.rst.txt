.. _project_description:

Project Description
-------------------

Purpose
^^^^^^^

OC Lettings is the website of **Orange County Lettings**, a real-estate agency
based in Orange County, California. The application lets visitors browse the
catalog of rental properties (*lettings*) and the catalog of registered user
profiles.

The project started as a proof of concept built during the OpenClassrooms
"Python Application Developer" path (project 13) and has since been hardened
with automated tests, continuous integration, containerization, continuous
deployment and error monitoring.

Main features
^^^^^^^^^^^^^

* Home page giving access to the two catalogs.
* Lettings catalog: list of all rentals and a detail page per rental
  (title and full address).
* Profiles catalog: list of all user profiles and a detail page per profile
  (user information and favorite city).
* Administration back-office (Django admin) to manage addresses, lettings,
  profiles and users.
* Error monitoring and custom metrics through Sentry.
* Custom 404 and 500 error pages.

Applications
^^^^^^^^^^^^

The project follows the standard Django split between a *project* (the
configuration package) and *applications* (the business logic):

.. list-table::
   :header-rows: 1

   * - Component
     - Role
   * - ``oc_lettings_site``
     - Project configuration: settings, root URL configuration, home page and
       Sentry test view.
   * - ``lettings``
     - Lettings catalog: ``Address`` and ``Letting`` models, list and detail
       views, URL routes, admin configuration, tests.
   * - ``profiles``
     - Profiles catalog: ``Profile`` model, list and detail views, URL routes,
       admin configuration, tests.

Repository layout
^^^^^^^^^^^^^^^^^

.. code-block:: text

   Python-OC-Lettings-FR/
   +-- manage.py                  # Django command-line utility
   +-- oc_lettings_site/          # Project package (settings, urls, views)
   +-- lettings/                  # Lettings application
   |   +-- models.py
   |   +-- views.py
   |   +-- urls.py
   |   +-- admin.py
   |   +-- migrations/
   |   +-- tests/
   +-- profiles/                  # Profiles application (same structure)
   +-- templates/                 # HTML templates (base, index, 404, 500, ...)
   +-- static/                    # CSS, JavaScript, images and fonts
   +-- docs/                      # Sphinx documentation (this document)
   +-- Dockerfile                 # Container image definition
   +-- requirements.txt           # Python dependencies
   +-- setup.cfg                  # flake8, pytest and coverage configuration
   +-- .github/workflows/         # CI and CD pipelines (GitHub Actions)
   +-- oc-lettings-site.sqlite3   # SQLite database
