import json
import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()

from ResourceFinder.forms.surveyEditForm import SurveyEditForm
from ResourceFinder.models.question import Question
from ResourceFinder.models.survey import Survey


class TestSurveyEditForm(TestCase):
    def setUp(self):
        self.question1 = Question.objects.create(
            questionText="Question 1?",
            replies=["yes", "no"],
            resourceAnswers=[{"reply": "yes", "bool": True}],
            questionType="multiple_choice",
            isActive=True
        )
        self.question2 = Question.objects.create(
            questionText="Question 2?",
            replies=["yes", "no"],
            resourceAnswers=[{"reply": "yes", "bool": True}],
            questionType="multiple_choice",
            isActive=False
        )
        self.survey = Survey.objects.create(
            surveyID="1"
        )

    def test_init_method(self):
        form = SurveyEditForm(instance=self.survey)
        self.assertIn(self.question1, form.fields["questions"].queryset)
        self.assertNotIn(self.question2, form.fields["questions"].queryset)
        self.assertEqual(list(form.fields["questions"].initial), list(self.survey.questions.all()))

    def test_save_method(self):
        form = SurveyEditForm(data={"questions": [self.question1.pk]}, instance=self.survey)
        survey = form.save(commit=False)
        self.assertEqual(1,survey.pk)
        survey.save()
        form.save_m2m()
        self.assertIn(self.question1, survey.questions.all())
