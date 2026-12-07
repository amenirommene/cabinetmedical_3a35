from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm
# Create your views here.
class UpdateAppointment(UpdateView):
    model = Appointment
    fields = ['doctor','patient','appointment_date', 'reason']
    #context_object_name = "listpatients"
    template_name = "AppointmentApp/form_appointment.html"
  #  success_url = reverse_lazy('appointment-list')  # Redirige vers la liste des rendez-vous après la mise à jour

class CreateAppointment(CreateView):
    model = Appointment
    #fields = ['doctor','patient','appointment_date', 'reason']
    form_class= AppointmentForm
    #context_object_name = "listpatients"
    template_name = "AppointmentApp/form_appointment.html"
    success_url = reverse_lazy('list_appointments')  # Redirige vers la liste des rendez-vous après la mise à jour
    
class ListAppointment(ListView):
    queryset = Appointment.objects.all().select_related('doctor', 'patient') 
    context_object_name = "listappointments"
    template_name = "AppointmentApp/list_appointment.html"