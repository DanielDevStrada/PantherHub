import hashlib
import os
from importlib.resources import Resource

from django.db import models
from django.dispatch import receiver

from django.forms import ModelForm

from ResourceFinder.models.department import Department
from .base import BaseModel


class Resource(BaseModel):
    resourceID = models.AutoField(primary_key=True)
    resourceName = models.CharField(max_length=255, unique=True)
    department = models.ForeignKey(Department, null=True, on_delete=models.PROTECT)
    resourcePhone = models.CharField(max_length=20)
    resourceAddress = models.CharField(max_length=255)
    resourceDescription = models.TextField(max_length=1000, blank=True)
    resourceFile = models.FileField(upload_to="resource_files/", blank=True, null=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resource: {self.resourceName}"

    def _delete_old_file(self, old_instance):
        if old_instance.resourceFile and old_instance.resourceFile != self.resourceFile:
            if os.path.isfile(old_instance.resourceFile.path):
                if (
                    not Resource.objects.filter(resourceFile=old_instance.resourceFile)
                    .exclude(pk=self.pk)
                    .exists()
                ):
                    os.remove(old_instance.resourceFile.path)

    def _reuse_existing_file(self):
        new_file_hash = hashlib.md5(self.resourceFile.read()).hexdigest()
        self.resourceFile.seek(0)  # Reset file pointer after reading

        for resource in Resource.objects.exclude(pk=self.pk):
            if resource.resourceFile:
                existing_file_hash = hashlib.md5(
                    resource.resourceFile.read()
                ).hexdigest()
                resource.resourceFile.seek(0)  # Reset file pointer after reading
                if new_file_hash == existing_file_hash:
                    self.resourceFile = resource.resourceFile
                    break

    def save(self, *args, **kwargs):
        try:
            old_instance = Resource.objects.get(pk=self.pk)
            self._delete_old_file(old_instance)
        except Resource.DoesNotExist:
            pass

        if self.resourceFile:
            self._reuse_existing_file()

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if (
            self.resourceFile
            and os.path.isfile(self.resourceFile.path)
            and not Resource.objects.filter(resourceFile=self.resourceFile)
            .exclude(pk=self.pk)
            .exists()
        ):
            os.remove(self.resourceFile.path)
        super().delete(*args, **kwargs)

    @receiver(models.signals.post_delete, sender=Resource)
    def auto_delete_file_on_delete(sender, instance, **kwargs):
        if instance.resourceFile and os.path.isfile(instance.resourceFile.path):
            os.remove(instance.resourceFile.path)
