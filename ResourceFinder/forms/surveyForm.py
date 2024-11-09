from django import forms

class SurveyForm(forms.Form):
    def __init__(self, survey, *args, **kwargs):
        super(SurveyForm, self).__init__(*args, **kwargs)
        questions = survey.questions.filter(isActive=True)
        for question in questions:
            field_name = f'question_{question.pk}'
            choices = [(reply, reply) for reply in question.replies]
            label = f"{question.questionText} ({question.questionType})"

            # multiple-choice answers
            # self.fields[field_name] = forms.MultipleChoiceField(
            #     label=label,
            #     choices=choices,
            #     widget=forms.CheckboxSelectMultiple
            # )

            # single-choice answers
            self.fields[field_name] = forms.ChoiceField(
                label=label,
                choices=choices,
                widget=forms.RadioSelect
            )
