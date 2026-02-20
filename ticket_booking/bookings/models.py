from django.db import models
from django.contrib.auth.models import User
from buses.models import Trip
# Create your models here.
class Booking(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    trip=models.ForeignKey(Trip,on_delete=models.CASCADE)
    seat_booked=models.PositiveIntegerField()
    Booking_time=models.DateTimeField(auto_now_add=True)
    total_price=models.PositiveIntegerField(default=0)