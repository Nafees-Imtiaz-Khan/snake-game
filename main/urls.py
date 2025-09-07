from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),

    # Auth pages
    path('index/', views.index),
    path('login-user/', views.login_user, name='login_user'),
    path('signup-client/', views.signup_client, name='signup_client'),
    path('login-admin/', views.login_admin),
    

    path('signup-user/', views.signup_user, name='signup_user'),
    path('login-client/', views.login_client, name='login_client'),
    path('signup-admin/', views.signup_admin),

    # Student
    path('student/dashboard/', views.student_dashboard),
    path('student/search-flights/', views.search_flights, name='search_flights'),
    path('student/flight-details/<int:flight_id>/', views.flight_details, name='flight_details'),

    # Client
    path('client/dashboard/', views.client_dashboard),
    path('client/create-ad/', views.create_ad),
    path('client/view-performance/', views.view_performance),

    # Admin
    path('ozzy-admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('ozzy-admin/reports/', views.admin_reports),
    path('ozzy-admin/approve-ad/<int:ad_id>/', views.approve_ad, name='approve_ad'),
    path('ozzy-admin/reject-ad/<int:ad_id>/', views.reject_ad, name='reject_ad'),
    path('ozzy-admin/add-flight/', views.add_flight, name='add_flight'),
    ]
