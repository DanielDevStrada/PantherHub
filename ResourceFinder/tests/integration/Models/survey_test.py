import os
import django
from django.test import TestCase


os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.models.question import Question


class SurveyIntegrationTest(TestCase):

    def setUp(self):
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies="Red, Green, Blue",
            resourceAnswers="Red: True",
            questionType="Multiple Choice",
            isActive=True,
        )

        self.resource = Resource.objects.create(
            resourceID=1,
            resourceName="abc123",
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St",
        )
        self.survey = Survey.objects.create(
            surveyID=1,
            isActive=True,
            resourceName=self.resource,
        )
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1,
            surveyID=self.survey,
            questionID=self.question,
            isActive=True,
        )


    def test_WhenSurveyIsDeleted_ThenResourceShouldRemain(self):
        self.assertEqual(Resource.objects.count(), 1, msg="Resource should be created")
        self.assertEqual(Survey.objects.count(), 1, msg="Survey should be created")

        self.survey.delete()
        self.assertEqual(Survey.objects.count(), 0, msg="Survey should be deleted")

        self.assertEqual(Resource.objects.count(), 1)
        self.assertEqual(
            Resource.objects.first().resourceName,
            "abc123",
            msg="Resource should remain after survey deletion",
        )

    def test_WhenSurveyIsDeleted_ThenSurveyQuestionShouldAlsoDelete(self):
        self.assertEqual(Survey.objects.count(), 1, "Survey should be created")
        self.assertEqual(
            SurveyQuestion.objects.count(), 1, "SurveyQuestion should be created"
        )
        self.survey.delete()
        self.assertEqual(Survey.objects.count(), 0, "Survey should be deleted")
        self.assertEqual(
            SurveyQuestion.objects.count(),
            0,
            "SurveyQuestion should be deleted with Survey",
        )

    def test_WhenSurveyIsDeleted_OtherSurveyQuestionsRemain(self):
        resource2 = Resource.objects.create(
            resourceID=2,
            resourceName="def456",
            resourcePhone="098-765-4321",
            resourceAddress="456 Elm St",
        )
        survey2 = Survey.objects.create(
            surveyID=2,
            isActive=True,
            resourceName=resource2
        )
        survey_question2 = SurveyQuestion.objects.create(
            surveyQuestionID=2,
            surveyID=survey2,
            questionID=self.question,
            isActive=True,
        )

        self.assertEqual(Survey.objects.count(), 2, "Two Surveys should be created")
        self.assertEqual(
            SurveyQuestion.objects.count(), 2, "Two SurveyQuestions should be created"
        )

        # Delete the first survey
        self.survey.delete()

        self.assertEqual(
            Survey.objects.count(), 1, "One Survey should remain after deletion"
        )
        self.assertEqual(
            SurveyQuestion.objects.count(),
            1,
            "One SurveyQuestion should remain after deletion",
        )
        self.assertEqual(
            survey2, Survey.objects.first(), "Remaining Survey should be survey2"
        )
        self.assertEqual(
            survey_question2,
            SurveyQuestion.objects.first(),
            "Remaining SurveyQuestion should be survey_question2",
        )

    def test_WhenSurveyIsDeleted_ThenQuestionShouldRemain(self):
        self.assertEqual(Survey.objects.count(), 1, "Survey should be created")
        self.survey.delete()
        self.assertEqual(Survey.objects.count(), 0, "Survey should be deleted")
        self.assertEqual(
            SurveyQuestion.objects.count(),
            0,
            "SurveyQuestion should be deleted with Survey",
        )
        self.assertEqual(Question.objects.count(), 1, "Question should remain")
