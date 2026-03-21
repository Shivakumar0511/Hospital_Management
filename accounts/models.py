

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"



class Admin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Basic Info
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    # Optional
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
    
    

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Basic Info
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    # Photo
    photo = models.ImageField(upload_to='doctors/', null=True, blank=True)

    # Professional Info
    specialization = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(help_text="Years of experience")

    # Hospital Info
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.name}"





class Patient(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Basic Info
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address=models.TextField(blank=True)

    # Photo
    photo = models.ImageField(upload_to='patients/', null=True, blank=True)

    # Medical Info
    medical_history = models.TextField(blank=True)

    # System Info
    created_at = models.DateTimeField(auto_now_add=True)
    
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.name
