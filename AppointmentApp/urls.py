from django.urls import path

from . import views
urlpatterns = [
    path('list/', views.ListAppointment.as_view(), name='list_appointments'),
    path('create/', views.CreateAppointment.as_view(), name='create_appointment'),
    path('update/<int:pk>/', views.UpdateAppointment.as_view(), name='update_appointment'),
]