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
            replies=json.dumps(["Yes", "No"]),
            resourceAnswers=[{"reply": "yes", "bool": True}],
            questionType="Multiple Choice",
            isActive=True,
        )

    def test_get_all_questions(self):
        # arrange
        url = reverse("questions_all")

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET all questions")

    def test_get_question_create(self):
        # arrange
        url = reverse("questions_create")

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET question create")

    def test_post_questions_all(self):
        # arrange
        url = reverse("questions_all")
        create_data = {
            "questionText": "What is your favorite color?",
            "replies": "red, blue, green",
            "resourceAnswers": '[{"reply": "red", "bool": true}, {"reply": "blue", "bool": false}, {"reply": "green", "bool": true}]',
            "questionType": "Multiple Choice",
            "isActive": True,
        }

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 302 for POST questions all")

    def test_post_question_create(self):
        # arrange
        url = reverse("questions_create")
        create_data = {
            "questionText": "What is your favorite color?",
            "replies": "red, blue, green",
            "resourceAnswers": '[{"reply": "red", "bool": true}, {"reply": "blue", "bool": false}, {"reply": "green", "bool": true}]',
            "questionType": "Select One",
            "isActive": True,
        }

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 302 for POST question create")
        self.assertRedirects(response, reverse("questions_all"), msg_prefix="Expected redirect to questions all")

        new_question = Question.objects.get(questionText="What is your favorite color?")
        self.assertEqual(new_question.replies, ["red", "blue", "green"], "Expected replies to match")

        self.assertEqual(new_question.questionType, "Select One", "Expected questionType to be 'Select One'")
        self.assertEqual(new_question.isActive, True, "Expected isActive to be True")

    def test_post_resource_create_invalid_data(self):
        # arrange
        url = reverse("questions_create")
        create_data = {}

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 200 for POST resource create with invalid data")

    def test_get_question_edit(self):
        # arrange
        url = reverse("questions_edit", kwargs={"pk": self.question.pk})

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET question edit")

    def test_post_question_edit(self):
        # arrange
        url = reverse("questions_edit", kwargs={"pk": self.question.pk})
        edit_data = {
            "questionText": "What is your favorite color?",
            "replies": "red, blue, green",
            "resourceAnswers": json.dumps(
                [{"reply": "red", "bool": True}, {"reply": "blue", "bool": False}, {"reply": "green", "bool": True}]
                ),
            "questionType": "Select One",
            "isActive": True,
        }

        # act
        response = self.client.post(url, data=edit_data)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 302 for POST question edit")

        self.question.refresh_from_db()
        self.assertEqual(self.question.questionText, edit_data["questionText"], "Expected questionText to match")
        self.assertEqual(self.question.replies, ["red", "blue", "green"], "Expected replies to match")
        self.assertEqual(
            self.question.resourceAnswers,
            [{"reply": "red", "bool": True}, {"reply": "blue", "bool": False}, {"reply": "green", "bool": True}],
            "Expected resourceAnswers to match"
        )
        self.assertEqual(self.question.questionType, edit_data["questionType"], "Expected questionType to match")
        self.assertEqual(self.question.isActive, edit_data["isActive"], "Expected isActive to match")

    def test_post_question_update_invalid_data(self):
        # arrange
        url = reverse("questions_edit", kwargs={"pk": self.question.pk})
        edit_data = {}

        # act
        response = self.client.post(url, data=edit_data)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 302 for POST question update with invalid data")

    def test_get_question_delete(self):
        # arrange
        url = reverse("questions_delete", kwargs={"pk": self.question.pk})

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET question delete")

    def test_get_question_delete_returns_404_for_nonexistent_key(self):
        # arrange
        url = reverse("questions_delete", kwargs={"pk": 999})

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_QUESTION_MSG)

    def test_post_question_delete(self):
        # arrange
        url = reverse("questions_delete", kwargs={"pk": self.question.pk})

        # act
        response = self.client.post(url)

        # assert
        self.assertEqual(response.status_code, 302, "Expected status code 302 for POST question delete")
        self.assertFalse(Question.objects.filter(pk=self.question.pk).exists(), "Expected question to be deleted")