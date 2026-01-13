from rest_framework import serializers
from organization .models import Organization,Address

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

class OrganizationSerializer(serializers.ModelSerializer):
    address = AddressSerializer()   
    class Meta:
        model = Organization
        fields = '__all__'          