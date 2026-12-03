"""Tests for the site error pages."""

from django.test import Client, RequestFactory, override_settings
from django.views.defaults import server_error
from pytest_django.asserts import assertTemplateUsed


@override_settings(DEBUG=False)
def test_404_page():
    """Test that an unknown URL returns a 404 response rendering '404.html'.

    :raises AssertionError: If the status code, template or
    content does not match the expected values.
    """
    client = Client()
    response = client.get("/this-url-does-not-exist/")
    assert response.status_code == 404
    assertTemplateUsed(response, "404.html")
    assert b"404" in response.content


def test_500_page():
    """Test that the server error view returns a 500 response containing '500'.

    :raises AssertionError: If the status code or content does not match the expected values.
    """
    factory = RequestFactory()
    request = factory.get("/")
    response = server_error(request)
    assert response.status_code == 500
    assert b"500" in response.content
