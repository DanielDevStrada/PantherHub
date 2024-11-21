from django.forms import ModelForm
from ResourceFinder.models.question import Question


class QuestionModelForm(ModelForm):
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
