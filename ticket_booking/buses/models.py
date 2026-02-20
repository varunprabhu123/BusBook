from django.db import models

# Create your models here.
class Bus(models.Model):
    name=models.CharField(max_length=100)
    number=models.CharField(max_length=20)
    seat_count=models.PositiveIntegerField()

class Trip(models.Model):
    bus=models.ForeignKey(Bus, on_delete=models.CASCADE)
    origin=models.CharField(max_length=100)
    destination=models.CharField(max_length=100)
    date=models.DateField()
    time=models.TimeField()
    price=models.DecimalField(max_digits=8,decimal_places=2)