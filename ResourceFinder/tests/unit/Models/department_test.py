import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.department import Department


class DepartmentModelTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            departmentID=1,
            departmentName="abc123",
            departmentPhone="123-456-7890",
            departmentAddress="123 Main St",
        )

    def test_WhenDepartmentIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual(
            "123-456-7890",
            self.department.departmentPhone,
            msg="Department phone number was not set correctly.",
        )
        self.assertEqual(
            "123 Main St",
            self.department.departmentAddress,
            msg="Department address was not set correctly.",
        )
        self.assertIsNotNone(
            self.department.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "abc123",
            str(self.department),
            msg="String representation of the Department model is incorrect.",
        )
