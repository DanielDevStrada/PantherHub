import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.question import Question


class QuestionModelTest(TestCase):
    testQuestion = "What is your favorite color?"

    def setUp(self):
        self.question = Question.objects.create(
            questionID=1,
            questionText=self.testQuestion,
            replies=["Red", "Blue", "Green"],
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
        )

    def test_WhenQuestionIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual(
            1,
            self.question.questionID,
            msg="Question questionID was not auto-populated to 1.",
        )
        self.assertEqual(
            self.testQuestion,
            self.question.questionText,
            msg="Question questionText was not set correctly.",
        )
        self.assertEqual(
            ["Red", "Blue", "Green"],
            self.question.replies,
            msg="Question replies was not set correctly.",
        )
        self.assertEqual(
            ["Red"],
            self.question.resourceAnswers,
            msg="Question resourceAnswers was not set correctly.",
        )
        self.assertEqual(
            "Multiple Choice",
            self.question.questionType,
            msg="Question questionType was not set correctly.",
        )
        self.assertEqual(
            True,
            self.question.isActive,
            msg="Question isActive did not auto-populated to True.",
        )
        self.assertIsNotNone(
            self.question.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "What is your favorite color?",
            str(self.question),
            msg="String representation of the Question model is incorrect.",
        )
