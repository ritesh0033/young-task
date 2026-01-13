from rest_framework import serializers
from organization .models import Organization,Address

class cAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

class         