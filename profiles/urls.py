"""URL configuration for the profiles app.

Maps the profiles views to their paths:

- ``/profiles/`` -> :func:`profiles.views.index`
- ``/profiles/<username>/`` -> :func:`profiles.views.profile`
"""

from django.urls import path

from profiles import views

app_name = "profiles"

urlpatterns = [
    path("", views.index, name="index"),
    path("<str:username>/", views.profile, name="profile"),
]
