from django import forms

from forum.models import Comment, ForumPost

INPUT_CLASS = "w-full rounded-sm border border-gray-300 bg-white px-3.5 py-2.5 text-sm text-gray-900 outline-none transition-colors duration-150 placeholder:text-gray-400 hover:border-gray-400 focus:border-emerald-700 focus:ring-2 focus:ring-emerald-700/20 disabled:cursor-not-allowed disabled:border-gray-200 disabled:bg-gray-50 disabled:text-gray-500"


class ForumPostsForm(forms.ModelForm):
    class Meta:
        model = ForumPost
        fields = "__all__"




class ForumCreatePostForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        is_editing = self.instance and self.instance.pk
        if is_editing:
            self.fields["title"].widget.attrs.update(
                {
                    "class": f"{INPUT_CLASS} cursor-not-allowed",
                    "readonly": "readonly",
                    "disabled": "disabled",
                }
            )
            self.fields["title"].required = False

    def clean_title(self):
        title = self.cleaned_data.get("title")
        if not title and self.instance and self.instance.pk:
            return self.instance.title
        return title

    class Meta:
        model = ForumPost
        fields = ("title", "content")

        widgets = {
            "title": forms.TextInput(attrs={"class": INPUT_CLASS}),
            "content": forms.Textarea(
                attrs={"class": INPUT_CLASS, "style": "resize:none"}
            ),
        }


class ForumCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("content",)

        widgets = {
            "content": forms.Textarea(
                attrs={
                    "rows": 3,
                    "cols": 40,
                    "style": "resize:none",
                    "class": INPUT_CLASS,
                    "placeholder": "Add a comment...",
                }
            )
        }

        error_messages = {
            "content": {
                "required": "This field is required",
            }
        }
