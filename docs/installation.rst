.. _installation:

Installation
------------

Prerequisites
^^^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Tool
     - Version
     - Notes
   * - Python
     - 3.13
     - Version used by the CI pipeline and the Docker image.
   * - Git
     - any recent version
     - Required to clone the repository.
   * - Docker (optional)
     - any recent version
     - Only required to build or run the container image.

Get the sources
^^^^^^^^^^^^^^^

.. code-block:: bash

   git clone https://github.com/Q1009/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR

Create the virtual environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

macOS / Linux:

.. code-block:: bash

   python -m venv venv
   source venv/bin/activate

Windows (PowerShell):

.. code-block:: powershell

   python -m venv venv
   .\venv\Scripts\Activate.ps1

Install the dependencies
^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   python -m pip install --upgrade pip
   pip install -r requirements.txt

Configure the environment
^^^^^^^^^^^^^^^^^^^^^^^^^

The application reads its configuration from environment variables, loaded
from a ``.env`` file at the repository root (via ``python-dotenv``). Create
this file with the following content:

.. code-block:: bash

   SECRET_KEY=any-long-random-string
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   CSRF_TRUSTED_ORIGINS=
   SENTRY_DSN=

.. list-table::
   :header-rows: 1

   * - Variable
     - Required
     - Description
   * - ``SECRET_KEY``
     - yes
     - Django secret key used to sign session cookies and CSRF tokens.
       The application refuses to start without it.
   * - ``DEBUG``
     - no
     - ``True`` enables debug mode (default). Set to ``False`` in production.
   * - ``ALLOWED_HOSTS``
     - yes
     - Comma-separated list of hostnames the site is allowed to serve.
   * - ``CSRF_TRUSTED_ORIGINS``
     - no
     - Comma-separated list of trusted origins (with the scheme, e.g.
       ``https://my-app.onrender.com``) allowed to send POST requests.
       Required in production when the site is served over HTTPS behind a
       reverse proxy (as on Render): without it, POST requests such as the
       admin login fail with an "Origin checking failed" CSRF error.
       Leave empty for local development.
   * - ``SENTRY_DSN``
     - no
     - Sentry DSN used for error monitoring and custom metrics.
       Leave empty to disable Sentry.

Start the development server
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   python manage.py runserver

The site is then available at http://localhost:8000 and the admin back-office
at http://localhost:8000/admin.
