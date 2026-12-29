.. _technologies:

Technologies and Languages
--------------------------

Programming languages
^^^^^^^^^^^^^^^^^^^^^

The application back-end is written in **Python** (version 3.13, see the
``Dockerfile`` and the CI matrix). Pages are rendered with the **Django
template language** (HTML), and the front-end assets are plain **CSS** and
**JavaScript**. This documentation is written in **reStructuredText**.

Framework and libraries
^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Technology
     - Role
   * - `Django <https://www.djangoproject.com/>`_
     - Web framework: ORM, URL routing, template engine, admin back-office.
   * - `Sentry SDK <https://docs.sentry.io/platforms/python/>`_ (``sentry-sdk``)
     - Error monitoring and custom metrics (counters, gauges, distributions).
   * - ``python-dotenv``
     - Loads environment variables from the ``.env`` file.
   * - `SQLite <https://www.sqlite.org/>`_
     - Embedded relational database (file ``oc-lettings-site.sqlite3``).

Development and quality tools
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Tool
     - Role
   * - ``pytest`` / ``pytest-django``
     - Test runner and Django integration.
   * - ``pytest-cov`` / ``coverage``
     - Code coverage measurement (minimum 80% enforced in CI).
   * - ``flake8``
     - Style and quality checks (max line length 99, see ``setup.cfg``).
   * - `Sphinx <https://www.sphinx-doc.org/>`_
     - Documentation generator; sources in reStructuredText (``docs/``).

Infrastructure
^^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Technology
     - Role
   * - `Docker <https://www.docker.com/>`_
     - Container image (``python:3.13-slim`` base, multi-arch amd64/arm64).
   * - `Docker Hub <https://hub.docker.com/>`_
     - Registry storing the published images.
   * - `GitHub Actions <https://docs.github.com/actions>`_
     - CI pipeline (compile, test, lint, package) and CD pipeline (deploy).
   * - `Render <https://render.com/>`_
     - Hosting platform running the deployed container.
