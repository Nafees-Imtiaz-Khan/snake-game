from django.shortcuts import render
from .forms import AdvertisementForm
from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .models import Advertisement
from .forms import AdminSignupForm
from .models import Profile
from django.contrib.auth import authenticate, login
from .forms import StudentSignupForm
from .forms import ClientSignupForm
from .forms import FlightForm
from .models import Flight


# Home & Auth Pages
def index(request):
    return render(request, 'index.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and user.profile.user_type == 'student':
            login(request, user)
            return redirect('/student/dashboard/')
        else:
            return render(request, 'login-user.html', {'error': 'Invalid credentials or not a student.'})
    return render(request, 'login-user.html')

def login_client(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and user.profile.user_type == 'client':
            login(request, user)
            return redirect('/client/dashboard/')
        else:
            return render(request, 'login-client.html', {'error': 'Invalid credentials or not a client.'})
    return render(request, 'login-client.html')

def login_admin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.profile.user_type == 'admin':
            login(request, user)
            return redirect('/ozzy-admin/dashboard/')
        else:
            return render(request, 'login-admin.html', {'error': 'Invalid credentials or not an admin.'})
    return render(request, 'login-admin.html')

def signup_user(request):
    if request.method == 'POST':
        form = StudentSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.filter(user=user).update(user_type='student')
            login(request, user)
            return redirect('/student/dashboard/')
    else:
        form = StudentSignupForm()
    return render(request, 'signup-user.html', {'form': form})


def signup_client(request):
    if request.method == 'POST':
        form = ClientSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.filter(user=user).update(user_type='client')
            login(request, user)
            return redirect('/client/dashboard/')
    else:
        form = ClientSignupForm()
    return render(request, 'signup-client.html', {'form': form})

def signup_admin(request):
    if request.method == 'POST':
        form = AdminSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.filter(user=user).update(user_type='admin')
            login(request, user)
            return redirect('/ozzy-admin/dashboard/')
    else:
        form = AdminSignupForm()
    return render(request, 'signup-admin.html', {'form': form})

# Student Pages
def student_dashboard(request):
    ads = Advertisement.objects.filter(status='approved')
    return render(request, 'student/dashboard.html', {'ads': ads})

def search_flights(request):
    flights = None
    if request.method == 'POST':
        origin = request.POST.get('origin')
        destination = request.POST.get('destination')
        departure_date = request.POST.get('departure_date')
        sort = request.POST.get('sort')

        flights = Flight.objects.filter(
            origin__iexact=origin,
            destination__iexact=destination,
            departure_date=departure_date
        )

        if sort == 'cheapest':
            flights = flights.order_by('price')
        elif sort == 'duration':
            flights = flights.order_by('duration')
        elif sort == 'time':
            flights = flights.order_by('departure_date')

    return render(request, 'student/search-flights.html', {'flights': flights})



def flight_details(request, flight_id):
    flight = get_object_or_404(Flight, id=flight_id)
    return render(request, 'student/flight-details.html', {'flight': flight})


# Client Pages
def client_dashboard(request):
    return render(request, 'client/dashboard.html')

def create_ad(request):
    if request.method == 'POST':
        form = AdvertisementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/client/dashboard/')
    else:
        form = AdvertisementForm()

    return render(request, 'client/create-ad.html', {'form': form})

def view_performance(request):
    return render(request, 'client/view-performance.html')

# Admin Pages
def admin_dashboard(request):
    ads = Advertisement.objects.filter(status='pending')
    return render(request, 'admin/dashboard.html', {'ads': ads})


def admin_reports(request):
    return render(request, 'admin/reports.html')


def approve_ad(request, ad_id):
    ad = get_object_or_404(Advertisement, id=ad_id)
    ad.status = 'approved'
    ad.save()
    return redirect('/ozzy-admin/dashboard/')

def reject_ad(request, ad_id):
    ad = get_object_or_404(Advertisement, id=ad_id)
    ad.status = 'rejected'
    ad.save()
    return redirect('/ozzy-admin/dashboard/')


def add_flight(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/ozzy-admin/dashboard/')
    else:
        form = FlightForm()
    return render(request, 'admin/add-flight.html', {'form': form})

