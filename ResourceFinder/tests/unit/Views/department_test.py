# ResourceFinder/tests/unit/Views/department_test.py
from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.department import Department
from ResourceFinder.forms.departmentForm import DepartmentModelForm


class DepartmentViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.department = Department.objects.create(
            departmentName="Test Department",
            departmentPhone="123-456-7890",
            departmentAddress="123 Main St",
            departmentHead="Test Head",
        )

    def test_departments_all_view(self):
        response = self.client.get(reverse("departments_all"))
        assert (
            response.status_code == 200
        ), "Expected status code 200 for departments_all view"
        assert "departments_all.html" in [
            t.name for t in response.templates
        ], "Expected template 'departments_all.html' to be used"
        assert (
            "Test Department" in response.content.decode()
        ), "Expected response to contain 'Test Department'"

    def test_department_create_view_get(self):
        response = self.client.get(reverse("departments_create"))
        assert (
            response.status_code == 200
        ), "Expected status code 200 for create_department view"
        assert "departments_create.html" in [
            t.name for t in response.templates
        ], "Expected template 'departments_create.html' to be used"
        assert isinstance(
            response.context["form"], DepartmentModelForm
        ), "Expected form to be an instance of DepartmentModelForm"

    def test_department_create_view_post(self):
        response = self.client.post(
            reverse("departments_create"),
            {
                "departmentName": "New Department",
                "departmentPhone": "987-654-3210",
                "departmentAddress": "456 Elm St",
                "departmentHead": "New Head",
            },
        )
        assert (
            response.status_code == 302
        ), "Expected status code 302 for successful department creation"
        assert response.url == reverse(
            "departments_all"
        ), "Expected redirect to departments_all view"
        assert Department.objects.filter(
            departmentName="New Department"
        ).exists(), "Expected 'New Department' to be created"

    def test_department_update_view_get(self):
        response = self.client.get(
            reverse("departments_edit", args=[self.department.departmentID])
        )
        assert (
            response.status_code == 200
        ), "Expected status code 200 for edit_department view"
        assert "departments_edit.html" in [
            t.name for t in response.templates
        ], "Expected template 'departments_edit.html' to be used"
        assert isinstance(
            response.context["form"], DepartmentModelForm
        ), "Expected form to be an instance of DepartmentModelForm"

    def test_department_update_view_post(self):
        response = self.client.post(
            reverse("departments_edit", args=[self.department.departmentID]),
            {
                "departmentName": "Updated Department",
                "departmentPhone": "987-654-3210",
                "departmentAddress": "456 Elm St",
                "departmentHead": "Updated Head",
            },
        )
        assert (
            response.status_code == 302
        ), "Expected status code 302 for successful department update"
        assert response.url == reverse(
            "departments_all"
        ), "Expected redirect to departments_all view"
        self.department.refresh_from_db()
        assert (
            self.department.departmentName == "Updated Department"
        ), "Expected department name to be updated to 'Updated Department'"

    def test_department_delete_view_get(self):
        response = self.client.get(
            reverse("departments_delete", args=[self.department.departmentID])
        )
        assert (
            response.status_code == 200
        ), "Expected status code 200 for delete_department view"
        assert "departments_delete.html" in [
            t.name for t in response.templates
        ], "Expected template 'departments_delete.html' to be used"

    def test_department_delete_view_post(self):
        response = self.client.post(
            reverse("departments_delete", args=[self.department.departmentID])
        )
        assert (
            response.status_code == 302
        ), "Expected status code 302 for successful department deletion"
        assert response.url == reverse(
            "departments_all"
        ), "Expected redirect to departments_all view"
        assert not Department.objects.filter(
            departmentID=self.department.departmentID
        ).exists(), "Expected department to be deleted"
