from django.shortcuts import render
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import registration
from django.http import HttpResponse
# Create your views here.
def index(request):
    registrations = registration.objects.all()
    
    return render(request, 'main.html', {'registrations': registrations})

def generate_pdf(request):
    # Fetch data from the database
    registrations = registration.objects.all()
    
    # Load the template
    template = get_template('generate_pdf.html')
    
    # Define context
    context = {
        'registrations': registrations,
    }
    
    # Render the template with context
    html = template.render(context)
    
    # Create a PDF response
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'filename="registrations.pdf"'
    
    # Create PDF
    pisa_status = pisa.CreatePDF(html, dest=response)
    
    # If there's an error, show it
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    
    return response
