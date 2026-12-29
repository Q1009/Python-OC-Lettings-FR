.. _interfaces:

Programming Interfaces
----------------------

The application exposes two kinds of interfaces: the **HTTP interface**
(URL routes and views) consumed by browsers, and the **Python interface**
(view functions and models) consumed by the Django framework and the tests.

HTTP routes
^^^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - URL
     - Route name
     - View
     - Template
     - Description
   * - ``/``
     - ``index``
     - ``oc_lettings_site.views.index``
     - ``index.html``
     - Home page.
   * - ``/admin/``
     - ``admin:*``
     - Django admin site
     - admin templates
     - Back-office (authentication required).
   * - ``/lettings/``
     - ``lettings:index``
     - ``lettings.views.index``
     - ``lettings/index.html``
     - List of all lettings.
   * - ``/lettings/<id>/``
     - ``lettings:letting``
     - ``lettings.views.letting``
     - ``lettings/letting.html``
     - Detail page of one letting. Returns 404 if the id does not exist.
   * - ``/profiles/``
     - ``profiles:index``
     - ``profiles.views.index``
     - ``profiles/index.html``
     - List of all profiles.
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - ``profiles.views.profile``
     - ``profiles/profile.html``
     - Detail page of one profile. Returns 404 if the username does not exist.
   * - ``/sentry-debug/``
     - ``trigger_error``
     - ``oc_lettings_site.views.trigger_error``
     - none
     - Deliberately raises an exception to test the Sentry integration.

Routes are declared in ``oc_lettings_site/urls.py`` (root configuration) and
in the ``urls.py`` module of each application, under the ``lettings`` and
``profiles`` namespaces.

Views
^^^^^

Each view is a plain Python function with the signature
``view(request, ...) -> HttpResponse``:

.. list-table::
   :header-rows: 1

   * - Function
     - Signature
     - Behavior
   * - ``oc_lettings_site.views.index``
     - ``index(request)``
     - Renders the home page.
   * - ``oc_lettings_site.views.trigger_error``
     - ``trigger_error(request)``
     - Raises ``ZeroDivisionError`` (Sentry integration test).
   * - ``lettings.views.index``
     - ``index(request)``
     - Renders all lettings; emits Sentry metrics.
   * - ``lettings.views.letting``
     - ``letting(request, letting_id)``
     - Renders one letting with its address, logs the visit to Sentry, or
       raises ``Http404``.
   * - ``profiles.views.index``
     - ``index(request)``
     - Renders all profiles; emits Sentry metrics.
   * - ``profiles.views.profile``
     - ``profile(request, username)``
     - Renders one profile, logs the visit to Sentry, or raises ``Http404``.

Templates
^^^^^^^^^

.. list-table::
   :header-rows: 1

   * - Template
     - Purpose
   * - ``templates/base.html``
     - Base layout (navigation, static assets) extended by all pages.
   * - ``templates/index.html``
     - Home page.
   * - ``templates/lettings/index.html``
     - Lettings list.
   * - ``templates/lettings/letting.html``
     - Letting detail.
   * - ``templates/profiles/index.html``
     - Profiles list.
   * - ``templates/profiles/profile.html``
     - Profile detail.
   * - ``templates/404.html`` / ``templates/500.html``
     - Custom error pages.

Monitoring interface (Sentry)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The views emit custom telemetry through ``sentry-sdk``:

.. list-table::
   :header-rows: 1

   * - Metric / event
     - Type
     - Emitted by
   * - ``lettings.index.views`` / ``profiles.index.views``
     - counter
     - Index views (page view count).
   * - ``lettings.total_count`` / ``profiles.total_count``
     - gauge
     - Index views (number of rows in the database).
   * - ``lettings.index.query_time`` / ``profiles.index.query_time``
     - distribution (ms)
     - Index views (database query duration).
   * - ``lettings.index.response_time`` / ``profiles.index.response_time``
     - distribution (ms)
     - Index views (total processing time).
   * - ``Letting detail page visited`` / ``Profile detail page visited``
     - message event
     - Detail views (each visit, with extra context).
   * - exceptions
     - error event
     - Automatically, plus explicit ``capture_exception`` calls when a
       detail page raises ``Http404``.

Administration interface
^^^^^^^^^^^^^^^^^^^^^^^^

The Django admin site (``/admin/``) exposes CRUD operations on ``Address``
and ``Letting`` (registered in ``lettings/admin.py`` with all fields
displayed in the list view) and on ``Profile`` (registered in
``profiles/admin.py``), as well as on the built-in users and groups. Access
requires a staff account created with ``python manage.py createsuperuser``.
