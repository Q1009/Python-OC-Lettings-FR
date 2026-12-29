.. _quick_start:

Quick Start Guide
-----------------

This guide takes you from a fresh clone to a running site in a few commands.
Detailed explanations for each step are given in the
:ref:`installation <installation>` section.

Run the site locally (macOS / Linux)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   git clone https://github.com/<your-organization>/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

Create the ``.env`` file (see :ref:`installation <installation>`), then:

.. code-block:: bash

   python manage.py runserver

Open http://localhost:8000 in a browser. The admin back-office is available
at http://localhost:8000/admin.

Verify the installation
^^^^^^^^^^^^^^^^^^^^^^^

Run the test suite and the linter:

.. code-block:: bash

   pytest
   flake8

Run with Docker
^^^^^^^^^^^^^^^

Build and run the image locally:

.. code-block:: bash

   docker build -t oc-lettings .
   docker run -d --name oc-lettings -p 8000:8000 \
     -e SECRET_KEY="local-test-key" \
     -e DEBUG="True" \
     -e ALLOWED_HOSTS="localhost,127.0.0.1" \
     oc-lettings

Or pull the published image instead of building it:

.. code-block:: bash

   docker pull <DOCKERHUB_USERNAME>/oc-lettings:latest
   docker run -d --name oc-lettings -p 8000:8000 \
     -e SECRET_KEY="local-test-key" \
     -e DEBUG="True" \
     -e ALLOWED_HOSTS="localhost,127.0.0.1" \
     <DOCKERHUB_USERNAME>/oc-lettings:latest

``SECRET_KEY`` and ``ALLOWED_HOSTS`` are mandatory: the application crashes
without them (the ``.env`` file is not copied into the image). Any value works
locally; do not reuse the production key.
