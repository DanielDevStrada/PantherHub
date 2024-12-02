import json

from django import forms
from django.forms import ModelForm

from ResourceFinder.models.survey import Survey


class SurveyForm(forms.Form):
    def __init__(self, survey, *args, **kwargs):
        super(SurveyForm, self).__init__(*args, **kwargs)
        questions = survey.questions.filter(isActive=True)
        for question in questions:
            field_name = f"question_{question.pk}"
            choices = [(reply, reply) for reply in (
                json.loads(question.replies) if isinstance(question.replies, str) else question.replies
            )]
            label = f"{question.questionText} ({question.questionType})"

            # multiple-choice answers
            # self.fields[field_name] = forms.MultipleChoiceField(
            #     label=label,
            #     choices=choices,
            #     widget=forms.CheckboxSelectMultiple
            # )

            # single-choice answers
            self.fields[field_name] = forms.ChoiceField(
                label=label, choices=choices, widget=forms.RadioSelect
            )


class SurveyCreationForm(ModelForm):
    class Meta:
        model = Survey
        fields = ["isActive", "surveyID", "resourceName", "questions"]
