from django.contrib.auth.models import User
from django.utils import timezone

from rest_framework import serializers

from .models import Patient, Doctor, Appointment


class PatientRegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    phone = serializers.CharField(write_only=True)

    address = serializers.CharField(write_only=True)

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'email',
            'password',
            'phone',
            'address',
        ]

    def create(self, validated_data):

        phone = validated_data.pop('phone')
        address = validated_data.pop('address')

        user = User.objects.create_user(**validated_data)

        Patient.objects.create(
            user=user,
            phone=phone,
            address=address
        )

        return user


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ['id']


class AppointmentSerializer(serializers.ModelSerializer):

    doctor = serializers.PrimaryKeyRelatedField(
        queryset=Doctor.objects.filter(is_active=True)
    )

    class Meta:
        model = Appointment

        fields = [
            'id',
            'doctor',
            'appointment_datetime',
            'reason',
            'status',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'status',
            'created_at',
        ]

    def validate_appointment_datetime(self, value):

        if value <= timezone.now():
            raise serializers.ValidationError(
                "Appointment must be in the future."
            )

        return value