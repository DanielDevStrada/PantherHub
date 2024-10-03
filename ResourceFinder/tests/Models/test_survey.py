import os
import django
from django.test import TestCase
from django.conf import settings

os.environ['DJANGO_SETTINGS_MODULE'] = 'PantherHub.settings'
django.setup()

from ...models.survey import Survey


class SurveyModelTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create(
            departmentID="01",
            resourceID="01",
            isActive=True)

    def test_string_representation(self):
        self.assertEqual(
            str(self.survey),
            "Survey: 01 (Department ID: 01)",
            msg="String representation for Survey model is incorrect"
        )

    def test_survey_creation(self):
        self.assertEqual(self.survey.departmentID, "01",
                         msg="DepartmentID was not set correctly")
        self.assertEqual(self.survey.resourceID, "01",
                         msg="ResourceID was not set correctly")
        self.assertTrue(self.survey.isActive,
                        msg="isActive flag was not set correctly")

    def test_survey_auto_created_on(self):
        self.assertIsNotNone(self.survey.createdOn,
                             msg="createdOn field should be auto-populated but it is None")

    def test_survey_update(self):
        self.survey.isActive = False
        self.survey.save()
        updated_survey = Survey.objects.get(pk=self.survey.pk)
        self.assertFalse(updated_survey.isActive,
                         msg="Survey update for isActive did not save correctly")

    def test_survey_deletion(self):
        survey_count_before = Survey.objects.count()
        self.survey.delete()
        survey_count_after = Survey.objects.count()
        self.assertEqual(survey_count_before - 1, survey_count_after,
                         msg="Survey deletion did not work as expected")