from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    PatientRegisterView,
    DoctorViewSet,
    AppointmentViewSet,
)

router = DefaultRouter()

router.register(
    'doctors',
    DoctorViewSet,
    basename='doctor'
)

router.register(
    'appointments',
    AppointmentViewSet,
    basename='appointment'
)

urlpatterns = [

    path('register/', PatientRegisterView.as_view()),

    path('', include(router.urls)),
]