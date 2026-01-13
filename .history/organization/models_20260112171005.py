from django.db import models



class Addresss(models.Model):
    provience = models.CharField(max_length=20)
    district = models.CharField(max_length=20)
    municipality = models.CharField(max_length=20)

    def __str__(self):
        return self.provience

class TimeStamp(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Organization(models.Model):
    name = models.CharField(max_length=20)
    address = models.ForeignKey(Addresss, on_delete=models.CASCADE)
    contact = models.CharField(max_length=10)

    def __str__(self):
        return self.name
