from django.shortcuts import render
from django.views.generic import UpdateView

from AppointmentApp.models import Appointment

# Create your views here.
class UpdateAppointment(UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']
    #context_object_name = "listpatients"
    template_name = "AppointmentApp/form_appointment.html"
    #success_url = "/admin/AppointmentApp/appointment/"  # Redirige vers la liste des rendez-vous après la mise à jour
