from django.db import models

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
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resource: {self.resourceName}"