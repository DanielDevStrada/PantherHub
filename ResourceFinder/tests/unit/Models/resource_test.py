import hashlib
import os
import time

import django
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings

os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.resource import Resource


TEMP_MEDIA_ROOT = "/tmp/media"


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class ResourceModelTest(TestCase):

    def setUp(self):
        os.makedirs(TEMP_MEDIA_ROOT, exist_ok=True)

        self.file_content = b"This is a test file."
        self.file = SimpleUploadedFile("test_file.txt", self.file_content)
        self.resource = Resource.objects.create(
            resourceID=1,
            resourceName="abc123",
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St",
            resourceDescription="Description",
            resourceFile=self.file,
        )

    def tearDown(self):
        if self.resource.pk and self.resource.resourceFile:
            if not self.resource.resourceFile.closed:
                self.resource.resourceFile.close()
            retry_count = 5
            while retry_count > 0:
                try:
                    self.resource.resourceFile.delete(save=False)
                    self.resource.delete()
                    break
                except PermissionError:
                    retry_count -= 1
                    time.sleep(0.1)

    def test_ResourceIsCreated_ThenAllAttributesShouldExist(self):
        print(f"Resource created with ID: {self.resource.pk}")
        self.assertEqual(
            "123-456-7890",
            self.resource.resourcePhone,
            msg="Resource phone number was not set correctly.",
        )
        self.assertEqual(
            "123 Main St",
            self.resource.resourceAddress,
            msg="Resource address was not set correctly.",
        )
        self.assertIsNotNone(
            self.resource.createdOn,
            msg="The createdOn field should be auto-populated but it is None.",
        )
        self.assertEqual(
            "Resource: abc123",
            str(self.resource),
            msg="String representation of the Resource model is incorrect.",
        )
        self.assertEqual(
            "Description",
            self.resource.resourceDescription,
            msg="Resource description was not set correctly.",
        )

    def test_delete_removes_file(self):
        file_path = self.resource.resourceFile.path
        print(f"File path before delete: {file_path}")
        self.resource.delete()
        print(f"File path after delete: {file_path}")

        self.assertFalse(
            os.path.exists(file_path),
            msg="The file should be deleted if it is no longer in use.",
        )

    def test_save_reuses_existing_file(self):
        # Create a new file with the same content for the second resource
        new_file_content = ContentFile(self.file_content, name="test_file.txt")
        resource2 = Resource.objects.create(
            resourceID=2,
            resourceName="def456",
            resourcePhone="123-456-7890",
            resourceAddress="123 Main St",
            resourceDescription="Description",
            resourceFile=new_file_content,
        )
        print(f"Resource2 created with file: {resource2.resourceFile}")

        # Reset file pointer to the beginning before reading again
        self.resource.resourceFile.seek(0)
        resource2.resourceFile.seek(0)

        resource1_file_hash = hashlib.md5(self.resource.resourceFile.read()).hexdigest()
        resource2_file_hash = hashlib.md5(resource2.resourceFile.read()).hexdigest()

        self.assertEqual(
            resource1_file_hash,
            resource2_file_hash,
            msg="The file should be reused if it is the same as an existing file.",
        )

    def test_save_deletes_old_file(self):
        new_file = SimpleUploadedFile("test_file2.txt", b"This is a test file.")
        old_file_path = self.resource.resourceFile.path
        self.resource.resourceFile = new_file
        self.resource.save()
        new_file_path = self.resource.resourceFile.path

        print(f"Old file path: {old_file_path}")
        print(f"New file path: {new_file_path}")

        self.assertFalse(
            os.path.exists(old_file_path),
            msg="The old file should be deleted when a new file is uploaded.",
        )
        self.assertTrue(
            os.path.exists(new_file_path),
            msg="The new file should exist after being uploaded.",
        )
        self.assertEqual(
            1,
            Resource.objects.filter(resourceFile=self.resource.resourceFile).count(),
            msg="There should only be one file in the database.",
        )
