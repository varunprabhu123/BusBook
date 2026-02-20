from django.shortcuts import get_object_or_404,render
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Booking

def generate_pdf(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    template = get_template('pdf_ticket.html')
    html = template.render({
        'booking': booking,
        'trip': booking.trip,
        'user': booking.user,
    })
    response = HttpResponse(content_type='application/pdf')
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('PDF generation failed')
    return response

def home_view(request):
    return render(request,"main_page.html")
