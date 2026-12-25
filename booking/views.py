from django.db import transaction
from django.utils import timezone

from rest_framework import generics, mixins, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
)
from rest_framework.response import Response
from rest_framework import status

from .models import Doctor, Appointment
from .serializers import (
    PatientRegisterSerializer,
    DoctorSerializer,
    AppointmentSerializer,
)


class PatientRegisterView(generics.CreateAPIView):

    serializer_class = PatientRegisterSerializer

    permission_classes = [AllowAny]


class DoctorViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Doctor.objects.filter(is_active=True)

    serializer_class = DoctorSerializer

    permission_classes = [AllowAny]


class AppointmentViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet
):

    serializer_class = AppointmentSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Appointment.objects.filter(
            patient__user=self.request.user
        ).select_related(
            'doctor', 'patient'
        ).order_by('-appointment_datetime')

    def perform_create(self, serializer):

        patient = self.request.user.patient

        appointment_time = serializer.validated_data[
            'appointment_datetime'
        ]

        doctor = serializer.validated_data['doctor']

        with transaction.atomic():

            # Lock this doctor's database row.
            Doctor.objects.select_for_update().get(
                pk=doctor.pk,
                is_active=True
            )

            # Check whether this doctor is already booked.
            already_booked = Appointment.objects.filter(
                doctor=doctor,
                appointment_datetime=appointment_time,
                status='booked'
            ).exists()

            if already_booked:
                from rest_framework.exceptions import ValidationError

                raise ValidationError({
                    'appointment_datetime':
                    'This appointment slot is already booked.'
                })

            serializer.save(patient=patient)

    @action(
        detail=True,
        methods=['post'],
        url_path='cancel'
    )
    def cancel(self, request, pk=None):

        appointment = self.get_object()

        if appointment.status == 'cancelled':

            return Response(
                {'message': 'Appointment already cancelled.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        appointment.status = 'cancelled'

        appointment.save(update_fields=['status'])

        return Response({
            'message': 'Appointment cancelled successfully.'
        })