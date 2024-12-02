from django import forms
from django.forms import ModelForm
from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
import json


class QuestionModelForm(ModelForm):
    resourceAnswers = forms.CharField(
        widget=forms.Textarea(attrs={'placeholder': 'Enter replies, separated by commas'}),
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

    def clean_resource_answers(self):
        resourceAnswers = self.cleaned_data.get("resourceAnswers")

        if not resourceAnswers:
            return json.dumps([])

        resourceAnswers_list = []
        for item in resourceAnswers.split(","):
            reply, bool_value = item.split(":")
            resourceAnswers_list.append({"reply": reply.strip(), "bool": bool(bool_value.strip())})

        return json.dumps(resourceAnswers_list)

    def clean_replies(self):
        replies = self.cleaned_data.get("replies")

        if not replies:
            return json.dumps([])

        replies_list = [reply.strip() for reply in replies.split(",") if reply.strip()]

        return json.dumps(replies_list)