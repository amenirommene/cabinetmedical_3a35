from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def bonjour3a(request, classe):
    return HttpResponse("Bonjour " + classe)

def list_doctors(request):
    return render(request,"AccountApp/list_doctors.html", {'var1':"3a35"})