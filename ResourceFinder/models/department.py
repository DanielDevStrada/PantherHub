from django.db import models

from .base import BaseModel


class Department(BaseModel):
    departmentID = models.AutoField(primary_key=True)
    departmentName = models.CharField(max_length=255, unique=True)
    departmentPhone = models.CharField(max_length=20)
    departmentAddress = models.CharField(max_length=255)
    departmentHead = models.CharField(max_length=255)

    def __str__(self):
        return self.departmentName
