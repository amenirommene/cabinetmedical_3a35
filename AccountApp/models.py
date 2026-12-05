from django.db import models

# Create your models here.
from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator
from django.contrib.auth.models import AbstractUser
from django.utils import timezone 
from django.core.exceptions import ValidationError
# ======================= Validators réutilisables =======================

phone_validator = RegexValidator(  
    regex=r'^\d{8}$', 
    message="Le téléphone doit contenir exactement 8 chiffres.",  
    code="invalid_phone"
)  

cin_validator = RegexValidator(  # Validator pour le numéro de CIN du patient
    regex=r'^\d{8}$',  # Le CIN tunisien est composé d'exactement 8 chiffres
    message="Le CIN doit contenir exactement 8 chiffres.",  # Message d'erreur du CIN
    code="invalid_cin"
)
#==============méthode============

def validate_past_date(value):  
    if value >= timezone.localdate(): 
        raise ValidationError( 
            "La date de naissance doit être antérieure à la date du jour."  
        ) 
# Create your models here.
class User(AbstractUser):  # Notre modèle utilisateur hérite de AbstractUser (déclaré dans AUTH_USER_MODEL)
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"


class Speciality(models.Model):
    name = models.CharField(max_length=50)
    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"
    def __str__(self):
        return  f"Dr {self.id} {self.name}"
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[cin_validator])
    phone = models.CharField(max_length=8,validators=[phone_validator])
    birth_date = models.DateField(blank=True, null=True, validators=[validate_past_date])  # Validation de la date de naissance
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return self.national_id
    
class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
    phone = models.CharField(max_length=8,validators=[RegexValidator(  
    regex=r'^\d{8}$',  # ^ = début, \d{8} = exactement 8 chiffres, $ = fin
    message="Le téléphone doit contenir exactement 8 chiffres.",  
    code="invalid_phone"
)  ])
    specialities = models.ManyToManyField(Speciality, related_name='doctors')
    class Meta:
        verbose_name = "Docteur"
        verbose_name_plural = "Docteurs"
    def __str__(self):
        return f"Dr {self.first_name} {self.last_name}"




