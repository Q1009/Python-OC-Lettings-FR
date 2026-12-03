"""Tests for the site root URLs."""

from django.urls import resolve, reverse


def test_oc_lettings_site_index_url_reverse():
    """Test that reversing 'index' returns '/'.

    :raises AssertionError: If the reversed path does not match '/'.
    """
    path = reverse("index")
    assert path == "/"


def test_oc_lettings_site_index_url_resolve():
    """Test that resolving '/' matches the 'index' view.

    :raises AssertionError: If the resolved view name is not 'index'.
    """
    match = resolve("/")
    assert match.view_name == "index"


def test_lettings_urls_included():
    """Test that '/lettings/' resolves to the 'lettings:index' view.

    :raises AssertionError: If the resolved view name is not 'lettings:index'.
    """
    match = resolve("/lettings/")
    assert match.view_name == "lettings:index"


def test_profiles_urls_included():
    """Test that '/profiles/' resolves to the 'profiles:index' view.

    :raises AssertionError: If the resolved view name is not 'profiles:index'.
    """
    match = resolve("/profiles/")
    assert match.view_name == "profiles:index"


def test_admin_url_resolve():
    """Test that '/admin/' resolves to the 'admin:index' view.

    :raises AssertionError: If the resolved view name is not 'admin:index'.
    """
    match = resolve("/admin/")
    assert match.view_name == "admin:index"
