import os
import django
from django.test import TestCase


os.environ['DJANGO_SETTINGS_MODULE'] = 'PantherHub.settings'
django.setup()
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.resource import Resource


class ResourceIntegrationTest(TestCase):

    def setUp(self):
        self.resource = Resource.objects.create(
            resourceID=1,
            resourceName="abc123",
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St"
        )
        self.survey = Survey.objects.create(
            surveyID=1,
            resourceName=self.resource,
            isActive=True
        )

    def test_WhenResourceIsDeleted_ThenSurveyShouldAlsoDelete(self):
        self.assertEqual(Resource.objects.count(), 1,
                         msg="Resource failed to be created")
        self.assertEqual(Survey.objects.count(), 1,
                         msg="Survey failed to be created")
        self.resource.delete()
        self.assertEqual(Resource.objects.count(), 0,
                         msg="Resource failed to be deleted")
        self.assertEqual(Survey.objects.count(), 0,
                         msg="Survey did not cascade delete with resource")