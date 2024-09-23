import os
import django
from django.test import TestCase
from django.conf import settings

os.environ['DJANGO_SETTINGS_MODULE'] = 'PantherHub.settings'
django.setup()

from ...models.resource import Resource
from ...models.survey import Survey


class ResourceModelTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create(
            departmentID="1",
            resourceID="abc123",
            isActive=True)

        self.resource = Resource.objects.create(
            surveyID=self.survey,
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St",
            createdOn="2024-09-19 10:00:00"
        )

    def test_string_representation(self):
        """Test the __str__ method of Resource"""
        self.assertEqual(str(self.resource), "Resource: 123 Main St (Survey ID: 1)",
                         msg="String representation of the Resource model is incorrect.")

    def test_resource_creation(self):
        """Test if a Resource object is correctly created"""
        self.assertEqual(self.resource.resourcePhone, "123-456-7890",
                         msg="Resource phone number was not set correctly.")
        self.assertEqual(self.resource.resourceAddress, "123 Main St",
                         msg="Resource address was not set correctly.")
        self.assertEqual(self.resource.surveyID, self.survey,
                         msg="Survey foreign key was not set correctly.")

    def test_relationship_with_survey(self):
        """Test the ForeignKey relationship with the Survey model"""
        self.assertEqual(self.resource.surveyID.resourceID, "abc123",
                         msg="ForeignKey relationship with Survey model failed to return correct resourceID.")

    def test_default_createdOn(self):
        self.assertIsNotNone(self.resource.createdOn,
                             msg="The createdOn field should be auto-populated but it is None.")
