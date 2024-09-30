from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey

class ResourceViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.survey = Survey.objects.create(departmentID="01", resourceID="02", isActive=True)
        self.resource = Resource.objects.create(surveyID=self.survey, resourcePhone="(098)765-4321", resourceAddress="001 W. Test Rd.")

    def test_resource_render_get(self):
        """Test if resource view renders successfully"""
        response = self.client.get(reverse('resource', kwargs={'pk': self.resource.pk}))

        self.assertEqual(response.status_code, 200, msg="view did not return successful response")
        self.assertTemplateUsed(response, 'resource.html')