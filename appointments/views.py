
# Create your views here.

from django.shortcuts import render, redirect ,get_object_or_404
from .models import Appointment,MedicalReport,Prescription
from accounts.models import Doctor, Patient
from django.contrib.auth.decorators import login_required




@login_required
def book_appointment(request):
    if request.user.profile.role != 'patient':
        return redirect('login')
    doctors = Doctor.objects.all()

    if request.method == "POST":
        doctor_id = request.POST['doctor']
        date = request.POST['date']
        time = request.POST['time']
        reason = request.POST['reason']

        Appointment.objects.create(
            patient=request.user.patient,
            doctor_id=doctor_id,
            appointment_date=date,
            appointment_time=time,
            reason=reason
        )
        return redirect('patient_dashboard')

    return render(request, 'accounts/book_appointment.html', {'doctors': doctors})



# @login_required
# def book_appointment(request, doctor_id):
#     # Allow only patients
    

#     doctor = Doctor.objects.get(id=doctor_id)

#     if request.method == "POST":
#         Appointment.objects.create(
#             patient=request.user.patient,
#             doctor=doctor,
#             appointment_date=request.POST['date'],
#             appointment_time=request.POST['time'],
#             reason=request.POST['reason']
#         )
#         return redirect('patient_dashboard')

#     return render(
#         request,
#         'accounts/book_appointment.html',
#         {'doctor': doctor}
#     )



@login_required
def admin_appointments(request):
    appointments = Appointment.objects.all().order_by('-created_at')
    return render(request, 'accounts/admin_appointments.html', {'appointments': appointments})


@login_required
def update_appointment_status(request, id, status):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.status = status
    appointment.save()
    return redirect('admin_appointments')


@login_required
def patient_appointments(request):
    patient = request.user.patient
    appointments = Appointment.objects.filter(
        patient=patient
    ).order_by('-appointment_date', '-appointment_time')

    return render(
        request,
        'accounts/patient_appointments.html',
        {'appointments': appointments}
    )



@login_required
def doctor_appointments(request):
    doctor = request.user.doctor
    appointments = Appointment.objects.filter(
        doctor=doctor
    ).order_by('-appointment_date', '-appointment_time')

    return render(
        request,
        'accounts/doctor_appointments.html',
        {'appointments': appointments}
    )


@login_required
def doctor_update_appointment_status(request, id, status):
    appointment = get_object_or_404(Appointment, id=id, doctor=request.user.doctor)
    appointment.status = status
    appointment.save()
    return redirect('doctor_appointments')


@login_required
def doctor_patients(request):
    doctor = request.user.doctor

    # Get unique patients who have appointments with this doctor
    patients = (
        Appointment.objects
        .filter(doctor=doctor)
        .select_related('patient')
        .values(
            'patient__id',
            'patient__name',
            'patient__age',
            'patient__gender',
            'patient__phone',
            'patient__photo'
        )
        .distinct()
    )

    return render(
        request,
        'accounts/doctor_patients.html',
        {'patients': patients}
    )


@login_required
def upload_medical_report(request):
    doctor = request.user.doctor
    patients = Patient.objects.all()

    if request.method == "POST":
        MedicalReport.objects.create(
            doctor=doctor,
            patient_id=request.POST['patient'],
            title=request.POST['title'],
            description=request.POST['description'],
            report_file=request.FILES['report_file']
        )
        return redirect('doctor_upload_medical_report')

    return render(
        request,
        'accounts/doctor_upload_report.html',
        {'patients': patients}
    )
    
    
@login_required
def patient_medical_reports(request):
    patient = request.user.patient
    reports = MedicalReport.objects.filter(patient=patient).order_by('-created_at')

    return render(
        request,
        'accounts/patient_medical_reports.html',
        {'reports': reports}
    )


@login_required
def add_prescription(request):
    doctor = request.user.doctor
    patients = Patient.objects.all()

    if request.method == "POST":
        Prescription.objects.create(
            doctor=doctor,
            patient_id=request.POST['patient'],
            diagnosis=request.POST['diagnosis'],
            medicines=request.POST['medicines'],
            instructions=request.POST['instructions']
        )
        return redirect('doctor_prescriptions')

    return render(
        request,
        'accounts/doctor_add_prescription.html',
        {'patients': patients}
    )


@login_required
def doctor_prescriptions(request):
    doctor = request.user.doctor
    prescriptions = Prescription.objects.filter(doctor=doctor).order_by('-created_at')
    return render(
        request,
        'accounts/doctor_prescriptions.html',
        {'prescriptions': prescriptions}
    )


@login_required
def edit_prescription(request, id):
    doctor = request.user.doctor
    prescription = get_object_or_404(Prescription, id=id, doctor=doctor)

    if request.method == "POST":
        prescription.diagnosis = request.POST['diagnosis']
        prescription.medicines = request.POST['medicines']
        prescription.instructions = request.POST['instructions']
        prescription.save()
        return redirect('doctor_prescriptions')

    return render(
        request,
        'accounts/doctor_edit_prescription.html',
        {'prescription': prescription}
    )



@login_required
def delete_prescription(request, id):
    doctor = request.user.doctor
    prescription = get_object_or_404(Prescription, id=id, doctor=doctor)

    prescription.delete()
    return redirect('doctor_prescriptions')


@login_required
def patient_prescriptions(request):
    patient = request.user.patient
    prescriptions = Prescription.objects.filter(
        patient=patient
    ).order_by('-created_at')

    return render(
        request,
        'accounts/patient_prescriptions.html',
        {'prescriptions': prescriptions}
    )
    



@login_required
def patient_visit_history(request):
    patient = request.user.patient
    visits = Appointment.objects.filter(
        patient=patient,
        status='Completed'
    ).order_by('-appointment_date', '-appointment_time')

    return render(
        request,
        'accounts/patient_visit_history.html',
        {'visits': visits}
    )

