import pytest

from lettings.models import Address, Letting


@pytest.mark.django_db
def test_address_model():
    address = Address.objects.create(
        number=10,
        street='Main Street',
        city='Springfield',
        state='IL',
        zip_code=62701,
        country_iso_code='USA',
    )
    expected_value = "10 Main Street"
    assert str(address) == expected_value

@pytest.mark.django_db
def test_letting_model():
    address = Address.objects.create(
        number=10,
        street='Main Street',
        city='Springfield',
        state='IL',
        zip_code=62701,
        country_iso_code='USA',
    )
    letting = Letting.objects.create(id=2, title='Cozy flat', address=address)
    expected_value = "Cozy flat"
    assert str(letting) == expected_value