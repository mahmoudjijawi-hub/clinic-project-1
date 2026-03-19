from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.shortcuts import render, redirect, get_object_or_404

urlpatterns = [
    path('',views.home_view,name='home'),
    path('dashboard/',views.doctor_dashboard,
    name='dashboard'),
    path('update-status/<int:pk>/<str:status>/',views.update_status,name='update_status'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    path('settings/',views.clinic_settings,name='clinic_settings'),
]