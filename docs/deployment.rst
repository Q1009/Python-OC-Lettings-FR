.. _deployment:

Deployment and Operations
-------------------------

Pipeline overview
^^^^^^^^^^^^^^^^^

The delivery pipeline is fully automated with GitHub Actions:

.. code-block:: text

   push (any branch)
       |
       v
   CI workflow (.github/workflows/ci.yml)
       +-- compile : Django system check (python manage.py check)
       +-- test    : pytest with coverage (--cov-fail-under=80)
       +-- lint    : flake8
       +-- package : build and push the Docker image (main branch only)
                       |
                       v  CI succeeded on main
                     CD workflow (.github/workflows/cd.yml)
                       +-- deploy : trigger a deploy on Render (Render API)

Continuous integration
^^^^^^^^^^^^^^^^^^^^^^

The CI workflow (``.github/workflows/ci.yml``) triggers on every push and runs
four jobs sequentially on Python 3.13:

.. list-table::
   :header-rows: 1

   * - Job
     - Content
   * - ``compile``
     - Installs the dependencies and runs ``python manage.py check``.
   * - ``test``
     - Runs ``pytest`` with coverage on ``lettings``, ``profiles`` and
       ``oc_lettings_site``; fails below 80% coverage; uploads the HTML
       coverage report as an artifact.
   * - ``lint``
     - Runs ``flake8`` on the whole repository.
   * - ``package``
     - On the ``main`` branch only: builds the Docker image (multi-arch
       ``linux/amd64`` and ``linux/arm64``) and pushes it to Docker Hub with
       two tags: the commit SHA and ``latest``.

Continuous deployment
^^^^^^^^^^^^^^^^^^^^^

The CD workflow (``.github/workflows/cd.yml``) triggers when the CI
workflow completes successfully on the ``main`` branch. Its single ``deploy``
job calls the Render API to deploy the image tagged with the commit SHA:

.. code-block:: bash

   curl -fsS -X POST \
     "https://api.render.com/v1/services/${RENDER_SERVICE_ID}/deploys" \
     -H "Authorization: Bearer ${RENDER_API_KEY}" \
     -H "Content-Type: application/json" \
     -d '{"image": "<DOCKERHUB_USERNAME>/oc-lettings:<commit-sha>"}'

Because each image is tagged with its commit SHA, any previous version can be
redeployed by triggering a deploy with the corresponding tag (rollback).

Docker image
^^^^^^^^^^^^

The ``Dockerfile`` is based on ``python:3.13-slim``, installs
``requirements.txt``, copies the sources and starts the development server on
port 8000 (or ``$PORT`` if defined). The ``.env`` file is **not** copied into
the image (see ``.dockerignore``): configuration must be provided through
environment variables at runtime.

Configuration and secrets
^^^^^^^^^^^^^^^^^^^^^^^^^

Both workflows read their configuration from GitHub Actions secrets:

.. list-table::
   :header-rows: 1

   * - Secret
     - Used by
     - Description
   * - ``SECRET_KEY``
     - CI, CD, runtime
     - Django secret key.
   * - ``DEBUG``
     - CI, CD, runtime
     - Debug flag (``False`` in production).
   * - ``ALLOWED_HOSTS``
     - CI, CD, runtime
     - Comma-separated list of served hostnames.
   * - ``CSRF_TRUSTED_ORIGINS``
     - CI, CD, runtime
     - Comma-separated list of trusted HTTPS origins for POST requests
       (e.g. ``https://my-app.onrender.com``). Required on Render: the
       proxy forwards requests to Django over HTTP, so without this
       setting the admin login fails CSRF origin checking.
   * - ``SENTRY_DSN``
     - CI, CD, runtime
     - Sentry DSN for error monitoring.
   * - ``DOCKERHUB_USERNAME`` / ``DOCKERHUB_TOKEN``
     - CI (package)
     - Docker Hub credentials used to push the image.
   * - ``RENDER_SERVICE_ID`` / ``RENDER_API_KEY``
     - CD
     - Render service identifier and API key used to trigger deploys.

Running the image locally
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   docker pull <DOCKERHUB_USERNAME>/oc-lettings:latest
   docker run -d --name oc-lettings -p 8000:8000 \
     -e SECRET_KEY="local-test-key" \
     -e DEBUG="True" \
     -e ALLOWED_HOSTS="localhost,127.0.0.1" \
     <DOCKERHUB_USERNAME>/oc-lettings:latest

Monitoring
^^^^^^^^^^

Errors and custom metrics are collected by Sentry (see
:ref:`interfaces <interfaces>` for the list of emitted metrics). The
``/sentry-debug/`` route raises a deliberate exception to validate the
integration after each deployment.

Operations procedures
^^^^^^^^^^^^^^^^^^^^^

* **Apply schema changes:** push the new migrations; they are applied with
  ``python manage.py migrate`` on the target environment.
* **Back up the database:** copy the ``oc-lettings-site.sqlite3`` file
  (SQLite single-file database).
* **Rollback:** trigger a Render deploy with the image tag of a previous
  commit SHA (images are kept on Docker Hub).
* **Rotate secrets:** update the GitHub Actions secrets, then redeploy so the
  new values are injected.
