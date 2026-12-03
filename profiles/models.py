"""Models for the profiles app."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """User profile with a favorite city.

    :ivar user: The user this profile belongs to.
    :vartype user: OneToOneField
    :ivar favorite_city: The user's favorite city, up to 64 characters. Optional.
    :vartype favorite_city: CharField
    """

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Return the string representation of the profile.

        :return: The username of the associated user.
        :rtype: str
        """
        return self.user.username
