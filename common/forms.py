from django import forms

from common.models import ReportedIssues


class ReportIssueForm(forms.ModelForm):
    class Meta:
        model = ReportedIssues
        fields = ["title", "issue"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20"
                }
            ),
            "issue": forms.Textarea(
                attrs={
                    "class": "w-full rounded-lg border border-emerald-300 bg-emerald-50/40 px-3.5 py-2.5 text-base text-emerald-950 placeholder:text-emerald-900/40 outline-none focus:border-emerald-700 focus:bg-white focus:ring-2 focus:ring-emerald-700/20",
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
