from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import Doctor, Patient
from django.views.generic import DetailView, ListView
# Create your views here.
#=========================Function based views ========================================
def bonjour(request):
    return HttpResponse("Hello")

def bonjour3a(request, classe):
    return HttpResponse("Bonjour " + classe)

def list_doctors(request):
    doctors = Doctor.objects.all()
    return render(request,"AccountApp/doctors/list_doctors.html", {'var1':"3a35", 'var2':"3a36", 'listdoctors': doctors})

def details_doctor(request,doctor_id):
    try:
        doctor = Doctor.objects.get(pk=doctor_id)
    except Doctor.DoesNotExist:  
        raise Http404("Ce médecin n'existe pas")
    
    return render(request,"AccountApp/doctors/details_doctor.html", {"doctor":doctor})

def home(request):
    return render(request, "AccountApp/home.html")

def register(request):
    if request.method == 'POST':
        # Handle form submission and user creation logic here
        pass
    return render(request, 'AccountApp/register.html')
#=============================Class Based Generic views============================================
    
class ListDoctorsListView(ListView):
    model = Doctor
    context_object_name = "listdoctors"
    template_name = "AccountApp/doctors/list_doctors.html"
    
class DetailsDoctorsDetailsView(DetailView):
    model = Doctor
    context_object_name = "doctor"
    template_name = "AccountApp/doctors/details_doctor.html"

class ListPatientsListView(ListView):
    model = Patient
    context_object_name = "listpatients"
    template_name = "AccountApp/patients/list_patients.html"
    
