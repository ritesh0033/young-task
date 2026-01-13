from rest_framework import serializers
from organization.models import Organization, Address


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['province', 'district', 'municipality']  # ❌ id removed


class OrganizationSerializer(serializers.ModelSerializer):
    # Read-only full address (without id)
    address = AddressSerializer(read_only=True)

    # Write-only address selector
    address_id = serializers.PrimaryKeyRelatedField(
        queryset=Address.objects.all(),
        source='address',
        write_only=True
    )

    class Meta:
        model = Organization
        fields = [
            'id',              # keep Organization id (recommended)
            'name',
            'contact_number',
            'email',
            'address',         # response
            'address_id',      # request
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['created_at', 'updated_at']
