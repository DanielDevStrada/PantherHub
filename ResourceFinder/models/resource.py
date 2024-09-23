from django.db import models
from .survey import Survey

class Resource(models.Model):
    surveyID = models.ForeignKey(Survey, on_delete=models.CASCADE)
    resourcePhone = models.CharField(max_length=20)
    resourceAddress = models.CharField(max_length=255)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resource: {self.resourceAddress} (Survey ID: {self.surveyID.id})"