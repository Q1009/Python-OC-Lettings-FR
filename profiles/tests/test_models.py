"""Tests for the profiles models."""

import pytest
from django.contrib.auth.models import User

from profiles.models import Profile


@pytest.mark.django_db
def test_profile_profile_url():
    """Test that Profile.__str__ returns the username of the associated user.
    """
    user = User.objects.create_user(username="jdoe", password="secret123")
    profile = Profile.objects.create(user=user, favorite_city="Paris")
    expected_value = "jdoe"
    assert str(profile) == expected_value
