"""Tests for the profiles URLs."""

import pytest
from django.contrib.auth.models import User
from django.urls import resolve, reverse

from profiles.models import Profile


def test_profile_index_url_reverse():
    """Test that reversing 'profiles:index' returns '/profiles/'.

    :raises AssertionError: If the reversed path does not match '/profiles/'.
    """
    path = reverse("profiles:index")
    assert path == "/profiles/"


def test_profile_index_url_resolve():
    """Test that resolving '/profiles/' matches the 'profiles:index' view.

    :raises AssertionError: If the resolved view name is not 'profiles:index'.
    """
    match = resolve("/profiles/")
    assert match.view_name == "profiles:index"


@pytest.mark.django_db
def test_profile_profile_url():
    """Test that reversing and resolving 'profiles:profile' use the username.

    :raises AssertionError: If the path, view name or kwargs do not match the expected values.
    """
    user = User.objects.create_user(username="jdoe", password="secret123")
    profile = Profile.objects.create(user=user, favorite_city="Paris")
    path = reverse("profiles:profile", kwargs={"username": profile.user.username})
    assert path == "/profiles/jdoe/"

    match = resolve(path)
    assert match.view_name == "profiles:profile"
    assert match.kwargs == {"username": "jdoe"}
