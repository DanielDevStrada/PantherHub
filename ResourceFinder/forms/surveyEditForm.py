from django import forms
from django.core.exceptions import ValidationError
from django.forms import ModelForm

from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question


class SurveyEditForm(ModelForm):
    class Meta:
        model = Survey
        fields = ["isActive", "surveyID", "questions"]

    def __init__(self, *args, **kwargs):
        super(SurveyEditForm, self).__init__(*args, **kwargs)
        self.fields["questions"].queryset = Question.objects.filter(isActive=True)
        if self.instance.pk:
            self.fields["questions"].initial = self.instance.questions.all()


def clean_questions(self):
        questions = self.cleaned_data.get("questions")
        if not questions:
            raise ValidationError("At least one question must be selected.")
        return questions

def save(self, commit=True):
    survey = super(SurveyEditForm, self).save(commit=False)
    if commit:
        survey.save()
        self.save_m2m()
    return survey