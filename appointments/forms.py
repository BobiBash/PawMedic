from datetime import time

from django import forms

from appointments.models import AppointmentSlot


def generate_timeslots():
    slots = []
    for hour in range(7, 21):
        for minute in (0, 30):
            t = time(hour, minute)
            label = t.strftime("%I:%M %p")
            value = t.strftime("%H:%M")
            slots.append((value, label))
    return slots


class VetScheduleForm(forms.Form):
    available_slots = forms.MultipleChoiceField(
        choices=generate_timeslots(),
        widget=forms.CheckboxSelectMultiple(
            attrs={
                "class": "grid grid-cols-2 gap-2 text-emerald-900 select-none cursor-pointer sm:grid-cols-3 [&_label]:flex [&_label]:items-center [&_label]:gap-2 [&_label]:rounded-lg [&_label]:px-3 [&_label]:py-2 [&_label]:text-sm [&_label:hover]:bg-emerald-50 [&_input]:accent-emerald-700",
            }
        ),
        required=False,
    )

    selected_date = forms.DateField(widget=forms.HiddenInput())

    class Meta:
        model = AppointmentSlot
        fields = ["date", "time"]
