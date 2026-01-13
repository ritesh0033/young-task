from django.contrib import admin
from .models import Address, Organization

# ================================
# Address Admin
# ================================
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('province', 'district', 'municipality')
    search_fields = ('province', 'district', 'municipality')


# ================================
# Inline for Organization to edit Address directly
# ================================
class AddressInline(admin.StackedInline):  # TabularInline is also possible
    model = Organization.address.field.remote_field.model  # get related model of FK
    extra = 0
    max_num = 1  # only allow one address per organization
    can_delete = False  # prevent deleting address from here


# ================================
# Organization Admin
# ================================
@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number', 'email', 'get_address')
    search_fields = ('name', 'contact_number', 'email', 'address__province', 'address__district', 'address__municipality')
    list_filter = ('address__province', 'address__district', 'address__municipality')

    # Optional: show address as string
    def get_address(self, obj):
        return obj.address
    get_address.short_description = 'Address'

    # Optional: allow inline editing of address
    # inlines = [AddressInline]  # uncomment if you want inline edit
