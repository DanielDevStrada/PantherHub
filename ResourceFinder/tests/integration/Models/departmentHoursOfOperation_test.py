import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.departmentHoursOfOperation import DepartmentHoursOfOperation
from ResourceFinder.models.department import Department


class DepartmentHoursOfOperationIntegrationTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            departmentID=1, departmentName="abc123"
        )
        self.departmentHoursOfOperation = DepartmentHoursOfOperation.objects.create(
            departmentHoursOfOperationID=1,
            department=self.department,
            dayOfWeek="M",
            openTime="08:00",
            closeTime="17:00",
        )

    def test_WhenDepartmentIsDeleted_ThenDepartmentHoursShouldDelete(self):
        self.assertEqual(
            DepartmentHoursOfOperation.objects.count(),
            1,
            msg="DepartmentHoursOfOperation failed to be created",
        )
        self.assertEqual(
            Department.objects.count(), 1, msg="Department failed to be created"
        )
        self.department.delete()
        self.assertEqual(
            DepartmentHoursOfOperation.objects.count(),
            0,
            msg="DepartmentHoursOfOperation failed to be deleted",
        )
        self.assertEqual(
            Department.objects.count(),
            0,
            msg="Department did not cascade delete with DepartmentHoursOfOperation",
        )

    def test_GivenADepartmentHasManyHoursOfOperation_ThenManyHoursOfOperationShouldExist(
        self,
    ):
        self.departmentHoursOfOperation2 = DepartmentHoursOfOperation.objects.create(
            departmentHoursOfOperationID=2,
            department=self.department,
            dayOfWeek="T",
            openTime="08:00",
            closeTime="17:00",
        )
        self.assertEqual(
            DepartmentHoursOfOperation.objects.count(),
            2,
            msg="DepartmentHoursOfOperation failed to be created",
        )
        self.assertEqual(
            Department.objects.count(), 1, msg="Department failed to be created"
        )
        self.department.delete()
        self.assertEqual(
            DepartmentHoursOfOperation.objects.count(),
            0,
            msg="DepartmentHoursOfOperation failed to be deleted",
        )
        self.assertEqual(
            Department.objects.count(),
            0,
            msg="Department did not cascade delete with DepartmentHoursOfOperation",
        )
