from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)
from django.core.exceptions import ValidationError

from .mixins import AnonymousRequiredMixin, PasswordValidationMixin
from .models import PawMedicUser, VetProfile
from .validators import validate_password_strength, validate_username_taken

INPUT_CLASSES = (
    "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 "
    "text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none "
    "focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
)


class RegistrationForm(UserCreationForm):
    class Meta:
        model = PawMedicUser
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
            "phone",
        )

    def __init__(self, *args, role=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.role = role

        input_classes = (
            "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 "
            "text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none "
            "focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
        )
        for field in self.fields:
            css = (
                f"{input_classes} pr-11"
                if field in ("password1", "password2")
                else input_classes
            )
            self.fields[field].widget.attrs["class"] = css
            self.fields[field].help_text = None
            self.fields[field].error_messages = {
                "required": "This field is required.",
            }

        self.fields["phone"].required = False

    def clean_username(self):
        username = self.cleaned_data.get("username")
        validate_username_taken(username)
        return username

    def clean_password1(self):
        password1 = self.cleaned_data.get("password1")
        validate_password_strength(password1)
        return password1


class VetProfileForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        input_classes = (
            "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 "
            "text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none "
            "focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
        )
        for field in self.fields:
            self.fields[field].widget.attrs["class"] = input_classes
            self.fields[field].help_text = None
            self.fields[field].error_messages = {
                "required": "This field is required.",
            }

    class Meta:
        model = VetProfile
        fields = ("specialization", "years_of_experience", "bio")

        widgets = {
            "bio": forms.Textarea(
                attrs={
                    "rows": 6,
                    "style": "resize:none",
                }
            ),
            "years_of_experience": forms.NumberInput(attrs={}),
        }


class LoginForm(AuthenticationForm):
    error_messages = {
        "invalid_login": "Invalid username/email or password.",
        "inactive": "Please confirm your email.",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        input_classes = (
            "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 "
            "text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none "
            "focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
        )
        self.fields["username"].widget.attrs.update(
            {"class": input_classes, "autocomplete": "username"}
        )
        self.fields["password"].widget.attrs.update(
            {
                "class": f"{input_classes} pr-11",
                "autocomplete": "current-password",
            }
        )

        self.fields["username"].error_messages = {
            "required": "Please enter your username or email.",
        }
        self.fields["password"].error_messages = {
            "required": "Please enter your password.",
        }

    def confirm_login_allowed(self, user):
        if not user.is_active:
            raise ValidationError(
                self.error_messages["inactive"],
                code="inactive",
            )


class PawMedicUserPasswordReset(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["email"].widget.attrs["class"] = INPUT_CLASSES
        self.fields["email"].error_messages = {
            "required": "Please enter your email address to reset your password.",
            "invalid": "Please enter a valid email address.",
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if email and not PawMedicUser.objects.filter(email=email).exists():
            raise ValidationError("No account with this email exists")

        return email


class PawMedicPasswordResetForm(AnonymousRequiredMixin, SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in ("new_password1", "new_password2"):
            self.fields[field].widget.attrs["class"] = f"{INPUT_CLASSES} pr-11"
        self.fields["new_password1"].validators = []

        self.fields["new_password1"].error_messages = {
            "required": "This field is required.",
            "invalid": "Please enter a valid password.",
        }

    def clean_new_password1(self):
        password = self.cleaned_data.get("new_password1")
        if password:
            validate_password_strength(password)
        return password

    def clean(self):
        password1 = self.cleaned_data.get("new_password1")
        password2 = self.cleaned_data.get("new_password2")

        if password1 and password2 and password1 != password2:
            raise ValidationError("The two password fields didn't match.")

        return self.cleaned_data

    def _post_clean(self):
        pass


class PawMedicPasswordChangeForm(PasswordValidationMixin, PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in ("old_password", "new_password1", "new_password2"):
            self.fields[field].widget.attrs["class"] = f"{INPUT_CLASSES} pr-11"
