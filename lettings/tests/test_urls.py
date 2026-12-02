import pytest
from django.urls import resolve, reverse

from lettings.models import Address, Letting


def test_letting_index_url_reverse():
    path = reverse('lettings:index')
    assert path == '/lettings/'

def test_letting_index_url_resolve():
    match = resolve('/lettings/')
    assert match.view_name == 'lettings:index'

@pytest.mark.django_db
def test_letting_letting_url():
    address = Address.objects.create(
        number=10,
        street='Main Street',
        city='Springfield',
        state='IL',
        zip_code=62701,
        country_iso_code='USA',
    )
    Letting.objects.create(id=2, title='Cozy flat', address=address)

    letting = Letting.objects.get(id=2)

    path = reverse('lettings:letting', kwargs={'letting_id': letting.id})
    assert path == '/lettings/2/'

    match = resolve(path)
    assert match.view_name == 'lettings:letting'
    assert match.kwargs == {'letting_id': 2}