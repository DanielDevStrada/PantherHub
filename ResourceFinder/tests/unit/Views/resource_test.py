from django.test import TestCase, Client
from django.urls import reverse

from ResourceFinder.models.department import Department
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey


class ResourceViewsTest(TestCase):
    NONEXISTENT_RESOURCE_MSG = "Nonexistent resource should return a 404 status"

    def setUp(self):
        self.client = Client()
        self.department1 = Department.objects.create(
            departmentName="Dep of Testing",
            departmentPhone="(109)876-5432",
            departmentAddress="002. E. Test St.",
            departmentHead="John Test",
        )
        self.department2 = Department.objects.create(
            departmentName="New Department",
            departmentPhone="(210)987-6543",
            departmentAddress="003. N Test Ave.",
            departmentHead="Steve Test",
        )
        self.resource = Resource.objects.create(
            resourceName="Testing Resource",
            department=self.department1,
            resourcePhone="(098)765-4321",
            resourceAddress="001 W. Test Rd.",
        )

    def test_get_single_resource(self):
        response = self.client.get(
            reverse("resources_detail", kwargs={"pk": self.resource.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_get_single_resource_suggestions(self):
        correct_suggestion = Resource.objects.create(
            resourceName="Correct Suggestion",
            department=self.department1,
            resourcePhone="(000)000-0001",
            resourceAddress="001 N. Suggestion St.",
        )
        Resource.objects.create(
            resourceName="Incorrect Suggestion",
            department=self.department2,
            resourcePhone="(000)000-0002",
            resourceAddress="001 S. Suggestion Ave.",
        )

        response = self.client.get(
            reverse("resources_detail", kwargs={"pk": self.resource.pk})
        )
        suggestions = response.context["suggestions"]
        total_resources = Resource.objects.count()
        self.assertEqual(len(suggestions), 1)
        self.assertEqual(total_resources, 3)
        self.assertEqual(correct_suggestion, suggestions[0])

    def test_get_resource_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse("resources_detail", kwargs={"pk": 999}))
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_RESOURCE_MSG)

    def test_get_resource_update(self):
        response = self.client.get(
            reverse("resources_edit", kwargs={"pk": self.resource.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_get_resource_update_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse("resources_edit", kwargs={"pk": 999}))
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_RESOURCE_MSG)

    def test_post_resource_update(self):
        update_data = {
            "resourceName": "New Name",
            "department": self.department2.pk,
            "resourcePhone": "(123)456-7890",
            "resourceAddress": "123 Update St.",
            "resourceDescription": "Updated Description",
        }
        response = self.client.post(
            reverse("resources_edit", kwargs={"pk": self.resource.pk}), data=update_data
        )
        self.assertEqual(response.status_code, 302)

        self.resource.refresh_from_db()

        self.assertEqual(self.resource.resourceName, update_data["resourceName"])
        self.assertEqual(self.resource.department.pk, update_data["department"])
        self.assertEqual(self.resource.resourcePhone, update_data["resourcePhone"])
        self.assertEqual(self.resource.resourceAddress, update_data["resourceAddress"])
        self.assertEqual(
            self.resource.resourceDescription, update_data["resourceDescription"]
        )

    def test_post_resource_update_without_description(self):
        update_data = {
            "resourceName": "No Description Resource",
            "department": self.department2.pk,
            "resourcePhone": "(123)456-7890",
            "resourceAddress": "123 Update St.",
        }

        response = self.client.post(
            reverse("resources_edit", kwargs={"pk": self.resource.pk}), data=update_data
        )
        self.assertEqual(response.status_code, 302)

    def test_post_resource_update_invalid_data(self):
        update_data = {}

        response = self.client.post(
            reverse("resources_edit", kwargs={"pk": self.resource.pk}), data=update_data
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")

    def test_get_resource_create(self):
        response = self.client.get(reverse("resources_create"))
        self.assertEqual(response.status_code, 200)

    def test_post_resource_create(self):
        create_data = {
            "resourceName": "Created Resource",
            "department": self.department1.pk,
            "resourcePhone": "(346)651-2308",
            "resourceAddress": "004 S. Create Rd.",
            "resourceDescription": "Created Description",
        }
        response = self.client.post(reverse("resources_create"), data=create_data)
        self.assertEqual(response.status_code, 302)

        new_resource = Resource.objects.get(resourceName="Created Resource")

        self.assertEqual(new_resource.resourceName, create_data["resourceName"])
        self.assertEqual(new_resource.department.pk, create_data["department"])
        self.assertEqual(new_resource.resourcePhone, create_data["resourcePhone"])
        self.assertEqual(new_resource.resourceAddress, create_data["resourceAddress"])
        self.assertEqual(
            new_resource.resourceDescription, create_data["resourceDescription"]
        )

    def test_post_resource_create_without_description(self):
        create_data = {
            "resourceName": "No Description Resource",
            "department": self.department1.pk,
            "resourcePhone": "(346)651-2308",
            "resourceAddress": "004 S. Create Rd.",
        }

        response = self.client.post(reverse("resources_create"), data=create_data)
        self.assertEqual(response.status_code, 302)

    def test_post_resource_create_invalid_data(self):
        create_data = {}

        response = self.client.post(reverse("resources_create"), data=create_data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required")

    def test_get_resource_delete(self):
        response = self.client.get(
            reverse("resources_delete", kwargs={"pk": self.resource.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_get_resource_delete_returns_404_for_nonexistent_key(self):
        response = self.client.get(reverse("resources_delete", kwargs={"pk": 999}))
        self.assertEqual(response.status_code, 404, msg=self.NONEXISTENT_RESOURCE_MSG)

    def test_post_resource_delete(self):
        response = self.client.post(
            reverse("resources_delete", kwargs={"pk": self.resource.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Resource.objects.filter(pk=self.resource.pk).exists())

    def test_get_resources_all(self):
        response = self.client.get(reverse("resources_all"))
        self.assertEqual(response.status_code, 200)

    def test_post_resources_all(self):
        create_data = {
            "resourceName": "Created Resource",
            "department": self.department1.pk,
            "resourcePhone": "(346)651-2308",
            "resourceAddress": "004 S. Create Rd.",
            "resourceDescription": "Created Description",
        }
        response = self.client.post(reverse("resources_all"), data=create_data)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("resources_all"))
