"""URL configuration for the lettings app.

Maps the lettings views to their paths:

- ``/lettings/`` -> :func:`lettings.views.index`
- ``/lettings/<letting_id>/`` -> :func:`lettings.views.letting`
"""

from django.urls import path

from lettings import views

app_name = "lettings"

urlpatterns = [
    path("", views.index, name="index"),
    path("<int:letting_id>/", views.letting, name="letting"),
]
