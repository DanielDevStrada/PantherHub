from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from .base import BaseModel

class SurveyQuestion(BaseModel):
    surveyQuestionID = models.AutoField(primary_key=True)
    surveyID = models.ForeignKey("ResourceFinder.survey", on_delete=models.CASCADE)
    questionID = models.ForeignKey("ResourceFinder.question", on_delete=models.CASCADE)
    isActive = models.BooleanField(default=True)
    createdOn = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.surveyQuestionID}"

    class Meta:
        unique_together = ("surveyID", "questionID")


@receiver(post_delete, sender="ResourceFinder.survey")
def delete_survey_questions(sender, instance, **kwargs):
    SurveyQuestion.objects.filter(surveyID=instance).delete()
