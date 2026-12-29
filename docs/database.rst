.. _database:

Database and Data Models
------------------------

Database engine
^^^^^^^^^^^^^^^

The application uses **SQLite** (see ``DATABASES`` in
``oc_lettings_site/settings.py``). The database is stored in a single file,
``oc-lettings-site.sqlite3``, at the repository root. A pre-filled database is
shipped with the project; the schema can be recreated at any time with:

.. code-block:: bash

   python manage.py migrate

Data models
^^^^^^^^^^^

Three business models are defined, spread over two applications. They rely on
the built-in ``django.contrib.auth`` models (notably ``User``).

Address (``lettings`` app)
""""""""""""""""""""""""""

Postal address of a letting. Database table: ``lettings_address``.

.. list-table::
   :header-rows: 1

   * - Field
     - Type
     - Constraints
     - Description
   * - ``id``
     - ``AutoField``
     - primary key
     - Internal identifier.
   * - ``number``
     - ``PositiveIntegerField``
     - ``MaxValueValidator(9999)``
     - House number (at most 4 digits).
   * - ``street``
     - ``CharField(64)``
     - required
     - Street name.
   * - ``city``
     - ``CharField(64)``
     - required
     - City name.
   * - ``state``
     - ``CharField(2)``
     - ``MinLengthValidator(2)``
     - Two-letter state code.
   * - ``zip_code``
     - ``PositiveIntegerField``
     - ``MaxValueValidator(99999)``
     - ZIP code (at most 5 digits).
   * - ``country_iso_code``
     - ``CharField(3)``
     - ``MinLengthValidator(3)``
     - Three-letter ISO country code.

Letting (``lettings`` app)
""""""""""""""""""""""""""

A rental property. Database table: ``lettings_letting``.

.. list-table::
   :header-rows: 1

   * - Field
     - Type
     - Constraints
     - Description
   * - ``id``
     - ``AutoField``
     - primary key
     - Internal identifier.
   * - ``title``
     - ``CharField(256)``
     - required
     - Title of the letting.
   * - ``address``
     - ``OneToOneField(Address)``
     - ``on_delete=CASCADE``
     - Address of the property. Each letting has exactly one address and each
       address belongs to at most one letting.

Profile (``profiles`` app)
""""""""""""""""""""""""""

Extension of the built-in Django user. Database table: ``profiles_profile``.

.. list-table::
   :header-rows: 1

   * - Field
     - Type
     - Constraints
     - Description
   * - ``id``
     - ``AutoField``
     - primary key
     - Internal identifier.
   * - ``user``
     - ``OneToOneField(User)``
     - ``on_delete=CASCADE``
     - Link to the built-in Django user. Deleting the user deletes the profile.
   * - ``favorite_city``
     - ``CharField(64)``
     - ``blank=True``
     - Favorite city of the user (optional).

Relationships
^^^^^^^^^^^^^

.. code-block:: text

   auth.User  1 <-> 0..1  Profile   (profiles_profile.user)
   Address    1 <-> 0..1  Letting   (lettings_letting.address)

Both relationships are one-to-one with ``on_delete=CASCADE``: deleting the
referenced row deletes the dependent row.

Migrations
^^^^^^^^^^

Schema changes are versioned with Django migrations (``lettings/migrations/``
and ``profiles/migrations/``). After pulling new migrations, apply them with:

.. code-block:: bash

   python manage.py migrate
