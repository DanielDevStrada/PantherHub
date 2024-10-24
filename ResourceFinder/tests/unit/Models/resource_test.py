import os
import django
from django.test import TestCase
os.environ['DJANGO_SETTINGS_MODULE'] = 'PantherHub.settings'
django.setup()
from ResourceFinder.models.resource import Resource



class ResourceModelTest(TestCase):

    def setUp(self):
        self.resource = Resource.objects.create(
            resourceID=1,
            resourceName="abc123",
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St",
            resourceDescription="Description"
        )

    def test_ResourceIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual("123-456-7890", self.resource.resourcePhone,
                         msg="Resource phone number was not set correctly.")
        self.assertEqual("123 Main St", self.resource.resourceAddress,
                         msg="Resource address was not set correctly.")
        self.assertIsNotNone(self.resource.createdOn,
                             msg="The createdOn field should be auto-populated but it is None.")
        self.assertEqual("Resource: abc123", str(self.resource),
                         msg="String representation of the Resource model is incorrect.")
        self.assertEqual("Description", self.resource.resourceDescription,
                         msg="Resource description was not set correctly.")
