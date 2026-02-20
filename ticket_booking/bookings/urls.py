from django.urls import path 
from . import views 
from buses.views import book_trip

urlpatterns = [ 
path('book/<int:trip_id>/', book_trip, name='book_trip'),
path('ticket/<int:booking_id>/pdf/', views.generate_pdf, name='generate_pdf'),
] 