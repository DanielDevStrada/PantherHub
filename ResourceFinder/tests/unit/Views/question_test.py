from django.test import TestCase, Client
from django.urls import reverse
import json

from ResourceFinder.models.question import Question
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.department import Department


class QuestionViewsTest(TestCase):
    NONEXISTENT_QUESTION_MSG = "Nonexistent question should return a 404 status"

    def setUp(self):
        self.client = Client()
        self.department = Department.objects.create(
            departmentName="Dep of Testing",
            departmentPhone="(109)876-5432",
            departmentAddress="002. E. Test St.",
            departmentHead="John Test",
        )
        self.resource = Resource.objects.create(
            resourceName="Testing Resource",
            department=self.department,
            resourcePhone="(098)765-4321",
            resourceAddress="001 W. Test Rd.",
        )
        self.question = Question.objects.create(
            questionID=1,
            questionText="Are you in need of tutoring?",
            replies="yes, no",
            resourceAnswers=[self.resource.pk],
            questionType="Multiple Choice",
            isActive=True,
        )


    def test_get_all_questions(self):
        response = self.client.get(reverse("questions_all"))
        self.assertEqual(response.status_code, 200)

    def test_get_question_create(self):
        response = self.client.get(reverse("questions_create"))
        self.assertEqual(response.status_code, 200)

    def test_post_questions_all(self):
        create_data = {
            "questionText": "What is your favorite color?",
            "replies": 'red, blue, green',
            "resourceAnswers": [self.resource.pk],
            "questionType": "Multiple Choice",
            "isActive": True,
        }
        response = self.client.post(reverse("questions_all"), data=create_data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("questions_all"))

    def test_post_question_create(self):
        create_data = {
            "questionText": "What is your favorite color?",
            "replies": 'red, blue, green',
            "resourceAnswers": [self.resource.pk],
            "questionType": "Multiple Choice",
            "isActive": True,
        }
        response = self.client.post(reverse("questions_create"), data=create_data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("questions_all"))

        new_question = Question.objects.get(questionText="What is your favorite color?")

        self.assertEqual(
            json.loads(new_question.replies),
            ["red", "blue", "green"]
        )
        self.assertEqual(
            json.loads(new_question.resourceAnswers),
            [{"id": self.resource.resourceID, "name": self.resource.resourceName}]
        )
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
            "replies": "yes, no, maybe",
            "resourceAnswers": [self.resource.pk],
            "questionType": "Multiple Choice",
            "isActive": True,
        }
        response = self.client.post(
            reverse("questions_edit", kwargs={"pk": self.question.pk}), data=edit_data
        )
        self.assertEqual(response.status_code, 302)

        self.question.refresh_from_db()

        self.assertEqual(self.question.questionText, edit_data["questionText"])
        self.assertEqual(self.question.replies, '["yes", "no", "maybe"]')
        self.assertEqual(
            self.question.resourceAnswers,
            '[{"id": 1, "name": "Testing Resource"}]',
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
