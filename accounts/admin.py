
# Register your models here.

from django.contrib import admin
from .models import Doctor, Patient,Admin

@admin.register(Admin)
class Admin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'is_active', 'created_at')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'specialization',
        'experience',
        'consultation_fee',
        'is_available'
    )
    search_fields = ('name', 'specialization')
    list_filter = ('specialization', 'is_available')
    readonly_fields = ('photo_preview',)

    def photo_preview(self, obj):
        if obj.photo:
            return f'<img src="{obj.photo.url}" width="80"/>'
        return "No Image"

    photo_preview.allow_tags = True
    photo_preview.short_description = "Photo"




@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'created_at')
    search_fields = ('name', 'phone')
    list_filter = ('gender',)

