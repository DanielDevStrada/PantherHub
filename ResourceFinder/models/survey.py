from django.db import models
from .base import BaseModel
from ResourceFinder.models.surveyQuestion import SurveyQuestion


class Survey(BaseModel):
    surveyID = models.AutoField(primary_key=True)
    resourceName = models.OneToOneField(
        "ResourceFinder.resource", null=True, on_delete=models.CASCADE
    )
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)
    questions = models.ManyToManyField(
        "ResourceFinder.question", through=SurveyQuestion, related_name="surveys"
    )

    def __str__(self):
        return f"Survey: {self.surveyID} - (Resource ID: {self.resourceName})"
