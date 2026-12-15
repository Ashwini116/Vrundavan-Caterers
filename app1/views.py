from django.shortcuts import render, redirect
from .models import Booking

def home(request):
    return render(request, 'home.html')

def booking(request):
    if request.method == "POST":
        Booking.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            event_type=request.POST['event'],
            date=request.POST['date'],
            guests=request.POST['guests'],
            message=request.POST['message']
        )
        return redirect('home')

    return render(request, 'booking.html')

def gallery(request):
    return render(request, 'gallery.html')