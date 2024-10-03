from django.db import models
from .base import BaseModel
from ResourceFinder.models.resource import Resource


class Survey(BaseModel):
    surveyID = models.AutoField(primary_key=True)
    resourceName = models.ForeignKey(Resource, null=True, on_delete=models.CASCADE)
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (f"Survey: {self.surveyID} - "
                f"(Resource ID: {self.resourceName})")
