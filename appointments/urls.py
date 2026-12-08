from django.views.generic.base import TemplateView
from appointments.api_views import AppointmentSlotApiView
from django.urls import path

from appointments.views import (
    UserAppointmentsView,
    UserMakeAppointMentView,
    VetScheduleView,
)

urlpatterns = [
    path("my-appointments", UserAppointmentsView.as_view(), name="appointments"),
    path("<slug:slug>", VetScheduleView.as_view(), name="vet-schedule"),
    path(
        "<slug:slug>/make-appointment",
        UserMakeAppointMentView.as_view(),
        name="make-appointment",
    ),
    path("api/appointments", AppointmentSlotApiView.as_view(), name="appointmentslot-api"),
]
