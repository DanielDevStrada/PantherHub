import os
import django
from django.test import TestCase

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.survey import Survey


class SurveyModelTest(TestCase):

    def setUp(self):
        self.survey = Survey.objects.create()

    def test_WhenSurveyIsCreated_ThenAllAttributesShouldExist(self):
        self.assertEqual(
            1, self.survey.surveyID, msg="Survey surveyID was not auto-populated to 1."
        )
        self.assertEqual(
            True,
            self.survey.isActive,
            msg="Survey isActive did not auto-populated to True.",
        )
        self.assertIsNotNone(
            self.survey.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "Survey: 1 - (Resource ID: None)",
            str(self.survey),
            msg="String representation of the Survey model is incorrect.",
        )
