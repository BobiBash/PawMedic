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
                    "class": "w-full rounded-sm border border-gray-300 bg-white px-3.5 py-2.5 text-sm text-gray-900 outline-none transition-colors duration-150 placeholder:text-gray-400 hover:border-gray-400 focus:border-emerald-700 focus:ring-2 focus:ring-emerald-700/20 disabled:cursor-not-allowed disabled:border-gray-200 disabled:bg-gray-50 disabled:text-gray-500",
                    "id": "pet-select",
                }
            )
        }
