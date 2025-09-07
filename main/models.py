from django.db import models
from django.contrib.auth.models import User
import datetime

# Create your models here.

class Profile(models.Model):
    USER_TYPES = [
        ('student', 'Student'),
        ('client', 'Client'),
        ('admin', 'Admin'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPES)

class Advertisement(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    discount = models.CharField(max_length=50, blank=True)
    banner = models.ImageField(upload_to='ads/', blank=True)
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.title

from django.db import models

class Flight(models.Model):
    airline = models.CharField(max_length=100)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_date = models.DateField()
    departure_time = models.TimeField(default=datetime.time(0, 0))
    duration = models.IntegerField(help_text="In minutes")
    price = models.DecimalField(max_digits=8, decimal_places=2)
    baggage = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.airline} ({self.origin} → {self.destination})"


