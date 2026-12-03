"""Tests for the lettings views."""

import pytest
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed

from lettings.models import Address, Letting


@pytest.mark.django_db
def test_index_view():
    """Index view returns 200 and renders 'lettings/index.html'."""
    client = Client()
    path = reverse("lettings:index")
    response = client.get(path)
    assert response.status_code == 200
    assertTemplateUsed(response, "lettings/index.html")


@pytest.mark.django_db
def test_letting_view():
    """Letting view returns 200, renders 'lettings/letting.html'
    and shows the letting and its address."""
    client = Client()
    address = Address.objects.create(
        number=10,
        street="Main Street",
        city="Springfield",
        state="IL",
        zip_code=62701,
        country_iso_code="USA",
    )
    letting = Letting.objects.create(id=2, title="Cozy flat", address=address)
    path = reverse("lettings:letting", kwargs={"letting_id": letting.id})
    response = client.get(path)
    content = response.content.decode()

    assert "Cozy flat" in content
    assert "10 Main Street" in content
    assert "Springfield, IL 62701" in content
    assert response.status_code == 200
    assertTemplateUsed(response, "lettings/letting.html")
