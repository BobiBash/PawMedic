from django import forms


class VetAppointmentForm(forms.Form):
    pet_name = forms.CharField(max_length=100, required=True)
    date = forms.DateField(required=True)
