import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.question import Question
from ResourceFinder.models.surveyQuestion import SurveyQuestion


class SurveyQuestionModelTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create(
            surveyID=1,
        )
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies=["Red", "Blue", "Green"],
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
        )
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1, surveyID=self.survey, questionID=self.question
        )

    def test_WhenSurveyQuestionIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual(
            1,
            self.surveyQuestion.surveyQuestionID,
            msg="surveyQuestionID was not auto-populated to 1.",
        )
        self.assertEqual(
            self.survey,
            self.surveyQuestion.surveyID,
            msg="SurveyQuestion surveyID was not set.",
        )
        self.assertEqual(
            self.question,
            self.surveyQuestion.questionID,
            msg="SurveyQuestion questionID was not set.",
        )
        self.assertIsNotNone(
            self.surveyQuestion.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "1",
            str(self.surveyQuestion),
            msg="String representation of surveyQuestion model is incorrect.",
        )
