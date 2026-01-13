from django.contrib import admin
from .models import Address, Organization

# Register Address model
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('province', 'district', 'municipality')
    search_fields = ('province', 'district', 'municipality')


# Register Organization model
@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number', 'email', 'address')
    search_fields = ('name', 'contact_number', 'email', 'address__province', 'address__district', 'address__municipality')
