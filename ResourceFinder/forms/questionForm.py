import json

from django import forms
from django.forms import ModelForm
from ResourceFinder.models.question import Question


class QuestionModelForm(ModelForm):
    resourceAnswers = forms.CharField(
        widget=forms.Textarea(
            attrs={'placeholder': 'Enter replies and booleans separated by commas, '
                                  'e.g. "Yes: true, No: false"'}
        ),
        required=False,
        label="Resource Answers",
    )

    replies = forms.CharField(
        widget=forms.Textarea(
            attrs={'placeholder': 'Enter replies separated by commas, e.g. "Yes, No, Maybe"'}
        ),
        required=False,
        label="Replies",
    )

    class Meta:
        model = Question
        fields = [
            "questionID",
            "questionText",
            "replies",
            "resourceAnswers",
            "questionType",
            "isActive",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Pre-populate fields for editing
        if self.instance and self.instance.pk:
            # Convert `resourceAnswers` from JSON to a user-friendly string
            if self.instance.resourceAnswers:
                resource_answers = ", ".join(
                    f"{item['reply']}: {'true' if item['bool'] else 'false'}"
                    for item in self.instance.resourceAnswers
                    if isinstance(item, dict)
                )
                self.fields["resourceAnswers"].initial = resource_answers

            # Convert `replies` from JSON list to a comma-separated string
            if self.instance.replies:
                self.fields["replies"].initial = ", ".join(self.instance.replies)

    def clean_resourceAnswers(self):
        resourceAnswers = self.cleaned_data.get("resourceAnswers")

        if not resourceAnswers:
            return []

        resource_answers_list = []
        try:
            # Check if resourceAnswers is a double-encoded JSON string
            if resourceAnswers.startswith('[') and resourceAnswers.endswith(']'):
                try:
                    resource_answers_list = json.loads(resourceAnswers)
                    if all(isinstance(item, dict) for item in resource_answers_list):
                        return resource_answers_list
                except json.JSONDecodeError:
                    pass

            for item in resourceAnswers.split(","):
                # Split by `:` to get the reply and bool value
                reply, bool_value = item.split(":")
                resource_answers_list.append({
                    "reply": reply.strip(),
                    "bool": bool_value.strip().lower() == 'true'
                })
            return resource_answers_list
        except ValueError:
            raise forms.ValidationError(
                "Each item in Resource Answers must be in the format 'reply: bool_value', separated by commas."
            )

    def clean_replies(self):
        replies = self.cleaned_data.get("replies")

        if not replies:
            return []

        # Split by commas and strip whitespace
        return [reply.strip() for reply in replies.split(",")]