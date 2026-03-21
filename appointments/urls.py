from django.urls import path
from .views import *
from appointments import views

urlpatterns = [
    path('book_appointment/', views.book_appointment, name='book_appointment'),
    path('admin_appointments/', views.admin_appointments, name='admin_appointments'),
    path('update_appointment_status/<int:id>/<str:status>/', views.update_appointment_status, name='update_appointment_status'),
    path('my_appointments/', views.patient_appointments, name='patient_appointments'),
    path('doctor_appointments', views.doctor_appointments, name='doctor_appointments'),
    path('doctor_update/<int:id>/<str:status>/',views.doctor_update_appointment_status,name='doctor_update_appointment_status'),
    path('doctor_patients/',views.doctor_patients, name='doctor_patients'),
    path('doctor_upload-report/', views.upload_medical_report, name='doctor_upload_medical_report'),
    path('patient_reports/', views.patient_medical_reports, name='patient_medical_reports'),
    path('doctor_prescriptions/',views.doctor_prescriptions, name='doctor_prescriptions'),
    path('doctor_add_prescription/',views.add_prescription, name='doctor_add_prescription'),
    path('doctor_prescription/edit/<int:id>/', views.edit_prescription, name='edit_prescription'),
    path('doctor_prescription/delete/<int:id>/', views.delete_prescription, name='delete_prescription'),
    path('patient_prescriptions/', views.patient_prescriptions, name='patient_prescriptions'),
    path('patient_visits/', views.patient_visit_history, name='patient_visit_history'),

]

