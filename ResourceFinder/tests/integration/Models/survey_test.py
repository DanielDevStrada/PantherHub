import os
import django
from django.test import TestCase


os.environ['DJANGO_SETTINGS_MODULE'] = 'PantherHub.settings'
django.setup()
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.resource import Resource


class SurveyIntegrationTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create(
            surveyID=1,
            isActive=True
        )
        self.resource = Resource.objects.create(
            resourceID=1,
            resourceName="abc123",
            survey=self.survey,
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St"
        )

    def test_WhenSurveyIsDeleted_ThenResourceShouldRemain(self):
        self.assertEqual(Resource.objects.count(), 1,
                         msg="Resource should be created")
        self.assertEqual(Survey.objects.count(), 1,
                         msg="Survey should be created")

        self.survey.delete()
        self.assertEqual(Survey.objects.count(), 0,
                         msg="Survey should be deleted")

        self.assertEqual(Resource.objects.count(), 1)
        self.assertEqual(Resource.objects.first().resourceName, "abc123",
                         msg= "Resource should remain after survey deletion")
