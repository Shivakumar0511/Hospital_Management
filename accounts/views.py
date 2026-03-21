
# Create your views here.
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from .models import Profile, Doctor, Patient,Admin
from appointments.models import Appointment
from django.contrib.auth.models import User
from django.contrib import messages


def home(request):
    return render(request, 'accounts/home.html')

def logout_view(request):
    logout(request)
    return redirect('home') 


def admin_login_redirect(request):
    if request.user.is_authenticated:
        if request.user.groups.filter(name='Patient').exists():
            return redirect('patient_dashboard')
        else:
            return redirect('admin_dashboard')
    return redirect('login')


def patient_login_redirect(request):
    if request.user.is_authenticated:
        if request.user.groups.filter(name='Patient').exists():
            return redirect('patient_dashboard')
        else:
            return redirect('patient_dashboard')
    return redirect('login')



@login_required
def user_redirect(request):
    user = request.user

    if user.is_superuser:
        return redirect('admin_dashboard')

    if user.profile.role == 'doctor':
        return redirect('doctor_dashboard')

    if user.profile.role == 'patient':
        return redirect('patient_dashboard')

    return redirect('home')



def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)
        
        if user:
            login(request, user)
            role = user.profile.role

            if role == 'admin':
                return redirect('admin_dashboard')
            elif user.is_superuser:
                return redirect('admin_dashboard')
            elif role == 'doctor':
                return redirect('doctor_dashboard')
            elif role == 'patient':
                return redirect('patient_dashboard')
        else:
            return render(request, 'accounts/login.html', {
            'error': 'Invalid credentials or not an admin'
        })
    return render(request, 'accounts/login.html')



# REGISTER VIEW
def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']

         # 2️⃣ Email already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html', {
                'error': 'Email already registered'
        })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Create Role Profile
        Profile.objects.create(user=user, role=role)

        # Create Doctor / Patient record
        
        profile, created = Profile.objects.get_or_create(user=user)
        profile.role = role
        profile.save()



        if role == 'admin':
            Admin.objects.create(
                user=user,
                name=username,
                email=email
            )
    
        elif role == 'doctor':
            Doctor.objects.create(
                user=user,
                name=username,
                email=email,
                phone=request.POST.get('doctor_phone'),
                specialization=request.POST.get('specialization'),
                experience=request.POST.get('experience'),
                consultation_fee=request.POST.get('consultation_fee'),
                photo=request.FILES.get('photo')
                
            )
        elif role == 'patient':
            Patient.objects.create(
                user=user,
                name=username,
                age=request.POST.get('age'),
                gender=request.POST.get('gender'),
                phone=request.POST.get('patient_phone'),
                photo=request.FILES.get('photo'),
                medical_history=request.POST.get('medical_history'),
                address=request.POST.get('address'),
                email=email
            )

        messages.success(request, "Registration successful. Please login.")
        return redirect('login')

    return render(request, 'accounts/register.html')








@login_required
def admin_dashboard(request):
    context = {
        'total_doctors': Doctor.objects.count(),
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.count(),
    }
    return render(request, 'accounts/admin_dashboard.html',context)



@login_required
def doctor_dashboard(request):
    doctor = request.user.doctor

    context = {
        'today_appointments': Appointment.objects.filter(doctor=doctor).count(),
        'approved_appointments': Appointment.objects.filter(
            doctor=doctor, status='Approved'
        ).count(),
    }
    return render(request, 'accounts/doctor_dashboard.html', context)

# @login_required
# def doctor_dashboard(request):
#     return render(request, 'accounts/doctor_dashboard.html')


@login_required
def patient_dashboard(request):
    patient = request.user.patient

    context = {
        'my_appointments': Appointment.objects.filter(patient=patient).count(),
        'pending_appointments': Appointment.objects.filter(
            patient=patient, status='Pending'
        ).count(),
    }
    return render(request, 'accounts/patient_dashboard.html', context)


@login_required
def admin_manage_doctors(request):
    doctors = Doctor.objects.all().order_by('-id')
    return render(request, 'accounts/admin_manage_doctors.html', {'doctors': doctors})


@login_required
def toggle_doctor_status(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    doctor.is_available = not doctor.is_available
    doctor.save()
    return redirect('admin_manage_doctors')

@login_required
def admin_manage_patients(request):
    patients = Patient.objects.all().order_by('-id')
    return render(request, 'accounts/admin_manage_patients.html', {'patients': patients})


@login_required
def toggle_patient_status(request, id):
    patient = get_object_or_404(Patient, id=id)
    patient.is_active = not patient.is_active
    patient.save()
    return redirect('admin_manage_patients')


@login_required
def doctor_profile_manage(request):
    doctor = request.user.doctor

    if request.method == "POST":
        doctor.name = request.POST['name']
        doctor.phone = request.POST['phone']
        doctor.email = request.POST['email']
        doctor.specialization = request.POST['specialization']
        doctor.experience = request.POST['experience']
        doctor.consultation_fee = request.POST['consultation_fee']

        if 'photo' in request.FILES:
            doctor.photo = request.FILES['photo']

        doctor.save()
        return redirect('doctor_profile_manage')

    return render(
        request,
        'accounts/doctor_profile_manage.html',
        {'doctor': doctor}
    )
    
    
@login_required
def patient_profile_manage(request):
    patient = request.user.patient

    if request.method == "POST":
        patient.name = request.POST['name']
        patient.age = request.POST['age']
        patient.gender = request.POST['gender']
        patient.phone = request.POST['phone']
        patient.email = request.POST['email']
        patient.medical_history = request.POST['medical_history']

        if 'photo' in request.FILES:
            patient.photo = request.FILES['photo']

        patient.save()
        return redirect('patient_profile_manage')

    return render(
        request,
        'accounts/patient_profile_manage.html',
        {'patient': patient}
    )


def doctor_list(request):
    doctors = Doctor.objects.filter(is_available=True)
    return render(request, 'accounts/doctor_list.html', {'doctors': doctors})
