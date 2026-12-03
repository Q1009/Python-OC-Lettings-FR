"""Tests for the site navigation flow."""

import pytest
from django.contrib.auth.models import User
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from lettings.models import Address, Letting
from profiles.models import Profile


@pytest.mark.django_db
def test_navigation_flow_with_letting_and_profile():
    """Test the full navigation flow: home, lettings list,
    letting detail, profiles list and profile detail.

    Creates a letting and a profile, then follows the flow:
    home -> lettings -> letting detail -> home -> profiles -> profile detail.

    :raises AssertionError: If any page does not return 200,
    does not use the expected template or misses the expected content.
    """
    # Test Data
    address = Address.objects.create(
        number=10,
        street="Main Street",
        city="Springfield",
        state="IL",
        zip_code=62701,
        country_iso_code="USA",
    )
    letting = Letting.objects.create(title="Cozy flat", address=address)
    user = User.objects.create_user(
        username="jdoe",
        password="secret123",
        first_name="John",
        last_name="Doe",
        email="jdoe@example.com",
    )
    Profile.objects.create(user=user, favorite_city="Paris")

    client = Client()

    # 1. Home page
    response = client.get(reverse("index"))
    assert response.status_code == 200
    assertTemplateUsed(response, "index.html")
    assert b"Lettings" in response.content
    assert b"Profiles" in response.content

    # 2. Lettings page
    response = client.get(reverse("lettings:index"))
    assert response.status_code == 200
    assertTemplateUsed(response, "lettings/index.html")
    assert b"Cozy flat" in response.content

    # 3. Letting detail page
    response = client.get(
        reverse("lettings:letting", kwargs={"letting_id": letting.id})
    )
    assert response.status_code == 200
    assertTemplateUsed(response, "lettings/letting.html")
    assert b"Cozy flat" in response.content
    assert b"Main Street" in response.content

    # 4. Back to home page
    response = client.get(reverse("index"))
    assert response.status_code == 200

    # 5. Profiles page
    response = client.get(reverse("profiles:index"))
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/index.html")
    assert b"jdoe" in response.content

    # 6. Profile detail page
    response = client.get(reverse("profiles:profile", kwargs={"username": "jdoe"}))
    assert response.status_code == 200
    assertTemplateUsed(response, "profiles/profile.html")
    assert b"jdoe" in response.content
    assert b"Paris" in response.content
