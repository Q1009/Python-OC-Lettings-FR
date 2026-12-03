"""Models for the lettings app."""

from django.core.validators import MaxValueValidator, MinLengthValidator
from django.db import models


class Address(models.Model):
    """Postal address of a letting.

    :ivar number: House number, at most 4 digits.
    :vartype number: PositiveIntegerField
    :ivar street: Street name, up to 64 characters.
    :vartype street: CharField
    :ivar city: City name, up to 64 characters.
    :vartype city: CharField
    :ivar state: Two-letter state code.
    :vartype state: CharField
    :ivar zip_code: ZIP code, at most 5 digits.
    :vartype zip_code: PositiveIntegerField
    :ivar country_iso_code: Three-letter ISO country code.
    :vartype country_iso_code: CharField
    """

    number = models.PositiveIntegerField(validators=[MaxValueValidator(9999)])
    street = models.CharField(max_length=64)
    city = models.CharField(max_length=64)
    state = models.CharField(max_length=2, validators=[MinLengthValidator(2)])
    zip_code = models.PositiveIntegerField(validators=[MaxValueValidator(99999)])
    country_iso_code = models.CharField(
        max_length=3, validators=[MinLengthValidator(3)]
    )

    class Meta:
        verbose_name = "Adresse"
        verbose_name_plural = "Adresses"

    def __str__(self):
        """Return the string representation of the address.

        :return: House number followed by the street name, e.g. ``10 Main Street``.
        :rtype: str
        """
        return f"{self.number} {self.street}"


class Letting(models.Model):
    """A letting attached to a single address.

    :ivar title: Title of the letting, up to 256 characters.
    :vartype title: CharField
    :ivar address: Address where the letting is located.
    :vartype address: OneToOneField
    """

    title = models.CharField(max_length=256)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        """Return the string representation of the letting.

        :return: The letting title.
        :rtype: str
        """
        return self.title
