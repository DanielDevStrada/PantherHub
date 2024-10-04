from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.department import Department


class HomePageViewTest(TestCase):
    def setUp(self):
        self.client = Client()

        self.department = Department.objects.create(
            departmentName="Test Department",
            departmentPhone="(123)456-7890",
            departmentAddress="123 Test Street",
            departmentHead="John Doe"
        )

        self.resource = Resource.objects.create(
            resourceName="Test Resource",
            department=self.department,
            resourcePhone="(123)456-7890",
            resourceAddress="123 Test Street"
        )

        self.survey = Survey.objects.create(
            resourceName=self.resource,
            isActive=True
        )

    def test_get_all_models(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)