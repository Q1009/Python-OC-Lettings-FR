"""URL configuration for the OC Lettings site.

Maps the site views and includes the app URL configurations:
"""

from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("admin/", admin.site.urls),
    path("lettings/", include("lettings.urls", namespace="lettings")),
    path("profiles/", include("profiles.urls", namespace="profiles")),
    path("sentry-debug/", views.trigger_error, name="trigger_error"),
]
