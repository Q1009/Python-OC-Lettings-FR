.. _usage:

User Guide
----------

Actors
^^^^^^

.. list-table::
   :header-rows: 1

   * - Actor
     - Description
   * - Visitor
     - Anonymous user browsing the catalogs.
   * - Administrator
     - Staff user managing content through the admin back-office.

Use cases
^^^^^^^^^

UC-1 Browse the home page
"""""""""""""""""""""""""

* **Actor:** Visitor.
* **Precondition:** the site is running.
* **Steps:**

  1. Open ``http://localhost:8000/``.

* **Result:** the home page displays links to the lettings and profiles
  catalogs.

UC-2 Browse the lettings catalog
""""""""""""""""""""""""""""""""

* **Actor:** Visitor.
* **Steps:**

  1. Open ``/lettings/`` (or click the "Lettings" entry in the navigation bar).

* **Result:** all lettings are listed; each entry links to its detail page.

UC-3 Consult a letting
""""""""""""""""""""""

* **Actor:** Visitor.
* **Precondition:** at least one letting exists.
* **Steps:**

  1. From ``/lettings/``, click a letting, or open ``/lettings/<id>/`` directly.

* **Result:** the detail page shows the title and the full address of the
  letting. The visit is logged to Sentry.
* **Alternative flow:** an unknown id returns the custom 404 page and the
  exception is reported to Sentry.

UC-4 Browse the profiles catalog
""""""""""""""""""""""""""""""""

* **Actor:** Visitor.
* **Steps:**

  1. Open ``/profiles/`` (or click the "Profiles" entry in the navigation bar).

* **Result:** all profiles are listed by username; each entry links to its
  detail page.

UC-5 Consult a profile
""""""""""""""""""""""

* **Actor:** Visitor.
* **Precondition:** at least one profile exists.
* **Steps:**

  1. From ``/profiles/``, click a username, or open ``/profiles/<username>/``
     directly.

* **Result:** the detail page shows the user information and the favorite
  city. The visit is logged to Sentry.
* **Alternative flow:** an unknown username returns the custom 404 page and
  the exception is reported to Sentry.

UC-6 Manage content
"""""""""""""""""""

* **Actor:** Administrator.
* **Precondition:** a staff account exists (``python manage.py createsuperuser``).
* **Steps:**

  1. Open ``/admin/`` and log in.
  2. Use the *Lettings* and *Profiles* sections to create, edit or delete
     addresses, lettings and profiles.

* **Result:** the changes are immediately visible on the public site.

UC-7 Test error monitoring
""""""""""""""""""""""""""

* **Actor:** Administrator / developer.
* **Precondition:** ``SENTRY_DSN`` is configured.
* **Steps:**

  1. Open ``/sentry-debug/``.

* **Result:** a ``ZeroDivisionError`` is raised and reported to Sentry,
  confirming that the monitoring integration works.
