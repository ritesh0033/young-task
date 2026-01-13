from rest_framework import serializers
from organization .models import Organization,Address

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

class OrganizationSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)
    address_id = serializers.PrimaryKeyRelatedField(
        queryset=Address.objects.all(),
        source='address',
        write_only=True
    )

    class Meta:
        model = Organization
        fields = [
            'id',
            'name',
            'contact_number',
            'email',
            'address',
            'address_id',
            'created_at',
            'updated_at'
        ]
