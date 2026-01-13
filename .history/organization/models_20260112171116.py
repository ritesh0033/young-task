from django.db import models

# Abstract base model for timestamps
class TimeStamp(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


# Address model for province, district, municipality
class Address(models.Model):
    province = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    municipality = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.province}, {self.district}, {self.municipality}"


# Organization model for SMEs, BDSPs, Banks, etc.
class Organization(TimeStamp):
    name = models.CharField(max_length=100)
    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True)
    contact_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.name
