from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AccountApp.models import Doctor, Patient, Speciality, User
from AppointmentApp.admin import AppointmentInline

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations', {
            "fields": (
                'first_name', 'last_name', 'email'
            )
        }),
    )
    
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    search_fields = ('first_name', 'last_name')
    list_display = ('id','last_name', 'first_name', 'license_number', 'phone')
    fieldsets = ('Informations', {
                "fields": (
                    'username','first_name', 'last_name', 'email', 'license_number','specialities'
                )
            }),
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('first_name', 'last_name')
    fieldsets = ('Informations', {
                    "fields": (
                        'username','first_name', 'last_name', 'email', 'national_id'
                    )
                }),
    inlines=[AppointmentInline] # avec Foreignkey
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)