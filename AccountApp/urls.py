from django.urls import path, include
from . import views
urlpatterns = [
    path('bonjour/', views.bonjour,name="bonjour_route"),
    path('bonjour/<str:classe>', views.bonjour3a,name="bonjour3a_route"),
    path('doctors/', views.list_doctors, name="list_doctors"),
    path('doctors/listview', views.ListDoctorsListView.as_view(), name="list_doctors_listview"),
    path('patients/listview', views.ListPatientsListView.as_view(), name="list_patients_listview"),
    path('details/<int:doctor_id>',views.details_doctor, name="details_doctors"),
    path('detailsview/<int:pk>',views.DetailsDoctorsDetailsView.as_view(), name="details_doctors_view"),
  
]
