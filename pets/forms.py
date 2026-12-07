from django import forms
from django.core.exceptions import ValidationError

from .models import Pet

INPUT_CLASSES = (
    "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 text-base "
    "text-emerald-950 placeholder:text-emerald-900/40 outline-none focus:border-emerald-700 "
    "focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
)


class PetForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        is_editing = self.instance and self.instance.pk
        for name, field in self.fields.items():
            if name == "pet_photo":
                field.widget.attrs.update({"class": "hidden"})
                continue
            if is_editing and name in ["species", "date_of_birth"]:
                field.widget.attrs.update(
                    {
                        "class": f"{INPUT_CLASSES} cursor-not-allowed",
                        "readonly": "readonly",
                        "disabled": "disabled",
                    }
                )
                field.required = False
            else:
                field.widget.attrs.update({"class": INPUT_CLASSES})

    def clean_date_of_birth(self):
        date = self.cleaned_data.get("date_of_birth")
        if not date and self.instance and self.instance.pk:
            return self.instance.date_of_birth
        if date and date > date.today():
            raise ValidationError("Please enter a valid date.")
        return date

    def clean_species(self):
        species = self.cleaned_data.get("species")
        if not species and self.instance and self.instance.pk:
            return self.instance.species
        return species

    class Meta:
        model = Pet
        fields = ["name", "species", "breed", "date_of_birth"]

        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Pet name"}),
            "species": forms.TextInput(attrs={"placeholder": "Pet species"}),
            "breed": forms.TextInput(attrs={"placeholder": "Pet breed"}),
            "date_of_birth": forms.TextInput(
                attrs={
                    "type": "date",
                    "placeholder": "Pet birth date",
                    "id": "flatpickr-date",
                }
            ),
            "pet_photo": forms.FileInput(
                attrs={
                    "placeholder": "Pet picture",
                    "accept": "image/*",
                }
            ),
        }

        error_messages = {
            "name": {
                "required": "Pet name is required.",
                "max_length": "Pet name cannot exceed 100 characters.",
            },
            "species": {
                "required": "Pet species is required.",
                "max_length": "Pet species cannot exceed 100 characters.",
            },
            "breed": {
                "required": "Pet breed is required.",
                "max_length": "Pet breed cannot exceed 100 characters.",
            },
            "date_of_birth": {
                "required": "Pet birth date is required.",
            },
        }
