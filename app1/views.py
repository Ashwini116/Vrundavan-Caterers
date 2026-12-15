from django.shortcuts import render, redirect
from .models import Booking

def home(request):
    return render(request, 'home.html')


from django.shortcuts import render, redirect
from urllib.parse import quote
from .models import Booking


def booking(request):
    if request.method == "POST":

        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        event = request.POST.get('event', '')
        date = request.POST.get('date', '')
        guests = request.POST.get('guests') or None
        location = request.POST.get('location', '')
        message = request.POST.get('message', '')

        # Save enquiry in database
        Booking.objects.create(
            name=name,
            phone=phone,
            event_type=event,
            date=date,
            guests=guests,
            message=message
        )

        # Prepare WhatsApp message
        whatsapp_message = f"""
🌿 *NEW BOOKING ENQUIRY*
*Vrundavan Caterers*

👤 Name: {name}
📞 Phone: {phone}
🎉 Event: {event}
📅 Date: {date}
👥 Guests: {guests or 'Not specified'}
📍 Location: {location or 'Not specified'}

📝 Requirements:
{message or 'No additional requirements'}

Please contact the customer.
"""

        # Replace with your WhatsApp number
        whatsapp_number = "918390436166"

        whatsapp_url = (
            f"https://wa.me/{whatsapp_number}"
            f"?text={quote(whatsapp_message)}"
        )

        return redirect(whatsapp_url)

    return render(request, 'booking.html')


def gallery(request):
    return render(request, 'gallery.html')
