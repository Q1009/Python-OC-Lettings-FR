"""Admin configuration for the lettings app."""

from typing import ClassVar

from django.contrib import admin

from lettings.models import Address, Letting


class LettingAdmin(admin.ModelAdmin):
    """Admin for Letting, displaying all model fields in the list view."""

    list_display: ClassVar[list[str]] = [field.name for field in Letting._meta.fields]


class AddressAdmin(admin.ModelAdmin):
    """Admin for Address, displaying all model fields in the list view."""

    list_display: ClassVar[list[str]] = [field.name for field in Address._meta.fields]


admin.site.register(Letting, LettingAdmin)
admin.site.register(Address, AddressAdmin)
