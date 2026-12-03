import pytest
from django.test import Client
from django.urls import reverse
from pytest_django.asserts import assertTemplateUsed


@pytest.mark.django_db
def test_index_view():
    client = Client()
    path = reverse('index')
    response = client.get(path)
    assert response.status_code == 200
    assertTemplateUsed(response, "index.html")