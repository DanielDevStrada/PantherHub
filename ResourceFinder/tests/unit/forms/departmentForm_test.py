import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()

from ResourceFinder.models.department import Department
from ResourceFinder.forms.departmentForm import DepartmentModelForm


class TestDepartmentModelForm(TestCase):

    def test_valid_form(self):
        data = {
            "departmentID": 1,
            "departmentName": "HR",
            "departmentHead": "John Doe",
            "departmentPhone": "1234567890",
            "departmentAddress": "Building A",
        }
        form = DepartmentModelForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_form(self):
        data = {
            "departmentID": 1,
            "departmentName": "",
            "departmentHead": "John Doe",
            "departmentPhone": "1234567890",
            "departmentAddress": "Building A",
        }
        form = DepartmentModelForm(data=data)
        self.assertFalse(form.is_valid())
