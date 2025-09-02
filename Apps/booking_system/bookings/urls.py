from django.urls import path
from . import views

urlpatterns = [
    
    path('bookings/', views.book_appointment, name='bookings'),
]
