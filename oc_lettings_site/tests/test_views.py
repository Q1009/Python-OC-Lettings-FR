"""Tests for the site views."""

import pytest
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed


@pytest.mark.django_db
def test_index_view():
    """Test that the home view returns 200 and renders 'index.html'.

    :raises AssertionError: If the status code is not 200 or the template is not used.
    """
    client = Client()
    path = reverse("index")
    response = client.get(path)
    assert response.status_code == 200
    assertTemplateUsed(response, "index.html")
