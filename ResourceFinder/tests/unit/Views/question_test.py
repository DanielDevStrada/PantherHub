from django.test import TestCase, Client
from django.urls import reverse

from ResourceFinder.models.question import Question


class QuestionViewsTest(TestCase):
    NONEXISTENT_QUESTION_MSG = "Nonexistent question should return a 404 status"

    def setUp(self):
        self.client = Client()
        self.question = Question.objects.create(
            questionID=1,
            questionText="Are you in need of tutoring?",
            replies=[{"option1": "Yes"}, {"option2": "No"}],
            resourceAnswers=[{"resource": "Navigate360"}],
            questionType="Multiple Choice",
            isActive=True,
        )

    def test_get_all_questions(self):
        response = self.client.get(reverse("questions_all"))
        self.assertEqual(response.status_code, 200)

    def test_get_question_create(self):
        response = self.client.get(reverse("questions_create"))
        self.assertEqual(response.status_code, 200)

    def test_post_question_create(self):
        create_data = {
            "questionText": "What is your favorite color?",
            "replies": '[{"r": "Red"}, {"b": "Blue"}, {"g": "Green"}]',
            "resourceAnswers": '[{"resource": "Colors"}]',
            "questionType": "Multiple Choice",
            "isActive": True,
        }
        response = self.client.post(reverse("questions_create"), data=create_data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("questions_all"))

        new_question = Question.objects.get(questionText="What is your favorite color?")

        self.assertEqual(
            new_question.replies, [{"r": "Red"}, {"b": "Blue"}, {"g": "Green"}]
        )
        self.assertEqual(new_question.resourceAnswers, [{"resource": "Colors"}])
        self.assertEqual(new_question.questionType, "Multiple Choice")
        self.assertEqual(new_question.isActive, True)

    def test_post_resource_create_invalid_data(self):
        create_data = {}

        response = self.client.post(reverse("questions_create"), data=create_data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")

    def test_get_question_edit(self):
        response = self.client.get(
            reverse("questions_edit", kwargs={"pk": self.question.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_post_question_edit(self):
        edit_data = {
            "questionText": "Are you in need of tutoring?",
            "replies": '[{"option1": "Yes"}, {"option2": "No"}]',
            "resourceAnswers": '[{"resource": "Navigate360"}, {"resource": "Student Success Center"}]',
            "questionType": "Multiple Choice",
            "isActive": True,
        }
        response = self.client.post(
            reverse("questions_edit", kwargs={"pk": self.question.pk}), data=edit_data
        )
        self.assertEqual(response.status_code, 302)

        self.question.refresh_from_db()

        self.assertEqual(self.question.questionText, edit_data["questionText"])
        self.assertEqual(self.question.replies, [{"option1": "Yes"}, {"option2": "No"}])
        self.assertEqual(
            self.question.resourceAnswers,
            [{"resource": "Navigate360"}, {"resource": "Student Success Center"}],
        )
        self.assertEqual(self.question.questionType, edit_data["questionType"])
        self.assertEqual(self.question.isActive, edit_data["isActive"])

    def test_post_question_update_invalid_data(self):
        edit_data = {}

        response = self.client.post(
            reverse("questions_edit", kwargs={"pk": self.question.pk}), data=edit_data
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")

    def test_get_question_delete(self):
        response = self.client.get(
            reverse("questions_delete", kwargs={"pk": self.question.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_get_question_delete_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse("questions_delete", kwargs={"pk": 999}))
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_QUESTION_MSG)

    def test_post_question_delete(self):
        response = self.client.post(
            reverse("questions_delete", kwargs={"pk": self.question.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Question.objects.filter(pk=self.question.pk).exists())
