from django.urls import path, include
from . import views
urlpatterns = [
    path('bonjour/<str:classe>', views.bonjour3a,name="bonjour_route"),
    path('doctors', views.list_doctors, name="list_doctors")
    
]
