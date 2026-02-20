from django.shortcuts import render,redirect,get_object_or_404
from .models import Trip
from bookings.models import Booking
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now

# Create your views here.
def trip_view(request):
    trip=Trip.objects.all()
    return render(request,'home.html',{"trips":trip})

@login_required
def book_trip(request, trip_id):  
    trip = get_object_or_404(Trip, id=trip_id)
    if request.method == "POST":
        seat = int(request.POST['seats'])
        total_price=seat*float(trip.price)
        bus=trip.bus
        bus.seat_count -= seat
        bus.save()
        booking = Booking.objects.create(
            user=request.user,
            trip=trip,
            seat_booked=seat,
            Booking_time=now(),  # ✅ auto captured anyway, but good for clarity
            total_price=int(total_price)
        )
        return redirect("generate_pdf", booking_id=booking.id)  # ✅ pass to pdf
    return render(request, 'book_trip.html', {"trip": trip})
