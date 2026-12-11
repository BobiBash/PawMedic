from django.urls import path
from django.views.generic import TemplateView

from vets.api_views import VetSearchApiView
from vets.views import (
    AppointmentView,
    VetDetailView,
    VetListView,
    VetPublishView,
    VetSearchView,
)

urlpatterns = [
    path("", VetListView.as_view(), name="vets-list"),
    path("confirm-appointment/<slug:slug>/<int:slot_pk>", AppointmentView.as_view(), name="confirm-appointment"),
    path("confirmed-appointment/", TemplateView.as_view(template_name="vet-confirm_appointment.html"), name="confirmed_appointment"),
    path("appointment-final", TemplateView.as_view(template_name="vets/vet-appointment_final.html"), name="appointment-final"),
    path("<slug:slug>/<int:pk>", VetDetailView.as_view(), name="vets-detail"),
    path("publish-vet", VetPublishView.as_view(), name="publish-vet"),
    path("api/vets/", VetSearchApiView.as_view(), name="vet-api-search"),
    path("search", VetSearchView.as_view(), name="vet-search"),
]
