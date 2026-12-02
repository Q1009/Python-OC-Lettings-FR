from django.contrib import admin

from lettings.models import Address, Letting


class LettingAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Letting._meta.fields]


class AddressAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Address._meta.fields]


admin.site.register(Letting, LettingAdmin)
admin.site.register(Address, AddressAdmin)