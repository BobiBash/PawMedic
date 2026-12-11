from django import forms
from django.core.exceptions import ValidationError

from appointments.models import Appointment
from pets.models import Pet


class VetAppointmentForm(forms.ModelForm):
    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["pet"].queryset = Pet.objects.filter(owner_id=user.id)
        self.fields["pet"].error_messages["invalid_choice"] = "Error selecting a pet."
        self.fields["pet"].empty_label = None

    class Meta:
        model = Appointment
        fields = ["pet"]

        widgets = {
            "pet": forms.Select(
                attrs={
                    "class": "field",
                    "id": "pet-select",
                }
            )
        }
