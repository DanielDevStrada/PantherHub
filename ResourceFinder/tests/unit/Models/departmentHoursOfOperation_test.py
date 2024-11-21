import os

import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.department import Department
from ResourceFinder.models.departmentHoursOfOperation import DepartmentHoursOfOperation


class DepartmentHoursOfOperationModelTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            departmentID=1,
            departmentName="IT",
            departmentPhone="123-456-7890",
            departmentAddress="123 Main St",
            departmentHead="John Doe",
        )
        self.departmentHoursOfOperation = DepartmentHoursOfOperation.objects.create(
            departmentHoursOfOperationID=1,
            department=self.department,
            dayOfWeek="Th",
            openTime="08:00",
            closeTime="17:00",
        )

    def test_WhenDepartmentHoursOfOperationIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual(
            "Th",
            self.departmentHoursOfOperation.dayOfWeek,
            msg="DepartmentHoursOfOperation dayOfWeek was not set correctly.",
        )
        self.assertEqual(
            "08:00",
            self.departmentHoursOfOperation.openTime,
            msg="DepartmentHoursOfOperation openTime was not set correctly.",
        )
        self.assertEqual(
            "17:00",
            self.departmentHoursOfOperation.closeTime,
            msg="DepartmentHoursOfOperation closeTime was not set correctly.",
        )
        self.assertIsNotNone(
            self.departmentHoursOfOperation.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "DepartmentHoursOfOperation: Th -  08:00 to 17:00",
            str(self.departmentHoursOfOperation),
            msg="String representation of the DepartmentHoursOfOperation model is incorrect.",
        )
