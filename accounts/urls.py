from django.urls import path
from .views import *
from .views import home
from accounts import views



urlpatterns = [
    path('', home, name='home'),
    path('login/',views.login_view,name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('redirect/', user_redirect, name='user_redirect'),
    path('register/',views.register_view,name='register'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('doctor_dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('patient_dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('admin_doctors/', views.admin_manage_doctors, name='admin_manage_doctors'),
    path('admin_doctors/toggle/<int:id>/', views.toggle_doctor_status, name='toggle_doctor_status'),
    path('admin_patients/', views.admin_manage_patients, name='admin_manage_patients'),
    path('admin_patients/toggle/<int:id>/', views.toggle_patient_status, name='toggle_patient_status'),
    path('doctor_profile/',views.doctor_profile_manage,name='doctor_profile_manage'),
    path('patient_profile/',views.patient_profile_manage,name='patient_profile_manage'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('admin-login/',views.admin_login_redirect,name='admin_login_redirect'),
    path('patient-login/',views.patient_login_redirect,name='patient_login_redirect'),

]
