# ResourceFinder/tests/test_views.py
from django.test import TestCase, Client
from django.urls import reverse
from ResourceFinder.models.department import Department
from ResourceFinder.forms.departmentForm import DepartmentModelForm

class DepartmentViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.department = Department.objects.create(
            departmentName='Test Department',
            departmentPhone='123-456-7890',
            departmentAddress='123 Main St',
            departmentHead='Test Head'
        )

    def test_departments_all_view(self):
        response = self.client.get(reverse('departments_all'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'departments_all.html')
        self.assertContains(response, 'Test Department')

    def test_department_create_view_get(self):
        response = self.client.get(reverse('create_department'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'departments_create.html')
        self.assertIsInstance(response.context['form'], DepartmentModelForm)

    # ResourceFinder/tests/unit/Views/department_test.py

    def test_department_create_view_post(self):
        response = self.client.post(reverse('create_department'), {
            'departmentName': 'New Department',
            'departmentPhone': '987-654-3210',
            'departmentAddress': '456 Elm St',
            'departmentHead': 'New Head'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('departments_all'))
        self.assertTrue(Department.objects.filter(departmentName='New Department').exists())


    def test_department_update_view_get(self):
        response = self.client.get(reverse('edit_department', args=[self.department.departmentID]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'departments_edit.html')
        self.assertIsInstance(response.context['form'], DepartmentModelForm)

    def test_department_update_view_post(self):
        response = self.client.post(reverse('edit_department', args=[self.department.departmentID]), {
            'departmentName': 'Updated Department',
            'departmentPhone': '987-654-3210',
            'departmentAddress': '456 Elm St',
            'departmentHead': 'Updated Head'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('departments_all'))
        self.department.refresh_from_db()
        self.assertEqual(self.department.departmentName, 'Updated Department')


    def test_department_delete_view_get(self):
        response = self.client.get(reverse('delete_department', args=[self.department.departmentID]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'departments_delete.html')

    def test_department_delete_view_post(self):
        response = self.client.post(reverse('delete_department', args=[self.department.departmentID]))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('departments_all'))
        self.assertFalse(Department.objects.filter(departmentID=self.department.departmentID).exists())