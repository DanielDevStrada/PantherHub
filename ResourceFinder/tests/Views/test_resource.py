from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey


class ResourceViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.survey = Survey.objects.create(
            departmentID="01",
            resourceID="02",
            isActive=True
        )
        self.resource = Resource.objects.create(
            surveyID=self.survey,
            resourcePhone="(098)765-4321",
            resourceAddress="001 W. Test Rd."
        )

    def test_get_all_resources(self):
        response = self.client.get(reverse('resources'))
        self.assertEqual(response.status_code, 200)

    def test_get_single_resource(self):
        response = self.client.get(reverse('resources_detail', kwargs={'pk': self.resource.pk}))
        self.assertEqual(response.status_code, 200)

    def test_get_resource_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse('resources_detail', kwargs={'pk': 999}))  # Assume 999 doesn't exist
        self.assertEqual(response.status_code, 404, msg="Nonexistent resource should return a 404 status")
