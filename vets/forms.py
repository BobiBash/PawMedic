from django import forms


class VetAppointmentForm(forms.Form):
    pet = forms.CharField(max_length=100, required=True)
