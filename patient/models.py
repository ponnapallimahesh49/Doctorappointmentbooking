from django.db import models
from django.contrib.auth.models import AbstractUser
from .manager import customUserManager
from django.contrib.postgres.fields import ArrayField

# Custom User Model
class custom_userModel(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    mobile = models.BigIntegerField(null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = customUserManager()

    def __str__(self):
        return self.email

# Doctor Category Model
class Doctor_category(models.Model):
    category_id = models.BigAutoField(primary_key=True)
    category = models.CharField(max_length=100)
    category_desc = models.CharField(max_length=300, null=True, blank=True)

    def __str__(self):
        return self.category


from django.contrib.postgres.fields import ArrayField
from django.db import models

class Doctor(models.Model):
    

    doctor_name = models.CharField(max_length=200)
    phone_no = models.BigIntegerField(null=True, blank=True)
    degrees = models.CharField(max_length=100)
    category = models.ForeignKey("Doctor_category", on_delete=models.CASCADE)
    from django.contrib.postgres.fields import ArrayField

    available_day = models.CharField(
    max_length=20,
    choices=[
        ("Monday", "Monday"),
        ("Tuesday", "Tuesday"),
        ("Wednesday", "Wednesday"),
        ("Thursday", "Thursday"),
        ("Friday", "Friday"),
        ("Saturday", "Saturday"),
        ("Sunday", "Sunday"),
    ],
    blank=True,
    null=True,
)



    unavailable_Today = models.BooleanField(default=False)

    view_Patient_per_day = models.IntegerField(default=10)  # Set a sensible default


    
    def __str__(self):
        return self.doctor_name


# Appointment Model
class Appointment(models.Model):
    id = models.BigAutoField(primary_key=True)
    patient_name = models.CharField(max_length=100)
    patient_age = models.PositiveSmallIntegerField()
    email = models.ForeignKey(custom_userModel, on_delete=models.CASCADE)
    patient_phone = models.PositiveBigIntegerField(null=True, blank=True)
    address = models.CharField(max_length=300)
    appointment_date = models.DateField()
    appointment_time = models.TimeField(null=True, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    bookTime = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email.email
