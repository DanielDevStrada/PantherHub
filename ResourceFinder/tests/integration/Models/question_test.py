import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()

from ResourceFinder.models.question import Question
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.surveyQuestion import SurveyQuestion


class QuestionIntegrationTest(TestCase):

    def setUp(self):
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies='["Red", "Green", "Blue"]',
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
            isActive=True,
        )
        self.survey = Survey.objects.create(surveyID=1, isActive=True)
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1,
            surveyID=self.survey,
            questionID=self.question,
            isActive=True,
        )

    def test_WhenQuestionIsDeleted_ThenSurveyQuestionShouldAlsoDelete(self):
        self.assertEqual(Question.objects.count(), 1, "Question should be created")
        self.assertEqual(
            SurveyQuestion.objects.count(), 1, "SurveyQuestion should be created"
        )
        self.question.delete()
        self.assertEqual(Question.objects.count(), 0, "Question should be deleted")
        self.assertEqual(
            SurveyQuestion.objects.count(),
            0,
            "SurveyQuestion should be deleted with Question",
        )
        self.assertEqual(Survey.objects.count(), 1, "Survey should remain")

    def test_QuestionCanBeInMultipleSurveys(self):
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

    def test_MultipleQuestionsInSurvey(self):
        question2 = Question.objects.create(
            questionID=2,
            questionText="What is your age?",
            replies='["<18", "18-24", "25-34", "35+"]',
            resourceAnswers=["18-24"],
            questionType="Multiple Choice",
            isActive=True,
        )
        SurveyQuestion.objects.create(
            surveyQuestionID=2,
            surveyID=self.survey,
            questionID=question2,
            isActive=True,
        )
        self.assertEqual(Question.objects.count(), 2, "Two questions should exist")
        self.assertEqual(
            SurveyQuestion.objects.count(), 2, "Survey should have multiple questions"
        )

    def test_WhenQuestionIsDeleted_SurveyRemains(self):
        self.question.delete()
        self.assertEqual(Question.objects.count(), 0, "Question should be deleted")
        self.assertEqual(Survey.objects.count(), 1, "Survey should remain")
        self.assertEqual(
            SurveyQuestion.objects.count(),
            0,
            "SurveyQuestion should be deleted with Question",
        )
