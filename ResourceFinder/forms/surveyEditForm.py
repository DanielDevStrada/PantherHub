from django import forms
from django.core.exceptions import ValidationError
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question


class SurveyEditForm(forms.ModelForm):
    questions = forms.ModelMultipleChoiceField(
        queryset=Question.objects.filter(isActive=True),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Survey
        fields = ['isActive', 'surveyID', 'resourceName', 'questions']

    def __init__(self, *args, **kwargs):
        super(SurveyEditForm, self).__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['questions'].initial = self.instance.questions.all()

    def clean_questions(self):
        questions = self.cleaned_data.get('questions')
        if not questions:
            raise ValidationError("At least one question must be selected.")
        return questions
