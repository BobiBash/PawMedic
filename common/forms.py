from django import forms

from common.models import ReportedIssues


class ReportIssueForm(forms.ModelForm):
    class Meta:
        model = ReportedIssues
        fields = ["title", "issue"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full rounded-sm border border-gray-300 bg-white px-3.5 py-2.5 text-sm text-gray-900 outline-none transition-colors duration-150 placeholder:text-gray-400 hover:border-gray-400 focus:border-emerald-700 focus:ring-2 focus:ring-emerald-700/20 disabled:cursor-not-allowed disabled:border-gray-200 disabled:bg-gray-50 disabled:text-gray-500"
                }
            ),
            "issue": forms.Textarea(
                attrs={
                    "class": "w-full rounded-sm border border-gray-300 bg-white px-3.5 py-2.5 text-sm text-gray-900 outline-none transition-colors duration-150 placeholder:text-gray-400 hover:border-gray-400 focus:border-emerald-700 focus:ring-2 focus:ring-emerald-700/20 disabled:cursor-not-allowed disabled:border-gray-200 disabled:bg-gray-50 disabled:text-gray-500",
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
