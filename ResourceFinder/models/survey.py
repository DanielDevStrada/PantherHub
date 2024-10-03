from django.db import models

class Survey(models.Model):
    departmentID = models.CharField(max_length=255)
    resourceID = models.CharField(max_length=255)
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Survey: {self.resourceID} (Department ID: {self.departmentID})"