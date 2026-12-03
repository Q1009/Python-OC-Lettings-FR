"""Tests for the profiles views."""

import pytest
from django.contrib.auth.models import User
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from profiles.models import Profile


@pytest.mark.django_db
def test_index_view():
    """Test that the index view returns 200 and renders 'profiles/index.html'.

    :raises AssertionError: If the status code is not 200 or the template is not used.
    """
    client = Client()
    path = reverse("profiles:index")
    response = client.get(path)
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/index.html")


@pytest.mark.django_db
def test_profile_view():
    """Test that the profile view returns 200, renders
    'profiles/profile.html' and shows the user details and favorite city.

    :raises AssertionError: If the content, status code or template does
    not match the expected values.
    """
    client = Client()
    user = User.objects.create_user(
        username="jdoe", password="secret123", first_name="John", last_name="Doe"
    )
    profile = Profile.objects.create(user=user, favorite_city="Paris")
    path = reverse("profiles:profile", kwargs={"username": profile.user.username})
    response = client.get(path)
    content = response.content.decode()

    assert "John" in content
    assert "Doe" in content
    assert "Paris" in content
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/profile.html")
