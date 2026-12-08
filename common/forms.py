from django import forms

from common.models import ReportedIssues


class ReportIssueForm(forms.ModelForm):
    class Meta:
        model = ReportedIssues
        fields = ["title", "issue"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "field"
                }
            ),
            "issue": forms.Textarea(
                attrs={
                    "class": "field",
                    "cols": 40,
                    "rows": 8,
                    "style": "resize:none",
                }
            ),
        }

        error_messages = {
            "title": {"required": "This field is required."},
            "issue": {"required": "This field is required."},
        }
