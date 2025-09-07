from django import forms
from .models import Advertisement
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Flight

class AdvertisementForm(forms.ModelForm):
    class Meta:
        model = Advertisement
        fields = ['title', 'description', 'discount', 'banner']
        
class AdminSignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class StudentSignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        
class ClientSignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']   
        

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['airline', 'origin', 'destination', 'departure_date', 'departure_time', 'duration', 'price', 'baggage']


class FlightSearchForm(forms.Form):
    origin = forms.CharField(max_length=100)
    destination = forms.CharField(max_length=100)
    departure_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
