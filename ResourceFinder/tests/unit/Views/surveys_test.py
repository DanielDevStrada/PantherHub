from django.test import TestCase, Client
from django.urls import reverse
import json
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.department import Department
from ResourceFinder.models.question import Question
from ResourceFinder.models.surveyQuestion import SurveyQuestion
from ResourceFinder.models.resource import Resource


class SurveyViewsTest(TestCase):
    NONEXISTENT_SURVEY_MSG = "Nonexistent survey should return a 404 status"

    def setUp(self):
        self.client = Client()
        self.department1 = Department.objects.create(
            departmentName="Dep of Testing",
            departmentPhone="(109)876-5432",
            departmentAddress="002. E. Test St.",
            departmentHead="John Test",
        )
        self.resource = Resource.objects.create(
            resourceName="Testing Resource",
            department=self.department1,
            resourcePhone="(098)765-4321",
            resourceAddress="001 W. Test Rd.",
        )
        self.survey = Survey.objects.create(
            surveyID=3, isActive=True, resourceName=self.resource
        )
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies=json.dumps(["Red", "Green", "Blue"]),
            resourceAnswers=json.dumps([{"reply": "Red", "bool": True}]),
            questionType="Multiple Choice",
            isActive=True,
        )
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1,
            surveyID=self.survey,
            questionID=self.question,
            isActive=True,
        )

    def test_get_all_surveys_all(self):
        # arrange
        url = reverse("surveys_all")

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET all surveys")

    def test_get_single_survey(self):
        # arrange
        url = reverse("surveys_detail", kwargs={"pk": self.survey.pk})

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET single survey")
        self.assertEqual(
            response.context["survey"],
            self.survey,
            "The context should contain the requested survey",
        )

    def test_get_single_survey_404(self):
        # arrange
        url = reverse("surveys_detail", kwargs={"pk": 999})

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_SURVEY_MSG)

    def test_post_survey_with_valid_answers_displays_resources(self):
        # arrange
        url = reverse("surveys_detail", kwargs={"pk": self.survey.pk})
        data = {f"question_{self.question.pk}": "Red"}

        # act
        response = self.client.post(url, data=data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST survey with valid answers")
        self.assertIn(
            "resources",
            response.context,
            "Context should contain 'resources' after submitting survey",
        )
        self.assertTrue(
            response.context["resources"],
            "Resources should be returned for valid answers",
        )
        self.assertContains(
            response,
            "Recommended Resources",
            msg_prefix="Resources header should be displayed",
        )
        self.assertContains(
            response,
            self.resource.resourceName,
            msg_prefix="Resource name should be displayed",
        )

    def test_post_survey_with_invalid_answers(self):
        # arrange
        url = reverse("surveys_detail", kwargs={"pk": self.survey.pk})
        data = {f"question_{self.question.pk}": "Invalid Answer"}

        # act
        response = self.client.post(url, data=data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST survey with invalid answers")
        self.assertIn(
            "form", response.context, "Context should contain 'form' for invalid data"
        )
        self.assertNotIn(
            "resources",
            response.context,
            "Resources should not be in context for invalid form",
        )

    def test_get_resources_no_exact_match(self):
        # arrange
        url = reverse("surveys_detail", kwargs={"pk": self.survey.pk})
        data = {f"question_{self.question.pk}": "Green"}

        # act
        response = self.client.post(url, data=data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST survey with no exact match")
        self.assertIn(
            "resources",
            response.context,
            "Context should contain 'resources' even when there's no match",
        )
        self.assertFalse(
            response.context["resources"],
            "Resources should be an empty QuerySet when there's no match",
        )

    def test_get_resources_multiple_exact_matches(self):
        # arrange
        question2 = Question.objects.create(
            questionID=2,
            questionText="What's your second favorite color?",
            replies=json.dumps(["Yellow", "Red"]),
            resourceAnswers=json.dumps([{"reply": "Red", "bool": True}]),
            questionType="Multiple Choice",
            isActive=True,
        )

        SurveyQuestion.objects.create(
            surveyID=self.survey, questionID=question2, isActive=True
        )
        url = reverse("surveys_detail", kwargs={"pk": self.survey.pk})
        data = {
            f"question_{self.question.pk}": "Red",
            f"question_{question2.pk}": "Red",
        }

        # act
        response = self.client.post(url, data=data)

        # assert
        self.assertEqual(response.status_code, 200,
                         "Expected status code 200 for POST survey with multiple exact matches")
        self.assertIn(
            "resources",
            response.context,
            "Resources should be in context for valid matches",
        )
        self.assertTrue(
            response.context["resources"].exists(),
            "Resources should be returned for multiple matching answers",
        )

    def test_get_survey_create(self):
        # arrange
        url = reverse("surveys_create")

        # act
        response = self.client.get(url)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for GET survey create")

    def test_post_survey_create(self):
        # arrange
        url = reverse("surveys_create")
        create_data = {
            "resourceName": self.resource.pk,
            "isActive": True,
            "questions": [self.question.pk],
        }

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST survey create")

        new_survey = Survey.objects.get(surveyID=self.survey.surveyID)
        self.assertEqual(new_survey.resourceName.pk, create_data["resourceName"], "Expected resourceName to match")
        self.assertEqual(new_survey.isActive, create_data["isActive"], "Expected isActive to match")
        self.assertEqual(
            list(new_survey.questions.values_list("pk", flat=True)),
            create_data["questions"],
            "Expected questions to match",
        )

    def test_post_survey_create_invalid_data(self):
        # arrange
        url = reverse("surveys_create")
        create_data = {}

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST survey create with invalid data")
        self.assertContains(response, "This field is required", msg_prefix="Expected 'This field is required' message")

    def test_post_surveys_all(self):
        # arrange
        url = reverse("surveys_all")
        create_data = {
            "resourceName": self.resource.pk,
            "isActive": True,
            "questions": [self.question.pk],
        }

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST surveys all")

    def test_post_surveys_all_invalid_data(self):
        # arrange
        url = reverse("surveys_all")
        create_data = {}

        # act
        response = self.client.post(url, data=create_data)

        # assert
        self.assertEqual(response.status_code, 200, "Expected status code 200 for POST surveys all with invalid data")