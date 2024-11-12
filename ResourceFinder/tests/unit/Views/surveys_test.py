from django.test import TestCase, Client
from django.urls import reverse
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
            departmentHead="John Test"
        )
        self.resource = Resource.objects.create(
            resourceName="Testing Resource",
            department = self.department1,
            resourcePhone="(098)765-4321",
            resourceAddress="001 W. Test Rd."
        )
        self.survey = Survey.objects.create(
            surveyID=3,
            isActive=True,
            resourceName=self.resource
        )
        self.question = Question.objects.create(
            questionID=1,
            questionText="What is your favorite color?",
            replies=["Red", "Green", "Blue"],
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
            isActive=True
        )
        self.surveyQuestion = SurveyQuestion.objects.create(
            surveyQuestionID=1,
            surveyID=self.survey,
            questionID=self.question,
            isActive=True
        )

    def test_get_all_surveys(self):
        response = self.client.get(reverse('surveys'))
        self.assertEqual(response.status_code, 200)

    def test_get_all_surveys_all(self):
        response = self.client.get(reverse('surveys_all'))
        self.assertEqual(response.status_code, 200)

    def test_get_single_survey(self):
        response = self.client.get(reverse('survey_detail', kwargs={'pk': self.survey.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['survey'], self.survey, "The context should contain the requested survey")

    def test_get_single_survey_404(self):
        response = self.client.get(reverse('survey_detail', kwargs={'pk': 999}))
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_SURVEY_MSG)

    def test_post_survey_with_valid_answers_displays_resources(self):
        response = self.client.post(
            reverse('survey_detail', kwargs={'pk': self.survey.pk}),
            data={f'question_{self.question.pk}': 'Red'}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('resources', response.context, "Context should contain 'resources' after submitting survey")
        self.assertTrue(response.context['resources'], "Resources should be returned for valid answers")
        self.assertContains(response, "Recommended Resources", msg_prefix="Resources header should be displayed")
        self.assertContains(response, self.resource.resourceName, msg_prefix="Resource name should be displayed")

    def test_post_survey_with_invalid_answers(self):
        response = self.client.post(
            reverse('survey_detail', kwargs={'pk': self.survey.pk}),
            data={f'question_{self.question.pk}': 'Invalid Answer'}  # An answer that doesn't match any valid choice
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('form', response.context, "Context should contain 'form' for invalid data")
        self.assertNotIn('resources', response.context, "Resources should not be in context for invalid form")

    def test_get_resources_no_exact_match(self):
        response = self.client.post(
            reverse('survey_detail', kwargs={'pk': self.survey.pk}),
            data={f'question_{self.question.pk}': 'Green'}  # An answer that doesn’t match resourceAnswers
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('resources', response.context, "Context should contain 'resources' even when there's no match")
        self.assertFalse(response.context['resources'], "Resources should be an empty QuerySet when there's no match")

    def test_get_resources_multiple_exact_matches(self):
        # Create a second question with matching answers and add it to the survey
        question2 = Question.objects.create(
            questionID=2,
            questionText="What's your second favorite color?",
            replies=["Yellow", "Red"],
            resourceAnswers=["Red"],
            questionType="Multiple Choice",
            isActive=True
        )
        SurveyQuestion.objects.create(
            surveyID=self.survey,
            questionID=question2,
            isActive=True
        )

        response = self.client.post(
            reverse('survey_detail', kwargs={'pk': self.survey.pk}),
            data={
                f'question_{self.question.pk}': 'Red',
                f'question_{question2.pk}': 'Red'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('resources', response.context, "Resources should be in context for valid matches")
        self.assertTrue(response.context['resources'].exists(), "Resources should be returned for multiple matching answers")
