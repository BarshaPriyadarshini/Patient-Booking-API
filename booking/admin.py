from django.contrib import admin
from .models import Patient, Doctor, Appointment


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = ['id', 'user', 'phone']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'name',
        'specialization',
        'experience',
        'is_active',
    ]

    list_filter = ['specialization', 'is_active']

    search_fields = ['name']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'patient',
        'doctor',
        'appointment_datetime',
        'status',
    ]

    list_filter = ['status']

    search_fields = [
        'patient__user__username',
        'doctor__name',
    ]
