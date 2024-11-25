from django import forms
from django.forms import ModelForm
from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
import json


class QuestionModelForm(ModelForm):
    resourceAnswers = forms.ModelMultipleChoiceField(
        queryset=Resource.objects.all(),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'custom-checkbox'}),
        required=False,
        label="Resource Answers"
    )

    replies = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Enter replies, separated by commas'}),
        required=False,
        label="Replies"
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

    def clean_resourceAnswers(self):
        selected_resources = self.cleaned_data.get("resourceAnswers")

        if not selected_resources:
            return json.dumps([])

        serialized_resources = [
            {"id": resource.resourceID, "name": resource.resourceName} for resource in selected_resources
        ]
        return json.dumps(serialized_resources)

    def clean_replies(self):
        replies = self.cleaned_data.get("replies")

        if not replies:
            return json.dumps([])

        replies_list = [reply.strip() for reply in replies.split(",") if reply.strip()]

        return json.dumps(replies_list)
