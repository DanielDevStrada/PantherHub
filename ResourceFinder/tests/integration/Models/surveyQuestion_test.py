import os
import django
from django.test import TestCase
from django.db import IntegrityError, transaction

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()

from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question


class SurveyQuestionIntegrationTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create(surveyID=1, isActive=True)
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies=["Red", "Green", "Blue"],
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
            isActive=True,
        )
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1,
            surveyID=self.survey,
            questionID=self.question,
            isActive=True,
        )

    def test_WhenSurveyQuestionIsDeleted_ThenSurveyAndQuestionShouldRemain(self):
        self.assertEqual(
            SurveyQuestion.objects.count(), 1, "SurveyQuestion should be created"
        )
        self.surveyQuestion.delete()
        self.assertEqual(
            SurveyQuestion.objects.count(), 0, "SurveyQuestion should be deleted"
        )
        self.assertEqual(Survey.objects.count(), 1, "Survey should remain")
        self.assertEqual(Question.objects.count(), 1, "Question should remain")

    def test_WhenSurveyQuestionExists_ThenUniqueConstraintShouldBeEnforced(self):
        with transaction.atomic():
            with self.assertRaises(IntegrityError):
                SurveyQuestion.objects.create(
                    surveyQuestionID=2,
                    surveyID=self.survey,
                    questionID=self.question,
                    isActive=True,
                )
        self.assertEqual(
            SurveyQuestion.objects.count(),
            1,
            "Duplicate SurveyQuestion should not be created",
        )

    def test_WhenQuestionIsLinkedToMultipleSurveys_ThenSurveyQuestionShouldAllowIt(
        self,
    ):
        survey2 = Survey.objects.create(surveyID=2, isActive=True)
        SurveyQuestion.objects.create(
            surveyQuestionID=2,
            surveyID=survey2,
            questionID=self.question,
            isActive=True,
        )
        self.assertEqual(
            SurveyQuestion.objects.count(),
            2,
            "Question should be linked to multiple surveys",
        )
