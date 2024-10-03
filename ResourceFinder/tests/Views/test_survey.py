from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.survey import Survey


class SurveyViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.survey1 = Survey.objects.create(
            departmentID="01",
            resourceID="01",
            isActive=True)
        self.survey2 = Survey.objects.create(
            departmentID="02",
            resourceID="02",
            isActive=False,
            createdOn="2024-09-19 10:00:00")

    def test_get_all_surveys(self):
        response = self.client.get(reverse('surveys'))
        self.assertEqual(response.status_code, 200)

    def test_get_single_survey(self):
        response = self.client.get(reverse('surveys_detail', kwargs={'pk': self.survey1.pk}))
        self.assertEqual(response.status_code, 200)

    def test_get_survey_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse('surveys_detail', kwargs={'pk': 999}))  # Assume 999 doesn't exist
        self.assertEqual(response.status_code, 404, msg="Nonexistent survey should return a 404 status")
